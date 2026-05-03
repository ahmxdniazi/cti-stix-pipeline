"""
pdf_extractor.py
----------------
Extracts raw text from PDF documents using PyMuPDF (fitz).

This module handles PDF ingestion as the first stage of the
CTI-STIX pipeline, converting threat intelligence reports into
plain text for downstream entity extraction.
"""

import fitz  # PyMuPDF


def extract_text_from_pdf(pdf_path: str) -> str:
    """
    Extract all text content from a PDF file.

    Args:
        pdf_path (str): Absolute or relative path to the PDF file.

    Returns:
        str: Concatenated text from all pages of the PDF.

    Raises:
        FileNotFoundError: If the PDF path does not exist.
        RuntimeError: If PyMuPDF fails to open the document.

    Example:
        >>> text = extract_text_from_pdf("report.pdf")
        >>> print(text[:500])
    """
    doc = fitz.open(pdf_path)
    text = ""
    for page in doc:
        text += page.get_text()
    doc.close()
    return text


def preview_text(text: str, num_chars: int = 2000) -> None:
    """
    Print a preview of the extracted text.

    Args:
        text (str): The full extracted text string.
        num_chars (int): Number of characters to preview. Default is 2000.
    """
    print(f"[PDF Preview — first {num_chars} characters]\n")
    print(text[:num_chars])
    print(f"\n... ({len(text)} total characters extracted)")


if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print("Usage: python pdf_extractor.py <path_to_pdf>")
        sys.exit(1)

    pdf_path = sys.argv[1]
    cti_text = extract_text_from_pdf(pdf_path)
    preview_text(cti_text)
