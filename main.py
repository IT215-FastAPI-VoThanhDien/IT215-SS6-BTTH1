from fastapi import FastAPI, status, HTTPException
from pydantic import BaseModel, Field
from typing import Optional

app = FastAPI()

class CourseRequest(BaseModel):
    id:  Optional[int] = None
    code: str 
    name: str = Field(..., min_length=1)
    fee: int = Field(..., gt=0)
    duration: int = Field(..., ge=0)
  
courses = [
    {"id": 1, "code": "PY101", "name": "Python Basic", "duration": 30, "fee": 3000000},
    {"id": 2, "code": "API101", "name": "FastAPI Basic", "duration": 24, "fee": 2500000},
    {"id": 3, "code": "JV101", "name": "Java Basic", "duration": 40, "fee": 4000000}
]

@app.get("/courses", tags=["Courses"], status_code = status.HTTP_200_OK)
def get_courses():
    return {
        "status": "Success",
        "Message": "lấy danh sách khóa học thành công",
        "Data": courses
    }

@app.get("/courses/{course_id}", tags=["Courses"], status_code=status.HTTP_200_OK)
def get_courses_by_id(course_id: int):
    for course in courses:
        if course["id"] == course_id:
            return {
                "status": "Success",
                "Message": "Lấy khóa học thành công",
                "Data": course
            } 
               
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Course Not Found")

@app.post("/courses", tags=["Courses"], status_code=status.HTTP_201_CREATED)
def post_courses_by_id(course_request: CourseRequest):
    for course in courses:
        if course["code"] == course_request.code:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Code already exists")
        
    new_course = {
        "id": len(courses) + 1,
        "code": course_request.code,
        "name": course_request.name,
        "duration": course_request.duration,
        "fee": course_request.fee
    }

    courses.append(new_course)
    
    return {
        "status": "success",
        "message": "Lấy dữ liệu thành công",
        "Data": new_course
    }

@app.put("/courses/{course_id}", tags=["Courses"], status_code=status.HTTP_200_OK)
def put_courses_by_id(update_request: CourseRequest, course_id: int):
    for index, course in enumerate(courses):
        if course["id"] == course_id:
            courses[index].update(update_request)

            return {
                "status": "success",
                "message": "Cập nhật dữ liệu thành công",
                "Data": courses[index]
            }
        
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Course Not Found")

@app.delete("/courses/{course_id}", tags=["Courses"], status_code=status.HTTP_200_OK)
def delete_course_by_id(course_id: int):
    for index, course in enumerate(courses):
        if course["id"] == course_id:
            del courses[index]
            
            return {
                "status": "success",
                "message": "Cập xóa dữ liệu thành công",
            }
    
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Course Not Found")
