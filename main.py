from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import requests
import os
from dotenv import load_dotenv
import json
from pathlib import Path
from fastapi.middleware.gzip import GZipMiddleware

# FILE CONFIG

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "data.json"

# APP CONFIG
app = FastAPI()
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")
templates = Jinja2Templates(directory=BASE_DIR / "templates")

app.add_middleware(GZipMiddleware)


# APP ROUTES


@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    try:
        james = json.loads(DATA_FILE.read_text())
        print(james)
    except (FileNotFoundError, json.JSONDecodeError):
        james = []

    return templates.TemplateResponse(
        request=request, name='index.html', context={'james': james}
    )

