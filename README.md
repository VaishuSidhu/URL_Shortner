# CodeAlpha_URLShortener

A simple and clean URL shortener backend built with Flask and MongoDB for internship submission.

## 📝 Project Description

This is a RESTful API-based URL shortener service that converts long URLs into short, manageable links. When users access the short URL, they are automatically redirected to the original long URL. The application handles duplicate URLs efficiently by returning existing short codes and includes comprehensive error handling.

## 🛠️ Tech Stack

- **Backend Framework**: Python Flask 3.0.0
- **Database**: MongoDB
- **Libraries**:
  - `pymongo` - MongoDB driver for Python
  - `validators` - URL validation
  - `python-dotenv` - Environment variable management

## ✨ Features

- ✅ Shorten long URLs to compact short codes
- ✅ Automatic redirection from short URL to original URL
- ✅ Duplicate URL handling (returns existing short code)
- ✅ URL validation
- ✅ Click tracking
- ✅ Comprehensive error handling
- ✅ RESTful API design
- ✅ Clean and well-commented code

## 📡 API Endpoints

### 1. Shorten URL
**Endpoint**: `POST /shorten`

**Request Body**:
```json
{
  "url": "https://www.example.com/very/long/url/that/needs/shortening"
}
```

**Success Response** (201 Created):
```json
{
  "success": true,
  "original_url": "https://www.example.com/very/long/url/that/needs/shortening",
  "short_url": "http://localhost:5000/aBc123",
  "short_code": "aBc123"
}
```

**Duplicate URL Response** (200 OK):
```json
{
  "success": true,
  "original_url": "https://www.example.com/very/long/url/that/needs/shortening",
  "short_url": "http://localhost:5000/aBc123",
  "short_code": "aBc123",
  "message": "URL already exists, returning existing short code"
}
```

**Error Response** (400 Bad Request):
```json
{
  "error": "Invalid URL format",
  "message": "Please provide a valid URL (e.g., https://example.com)"
}
```

### 2. Redirect to Original URL
**Endpoint**: `GET /<short_code>`

**Example**: `GET /aBc123`

**Success Response**: HTTP 302 redirect to original URL

**Error Response** (404 Not Found):
```json
{
  "error": "Short code not found",
  "message": "No URL found for short code: aBc123"
}
```

### 3. Health Check
**Endpoint**: `GET /health`

**Success Response** (200 OK):
```json
{
  "status": "healthy",
  "message": "URL Shortener API is running",
  "database": "connected"
}
```

### 4. API Information
**Endpoint**: `GET /`

**Success Response**: Returns API documentation and usage examples

## 🚀 Steps to Run the Project

### Prerequisites
- Python 3.8 or higher
- MongoDB installed and running locally
- pip (Python package manager)

### Installation Steps

1. **Clone or download the project**
   ```bash
   cd url_shortner
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**
   - Windows:
     ```bash
     venv\Scripts\activate
     ```
   - macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Start MongoDB**
   - Make sure MongoDB is running on `mongodb://localhost:27017/`
   - Windows: MongoDB should start automatically if installed as a service
   - macOS/Linux:
     ```bash
     mongod
     ```

6. **Configure environment variables** (optional)
   - Copy `.env.example` to `.env`
   - Modify values if needed (default values work for local development)

7. **Run the application**
   ```bash
   python app.py
   ```

8. **Test the API**
   - The server will start at `http://localhost:5000`
   - Use Postman, curl, or any HTTP client to test the endpoints

## 🧪 Testing Examples

### Using curl

**Shorten a URL**:
```bash
curl -X POST http://localhost:5000/shorten \
  -H "Content-Type: application/json" \
  -d "{\"url\": \"https://www.google.com\"}"
```

**Access shortened URL** (in browser or curl):
```bash
curl -L http://localhost:5000/aBc123
```

**Health check**:
```bash
curl http://localhost:5000/health
```

### Using Postman
1. Create a new POST request to `http://localhost:5000/shorten`
2. Set header: `Content-Type: application/json`
3. Set body (raw JSON):
   ```json
   {
     "url": "https://www.example.com"
   }
   ```
4. Send the request and copy the `short_url` from response
5. Open the `short_url` in your browser to test redirection

## 📁 Project Structure

```
url_shortner/
│
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── .env.example          # Environment variables template
├── .gitignore            # Git ignore file
└── README.md             # Project documentation
```

## 🔧 Configuration

The application can be configured using environment variables:

- `MONGO_URI`: MongoDB connection string (default: `mongodb://localhost:27017/`)
- `BASE_URL`: Base URL for shortened links (default: `http://localhost:5000/`)
- `DEBUG`: Enable/disable debug mode (default: `True`)
- `PORT`: Server port (default: `5000`)

## 🛡️ Error Handling

The application includes comprehensive error handling for:
- Missing or invalid URL in request
- Invalid URL format
- Short code not found
- Database connection errors
- Internal server errors

## 📊 Database Schema

**Collection**: `urls`

**Document Structure**:
```json
{
  "_id": ObjectId("..."),
  "original_url": "https://www.example.com",
  "short_code": "aBc123",
  "created_at": ISODate("2026-01-20T07:48:46.000Z"),
  "click_count": 5
}
```

**Indexes**:
- `short_code`: Unique index for fast lookups and duplicate prevention
- `original_url`: Index for checking existing URLs

## 👨‍💻 Code Quality

- Clean and readable code structure
- Comprehensive comments explaining functionality
- Python best practices followed
- Beginner-friendly implementation
- Proper separation of concerns

## 📝 License

This project is created for educational purposes as part of CodeAlpha internship.

## 👤 Author

Created as part of CodeAlpha internship program.

---

**Note**: This is a simple implementation suitable for learning and demonstration purposes. For production use, consider adding features like:
- Custom short codes
- Expiration dates
- Analytics dashboard
- Rate limiting
- Authentication
- Database connection pooling
