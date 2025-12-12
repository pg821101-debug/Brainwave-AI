from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"status": "Brainwave AI Backend Running"}

@app.post("/chat")
def chat(query: dict):
    user_message = query.get("message", "")
    return {"reply": f"You said: {user_message}"}
