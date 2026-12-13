import numpy as np

def cosine_similarity(embedding1, embedding2):
    v1=np.array(embedding1)
    v2=np.array(embedding2)
    return np.dot(v1, v2) / (np.linalg.norm(v1) * np.linalg.norm(v2))
