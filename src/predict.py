def predict_story(backstory, story_chunks):
    claims = extract_claims(backstory)
    contradiction_count = 0

    for claim in claims:
        evidence = retrieve_evidence(claim, story_chunks)
        for e in evidence:
            verdict = classify_evidence(claim, e)
            if verdict == "CONTRADICT":
                contradiction_count += 1

    return 0 if contradiction_count > 0 else 1
