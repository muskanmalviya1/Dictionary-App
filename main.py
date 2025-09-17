from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import requests

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_methods=["*"],
    allow_headers=["*"],
)

BASE_URL = "https://api.dictionaryapi.dev/api/v2/entries/en"

@app.get("/{word}")
def define(word: str):
    r = requests.get(f"{BASE_URL}/{word}")
    if r.status_code != 200:
        raise HTTPException(status_code=404, detail="Word not found")

    data = r.json()
    try:
        first_definition = data[0]["meanings"][0]["definitions"][0]["definition"]
    except (IndexError, KeyError):
        first_definition = None

    try:
        example = data[0]["meanings"][0]["definitions"][0].get("example")
    except (IndexError, KeyError):
        example = None
    try:
        second_definition = data[0]["meanings"][1]["definitions"][0]["definition"]
    except (IndexError, KeyError):
        second_definition = None

    try:
        examplesec = data[0]["meanings"][1]["definitions"][0].get("example")
    except (IndexError, KeyError):
        examplesec = None

    return {
        "word": word,
        "definition": first_definition,
        "example": example,
        "second_definition": second_definition,
        "examplesec": examplesec
    }
