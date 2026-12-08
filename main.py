from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import requests
import os



API_KEY = os.getenv('API_KEY')

app = FastAPI()

url = 'https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&order=volume_desc&per_page=50&price_change_percentage=1h,24h,7d'
api_key = os.environ.get('API_KEY')

headers = {
    "accept" : "application/json",
    "Authorization" : f"Bearer {api_key}"
}



app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")





@app.get('/',response_class=HTMLResponse)
async def index(request : Request):
    james = requests.get(url, headers=headers)
    print(james.json())
    


    return templates.TemplateResponse(
        request=request, name='index.html', context={
            'james' : james.json()

        }
    )

