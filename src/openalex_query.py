"""OpenAlex DOI-based enrichment functions.

This module contains placeholder logic for DOI-based querying. Replace or
extend the parsing logic depending on the OpenAlex response fields required
for your dataset.
"""

import requests


OPENALEX_WORKS_ENDPOINT = "https://api.openalex.org/works/https://doi.org/{doi}"


def query_openalex_by_doi(doi: str) -> dict:
    """Query OpenAlex by DOI and return the JSON response."""
    if not doi:
        return {}

    url = OPENALEX_WORKS_ENDPOINT.format(doi=doi)
    try:
        response = requests.get(url, timeout=20)
        if response.status_code == 200:
            return response.json()
    except requests.RequestException:
        return {}

    return {}


def extract_ror_from_openalex(response: dict) -> tuple:
    """Extract a candidate ROR ID and institution name from an OpenAlex response.

    Returns:
        tuple: (ror_id, institution_name)
    """
    if not response:
        return "", ""

    authorships = response.get("authorships", [])
    for authorship in authorships:
        institutions = authorship.get("institutions", [])
        for institution in institutions:
            ror_id = institution.get("ror", "") or ""
            display_name = institution.get("display_name", "") or ""
            if ror_id:
                return ror_id, display_name

    return "", ""
