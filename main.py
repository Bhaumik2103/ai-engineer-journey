from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class TextRequest(BaseModel):
    text: str

@app.get("/")
def home():
    return {"message": "My first API works"}

@app.post("/analyse")
def analyse(request: TextRequest):
    words = request.text.lower().split()

    counts = {}
    for word in words:
        if word in counts:
            counts[word] = counts[word] + 1
        else:
            counts[word] = 1

    return {
        "word_count": len(words),
        "characters": len(request.text),
        "frequencies": counts,
    }