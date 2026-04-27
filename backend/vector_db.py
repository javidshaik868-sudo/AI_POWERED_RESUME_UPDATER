import faiss
import numpy as np
import json

dimension = 384
index = faiss.IndexFlatL2(dimension)

metadata_store = []

def store_embedding(embedding, metadata):
   
    vector = np.array([embedding]).astype("float32")
    index.add(vector)

    metadata_store.append(metadata)   # ✅ MUST EXIST


def search(query_embedding, k=5):
    import numpy as np

    if len(metadata_store) == 0:
        return []

    vector = np.array([query_embedding]).astype("float32")
    distances, indices = index.search(vector, k)

    results = []

    for i in indices[0]:
        # ✅ SAFE CHECK (VERY IMPORTANT)
        if i < len(metadata_store):
            results.append(metadata_store[i])

    return results



def save_to_file():
    with open("metadata.json", "w") as f:
        json.dump(metadata_store, f)

def load_from_file():
    global metadata_store
    try:
        with open("metadata.json", "r") as f:
            metadata_store = json.load(f)
    except:
        metadata_store = []
