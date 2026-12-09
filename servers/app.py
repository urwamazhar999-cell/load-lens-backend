from fastapi import FastAPI
import os

app = FastAPI()

server_name = os.getenv("SERVER_NAME", "Server 1")

@app.get("/")
def root():
    return {"message": f"Hello! I am {server_name}, I am working."}