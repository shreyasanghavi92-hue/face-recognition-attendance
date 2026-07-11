from typing import List

from fastapi import (
    APIRouter,
    UploadFile,
    File,
    Form,
    Depends
)

import os
import shutil
import json
import numpy as np
import uuid

from backend.core.deps import get_current_admin

from backend.db.models import Employee
from backend.db.database import SessionLocal

from backend.services.attendance_service import mark_attendance
from backend.services.face_engine import generate_embedding
from backend.services.employee_service import create_employee



router = APIRouter(
    prefix="/employees",
    tags=["Employees"]
)



UPLOAD_DIR = "backend/uploads/employees"


os.makedirs(
    UPLOAD_DIR,
    exist_ok=True
)





# ==========================
# REGISTER EMPLOYEE
# ==========================


@router.post("/register")
def register_employee(

    employee_id: str = Form(...),

    name: str = Form(...),

    files: List[UploadFile] = File(...)

):


    embeddings = []

    image_paths = []



    for file in files:


        file_path = os.path.join(

            UPLOAD_DIR,

            f"{uuid.uuid4()}_{file.filename}"

        )



        with open(
            file_path,
            "wb"
        ) as buffer:


            shutil.copyfileobj(
                file.file,
                buffer
            )



        embedding = generate_embedding(
            file_path
        )



        if embedding is not None:


            embeddings.append(
                embedding
            )


            image_paths.append(
                file_path
            )



    if len(embeddings) == 0:


        return {


            "status":"failed",

            "message":
            "No faces detected"

        }



    db = SessionLocal()



    employee = create_employee(

        db,

        employee_id,

        name,

        image_paths,

        embeddings

    )



    if employee is None:


        return {


            "status":"error",

            "message":
            "Employee already exists"

        }



    return {


        "status":"success",

        "message":
        "Employee registered successfully",

        "employee_id":
        employee.employee_id,

        "images_uploaded":
        len(image_paths)

    }







# ==========================
# VERIFY EMPLOYEE
# ==========================


@router.post("/verify")
def verify_employee(

    employee_id: str = Form(...),

    image: UploadFile = File(...)

):


    db = SessionLocal()



    employee = db.query(Employee).filter(

        Employee.employee_id == employee_id

    ).first()



    if employee is None:


        return {


            "status":"failed",

            "message":
            "Employee not found"

        }




    temp_path = os.path.join(

        UPLOAD_DIR,

        f"verify_{image.filename}"

    )



    with open(
        temp_path,
        "wb"
    ) as buffer:


        shutil.copyfileobj(
            image.file,
            buffer
        )



    query_embedding = generate_embedding(
        temp_path
    )



    if query_embedding is None:


        return {


            "status":"failed",

            "message":
            "No face detected"

        }



    query_embedding = np.array(

        query_embedding,

        dtype=np.float32

    )



    stored_embeddings = json.loads(

        employee.embedding

    )



    best_score = 0



    for emb in stored_embeddings:


        emb = np.array(

            emb,

            dtype=np.float32

        )



        score = np.dot(

            query_embedding,

            emb

        ) / (

            np.linalg.norm(query_embedding)

            *

            np.linalg.norm(emb)

        )



        best_score = max(

            best_score,

            float(score)

        )



    THRESHOLD = 0.45



    if best_score >= THRESHOLD:


        attendance = mark_attendance(

            db,

            employee.employee_id,

            employee.name

        )


        return {


            "status":"matched",

            "employee_id":
            employee.employee_id,


            "name":
            employee.name,


            "attendance":
            "PRESENT",


            "confidence":
            round(best_score,3)


        }



    return {


        "status":"failed",

        "message":
        "Face does not match",

        "confidence":
        round(best_score,3)

    }







# ==========================
# ADD MORE FACE DATA
# ==========================


@router.post("/{employee_id}/images")
def add_employee_images(

    employee_id: str,

    files: List[UploadFile] = File(...),

    admin = Depends(get_current_admin)

):


    db = SessionLocal()



    employee = db.query(Employee).filter(

        Employee.employee_id == employee_id

    ).first()



    if employee is None:


        return {


            "status":"failed",

            "message":
            "Employee not found"

        }




    new_embeddings = []

    new_paths = []





    for file in files:



        file_path = os.path.join(

            UPLOAD_DIR,

            f"{uuid.uuid4()}_{file.filename}"

        )



        with open(

            file_path,

            "wb"

        ) as buffer:


            shutil.copyfileobj(

                file.file,

                buffer

            )



        embedding = generate_embedding(

            file_path

        )



        if embedding is not None:



            new_embeddings.append(

                embedding

            )



            new_paths.append(

                file_path

            )





    if len(new_embeddings) == 0:


        return {


            "status":"failed",

            "message":
            "No faces detected"

        }





    old_embeddings = json.loads(

        employee.embedding

    )



    updated_embeddings = (

        old_embeddings

        +

        new_embeddings

    )



    employee.embedding = json.dumps(

        updated_embeddings

    )




    old_paths = []



    if employee.image_path:


        old_paths = json.loads(

            employee.image_path

        )




    employee.image_path = json.dumps(

        old_paths + new_paths

    )



    db.commit()



    return {


        "status":"success",

        "message":
        "Face dataset updated successfully",


        "new_images":
        len(new_embeddings),


        "total_embeddings":
        len(updated_embeddings)

    }







# ==========================
# GET EMPLOYEES
# ==========================


@router.get("/")
def get_employees():


    db = SessionLocal()


    return db.query(Employee).all()






# ==========================
# UPDATE EMPLOYEE NAME
# ==========================


@router.put("/{employee_id}")
def update_employee(

    employee_id: str,

    name: str = Form(...),

    admin = Depends(get_current_admin)

):


    db = SessionLocal()



    employee = db.query(Employee).filter(

        Employee.employee_id == employee_id

    ).first()



    if employee is None:


        return {


            "status":"failed",

            "message":
            "Employee not found"

        }



    employee.name = name


    db.commit()



    return {


        "status":"success",

        "message":
        "Employee updated"

    }






# ==========================
# DELETE EMPLOYEE
# ==========================


@router.delete("/{employee_id}")
def delete_employee(

    employee_id: str,

    admin = Depends(get_current_admin)

):


    db = SessionLocal()



    employee = db.query(Employee).filter(

        Employee.employee_id == employee_id

    ).first()



    if employee is None:


        return {


            "status":"failed",

            "message":
            "Employee not found"

        }



    db.delete(employee)


    db.commit()



    return {


        "status":"success",

        "message":
        "Employee deleted"

    }
# ==========================
# GET SINGLE EMPLOYEE
# ==========================

@router.get("/{employee_id}")
def get_employee(employee_id: str):

    db = SessionLocal()

    employee = db.query(Employee).filter(

        Employee.employee_id == employee_id

    ).first()

    if employee is None:

        return {

            "status": "failed",

            "message": "Employee not found"

        }

    image_paths = []

    if employee.image_path:

        image_paths = json.loads(employee.image_path)

    return {

        "status": "success",

        "employee_id": employee.employee_id,

        "name": employee.name,

        "images": image_paths,

        "total_faces": len(image_paths)

    }


# ==========================
# GET FACE DATASET
# ==========================

@router.get("/{employee_id}/images")
def get_employee_images(

    employee_id: str,

    admin=Depends(get_current_admin)

):

    db = SessionLocal()

    employee = db.query(Employee).filter(

        Employee.employee_id == employee_id

    ).first()

    if employee is None:

        return {

            "status": "failed",

            "message": "Employee not found"

        }

    image_paths = []

    if employee.image_path:

        image_paths = json.loads(

            employee.image_path

        )

    images = []

    for i, path in enumerate(image_paths):
        images.append({
            "index": i,
            "filename": os.path.basename(path),
            "path": path,
            "url": path.replace(
                "backend/uploads",
                "/uploads"
                ).replace("\\", "/")
                })

    return {

        "status": "success",

        "images": images

    }


# ==========================
# DELETE SINGLE FACE
# ==========================

@router.delete("/{employee_id}/images/{index}")
def delete_face(

    employee_id: str,

    index: int,

    admin=Depends(get_current_admin)

):

    db = SessionLocal()

    employee = db.query(Employee).filter(

        Employee.employee_id == employee_id

    ).first()

    if employee is None:

        return {

            "status": "failed",

            "message": "Employee not found"

        }

    image_paths = []

    embeddings = []

    if employee.image_path:

        image_paths = json.loads(

            employee.image_path

        )

    if employee.embedding:

        embeddings = json.loads(

            employee.embedding

        )

    if index < 0 or index >= len(image_paths):

        return {

            "status": "failed",

            "message": "Invalid face index"

        }

    try:

        if os.path.exists(

            image_paths[index]

        ):

            os.remove(

                image_paths[index]

            )

    except Exception as e:

        print(e)

    image_paths.pop(index)

    embeddings.pop(index)

    employee.image_path = json.dumps(

        image_paths

    )

    employee.embedding = json.dumps(

        embeddings

    )

    db.commit()

    return {

        "status": "success",

        "message": "Face deleted successfully",

        "remaining_faces": len(image_paths)

    }


# ==========================
# REPLACE SINGLE FACE
# ==========================

@router.put("/{employee_id}/images/{index}")
def replace_face(

    employee_id: str,

    index: int,

    file: UploadFile = File(...),

    admin=Depends(get_current_admin)

):

    db = SessionLocal()

    employee = db.query(Employee).filter(

        Employee.employee_id == employee_id

    ).first()

    if employee is None:

        return {

            "status": "failed",

            "message": "Employee not found"

        }

    image_paths = json.loads(employee.image_path)

    embeddings = json.loads(employee.embedding)

    if index >= len(image_paths):

        return {

            "status": "failed",

            "message": "Invalid face index"

        }

    file_path = os.path.join(

        UPLOAD_DIR,

        f"{uuid.uuid4()}_{file.filename}"

    )

    with open(

        file_path,

        "wb"

    ) as buffer:

        shutil.copyfileobj(

            file.file,

            buffer

        )

    embedding = generate_embedding(

        file_path

    )

    if embedding is None:

        return {

            "status": "failed",

            "message": "No face detected"

        }

    if os.path.exists(

        image_paths[index]

    ):

        os.remove(

            image_paths[index]

        )

    image_paths[index] = file_path

    embeddings[index] = embedding

    employee.image_path = json.dumps(

        image_paths

    )

    employee.embedding = json.dumps(

        embeddings

    )

    db.commit()

    return {

        "status": "success",

        "message": "Face replaced successfully"

    }