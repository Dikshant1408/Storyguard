import re

def extract_names(text):
    # Simple capitalized-name heuristic (hackathon-safe)
    return set(re.findall(r"\b[A-Z][a-z]+\b", text))

def same_character(claim, passage):
    claim_names = extract_names(claim)
    passage_names = extract_names(passage)

    if not claim_names:
        return True  # no explicit name → assume same

    return len(claim_names & passage_names) > 0
