from backend.ai.face_embedder import get_embedding


result = get_embedding(
    "test.jpg"
)


print(result)

print(len(result))