from fastapi import FastAPI
from src.api.routes import router

app = FastAPI(
    title="Boleto Validator API",
    version="1.0.0",
    description="API para validação de boletos bancários"
)

app.include_router(router)

@app.get("/health")
def health():
    return {"status": "ok"}