from fastapi import FastAPI
from app.routes import analyzer

app = FastAPI(title="SerenityAI")

# Incluir rutas
app.include_router(analyzer.router)
