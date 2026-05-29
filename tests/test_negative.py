def test_invalid_api_key(base_url):
    """
    Validates that the API returns 401 when an invalid API key is used.
    Note: some APIs return 403 instead of 401 - adjust as needed.
    """
    import requests

    bad_headers = {
        "X-Api-Key": "this-is-not-a-valid-key",
        "Content-Type": "application/json"
    }

    response = requests.get(
        f"{base_url}/resource",
        headers=bad_headers
    )

    assert response.status_code == 401

def test_invalid_resource_id(headers, base_url):
    """
    Validates that the API returns 404 when a non-existent resource ID is requested.
    Note: some APIs return 400 for malformed IDs - adjust as needed.
    """
    import requests

    response = requests.get(
        f"{base_url}/resource/this-is-not-a-valid-id",
        headers=headers
    )

    assert response.status_code == 404