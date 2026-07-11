from fastapi import FastAPI, UploadFile, File
import cv2
import numpy as np
import pickle
import os

from insightface.app import FaceAnalysis


app = FastAPI()


# -------------------------
# LOAD ARCFACE
# -------------------------

face_model = FaceAnalysis()
face_model.prepare(ctx_id=0)


# -------------------------
# LOAD EMBEDDINGS
# -------------------------

with open(
    "../../version2/embeddings.pkl",
    "rb"
) as f:

    embeddings_db = pickle.load(f)



def cosine_similarity(a,b):

    return np.dot(a,b)/(np.linalg.norm(a)*np.linalg.norm(b))


# -------------------------
# VERIFY API
# -------------------------

@app.post("/verify")
async def verify(
    image: UploadFile = File(...)
):

    contents = await image.read()


    np_image = np.frombuffer(
        contents,
        np.uint8
    )


    img = cv2.imdecode(
        np_image,
        cv2.IMREAD_COLOR
    )


    faces = face_model.get(img)


    if len(faces)==0:

        return {
            "error":"No face detected"
        }


    query_embedding = faces[0].embedding


    best_score = 0
    best_person = None


    for person, embeddings in embeddings_db.items():

        for stored in embeddings:


            score = cosine_similarity(
                query_embedding,
                stored
            )


            if score > best_score:

                best_score = score
                best_person = person



    if best_score > 0.5:

        return {

            "person":best_person,
            "verified":True,
            "score":float(best_score)

        }


    return {

        "person":"Unknown",
        "verified":False,
        "score":float(best_score)

    }