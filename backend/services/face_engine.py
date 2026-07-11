from backend.ai.face_embedder import get_embedding
from backend.ai.face_matcher import compare_faces



def generate_embedding(image_path):

    return get_embedding(image_path)



def match_faces(
    stored_embedding,
    current_embedding
):

    return compare_faces(
        stored_embedding,
        current_embedding
    )