from airflow.sdk import dag, task
from datetime import datetime
from pathlib import Path
import requests, os, json
from dotenv import load_dotenv

PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = PROJECT_DIR / "data" / "data.json"
load_dotenv(PROJECT_DIR / ".env")


@dag(schedule="@hourly", start_date=datetime(2026, 12, 1), catchup=False)
def fetch_api():

    @task
    def extract():
        headers = {"Authorization": f"Bearer {os.environ['API_KEY']}"}
        response = requests.get(os.environ["URL"], headers=headers)
        response.raise_for_status()
        return response.json()

    @task
    def load(data):
        DATA_FILE.parent.mkdir(parents=True, exist_ok=True)
        with open(DATA_FILE, "w") as f:
            json.dump(data, f)

    load(extract())


fetch_api()
