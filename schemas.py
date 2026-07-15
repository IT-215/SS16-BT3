from datetime import datetime
from pydantic import BaseModel, ConfigDict


class CourseBrief(BaseModel):
    """Thông tin rút gọn của Course, dùng khi trả về trong danh sách khóa học của sinh viên."""
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str


class StudentOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    full_name: str
    status: str


class CourseOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    max_students: int


class EnrollmentCreate(BaseModel):
    """Schema cho Request Body của POST /enrollments"""
    student_id: int
    course_id: int


class EnrollmentOut(BaseModel):
    """Schema cho Response của POST /enrollments"""
    model_config = ConfigDict(from_attributes=True)

    id: int
    student_id: int
    course_id: int
    enrolled_at: datetime


class StudentCoursesOut(BaseModel):
    """Schema cho Response của GET /students/{student_id}/courses"""
    model_config = ConfigDict(from_attributes=True)

    student_id: int
    full_name: str
    courses: list[CourseBrief]
