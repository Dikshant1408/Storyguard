import os
import csv
from chunking import chunk_story
from claims import extract_claims
from retrieval import retrieve_evidence
from reasoning import classify
from scoring import score_claim

def process_story(story_id):
    story_path = f"data/stories/{story_id}.txt"
    backstory_path = f"data/backstories/{story_id}.txt"

    with open(story_path, "r", encoding="utf-8") as f:
        story_text = f.read()

    with open(backstory_path, "r", encoding="utf-8") as f:
        backstory = f.read()

    chunks = chunk_story(story_text)
    claims = extract_claims(backstory)

    global_contradiction = False
    explanations = []

    for claim in claims:
        retrieved = retrieve_evidence(claim, chunks)
        evidence_results = []

        for idx, (passage, sim) in enumerate(retrieved):
            verdict = classify(claim, passage)

            evidence_results.append({
                "verdict": verdict,
                "similarity": sim,
                "position": idx / max(1, len(chunks))
            })

        score, hard = score_claim(evidence_results)

        if score < 0 or hard:
            global_contradiction = True
            explanations.append(f"Contradiction found for claim: {claim}")

    prediction = 0 if global_contradiction else 1
    rationale = explanations[0] if explanations else "No contradictions detected"

    return prediction, rationale

def main():
    results = []

    for file in os.listdir("data/stories"):
        story_id = int(file.replace(".txt", ""))
        pred, rationale = process_story(story_id)
        results.append([story_id, pred, rationale])

    with open("outputs/results.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["story_id", "prediction", "rationale"])
        writer.writerows(results)

if __name__ == "__main__":
    main()
