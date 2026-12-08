"""Back-end optionnel (FastAPI). À n'utiliser qu'à partir de la phase 3.

Installation :  pip install fastapi uvicorn
Lancement    :  uvicorn main:app --reload      (depuis le dossier backend/)
Test         :  http://127.0.0.1:8000/api/albums  et  http://127.0.0.1:8000/docs
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Sillon Bleu Records")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

ALBUMS = [
    {"id": 1, "title": "Marées basses", "artist": "Claire Valmont", "year": 2025},
    {"id": 2, "title": "Brumes", "artist": "Failles du Nord", "year": 2024},
    {"id": 3, "title": "Solstice", "artist": "Zélie Moreau", "year": 2026},
]

@app.get("/api/albums")
def list_albums():
    return ALBUMS
