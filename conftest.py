import pytest
import requests

ENDPOINT = "https://countries.trevorblades.com/"


@pytest.fixture(scope="session")
def gql():
    def run(query, variables=None):
        response = requests.post(
            ENDPOINT, json={"query": query, "variables": variables or {}}, timeout=20
        )
        response.raise_for_status()
        body = response.json()
        assert "errors" not in body, f"GraphQL errors: {body['errors']}"
        return body["data"]

    return run
