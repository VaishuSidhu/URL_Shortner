# Quick Start Guide - CodeAlpha URL Shortener

## 🚀 Quick Setup (5 minutes)

### Step 1: Install MongoDB
If you don't have MongoDB installed:

**Windows:**
1. Download MongoDB Community Server from: https://www.mongodb.com/try/download/community
2. Run the installer (use default settings)
3. MongoDB will start automatically as a Windows service

**macOS (using Homebrew):**
```bash
brew tap mongodb/brew
brew install mongodb-community
brew services start mongodb-community
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get install mongodb
sudo systemctl start mongodb
```

### Step 2: Set Up Python Environment
```bash
# Navigate to project directory
cd url_shortner

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Step 3: Run the Application
```bash
python app.py
```

You should see:
```
Starting URL Shortener API on port 5000...
Base URL: http://localhost:5000/
 * Running on http://0.0.0.0:5000
```

### Step 4: Test the API

**Option 1: Using the test script**
```bash
# In a new terminal (keep the server running)
python test_api.py
```

**Option 2: Using curl**
```bash
# Shorten a URL
curl -X POST http://localhost:5000/shorten -H "Content-Type: application/json" -d "{\"url\": \"https://www.google.com\"}"

# You'll get a response like:
# {
#   "success": true,
#   "short_url": "http://localhost:5000/aBc123",
#   "short_code": "aBc123"
# }

# Test the redirect (open in browser or use curl)
curl -L http://localhost:5000/aBc123
```

**Option 3: Using Postman**
1. Open Postman
2. Create POST request to `http://localhost:5000/shorten`
3. Set Headers: `Content-Type: application/json`
4. Set Body (raw JSON):
   ```json
   {
     "url": "https://www.example.com"
   }
   ```
5. Send request
6. Copy the `short_url` and open it in your browser

## 📝 Common Issues

### Issue: "Connection refused" or "Database connection failed"
**Solution**: Make sure MongoDB is running
```bash
# Windows: Check if MongoDB service is running in Services app
# macOS: brew services list
# Linux: sudo systemctl status mongodb
```

### Issue: "Port 5000 already in use"
**Solution**: Change the port in `.env` file or stop the other application using port 5000

### Issue: "Module not found"
**Solution**: Make sure you activated the virtual environment and installed dependencies
```bash
venv\Scripts\activate  # Windows
pip install -r requirements.txt
```

## 🎯 Next Steps

1. ✅ Test all endpoints using `test_api.py`
2. ✅ Try shortening different URLs
3. ✅ Test duplicate URL handling
4. ✅ Test error cases (invalid URLs, missing short codes)
5. ✅ Review the code and add comments if needed
6. ✅ Push to GitHub for internship submission

## 📦 GitHub Submission Checklist

- [ ] All files committed
- [ ] README.md is complete
- [ ] .env file is NOT committed (only .env.example)
- [ ] Code is well-commented
- [ ] Requirements.txt is up to date
- [ ] Project runs without errors
- [ ] API endpoints tested and working

## 🔗 Useful Commands

```bash
# Start MongoDB (if not running as service)
mongod

# Check MongoDB connection
mongosh  # or mongo (older versions)

# View database
use url_shortener_db
db.urls.find()

# Clear all shortened URLs (for testing)
db.urls.deleteMany({})
```

Good luck with your internship! 🎉
