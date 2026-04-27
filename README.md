# Humanitarian Aid System - Microservices (Python Version)

## 🛠 Technologies
- **Language:** Python 3.10+
- **Framework:** FastAPI (Modern, high-performance REST API)
- [cite_start]**Communication Style:** Synchronous REST over HTTP/JSON [cite: 73]
- **API Style:** Follows Newman's guidelines for resource-based endpoints.

## 🚀 How to Run
1. Install dependencies:
   `pip install fastapi uvicorn httpx`

2. Run **Aid Request Service** (Port 8001):
   `uvicorn aid_request_service.main:app --port 8001`

3. Run **User Service** (Port 8000):
   `uvicorn user_service.main:app --port 8000`

4. Test the flow:
   Open `http://127.0.0.1:8000/send-request` in your browser."# Humanitarian-Aid" 
