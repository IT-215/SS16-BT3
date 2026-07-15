from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, func
from sqlalchemy.orm import relationship
from database import Base


class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    full_name = Column(String(100), nullable=False)
    status = Column(String(20), default="ACTIVE")

    # Quan hệ 1-N: một sinh viên có nhiều lượt đăng ký
    enrollments = relationship("Enrollment", back_populates="student")

    # Quan hệ tắt N-N: lấy nhanh danh sách khóa học của sinh viên
    courses = relationship(
        "Course",
        secondary="enrollments",
        back_populates="students",
        viewonly=True
    )


class Course(Base):
    __tablename__ = "courses"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False, unique=True)
    max_students = Column(Integer, nullable=False)

    # Quan hệ 1-N: một khóa học có nhiều lượt đăng ký
    enrollments = relationship("Enrollment", back_populates="course")

    # Quan hệ tắt N-N: lấy nhanh danh sách sinh viên của khóa học
    students = relationship(
        "Student",
        secondary="enrollments",
        back_populates="courses",
        viewonly=True
    )


class Enrollment(Base):
    __tablename__ = "enrollments"

    id = Column(Integer, primary_key=True, index=True)
    student_id = Column(Integer, ForeignKey("students.id"), nullable=False)
    course_id = Column(Integer, ForeignKey("courses.id"), nullable=False)
    enrolled_at = Column(DateTime, server_default=func.now())

    # Đồng bộ hai chiều với Student và Course
    student = relationship("Student", back_populates="enrollments")
    course = relationship("Course", back_populates="enrollments")
