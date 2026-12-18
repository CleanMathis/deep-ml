import numpy as np

def orthonormal_basis(vectors: list[list[float]], tol: float = 1e-10) -> list[np.ndarray]:
    # Your code here
    norm = []

    for v in vectors:
        w = np.array(v, dtype=float)

        for u in norm:
            w = w - np.dot(w, u) *u
        
        length = np.linalg.norm(w)
        if length > tol:
            norm.append(w /length)

    return norm