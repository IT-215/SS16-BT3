from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from database import get_db
import schemas

app = FastAPI(title="Course Management API")


@app.post("/enrollments", response_model=schemas.EnrollmentOut, status_code=201)
def create_enrollment(enrollment: schemas.EnrollmentCreate, db: Session = Depends(get_db)):
    # Không yêu cầu viết logic chèn dữ liệu thực tế ở đây
    pass


@app.get("/students/{student_id}/courses", response_model=schemas.StudentCoursesOut)
def get_student_courses(student_id: int, db: Session = Depends(get_db)):
    # Không yêu cầu viết logic truy vấn dữ liệu thực tế ở đây
    pass
