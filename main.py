from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import requests
import os
from dotenv import load_dotenv
import json
from pathlib import Path

# FILE CONFIG

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "data.json"

# APP CONFIG
app = FastAPI()
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")
templates = Jinja2Templates(directory=BASE_DIR / "templates")

load_dotenv()

# API CONFIG

url = os.environ.get('URL')
api_key = os.environ.get('API_KEY')

headers = {
    "accept" : "application/json",
    "Authorization" : f"Bearer {api_key}"
}





# APP ROUTES


@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    try:
        james = json.loads(DATA_FILE.read_text())
    except (FileNotFoundError, json.JSONDecodeError):
        james = []

    return templates.TemplateResponse(
        request=request, name='index.html', context={'james': james}
    )

