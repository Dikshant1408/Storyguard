def chunk_story(text, min_chars=800):
    paragraphs = text.split("\n\n")
    chunks = []
    buffer = ""

    for p in paragraphs:
        buffer += p.strip() + "\n\n"
        if len(buffer) >= min_chars:
            chunks.append(buffer.strip())
            buffer = ""

    if buffer.strip():
        chunks.append(buffer.strip())

    return chunks
