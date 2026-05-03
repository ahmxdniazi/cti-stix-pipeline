"""
pipeline.py
-----------
End-to-end CTI-STIX Pipeline runner.

Orchestrates all pipeline stages:
  1. PDF text extraction      (pdf_extractor.py)
  2. CTI entity extraction    (entity_extractor.py OR llm_extractor.py)
  3. STIX 2.1 bundle creation (stix_builder.py)

Usage:
    python pipeline.py --pdf report.pdf --output bundle.json
    python pipeline.py --pdf report.pdf --llm --api-key sk-...
"""

import argparse
import sys
import os

# Ensure src/ is importable when run from repo root
sys.path.insert(0, os.path.dirname(__file__))

from pdf_extractor import extract_text_from_pdf, preview_text
from entity_extractor import extract_entities, print_entity_summary
from stix_builder import create_stix_bundle, save_bundle


def run_pipeline(
    pdf_path: str,
    output_path: str = "stix_bundle.json",
    use_llm: bool = False,
    api_key: str = None,
    preview: bool = True,
) -> None:
    """
    Execute the full CTI-STIX pipeline from PDF to STIX bundle.

    Args:
        pdf_path (str): Path to the input CTI PDF report.
        output_path (str): Destination path for the STIX JSON bundle.
        use_llm (bool): If True, use LLM extraction instead of regex heuristics.
        api_key (str, optional): OpenAI API key (required if use_llm=True).
        preview (bool): If True, print a text preview after extraction.
    """
    print("\n" + "=" * 60)
    print("  CTI-STIX PIPELINE")
    print("=" * 60)

    # Stage 1: PDF extraction
    print(f"\n[Stage 1] Extracting text from PDF: {pdf_path}")
    cti_text = extract_text_from_pdf(pdf_path)
    print(f"          → {len(cti_text):,} characters extracted")

    if preview:
        preview_text(cti_text, num_chars=500)

    # Stage 2: Entity extraction
    if use_llm:
        print("\n[Stage 2] LLM-powered entity extraction (GPT-4o-mini)...")
        from llm_extractor import extract_entities_with_llm
        entities = extract_entities_with_llm(cti_text, api_key=api_key)
    else:
        print("\n[Stage 2] Regex + keyword entity extraction...")
        entities = extract_entities(cti_text)

    print_entity_summary(entities)

    # Stage 3: STIX bundle creation
    print("\n[Stage 3] Building STIX 2.1 bundle...")
    bundle = create_stix_bundle(entities)

    object_count = len(bundle.objects)
    print(f"          → {object_count} STIX objects created")

    save_bundle(bundle, output_path)

    print("\n" + "=" * 60)
    print(f"  Pipeline complete! Bundle saved to: {output_path}")
    print("=" * 60 + "\n")


def main():
    parser = argparse.ArgumentParser(
        description="CTI-STIX Pipeline: PDF → STIX 2.1 Bundle"
    )
    parser.add_argument(
        "--pdf", required=True, help="Path to the input CTI PDF report"
    )
    parser.add_argument(
        "--output", default="stix_bundle.json",
        help="Output path for the STIX JSON bundle (default: stix_bundle.json)"
    )
    parser.add_argument(
        "--llm", action="store_true",
        help="Use LLM-based entity extraction (requires --api-key or OPENAI_API_KEY env var)"
    )
    parser.add_argument(
        "--api-key", default=None,
        help="OpenAI API key (optional if OPENAI_API_KEY env var is set)"
    )
    parser.add_argument(
        "--no-preview", action="store_true",
        help="Skip printing the PDF text preview"
    )

    args = parser.parse_args()

    run_pipeline(
        pdf_path=args.pdf,
        output_path=args.output,
        use_llm=args.llm,
        api_key=args.api_key,
        preview=not args.no_preview,
    )


if __name__ == "__main__":
    main()
