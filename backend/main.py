from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from backend.db.database import engine
from backend.db.models import Base
from backend.routers import dashboard
from backend.routers import employees
from backend.routers import auth
from backend.routers import attendance


Base.metadata.create_all(bind=engine)



app = FastAPI()
app.mount(
    "/uploads",
    StaticFiles(directory="backend/uploads"),
    name="uploads"
)


app.add_middleware(

    CORSMiddleware,

    allow_origins=[
        "http://localhost:5173"
    ],

    allow_credentials=True,

    allow_methods=["*"],

    allow_headers=["*"]

)



app.include_router(
    employees.router
)
app.include_router(dashboard.router)
app.include_router(auth.router)
app.include_router(
    attendance.router
)