# fastapi-python-airflow
A FastAPI Project that requests Crypto API using Airflow Orchestration

## Goal

The goal of the project is to fetch data from CoinGecko API and then orchestrate with Apache Airflow on a daily basis

## Stack

- FastAPI: web framework written in Python and used to build high-performance APIs
- Python: high-level programming language
- JSON: JavaScript Object Notation, a lightweight text format that stores and exchanges structured data as key-value pairs and arrays
- Apache Airflow: open-source platform for authoring, scheduling and monitoring data workflows, defined as Python code
- Tailwind CSS: utility-first CSS framework that styles elements by combining small single-purpose classes

## Project structure

```
.
├── dags/fetch_api.py      # Airflow DAG: fetches the CoinGecko API and writes data/data.json
├── data/data.json         # Latest data fetched by the DAG
├── main.py                # FastAPI app: renders data/data.json in templates/index.html
├── templates/index.html   # Jinja2 template
├── static/css/app.css     # Compiled Tailwind CSS (generated)
├── tailwindcss/           # Tailwind source and build script
└── requirements.txt
```

## How to launch the project

### Prerequisites

- Python 3.10+ (developed with Python 3.14)
- Node.js and npm (only needed to rebuild the CSS)
- A CoinGecko API key

### 1. Clone the repository and create a virtual environment

```bash
git clone <repository-url>
cd fastapi-python-airflow

python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 2. Configure the environment variables

Create a `.env` file at the root of the project (it is ignored by git):

```env
API_KEY=your_coingecko_api_key
URL=https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd
```

- `API_KEY`: your CoinGecko API key, sent as a `Bearer` token
- `URL`: the CoinGecko endpoint to call

### 3. Start Apache Airflow

Airflow keeps its local state in `airflow_home/` (ignored by git) and must load the DAGs from the `dags/` folder. In a terminal with the virtual environment activated:

```bash
export AIRFLOW_HOME="$(pwd)/airflow_home"
export AIRFLOW__CORE__DAGS_FOLDER="$(pwd)/dags"
export AIRFLOW__CORE__LOAD_EXAMPLES=False   # optional: hide the example DAGs

airflow standalone
```

`airflow standalone` initializes the database, creates an admin user and starts every Airflow component. The admin password is printed in the terminal and saved in `airflow_home/simple_auth_manager_passwords.json.generated`.

Then:

1. Open the Airflow UI at http://localhost:8080 and log in.
2. Find the `fetch_api` DAG, unpause it and click **Trigger** to run it once right away.
3. The DAG then runs on its schedule and writes the result to `data/data.json`.

You can also run the DAG once without the scheduler:

```bash
airflow dags test fetch_api
```

### 4. Start the FastAPI application

In a second terminal, from the project root with the virtual environment activated:

```bash
fastapi dev main.py
```

Open http://127.0.0.1:8000 to see the coin table. The page reads `data/data.json` on every request, so it shows the latest data fetched by Airflow.

> FastAPI uses port 8000 and Airflow port 8080, so both can run at the same time. If port 8000 is already taken, run `fastapi dev main.py --port 8001`.

### 5. (Optional) Rebuild the Tailwind CSS

The compiled CSS is already committed in `static/css/app.css`. To change the styles, rebuild it in watch mode:

```bash
cd tailwindcss
npm install
npm run dev
```
