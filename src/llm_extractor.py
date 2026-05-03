"""
llm_extractor.py
----------------
LLM-powered CTI entity extraction using the OpenAI API (GPT-4o-mini).

This module is the AI backbone of Phase 3 of the CTI-STIX pipeline.
It sends extracted PDF text to an LLM with a structured prompt and
parses the JSON response into entity categories.

Requires:
    - openai>=1.0.0
    - A valid OPENAI_API_KEY environment variable (or passed directly).
"""

import json
import os
from typing import Dict, List, Optional

try:
    from openai import OpenAI
except ImportError:
    raise ImportError(
        "openai package not found. Install it with: pip install openai"
    )


# ---------------------------------------------------------------------------
# Prompt template
# ---------------------------------------------------------------------------

CTI_EXTRACTION_PROMPT_TEMPLATE = """
You are a Cyber Threat Intelligence (CTI) analyst assistant.

Extract structured CTI entities from the following threat intelligence text.

Return ONLY a valid JSON object with these exact keys:
- "malware"         : list of malware family or variant names
- "attack_patterns" : list of attack techniques or tactics
- "indicators"      : list of IPs, domains, URLs, file hashes
- "threat_actors"   : list of threat actor group names or aliases
- "tools"           : list of tools or frameworks used by attackers
- "campaigns"       : list of campaign names or operation codenames

Text:
{text}
"""


# ---------------------------------------------------------------------------
# Core LLM extraction function
# ---------------------------------------------------------------------------

def extract_entities_with_llm(
    text: str,
    api_key: Optional[str] = None,
    model: str = "gpt-4o-mini",
    max_chars: int = 4000,
) -> Dict[str, List[str]]:
    """
    Use an OpenAI LLM to extract CTI entities from threat intelligence text.

    Args:
        text (str): Raw CTI text (will be truncated to max_chars).
        api_key (str, optional): OpenAI API key. Falls back to the
            OPENAI_API_KEY environment variable if not provided.
        model (str): OpenAI model identifier. Default: "gpt-4o-mini".
        max_chars (int): Maximum characters to send to the LLM. Default: 4000.

    Returns:
        dict: Parsed entity dictionary with keys:
            malware, attack_patterns, indicators, threat_actors, tools, campaigns.

    Raises:
        ValueError: If no API key is found.
        json.JSONDecodeError: If the LLM response cannot be parsed as JSON.

    Example:
        >>> entities = extract_entities_with_llm(report_text, api_key="sk-...")
        >>> print(entities["threat_actors"])
    """
    resolved_key = api_key or os.environ.get("OPENAI_API_KEY")
    if not resolved_key:
        raise ValueError(
            "No OpenAI API key provided. Set the OPENAI_API_KEY environment "
            "variable or pass api_key= to this function."
        )

    client = OpenAI(api_key=resolved_key)
    truncated_text = text[:max_chars]

    prompt = CTI_EXTRACTION_PROMPT_TEMPLATE.format(text=truncated_text)

    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
    )

    raw_content = response.choices[0].message.content.strip()

    # Strip markdown code fences if present
    if raw_content.startswith("```"):
        raw_content = raw_content.split("```")[1]
        if raw_content.startswith("json"):
            raw_content = raw_content[4:]

    entities = json.loads(raw_content)
    return entities


if __name__ == "__main__":
    import sys
    from pdf_extractor import extract_text_from_pdf

    if len(sys.argv) < 2:
        print("Usage: python llm_extractor.py <path_to_pdf>")
        sys.exit(1)

    cti_text = extract_text_from_pdf(sys.argv[1])
    print("[*] Sending text to LLM for entity extraction...")
    entities = extract_entities_with_llm(cti_text)
    print(json.dumps(entities, indent=2))
