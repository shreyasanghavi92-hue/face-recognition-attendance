import numpy as np



def compare_faces(
        known_embedding,
        unknown_embedding,
        threshold=0.45
):

    known = np.array(
        known_embedding
    )

    unknown = np.array(
        unknown_embedding
    )


    similarity = np.dot(
        known,
        unknown
    ) / (
        np.linalg.norm(known)
        *
        np.linalg.norm(unknown)
    )


    matched = similarity > threshold


    return {
        "match": matched,
        "similarity": float(similarity)
    }