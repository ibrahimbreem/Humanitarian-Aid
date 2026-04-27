import httpx
from fastapi import FastAPI

app = FastAPI()

@app.get("/send-request")
async def send_to_aid_service():
    url = "http://127.0.0.1:8001/api/v1/aid-requests"
    
    
    payload = {
        "requesterId": "220197079",  
        "needType": "Medicine",
        "urgency": "High",
        "location": "Gaza City",
        "description": "Urgent medical supplies for center A"
    }

    async with httpx.AsyncClient() as client:
        response = await client.post(url, json=payload)
        return response.json()