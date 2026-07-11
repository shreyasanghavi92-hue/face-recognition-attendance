import face_recognition

def detect_faces(image_path):
    image = face_recognition.load_image_file(image_path)
    locations = face_recognition.face_locations(image)
    return len(locations)