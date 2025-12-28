from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import os
from dotenv import load_dotenv
from shopify_client import ShopifyClient
from agent import AnalyticsAgent

load_dotenv()

app = FastAPI()

class QuestionRequest(BaseModel):
    store_id: str
    question: str
    access_token: str | None = None

@app.get("/")
def read_root():
    return {"status": "ok", "service": "Python AI Service"}

@app.post("/analyze")
async def analyze_question(request: QuestionRequest):
    try:
        client = ShopifyClient(shop_url=request.store_id, access_token=request.access_token or "mock_token")
        agent = AnalyticsAgent(client)
        
        result = agent.process_question(request.question)
        
        return {
            "answer": result["answer"],
            "analysis_details": {
                "generated_query": result["query"],
                "raw_data": result["data"],
                "confidence": "high"
            }
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
