# Scopus-to-ROR Affiliation Mapping Pipeline

A reproducible and scalable pipeline for mapping proprietary Scopus affiliation identifiers to open Research Organization Registry (ROR) identifiers using DOI-based enrichment via OpenAlex and API-driven matching with similarity-based validation.

## Overview

Institutional affiliation data are frequently inconsistent, duplicated, and difficult to integrate across scholarly infrastructures. This project provides a hybrid workflow that links Scopus affiliation identifiers to ROR identifiers by combining:

- DOI-based enrichment via OpenAlex
- API-based organization matching through the ROR API
- Similarity scoring and threshold-based validation
- Structured output generation for bibliometric and institutional analysis

The workflow supports reproducibility, transparency, and FAIR-aligned scholarly metadata practices.

## Pipeline Architecture

1. DOI Extraction  
   Extract DOI values and affiliation metadata from input records.

2. OpenAlex Query  
   Use DOI-linked metadata to retrieve associated institutional identifiers.

3. ROR API Matching  
   Resolve unmatched affiliation strings using the ROR API.

4. Similarity Validation  
   Apply string similarity scoring and a default threshold of 0.85.

5. Mapping Output  
   Generate a structured mapping table linking Scopus Affiliation IDs to ROR IDs.

## Repository Structure

```bash
.
├── data/
│   └── sample/
│       └── sample_affiliations.csv
├── src/
│   ├── preprocessing.py
│   ├── openalex_query.py
│   ├── ror_matching.py
│   ├── similarity.py
│   └── pipeline.py
├── results/
│   └── .gitkeep
├── notebooks/
│   └── .gitkeep
├── requirements.txt
├── LICENSE
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/[your-username]/scopus-ror-mapping.git
cd scopus-ror-mapping
```

Create and activate a virtual environment:

```bash
python -m venv venv
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the pipeline using the sample dataset:

```bash
python src/pipeline.py --input data/sample/sample_affiliations.csv --output results/mappings.csv --threshold 0.85
```

## Input Format

The input CSV file should include at least the following columns:

- `scopus_affiliation_id`
- `affiliation_name`
- `doi`

Example:

```csv
scopus_affiliation_id,affiliation_name,doi
12345,University of Anbar,10.xxxx/example
```

## Output

The pipeline generates a CSV file containing:

- Scopus affiliation ID
- original affiliation name
- normalized affiliation name
- DOI
- candidate ROR ID
- candidate organization name
- matching method
- similarity score
- match decision

## Reproducibility

The pipeline is implemented in Python and designed to run in a standard computing environment using a multi-core CPU and at least 16 GB RAM. The modular design allows each stage to be replicated, inspected, and adapted across different institutional datasets.

Due to licensing restrictions, raw Scopus data are not distributed. A sample dataset is provided only to demonstrate the expected input structure and workflow execution.

## Data and Code Availability

The code and workflow documentation are intended to support reproducibility and reuse. Raw Scopus-derived data cannot be shared because of licensing restrictions. Processed or example data may be provided where legally and ethically appropriate.

## Limitations

- DOI-based enrichment depends on DOI availability and metadata completeness.
- ROR API matching depends on the coverage and quality of ROR records.
- Fixed similarity thresholds may not generalize equally across all languages and institution types.

## Future Work

Future improvements may include adaptive thresholding, embedding-based semantic matching, transformer-based models, and multilingual normalization strategies.

## Citation

If you use this workflow, please cite the associated manuscript:

[Insert manuscript citation here]

## License

This project is released under the MIT License.
