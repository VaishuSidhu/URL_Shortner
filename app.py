from flask import Flask, request, jsonify, redirect
from pymongo import MongoClient
import string
import random
import validators
import os
from datetime import datetime

app = Flask(__name__)

MONGO_URI = os.getenv('MONGO_URI', 'mongodb://localhost:27017/')
client = MongoClient(MONGO_URI)
db = client['url_shortener_db']
urls_collection = db['urls']

urls_collection.create_index('short_code', unique=True)
urls_collection.create_index('original_url')

SHORT_CODE_LENGTH = 6
BASE_URL = os.getenv('BASE_URL', 'http://localhost:5000/')


def generate_short_code(length=SHORT_CODE_LENGTH):
    characters = string.ascii_letters + string.digits
    return ''.join(random.choices(characters, k=length))


def get_unique_short_code():
    max_attempts = 10
    for _ in range(max_attempts):
        short_code = generate_short_code()
        if not urls_collection.find_one({'short_code': short_code}):
            return short_code
    return generate_short_code(SHORT_CODE_LENGTH + 2)


@app.route('/shorten', methods=['POST'])
def shorten_url():
    try:
        data = request.get_json()
        
        if not data or 'url' not in data:
            return jsonify({
                'error': 'Missing URL in request body',
                'message': 'Please provide a URL in JSON format: {"url": "your-url"}'
            }), 400
        
        original_url = data['url'].strip()
        
        if not validators.url(original_url):
            return jsonify({
                'error': 'Invalid URL format',
                'message': 'Please provide a valid URL (e.g., https://example.com)'
            }), 400
        
        existing_url = urls_collection.find_one({'original_url': original_url})
        
        if existing_url:
            short_url = BASE_URL + existing_url['short_code']
            return jsonify({
                'success': True,
                'original_url': original_url,
                'short_url': short_url,
                'short_code': existing_url['short_code'],
                'message': 'URL already exists, returning existing short code'
            }), 200
        
        short_code = get_unique_short_code()
        
        url_document = {
            'original_url': original_url,
            'short_code': short_code,
            'created_at': datetime.utcnow(),
            'click_count': 0
        }
        
        urls_collection.insert_one(url_document)
        short_url = BASE_URL + short_code
        
        return jsonify({
            'success': True,
            'original_url': original_url,
            'short_url': short_url,
            'short_code': short_code
        }), 201
        
    except Exception as e:
        return jsonify({
            'error': 'Internal server error',
            'message': str(e)
        }), 500


@app.route('/<short_code>', methods=['GET'])
def redirect_to_url(short_code):
    try:
        url_document = urls_collection.find_one({'short_code': short_code})
        
        if not url_document:
            return jsonify({
                'error': 'Short code not found',
                'message': f'No URL found for short code: {short_code}'
            }), 404
        
        urls_collection.update_one(
            {'short_code': short_code},
            {'$inc': {'click_count': 1}}
        )
        
        return redirect(url_document['original_url'], code=302)
        
    except Exception as e:
        return jsonify({
            'error': 'Internal server error',
            'message': str(e)
        }), 500


@app.route('/health', methods=['GET'])
def health_check():
    try:
        db.command('ping')
        return jsonify({
            'status': 'healthy',
            'message': 'URL Shortener API is running',
            'database': 'connected'
        }), 200
    except Exception as e:
        return jsonify({
            'status': 'unhealthy',
            'message': 'Database connection failed',
            'error': str(e)
        }), 500


@app.route('/', methods=['GET'])
def home():
    return jsonify({
        'message': 'Welcome to CodeAlpha URL Shortener API',
        'version': '1.0.0',
        'endpoints': {
            'POST /shorten': 'Shorten a long URL',
            'GET /<short_code>': 'Redirect to original URL',
            'GET /health': 'Health check endpoint'
        },
        'example_usage': {
            'shorten': {
                'method': 'POST',
                'url': BASE_URL + 'shorten',
                'body': {
                    'url': 'https://example.com/very/long/url'
                }
            }
        }
    }), 200


@app.errorhandler(404)
def not_found(error):
    return jsonify({
        'error': 'Not found',
        'message': 'The requested resource was not found'
    }), 404


@app.errorhandler(500)
def internal_error(error):
    return jsonify({
        'error': 'Internal server error',
        'message': 'An unexpected error occurred'
    }), 500


if __name__ == '__main__':
    port = int(os.getenv('PORT', 5000))
    debug = os.getenv('DEBUG', 'True').lower() == 'true'
    
    print(f"Starting URL Shortener API on port {port}...")
    print(f"Base URL: {BASE_URL}")
    
    app.run(host='0.0.0.0', port=port, debug=debug)
