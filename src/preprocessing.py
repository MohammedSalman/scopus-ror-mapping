"""Preprocessing utilities for affiliation strings."""

import re
import pandas as pd


def normalize_affiliation_name(name: str) -> str:
    """Normalize affiliation strings before matching."""
    if pd.isna(name):
        return ""

    text = str(name).lower().strip()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    text = re.sub(r"\s+", " ", text).strip()

    replacements = {
        "univ ": "university ",
        "univ.": "university",
        "dept ": "department ",
        "coll ": "college ",
    }

    for old, new in replacements.items():
        text = text.replace(old, new)

    return text


def preprocess_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    """Add normalized affiliation names to the input dataframe."""
    required = {"scopus_affiliation_id", "affiliation_name", "doi"}
    missing = required.difference(df.columns)

    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    df = df.copy()
    df["normalized_affiliation_name"] = df["affiliation_name"].apply(normalize_affiliation_name)
    df["doi"] = df["doi"].fillna("").astype(str).str.strip()

    return df
