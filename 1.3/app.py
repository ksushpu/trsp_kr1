from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Numbers(BaseModel):
    num1: float
    num2: float

@app.post("/calculate")
async def calculate(data: Numbers):
    result = data.num1 + data.num2
    return {"result": result}
