from fastapi import FastAPI, status
from pydantic import BaseModel
import uuid

app = FastAPI()


class AidRequest(BaseModel):
    requesterId: str
    needType: str
    urgency: str
    location: str
    description: str

@app.post("/api/v1/aid-requests", status_code=status.HTTP_201_CREATED)
async def create_aid_request(request: AidRequest):
    request_id = f"REQ-{uuid.uuid4().hex[:8].upper()}"
    
    return {
        "requestId": request_id,
        "status": "Accepted",
        "message": "Humanitarian aid request submitted successfully"
    }