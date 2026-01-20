from pydantic import BaseModel, Field

class AnalyzeRequest(BaseModel):
    domain: str = Field(..., example="example.com")

class TrafficResponse(BaseModel):
    domain: str
    country: dict
    device: dict
    time: dict
    age_estimation: dict
    gender_estimation: dict
    disclaimer: str
