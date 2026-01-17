import re

def extract_claims(backstory):
    sentences = re.split(r"[.?!]", backstory)
    claims = []

    for s in sentences:
        s = s.strip()
        if len(s.split()) >= 4:
            claims.append(s)

    return claims
