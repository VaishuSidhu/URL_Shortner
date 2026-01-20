# URL Shortener - System Architecture

```
┌─────────────────────────────────────────────────────────────────────┐
│                            CLIENT LAYER                              │
│  ┌──────────┐      ┌──────────┐      ┌──────────┐                  │
│  │ Browser  │      │ Postman  │      │   curl   │                  │
│  └────┬─────┘      └────┬─────┘      └────┬─────┘                  │
└───────┼─────────────────┼─────────────────┼────────────────────────┘
        │                 │                 │
        └─────────────────┼─────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────────────────┐
│                      FLASK API SERVER                                │
│                    (app.py - Port 5000)                              │
│                                                                       │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │  POST /shorten                                               │   │
│  │  ┌────────────────────────────────────────────────────┐     │   │
│  │  │ 1. Receive long URL                                │     │   │
│  │  │ 2. Validate URL format                             │     │   │
│  │  │ 3. Check if URL exists (duplicate handling)        │     │   │
│  │  │ 4. Generate unique 6-char short code               │     │   │
│  │  │ 5. Store in MongoDB                                │     │   │
│  │  │ 6. Return short URL                                │     │   │
│  │  └────────────────────────────────────────────────────┘     │   │
│  └─────────────────────────────────────────────────────────────┘   │
│                                                                       │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │  GET /<short_code>                                           │   │
│  │  ┌────────────────────────────────────────────────────┐     │   │
│  │  │ 1. Receive short code from URL path                │     │   │
│  │  │ 2. Look up original URL in MongoDB                 │     │   │
│  │  │ 3. Increment click counter                         │     │   │
│  │  │ 4. Redirect (302) to original URL                  │     │   │
│  │  └────────────────────────────────────────────────────┘     │   │
│  └─────────────────────────────────────────────────────────────┘   │
│                                                                       │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │  GET /health                                                 │   │
│  │  ┌────────────────────────────────────────────────────┐     │   │
│  │  │ 1. Ping MongoDB connection                         │     │   │
│  │  │ 2. Return health status                            │     │   │
│  │  └────────────────────────────────────────────────────┘     │   │
│  └─────────────────────────────────────────────────────────────┘   │
│                                                                       │
└───────────────────────────┬───────────────────────────────────────┘
                            │
                            ▼
┌─────────────────────────────────────────────────────────────────────┐
│                      MONGODB DATABASE                                │
│                  (localhost:27017)                                   │
│                                                                       │
│  Database: url_shortener_db                                          │
│  Collection: urls                                                    │
│                                                                       │
│  ┌─────────────────────────────────────────────────────────────┐   │
│  │  Document Structure:                                         │   │
│  │  {                                                           │   │
│  │    "_id": ObjectId("..."),                                   │   │
│  │    "original_url": "https://example.com/long/url",           │   │
│  │    "short_code": "aBc123",                                   │   │
│  │    "created_at": ISODate("2026-01-20T07:48:46Z"),            │   │
│  │    "click_count": 5                                          │   │
│  │  }                                                           │   │
│  └─────────────────────────────────────────────────────────────┘   │
│                                                                       │
│  Indexes:                                                             │
│  • short_code (unique) - Fast lookups & duplicate prevention         │
│  • original_url - Check for existing URLs                            │
│                                                                       │
└─────────────────────────────────────────────────────────────────────┘


═══════════════════════════════════════════════════════════════════════
                          REQUEST FLOW EXAMPLES
═══════════════════════════════════════════════════════════════════════

Example 1: Shortening a URL
────────────────────────────

Client → Server:
  POST /shorten
  Content-Type: application/json
  Body: { "url": "https://www.example.com/very/long/url" }

Server → MongoDB:
  1. Check if URL exists: db.urls.findOne({ original_url: "..." })
  2. Generate short code: "aBc123"
  3. Insert document: db.urls.insertOne({ ... })

Server → Client:
  HTTP 201 Created
  {
    "success": true,
    "original_url": "https://www.example.com/very/long/url",
    "short_url": "http://localhost:5000/aBc123",
    "short_code": "aBc123"
  }


Example 2: Accessing Short URL
───────────────────────────────

Client → Server:
  GET /aBc123

Server → MongoDB:
  1. Look up: db.urls.findOne({ short_code: "aBc123" })
  2. Update: db.urls.updateOne({ ... }, { $inc: { click_count: 1 } })

Server → Client:
  HTTP 302 Found
  Location: https://www.example.com/very/long/url

Client Browser:
  Automatically redirects to original URL


Example 3: Duplicate URL
─────────────────────────

Client → Server:
  POST /shorten
  Body: { "url": "https://www.example.com/very/long/url" }
  (Same URL as Example 1)

Server → MongoDB:
  1. Check: db.urls.findOne({ original_url: "..." })
  2. Found existing document with short_code: "aBc123"

Server → Client:
  HTTP 200 OK
  {
    "success": true,
    "short_url": "http://localhost:5000/aBc123",
    "short_code": "aBc123",
    "message": "URL already exists, returning existing short code"
  }


═══════════════════════════════════════════════════════════════════════
                          ERROR HANDLING
═══════════════════════════════════════════════════════════════════════

┌─────────────────────────────────────────────────────────────────────┐
│  Error Type              │  HTTP Code  │  Response                   │
├──────────────────────────┼─────────────┼─────────────────────────────┤
│  Missing URL             │     400     │  "Missing URL in request"   │
│  Invalid URL format      │     400     │  "Invalid URL format"       │
│  Short code not found    │     404     │  "Short code not found"     │
│  Database error          │     500     │  "Internal server error"    │
│  General exception       │     500     │  "Internal server error"    │
└─────────────────────────────────────────────────────────────────────┘


═══════════════════════════════════════════════════════════════════════
                          TECHNOLOGY STACK
═══════════════════════════════════════════════════════════════════════

Backend Framework:  Flask 3.0.0
Database:           MongoDB (local instance)
Python Version:     3.8+

Dependencies:
  • flask           - Web framework
  • pymongo         - MongoDB driver
  • validators      - URL validation
  • python-dotenv   - Environment config
  • requests        - HTTP client (for testing)


═══════════════════════════════════════════════════════════════════════
                          SECURITY FEATURES
═══════════════════════════════════════════════════════════════════════

✓ URL Validation       - Prevents invalid URLs from being stored
✓ Input Sanitization   - Strips whitespace from URLs
✓ Unique Indexes       - Prevents duplicate short codes
✓ Error Handling       - Doesn't expose internal errors
✓ HTTP Methods         - Proper REST method restrictions


═══════════════════════════════════════════════════════════════════════
```
