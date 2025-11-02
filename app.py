from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from starlette.responses import FileResponse
from datetime import datetime


app = FastAPI(title="Containerization Lab API")


# CORS is permissive for simplicity in a lab setting
app.add_middleware(
CORSMiddleware,
allow_origins=["*"],
allow_credentials=True,
allow_methods=["*"],
allow_headers=["*"],
)


# Serve the /static directory
app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/api/time")
def get_time():
    now = datetime.utcnow().isoformat() + "Z"
    return {"message": "HELLO CCL STUDENT !!", "server_time": now}


# Serve the SPA at the root path
@app.get("/")
async def root():
    return FileResponse("static/index.html")