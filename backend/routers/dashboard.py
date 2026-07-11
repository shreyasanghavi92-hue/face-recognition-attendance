from fastapi import APIRouter
from backend.db.database import SessionLocal
from backend.db.models import Employee, Attendance
from datetime import datetime


router = APIRouter(
    prefix="/dashboard",
    tags=["Dashboard"]
)



@router.get("/")
def dashboard_stats():


    db = SessionLocal()


    today = datetime.now().strftime("%Y-%m-%d")


    total_employees = db.query(Employee).count()


    present_today = db.query(Attendance).filter(

        Attendance.date == today

    ).count()



    recent_attendance = db.query(
        Attendance
    ).order_by(
        Attendance.id.desc()
    ).limit(5).all()



    return {


        "total_employees":
        total_employees,


        "present_today":
        present_today,


        "date":
        today,


        "recent_attendance":
        [

            {

                "employee_id": item.employee_id,

                "name": item.name,

                "time": item.time,

                "status": item.status

            }

            for item in recent_attendance

        ]

    }