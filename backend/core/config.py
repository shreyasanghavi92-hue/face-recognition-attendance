import os

SECRET_KEY = "change-this-secret"
ALGORITHM = "HS256"

UPLOAD_DIR = "uploads"
EMPLOYEE_IMG_DIR = os.path.join(UPLOAD_DIR, "employees")
ATTENDANCE_IMG_DIR = os.path.join(UPLOAD_DIR, "attendance")