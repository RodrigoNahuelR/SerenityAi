from fastapi import APIRouter
from app.services.analyzer import analyze_text
from app.models.request_models import TextInput

router = APIRouter(prefix="/analyzer", tags=["Analyzer"])

@router.post("/")
def analyze(input_data: TextInput):
    return analyze_text(input_data.text)
