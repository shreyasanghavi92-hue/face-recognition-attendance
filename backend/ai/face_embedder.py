import cv2

from backend.services.face_engine_instance import face_app



def get_embedding(image_path):


    # Read image

    img = cv2.imread(
        image_path
    )



    # Check image loading

    if img is None:


        print(
            "Failed to read image:",
            image_path
        )


        return None




    # Detect faces

    faces = face_app.get(
        img
    )



    # No face found

    if len(faces) == 0:


        print(
            "No face detected:",
            image_path
        )


        return None




    # Select largest face
    # (better for employee registration)

    face = max(

        faces,

        key=lambda x:
        (
            x.bbox[2] - x.bbox[0]
        )
        *
        (
            x.bbox[3] - x.bbox[1]
        )

    )



    # ArcFace embedding

    embedding = face.embedding



    return embedding.tolist()