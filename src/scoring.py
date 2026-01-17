"""
Scoring engine for narrative consistency.

Principles:
1. Actions outweigh beliefs and emotions
2. Later story events matter more than early ones
3. Strong late contradictions cause immediate failure
4. Multiple weak contradictions accumulate
"""

def score_claim(evidence_results):
    """
    evidence_results: list of dicts
    {
        "verdict": "SUPPORT" | "CONTRADICT" | "NEUTRAL",
        "similarity": float,        # semantic similarity score
        "position": float           # 0.0 (start) → 1.0 (end of story)
    }

    Returns:
        total_score: float
        hard_contradiction: bool
    """

    total_score = 0.0
    hard_contradiction = False

    for ev in evidence_results:
        verdict = ev["verdict"]
        sim = max(0.0, ev["similarity"])
        pos = min(max(ev["position"], 0.0), 1.0)

        # Temporal weighting: later events dominate
        temporal_weight = 1.0 + pos  # range: 1.0 → 2.0

        if verdict == "SUPPORT":
            # Support is weak evidence by design
            total_score += 0.4 * sim * temporal_weight

        elif verdict == "CONTRADICT":
            # Contradictions are heavily penalized
            penalty = 3.0 * sim * temporal_weight
            total_score -= penalty

            # Strong late contradiction = immediate failure
            if pos > 0.6 and sim > 0.25:
                hard_contradiction = True

        # NEUTRAL → ignored

    return total_score, hard_contradiction
