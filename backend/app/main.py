from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from app.services.pubchem import get_drug_identity, DrugNotFound

app = FastAPI(title="PharmaImpact API", version="0.1.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # tighten before production (Day 14)
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/api/drug/{name}")
def drug(name: str):
    try:
        return get_drug_identity(name)
    except DrugNotFound as e:
        raise HTTPException(status_code=404, detail=str(e))