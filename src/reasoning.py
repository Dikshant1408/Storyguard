import re
from characters import same_character

EMOTIONS = {"feared", "hated", "loved", "despised"}
BELIEFS = {"believed", "trusted", "distrusted"}
ACTIONS = {
    "fought", "killed", "led", "commanded",
    "joined", "attacked", "defended"
}

NEGATIONS = {"never", "not", "no"}

def tokenize(text):
    return re.findall(r"\b\w+\b", text.lower())

def classify(claim, passage):
    # Character mismatch → ignore
    if not same_character(claim, passage):
        return "NEUTRAL"

    claim_toks = tokenize(claim)
    pass_toks = tokenize(passage)

    claim_action = any(w in ACTIONS for w in claim_toks)
    pass_action = any(w in ACTIONS for w in pass_toks)

    claim_emotion = any(w in EMOTIONS for w in claim_toks)
    pass_emotion = any(w in EMOTIONS for w in pass_toks)

    claim_belief = any(w in BELIEFS for w in claim_toks)
    pass_belief = any(w in BELIEFS for w in pass_toks)

    negated = any(w in NEGATIONS for w in claim_toks)

    # 🔥 Core rules
    if claim_emotion and pass_action:
        return "CONTRADICT"

    if claim_belief and pass_action:
        return "CONTRADICT"

    if negated and pass_action:
        return "CONTRADICT"

    if claim_action and pass_action:
        return "SUPPORT"

    if claim_emotion and pass_emotion:
        return "SUPPORT"

    return "NEUTRAL"
