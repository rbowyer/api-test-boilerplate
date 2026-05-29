import pytest
import os
from dotenv import load_dotenv

load_dotenv()

@pytest.fixture
def api_key():
    return os.getenv("API_KEY")

@pytest.fixture
def base_url():
    return os.getenv("BASE_URL")

@pytest.fixture
def headers(api_key):
    return {
        "X-Api-Key": api_key,
        "Content-Type": "application/json"
    }