# API Automation - Python + pytest + requests + Allure (JSONPlaceholder)

This repository is a **starter project for API automation** using **Python**, **pytest**, **requests**, and **Allure reporting**.  
It targets the public **JSONPlaceholder API** (https://jsonplaceholder.typicode.com/) to demonstrate **CRUD tests for users**.

---

## Project Structure


api-automation-python/
├── tests/ # CRUD tests with pytest and Allure
│ ├── test_create_user.py
│ ├── test_get_user.py
│ ├── test_update_user.py
│ └── test_delete_user.py
├── utils/ # Helper modules
│ ├── api_client.py # API client class
│ └── data_builder.py # Functions to build payloads
├── config.py # Base URL configuration
├── requirements.txt # Dependencies
└── README.md



---

## Quickstart

1. **Clone the repository:**


git clone <your-repo-url>
cd api-automation-python
Create a virtual environment (recommended):


python -m venv .venv
Activate the virtual environment:


# Windows
.venv\Scripts\activate
# Linux / Mac
source .venv/bin/activate
Install dependencies:


pip install -r requirements.txt
Run tests and collect Allure results:


pytest -s --alluredir=allure-results
Serve Allure report (requires Allure CLI):


allure serve allure-results



Notes
The API used is JSONPlaceholder (https://jsonplaceholder.typicode.com/).

Supports CRUD operations: Create, Read, Update, Delete.

POST, PUT, DELETE are mock operations: JSONPlaceholder returns simulated responses without persisting data.

All tests are annotated with Allure titles for better reporting.

You can extend utils/APIClient with headers, authentication, retries, timeouts, logging, etc.

Print statements in APIClient allow debugging endpoint URLs during test execution.


