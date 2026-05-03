"""
stix_builder.py
---------------
Converts extracted CTI entities into STIX 2.1 objects and bundles them
into a standards-compliant JSON file for downstream threat intelligence
sharing platforms.

Supported STIX 2.1 Domain Objects (SDOs):
  - Malware
  - AttackPattern
  - Indicator
  - ThreatActor
  - Relationship (SRO)
  - Bundle

Reference: https://docs.oasis-open.org/cti/stix/v2.1/
"""

import json
from typing import Dict, List

from stix2 import (
    AttackPattern,
    Bundle,
    Indicator,
    Malware,
    Relationship,
    ThreatActor,
)


# ---------------------------------------------------------------------------
# STIX object creation helpers
# ---------------------------------------------------------------------------

def build_stix_objects(entities: Dict[str, List[str]]) -> List:
    """
    Convert a flat entity dictionary into a list of STIX 2.1 SDOs.

    Args:
        entities (dict): Entity dict with keys:
            malware, attack_patterns, indicators, threat_actors.

    Returns:
        list: A list of stix2 SDO objects ready to bundle.

    Example:
        >>> stix_objects = build_stix_objects(entities)
        >>> print(len(stix_objects))
        6
    """
    stix_objects = []

    # Malware SDOs
    for malware_name in entities.get("malware", []):
        stix_objects.append(
            Malware(name=malware_name, is_family=False)
        )

    # AttackPattern SDOs
    for pattern_name in entities.get("attack_patterns", []):
        stix_objects.append(
            AttackPattern(name=pattern_name)
        )

    # Indicator SDOs (network indicators: IPs, domains)
    for indicator_value in entities.get("indicators", []):
        stix_objects.append(
            Indicator(
                name="indicator",
                pattern=f"[indicator:value = '{indicator_value}']",
                pattern_type="stix",
            )
        )

    # ThreatActor SDOs
    for actor_name in entities.get("threat_actors", []):
        stix_objects.append(
            ThreatActor(name=actor_name)
        )

    return stix_objects


def build_relationships(stix_objects: List) -> List:
    """
    Create a basic 'uses' relationship between the first two STIX objects.

    This is a heuristic shortcut. For production use, relationship
    inference should be driven by the LLM or a dedicated logic layer.

    Args:
        stix_objects (list): List of STIX SDO objects.

    Returns:
        list: A list of Relationship (SRO) objects.
    """
    relationships = []
    if len(stix_objects) >= 2:
        relationships.append(
            Relationship(
                source_ref=stix_objects[0].id,
                target_ref=stix_objects[1].id,
                relationship_type="uses",
            )
        )
    return relationships


def create_stix_bundle(entities: Dict[str, List[str]]) -> Bundle:
    """
    Build a complete STIX 2.1 Bundle from extracted CTI entities.

    Args:
        entities (dict): Entity dictionary from extract_entities() or
            extract_entities_with_llm().

    Returns:
        stix2.Bundle: A fully populated STIX 2.1 bundle.
    """
    stix_objects = build_stix_objects(entities)
    relationships = build_relationships(stix_objects)
    bundle = Bundle(objects=stix_objects + relationships)
    return bundle


def save_bundle(bundle: Bundle, output_path: str = "stix_bundle.json") -> None:
    """
    Serialize and save a STIX Bundle to a JSON file.

    Args:
        bundle (stix2.Bundle): The STIX bundle to serialize.
        output_path (str): Destination file path. Default: "stix_bundle.json".
    """
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(bundle.serialize(pretty=True))
    print(f"[✓] STIX bundle saved → {output_path}")


# ---------------------------------------------------------------------------
# CLI entry point
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    import sys
    from entity_extractor import extract_entities
    from pdf_extractor import extract_text_from_pdf

    if len(sys.argv) < 2:
        print("Usage: python stix_builder.py <path_to_pdf> [output.json]")
        sys.exit(1)

    pdf_path = sys.argv[1]
    output_path = sys.argv[2] if len(sys.argv) > 2 else "stix_bundle.json"

    print(f"[*] Extracting text from: {pdf_path}")
    cti_text = extract_text_from_pdf(pdf_path)

    print("[*] Running entity extraction...")
    entities = extract_entities(cti_text)

    print("[*] Building STIX 2.1 bundle...")
    bundle = create_stix_bundle(entities)

    save_bundle(bundle, output_path)
    print(json.dumps(json.loads(bundle.serialize()), indent=2)[:800] + "\n...")
