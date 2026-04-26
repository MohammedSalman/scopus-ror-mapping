"""ROR API matching functions."""

import requests


ROR_ENDPOINT = "https://api.ror.org/organizations"


def query_ror_api(affiliation_name: str) -> dict:
    """Query ROR API using an affiliation string."""
    if not affiliation_name:
        return {}

    params = {"query": affiliation_name}
    try:
        response = requests.get(ROR_ENDPOINT, params=params, timeout=20)
        if response.status_code == 200:
            return response.json()
    except requests.RequestException:
        return {}

    return {}


def extract_top_ror_candidate(response: dict) -> tuple:
    """Extract the top candidate ROR ID and organization name from ROR API output."""
    items = response.get("items", []) if response else []
    if not items:
        return "", ""

    top = items[0]
    ror_id = top.get("id", "") or ""
    name = top.get("name", "") or ""

    return ror_id, name
