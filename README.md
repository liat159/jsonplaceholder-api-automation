# API Automation - Python + pytest + requests + Allure (JSONPlaceholder)

This repository is a **starter project for API automation** using **Python**, **pytest**, **requests**, and **Allure reporting**.  
It targets the public **JSONPlaceholder API** (https://jsonplaceholder.typicode.com/) to demonstrate **CRUD tests for users**.

---

## Project Structure

api-automation-python/
├── tests/ # All API test cases
│ ├── test_create_user.py # Positive CRUD tests
│ ├── test_get_user.py
│ ├── test_update_user.py
│ ├── test_delete_user.py
│ ├── test_negative_user.py # Negative tests (invalid input/endpoints)
│ ├── test_edge_cases_user.py # Edge cases (non-existing users)
│ └── test_parameterized_user.py # Parameterized tests with multiple payloads
├── utils/ # Helper modules
│ ├── api_client.py # API client class with headers, retries, timeouts
│ └── data_builder.py # Functions to build payloads
├── config.py # Base URL configuration
├── requirements.txt # Python dependencies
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

The API used is JSONPlaceholder (https://jsonplaceholder.typicode.com/
).

Includes CRUD tests for users.

Negative tests check invalid inputs and endpoints.

Edge cases handle non-existing users.

Parameterized tests run the same test with multiple payloads.

APIClient includes:

Default headers (Content-Type: application/json)

Retries on failed requests (500, 502, 503, 504)

Timeout handling (5 seconds)

All tests are annotated with Allure titles for better reporting.

POST, PUT, DELETE are mock operations: JSONPlaceholder returns simulated responses without persisting data.

