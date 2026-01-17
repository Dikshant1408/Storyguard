import numpy as np
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

def embed(texts):
    return model.encode(texts, convert_to_numpy=True, show_progress_bar=False)

def retrieve_evidence(claim, story_chunks, top_k=6):
    claim_vec = embed([claim])[0]
    chunk_vecs = embed(story_chunks)

    scores = np.dot(chunk_vecs, claim_vec)
    idx = scores.argsort()[-top_k:][::-1]

    return [(story_chunks[i], scores[i]) for i in idx]
