from fastapi import FastAPI, Depends
from app.api import mentions
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Brand Mention & Reputation Tracker")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(mentions.router, prefix="/api")

@app.get("/")
async def root():
    return {"status": "ok"}
