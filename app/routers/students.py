from fastapi import APIRouter,Depends
from app.dependencies import get_current_user
router=APIRouter(dependencies=[Depends(get_current_user)])
@router.get("/students")
def get_students(user=Depends(get_current_user)):
    return {"msg":"all students",
            "user":user
            }
@router.get("/students/{student_id}")
def get_students_id(student_id:int):
    return {
        "student_id":student_id
    }
@router.post("students")
def create_student():
    return {
        "msg":"student created"
    }