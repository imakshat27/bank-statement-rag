import re


def retrieve_relevant_chunks(chunks, question):

    question = question.lower()

    scored_chunks = []

    for chunk in chunks:

        chunk_lower = chunk.lower()

        score = 0

        # exact date matching boost
        dates = re.findall(r'\d{2}-\d{2}-\d{4}', question)

        for date in dates:

            if date in chunk_lower:
                score += 100

        # keyword scoring
        for word in question.split():

            if word in chunk_lower:
                score += 1

        scored_chunks.append((score, chunk))

    scored_chunks.sort(
        reverse=True,
        key=lambda x: x[0]
    )

    top_chunks = [
        chunk
        for score, chunk in scored_chunks[:5]
        if score > 0
    ]

    return "\n".join(top_chunks)