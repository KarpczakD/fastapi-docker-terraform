from fastapi import FastAPI
from datetime import datetime
import random

app = FastAPI()

quotes = [
    "Sukces to suma małych wysiłków powtarzanych dzień po dniu.",
    "Nie bój się porażki, ucz się na niej.",
    "Każdy dzień jest nową szansą."
]

@app.get("/")
def read_root():
    return {
        "message": "Hello from FastAPI + Docker!",
        "datetime": datetime.now().isoformat(),
        "quote": random.choice(quotes)
    }
