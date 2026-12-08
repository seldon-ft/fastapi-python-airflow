from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import requests
import os
from dotenv import load_dotenv

# APP CONFIG

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")
load_dotenv()

# API CONFIG

url = os.environ.get('URL')
api_key = os.environ.get('API_KEY')

headers = {
    "accept" : "application/json",
    "Authorization" : f"Bearer {api_key}"
}


# APP ROUTES


@app.get('/',response_class=HTMLResponse)
async def index(request : Request):
    james = requests.get(url, headers=headers)

    return templates.TemplateResponse(
        request=request, name='index.html', context={
            'james' : james.json()

        }
    )

