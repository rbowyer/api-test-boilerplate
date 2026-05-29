# API Test Boilerplate

A pytest-based API testing project template. Designed to be adapted quickly 
to any REST API.

## Setup

### 1. Clone the repository
git clone git@github.com:rbowyer/api-test-boilerplate.git
cd api-test-boilerplate

### 2. Create and activate virtual environment
python3 -m venv .venv
source .venv/bin/activate  # Linux/Mac
.venv\Scripts\Activate.ps1  # Windows

### 3. Install dependencies
pip install requests pytest python-dotenv

### 4. Configure environment variables
Copy .env.example to .env and fill in your values:
cp .env.example .env

## Environment Variables

| Variable | Description |
|----------|-------------|
| API_KEY | Your API authentication key |
| BASE_URL | Base URL of the API e.g. https://api.example.com/v1 |
| WORKSPACE_ID | Optional - resource ID needed across multiple tests |

## Authentication

The default header uses X-Api-Key. Common alternatives in conftest.py:

Bearer token:
"Authorization": f"Bearer {api_key}"

Generic token:
"Authorization": f"Token {api_key}"

## Running Tests
pytest -v

## Notes

- POST response codes vary by API - 200 and 201 are both common
- Invalid ID responses vary - 400, 403, and 404 are all possible
- Adjust payload fields in test_post.py to match your API's requirements
- Print response.json() during development to debug unexpected responses