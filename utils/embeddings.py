from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
import re

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

index = None

stored_chunks = []


def clean_text(text):

    text = re.sub(

        r"\s+",

        " ",

        text

    )

    return text.strip()


def chunk_text(text):

    text = clean_text(
        text
    )

    sentences = text.split(
        "."
    )

    chunks = []

    current_chunk = ""

    for sentence in sentences:

        if len(

            current_chunk +

            sentence

        ) < 500:

            current_chunk += (

                sentence +

                ". "

            )

        else:

            chunks.append(

                current_chunk.strip()

            )

            current_chunk = (

                sentence +

                ". "

            )

    if current_chunk:

        chunks.append(

            current_chunk.strip()

        )

    return chunks


def create_embeddings(text):

    global index
    global stored_chunks

    stored_chunks = chunk_text(
        text
    )

    embeddings = model.encode(

        stored_chunks,

        normalize_embeddings=True

    )

    embeddings = np.array(

        embeddings,

        dtype=np.float32

    )

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatIP(
        dimension
    )

    index.add(
        embeddings
    )


def search_text(query):

    global index
    global stored_chunks

    if index is None:

        return ""

    query_embedding = model.encode(

        [query],

        normalize_embeddings=True

    )

    query_embedding = np.array(

        query_embedding,

        dtype=np.float32

    )

    distances, positions = index.search(

        query_embedding,

        3

    )

    results = []

    for pos in positions[0]:

        if (

            pos >= 0 and

            pos < len(
                stored_chunks
            )

        ):

            results.append(

                stored_chunks[pos]

            )

    unique_results = []

    for item in results:

        if item not in unique_results:

            unique_results.append(
                item
            )

    return "\n\n".join(

        unique_results

    )