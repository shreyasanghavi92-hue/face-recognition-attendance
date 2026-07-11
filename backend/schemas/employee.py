from pydantic import BaseModel



class EmployeeResponse(BaseModel):

    id:int

    employee_id:str

    name:str

    image_path:str


    class Config:
        from_attributes=True