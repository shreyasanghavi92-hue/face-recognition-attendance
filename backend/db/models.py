from sqlalchemy import Column, Integer, String, Text

from backend.db.database import Base



class Employee(Base):

    __tablename__ = "employees"



    employee_id = Column(

        String,

        primary_key=True,

        index=True

    )


    name = Column(

        String,

        nullable=False

    )


    image_path = Column(

        Text

    )


    embedding = Column(

        Text

    )




class Attendance(Base):

    __tablename__ = "attendance"



    id = Column(

        Integer,

        primary_key=True,

        index=True

    )


    employee_id = Column(

        String,

        nullable=False

    )


    name = Column(

        String,

        nullable=False

    )


    date = Column(

        String,

        nullable=False

    )


    time = Column(

        String,

        nullable=False

    )


    status = Column(

        String,

        default="PRESENT"

    )