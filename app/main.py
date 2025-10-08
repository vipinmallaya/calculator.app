from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Union
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = FastAPI(title="Calculator API", version="1.0.0")

class CalculationRequest(BaseModel):
    a: Union[int, float]
    b: Union[int, float]

class CalculationResponse(BaseModel):
    result: Union[int, float]
    operation: str

@app.get("/")
async def root():
    return {"message": "Calculator API - Use /add or /subtract endpoints"}

@app.post("/add", response_model=CalculationResponse)
async def add(request: CalculationRequest):
    """Add two numbers"""
    logger.info(f"Starting addition operation: {request.a} + {request.b}")
    result = request.a + request.b
    logger.info(f"Addition operation completed: {request.a} + {request.b} = {result}")
    return CalculationResponse(result=result, operation="add")

@app.post("/subtract", response_model=CalculationResponse)
async def subtract(request: CalculationRequest):
    """Subtract two numbers"""
    logger.info(f"Starting subtraction operation: {request.a} - {request.b}")
    result = request.a - request.b
    logger.info(f"Subtraction operation completed: {request.a} - {request.b} = {result}")
    return CalculationResponse(result=result, operation="subtract")

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8020)

