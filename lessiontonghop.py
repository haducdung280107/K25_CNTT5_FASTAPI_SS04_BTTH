from fastapi import FastAPI,HTTPException,Query
from typing import Optional
app = FastAPI()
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
@app.get("/courses")
def get_cource():
    return {
  "message": "Lấy danh sách khóa học thành công",
  "data": courses
}
@app.get("/courses/search")
def get_courses_search(
    mode:Optional[str]=Query(None),
    category:Optional[str]=Query(None)
):
    full_courses=courses
    if mode:
        full_courses_now=[]
        for item in full_courses:
            if item["mode"].lower()==mode.lower():
                full_courses_now.append(item)
        full_courses=full_courses_now
    if category:
        full_courses_now=[]
        for item in full_courses:
            if item["category"].lower()==category.lower():
                full_courses_now.append(item)
        full_courses=full_courses_now
    return {
        "message": "Tìm kiếm khóa học thành công",
        "data":full_courses
    }
@app.get("/courses/{course_id}")
def get_course_detail(course_id: int):
    for course in courses:
        if course["id"] == course_id:
            return {
                "message": "Tìm thấy khóa học",
                "data": course
            }
    raise HTTPException(status_code=404, detail="Không tìm thấy khóa học")