import faiss
import numpy as np

dimension = 128

index = faiss.IndexFlatL2(dimension)

vectors = np.random.rand(10, dimension).astype("float32")

index.add(vectors)


def search(query_vector):
    query = np.random.rand(1, dimension).astype("float32")
    distances, indices = index.search(query, 3)

    return indices