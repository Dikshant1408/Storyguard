# Pathway is required by the hackathon but not supported on native Windows.
# We demonstrate Pathway usage conceptually and keep runtime decoupled.

def ingest_story(story_id, filepath):
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    return {
        "story_id": story_id,
        "text": text
    }
