# 🧩 Python Edge Connector Backend

This is the Flask backend for your **Microsoft Edge extension**.  
It provides multiple endpoints (`/process`, `/summarize`, `/translate`, `/log`) secured with an API key.

## 🚀 Quick Start

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run locally:
   ```bash
   export API_KEY=YOUR_SECRET_KEY_12345
   python app.py
   ```

3. Deploy to [Render.com](https://render.com) using:
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app`

4. Add your API key in Render → Environment Variables → `API_KEY`

## 📡 Endpoints
| Endpoint | Method | Description |
|-----------|--------|--------------|
| `/process` | POST | Returns uppercase echo of input text |
| `/summarize` | POST | Shortens text to 80 chars |
| `/translate` | POST | Basic demo translation (hello→hola, world→mundo) |
| `/log` | POST | Logs custom user actions |
| `/status` | GET | Health check endpoint |

## 🧠 Example Request
```bash
curl -X POST https://your-backend.onrender.com/process       -H "Content-Type: application/json"       -H "X-API-Key: YOUR_SECRET_KEY_12345"       -d '{"text":"hello world"}'
```

## 📋 License
MIT License © 2025 Your Name or Brand
