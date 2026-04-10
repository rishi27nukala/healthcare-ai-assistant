import numpy as np
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

def retrieve(query, texts, index, k=2):
    query_vec = model.encode([query])
    _, indices = index.search(np.array(query_vec), k)
    return [texts[i] for i in indices[0]]
