import json
from sqlalchemy.orm import Session

from backend.db.models import Employee


def create_employee(
    db: Session,
    employee_id,
    name,
    image_paths,
    embeddings
):

    existing = db.query(Employee).filter(
        Employee.employee_id == employee_id
    ).first()


    if existing:
        return None


    employee = Employee(

        employee_id=employee_id,

        name=name,

        image_path=json.dumps(image_paths),

        embedding=json.dumps(embeddings)

    )


    db.add(employee)

    db.commit()

    db.refresh(employee)


    return employee