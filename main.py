from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class AskRequest(BaseModel):
    prompt: str

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/ask")
def ask(req: AskRequest):
    return {"response": f"[MOCK RESPONSE] 你输入的是: {req.prompt}"}
@app.get("/")
def root():
    return {"message": "Service is alive"}