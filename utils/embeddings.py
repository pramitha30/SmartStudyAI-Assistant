stored_chunks = []

def create_embeddings(text):

    global stored_chunks

    stored_chunks = text.split(".")[:500]


def search_text(query):

    global stored_chunks

    query = query.lower()

    results = []

    for chunk in stored_chunks:

        if any(word in chunk.lower() for word in query.split()):

            results.append(chunk)

    return "\n".join(results[:5])