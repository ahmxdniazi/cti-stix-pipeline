"""
entity_extractor.py
-------------------
Extracts Cyber Threat Intelligence (CTI) entities from raw text using
regex-based heuristics and keyword matching.

Entities extracted:
  - Malware names (trojan, ransomware, worm, virus)
  - Attack patterns (phishing, ddos, sql injection, brute force)
  - Network indicators (IPv4 addresses, domain names)
  - Threat actors (apt, group, team)

For LLM-powered extraction (Phase 3), see llm_extractor.py.
"""

import re
from typing import Dict, List


# ---------------------------------------------------------------------------
# Keyword dictionaries — extend these as needed
# ---------------------------------------------------------------------------

MALWARE_KEYWORDS: List[str] = ["trojan", "ransomware", "worm", "virus"]

ATTACK_KEYWORDS: List[str] = ["phishing", "ddos", "sql injection", "brute force"]

ACTOR_KEYWORDS: List[str] = ["apt", "group", "team"]

# Regex for IPv4 addresses
IPV4_PATTERN: str = r"\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b"

# Regex for common domain names
DOMAIN_PATTERN: str = r"\b[a-zA-Z0-9.-]+\.(com|net|org|io)\b"


# ---------------------------------------------------------------------------
# Core extraction function
# ---------------------------------------------------------------------------

def extract_entities(text: str) -> Dict[str, List[str]]:
    """
    Extract CTI entities from a plain-text threat intelligence report.

    Uses a hybrid approach:
      1. Regex for structured indicators (IPs, domains).
      2. Keyword matching for malware, attack patterns, and threat actors.

    Args:
        text (str): Raw text content extracted from a CTI PDF report.

    Returns:
        dict: A dictionary with four keys:
            - "malware"         : List[str] — matched malware family names.
            - "attack_patterns" : List[str] — matched attack technique names.
            - "indicators"      : List[str] — IPv4 addresses and domain names.
            - "threat_actors"   : List[str] — matched threat actor labels.

    Example:
        >>> entities = extract_entities(report_text)
        >>> print(entities["malware"])
        ['ransomware', 'virus']
    """
    data: Dict[str, List[str]] = {
        "malware": [],
        "attack_patterns": [],
        "indicators": [],
        "threat_actors": [],
    }

    # --- Network indicators ---
    ipv4_matches = re.findall(IPV4_PATTERN, text)
    data["indicators"].extend(ipv4_matches)

    domain_matches = re.findall(DOMAIN_PATTERN, text)
    data["indicators"].extend(domain_matches)

    # --- Malware keyword matching ---
    text_lower = text.lower()
    for keyword in MALWARE_KEYWORDS:
        if keyword in text_lower:
            data["malware"].append(keyword)

    # --- Attack pattern keyword matching ---
    for keyword in ATTACK_KEYWORDS:
        if keyword in text_lower:
            data["attack_patterns"].append(keyword)

    # --- Threat actor keyword matching ---
    for keyword in ACTOR_KEYWORDS:
        if keyword in text_lower:
            data["threat_actors"].append(keyword)

    return data


def print_entity_summary(entities: Dict[str, List[str]]) -> None:
    """
    Pretty-print a summary of extracted CTI entities.

    Args:
        entities (dict): Output from extract_entities().
    """
    print("\n=== Extracted CTI Entities ===")
    for category, items in entities.items():
        label = category.replace("_", " ").title()
        print(f"  {label:20s}: {items if items else '(none found)'}")
    print("=" * 32)


if __name__ == "__main__":
    import sys
    from pdf_extractor import extract_text_from_pdf

    if len(sys.argv) < 2:
        print("Usage: python entity_extractor.py <path_to_pdf>")
        sys.exit(1)

    cti_text = extract_text_from_pdf(sys.argv[1])
    entities = extract_entities(cti_text)
    print_entity_summary(entities)
