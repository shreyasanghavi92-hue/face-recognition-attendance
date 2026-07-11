from fastapi import APIRouter, Query

from backend.db.database import SessionLocal
from backend.db.models import Attendance

router = APIRouter(
    prefix="/attendance",
    tags=["Attendance"]
)


@router.get("/")
def get_attendance(

    employee_id: str | None = Query(None),

    name: str | None = Query(None),

    date: str | None = Query(None),

    sort: str | None = Query("date")

):

    db = SessionLocal()

    query = db.query(Attendance)

    # -------------------------
    # Filters
    # -------------------------

    if employee_id:

        query = query.filter(

            Attendance.employee_id.contains(employee_id)

        )

    if name:

        query = query.filter(

            Attendance.name.ilike(f"%{name}%")

        )

    if date:

        query = query.filter(

            Attendance.date == date

        )

    # -------------------------
    # Sorting
    # -------------------------

    if sort == "name":

        query = query.order_by(

            Attendance.name

        )

    elif sort == "employee_id":

        query = query.order_by(

            Attendance.employee_id

        )

    elif sort == "time":

        query = query.order_by(

            Attendance.time

        )

    else:

        query = query.order_by(

            Attendance.date.desc(),

            Attendance.time.desc()

        )

    records = query.all()

    return {

        "status": "success",

        "total_records": len(records),

        "records": records

    }