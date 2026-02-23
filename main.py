from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()


class Course(BaseModel):
    id: int
    course_title: str
    start_time: str
    duration_minutes: int
    available_slots: int
    trainer: str


courses: List[Course] = [
    Course(
        id=101,
        course_title="Crossfit Base",
        start_time="2023-10-25T18:00:00",
        duration_minutes=60,
        available_slots=5,
        trainer="Marco Rossi",
    ),
    Course(
        id=102,
        course_title="Yoga Flow",
        start_time="2023-10-25T19:30:00",
        duration_minutes=45,
        available_slots=0,
        trainer="Elena Bianchi",
    ),
]


@app.get("/courses", response_model=List[Course])
def get_courses():
    return courses
