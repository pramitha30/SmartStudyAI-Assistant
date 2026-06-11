from sentence_transformers import SentenceTransformer
import numpy as np
import re

model = None
stored_chunks = []


def get_model():

    global model

    if model is None:

        model = SentenceTransformer(
            "paraphrase-MiniLM-L3-v2"
        )

    return model


def clean_text(text):

    text = re.sub(
        r"\s+",
        " ",
        text
    )

    return text.strip()


def chunk_text(text):

    text = clean_text(text)

    sentences = text.split(".")

    chunks = []

    current_chunk = ""

    for sentence in sentences:

        if len(current_chunk + sentence) < 500:

            current_chunk += sentence + ". "

        else:

            chunks.append(
                current_chunk.strip()
            )

            current_chunk = sentence + ". "

    if current_chunk:

        chunks.append(
            current_chunk.strip()
        )

    return chunks


stored_embeddings = None


def create_embeddings(text):

    global stored_chunks
    global stored_embeddings

    stored_chunks = chunk_text(text)

    model = get_model()

    stored_embeddings = model.encode(
        stored_chunks,
        normalize_embeddings=True
    )


def search_text(query):

    global stored_chunks
    global stored_embeddings

    if stored_embeddings is None:

        return ""

    model = get_model()

    query_embedding = model.encode(
        [query],
        normalize_embeddings=True
    )[0]

    similarities = np.dot(
        stored_embeddings,
        query_embedding
    )

    top_indices = np.argsort(
        similarities
    )[-3:][::-1]

    results = []

    for idx in top_indices:

        results.append(
            stored_chunks[idx]
        )

    return "\n\n".join(results)