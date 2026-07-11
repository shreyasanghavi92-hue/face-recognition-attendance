from datetime import datetime
from backend.db.models import Attendance



def mark_attendance(
    db,
    employee_id,
    name
):


    today = datetime.now().strftime("%Y-%m-%d")


    existing = db.query(Attendance).filter(

        Attendance.employee_id == employee_id,

        Attendance.date == today

    ).first()



    if existing:

        return existing



    attendance = Attendance(

        employee_id=employee_id,

        name=name,

        date=today,

        time=datetime.now().strftime("%H:%M:%S"),

        status="PRESENT"

    )


    db.add(attendance)

    db.commit()

    db.refresh(attendance)


    return attendance