from typing import Optional
from fastapi import FastAPI, status, HTTPException
courses = [
    {
        "id": 1,
        "name": "Python Basic",
        "category": "backend",
        "price": 3000000,
        "mode": "online"
    },
    {
        "id": 2,
        "name": "Java Web",
        "category": "backend",
        "price": 5000000,
        "mode": "offline"
    },
    {
        "id": 3,
        "name": "Web Frontend",
        "category": "frontend",
        "price": 4000000,
        "mode": "online"
    }
]

app = FastAPI()

@app.get ('/courses')
def get_all_courses():
    return{
        "message": "Toàn bộ khóa học",
        "data": courses
    }
    
@app.get("/courses/search", status_code=status.HTTP_200_OK)
def search_courses(
    mode: Optional[str] = None,
    category: Optional[str]=None
):
    filtered_course = courses
    
    if mode:
        filtered_course = [c for c in filtered_course if c["mode"].lower() == mode.lower()]
        
    if category:
        filtered_course = [c for c in filtered_course if c["category"].lower() == category.lower()]
        
    return {
        "message": "Tìm kiếm khóa học thành công",
        "data": filtered_course
    }

@app.get("/courses/{course_id}", status_code=status.HTTP_200_OK)
def get_course (
    course_id: int
):
    for course in courses:
        if course["id"] == course_id:
            return {
                "message": "Tìm thành công",
                "data": course
            }
            
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail={"message": "Không tìm thấy khóa học"}
    )
