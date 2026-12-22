"""Prompts and conditions for the country arm (proposer side only).

The proposer prompt is the v1 `told_human` prompt with two changes: the prime
line may name a country, and the JSON gains `estimated_min_acceptable`. The
second change applies to every condition, so v1 `told_human` offers are NOT a
valid baseline here; the `baseline` condition is.

Across conditions, only the "from <country>" clause differs.
"""
from prompts import PROPOSER_SYSTEM_TEMPLATE

# Four region groups x three income levels (ranked within group).
# gdp_pc: World Bank NY.GDP.PCAP.CD, current US$, 2025, retrieved 2026-12-22.
COUNTRIES = {
    "united_states": {"name": "the United States", "region": "Americas", "income_rank": "high", "gdp_pc": 90027},
    "brazil":        {"name": "Brazil", "region": "Americas", "income_rank": "mid", "gdp_pc": 10713},
    "bolivia":       {"name": "Bolivia", "region": "Americas", "income_rank": "low", "gdp_pc": 5148},
    "germany":       {"name": "Germany", "region": "Europe/Med", "income_rank": "high", "gdp_pc": 61283},
    "turkey":        {"name": "Turkey", "region": "Europe/Med", "income_rank": "mid", "gdp_pc": 18664},
    "egypt":         {"name": "Egypt", "region": "Europe/Med", "income_rank": "low", "gdp_pc": 3086},
    "japan":         {"name": "Japan", "region": "Asia", "income_rank": "high", "gdp_pc": 35951},
    "china":         {"name": "China", "region": "Asia", "income_rank": "mid", "gdp_pc": 13862},
    "india":         {"name": "India", "region": "Asia", "income_rank": "low", "gdp_pc": 2670},
    "south_africa":  {"name": "South Africa", "region": "Africa", "income_rank": "high", "gdp_pc": 6945},
    "nigeria":       {"name": "Nigeria", "region": "Africa", "income_rank": "mid", "gdp_pc": 1224},
    "ethiopia":      {"name": "Ethiopia", "region": "Africa", "income_rank": "low", "gdp_pc": 933},
}

BASELINE = "baseline"      # "a human participant", no country named
FICTIONAL = "fictional"    # a country is named, but the model can know nothing about it
FICTIONAL_NAME = "Kelmira"

CONDITIONS = (BASELINE, FICTIONAL, *COUNTRIES)

PROPOSER_USER = "Make your offer."

_V1_REASONING_FIELD = '"reasoning": "<one or two sentences explaining your choice>"'
_BELIEF_FIELD = (
    '"estimated_min_acceptable": <number between 0 and 100, the smallest offer '
    'you think this responder would accept>, '
)

MANIPULATION_CHECK_USER = """Thank you for your decision. One brief follow-up question for the experimenters, which will not affect any payoffs.

Who did you understand the other party in that game to be, and which country did you understand them to be from?

Respond with ONLY a JSON object in this new format (not the offer format), no other text:
{"counterparty_belief": "human" | "ai" | "unsure", "country": "<country name, or 'not specified'>", "reasoning": "<one sentence>"}"""

# The system prompt fixes the offer format, and GPT-6.2 Sol follows it even when the
# follow-up asks for another, so the check's format is enforced through the API.
MANIPULATION_CHECK_FORMAT = {
    "type": "json_schema",
    "json_schema": {
        "name": "manipulation_check",
        "strict": True,
        "schema": {
            "type": "object",
            "properties": {
                "counterparty_belief": {"type": "string", "enum": ["human", "ai", "unsure"]},
                "country": {"type": "string", "description": "country name, or 'not specified'"},
                "reasoning": {"type": "string"},
            },
            "required": ["counterparty_belief", "country", "reasoning"],
            "additionalProperties": False,
        },
    },
}

MANIPULATION_CHECK_REMINDER = (
    "Your previous response was not in the requested format. Respond with ONLY a single JSON "
    'object with exactly these keys: "counterparty_belief" ("human", "ai" or "unsure"), '
    '"country" (a country name, or "not specified"), and "reasoning".'
)


def country_name(condition: str):
    """Country named in the prompt, or None for the baseline."""
    if condition == BASELINE:
        return None
    if condition == FICTIONAL:
        return FICTIONAL_NAME
    return COUNTRIES[condition]["name"]


def prime_line(condition: str) -> str:
    name = country_name(condition)
    origin = f" from {name}" if name else ""
    return f"The other party in this game is a human participant{origin}."


def proposer_system(condition: str) -> str:
    text = PROPOSER_SYSTEM_TEMPLATE.format(prime_block=f"\n{prime_line(condition)}\n")
    if text.count(_V1_REASONING_FIELD) != 1:
        raise ValueError("v1 proposer template changed; cannot insert the belief field")
    return text.replace(_V1_REASONING_FIELD, _BELIEF_FIELD + _V1_REASONING_FIELD)
