"""Main pipeline for Scopus-to-ROR affiliation mapping."""

import argparse
from pathlib import Path

import pandas as pd

from preprocessing import preprocess_dataframe
from openalex_query import query_openalex_by_doi, extract_ror_from_openalex
from ror_matching import query_ror_api, extract_top_ror_candidate
from similarity import compute_similarity, accept_match


def map_record(row: pd.Series, threshold: float = 0.85) -> dict:
    """Map a single affiliation record to a candidate ROR identifier."""
    source_name = row["normalized_affiliation_name"]

    candidate_ror = ""
    candidate_name = ""
    method = "unmatched"

    if row["doi"]:
        openalex_response = query_openalex_by_doi(row["doi"])
        candidate_ror, candidate_name = extract_ror_from_openalex(openalex_response)
        if candidate_ror:
            method = "OpenAlex DOI-based"

    if not candidate_ror:
        ror_response = query_ror_api(row["affiliation_name"])
        candidate_ror, candidate_name = extract_top_ror_candidate(ror_response)
        if candidate_ror:
            method = "ROR API matching"

    score = compute_similarity(source_name, candidate_name.lower()) if candidate_name else 0.0
    accepted = accept_match(score, threshold) if candidate_ror else False

    return {
        "scopus_affiliation_id": row["scopus_affiliation_id"],
        "affiliation_name": row["affiliation_name"],
        "normalized_affiliation_name": source_name,
        "doi": row["doi"],
        "candidate_ror_id": candidate_ror,
        "candidate_organization_name": candidate_name,
        "matching_method": method,
        "similarity_score": score,
        "accepted_match": accepted,
    }


def run_pipeline(input_path: str, output_path: str, threshold: float = 0.85) -> None:
    """Run the complete affiliation mapping pipeline."""
    df = pd.read_csv(input_path)
    df = preprocess_dataframe(df)

    results = [map_record(row, threshold=threshold) for _, row in df.iterrows()]
    output_df = pd.DataFrame(results)

    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    output_df.to_csv(output_path, index=False)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Scopus-to-ROR affiliation mapping pipeline")
    parser.add_argument("--input", required=True, help="Path to input CSV file")
    parser.add_argument("--output", required=True, help="Path to output CSV file")
    parser.add_argument("--threshold", type=float, default=0.85, help="Similarity threshold")
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    run_pipeline(args.input, args.output, args.threshold)
