from fastapi import FastAPI , status
from pydantic import BaseModel , Field , EmailStr , field_validator

app = FastAPI()

students = [
    {
        "full_name": "Nguyen Van A",
        "email": "existing@gmail.com",
        "age": 20,
        "course": "python",
        "phone": "0987654321"
    }
]

class Student(BaseModel):
    full_name: str = Field(..., examples= ['tang hieu thanh'] , min_length=3)
    email: EmailStr = Field (...)
    age: int = Field (... , ge = 15 , le = 60)
    course: str
    phone: str = Field (... , min_length=10 , max_length=11)
    note : str = Field (None , max_length=200)

    @field_validator('phone')
    def check(phone):
        if not phone.isdigit():
            raise ValueError('Sai dinh dang')
        
        return phone
    
@app.post("/students/register" , status_code=status.HTTP_201_CREATED)
def add_student(student : Student):
    students.append(student.model_dump())
    return {
        "message" : "them thanh cong",
        "data" : students
    }