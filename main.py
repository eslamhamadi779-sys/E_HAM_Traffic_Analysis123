from fastapi import FastAPI
from slowapi import Limiter
from slowapi.util import get_remote_address

from models import AnalyzeRequest, TrafficResponse
from security import validate_domain
from data_sources import get_basic_traffic
from inference import estimate_age_and_gender
from utils import build_disclaimer
from config import APP_NAME, VERSION

limiter = Limiter(key_func=get_remote_address)

app = FastAPI(
    title=APP_NAME,
    version=VERSION
)

@app.post("/analyze", response_model=TrafficResponse)
@limiter.limit("10/minute")
def analyze_site(request: AnalyzeRequest):
    domain = validate_domain(request.domain)

    traffic = get_basic_traffic(domain)
    age, gender = estimate_age_and_gender(domain)

    return {
        "domain": domain,
        "country": traffic["country"],
        "device": traffic["device"],
        "time": traffic["time"],
        "age_estimation": age,
        "gender_estimation": gender,
        "disclaimer": build_disclaimer()
    }
