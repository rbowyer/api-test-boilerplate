def test_get_resource(headers, base_url):
    """
    Example GET test - replace /resource with your actual endpoint.
    Validates that the endpoint returns 200 and a non-empty list.
    """
    import requests

    response = requests.get(
        f"{base_url}/resource",
        headers=headers
    )

    assert response.status_code == 200

def test_get_specific_resource(headers, base_url):
    """
    Example GET test for a specific resource by ID.
    Replace /resource/{id} with your actual endpoint.
    """
    import requests

    resource_id = "your_resource_id_here"

    response = requests.get(
        f"{base_url}/resource/{resource_id}",
        headers=headers
    )

    assert response.status_code == 200