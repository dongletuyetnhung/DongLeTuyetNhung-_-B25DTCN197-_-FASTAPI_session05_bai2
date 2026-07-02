from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

app = FastAPI()

enrollments = [
    {
        "id": 1,
        "student_id": "SV001",
        "course_id": 1
    },
    {
        "id": 2,
        "student_id": "SV002",
        "course_id": 1
    }
]

class EnrollmentCreate(BaseModel):
    student_id: str
    course_id: int


@app.post("/enrollments", status_code=status.HTTP_201_CREATED)
def create_enrollment(enrollment: EnrollmentCreate):
    for item in enrollments:
        if (
            item["student_id"] == enrollment.student_id
            and item["course_id"] == enrollment.course_id
        ):
            raise HTTPException(
                status_code=400,
                detail="Học viên đã đăng ký khóa học này"
            )
    new_enrollment = {
        "id": len(enrollments) + 1,
        "student_id": enrollment.student_id,
        "course_id": enrollment.course_id
    }
    enrollments.append(new_enrollment)

    return {
        "message": "Enroll successfully",
        "data": new_enrollment
    }
    
#Đoạn code ban đầu thêm bản ghi đăng ký mới vào danh sách enrollments mà không kiểm tra xem học viên đã đăng ký khóa học đó hay chưa
#Vì vậy, một học viên có thể đăng ký cùng một khóa học nhiều lần, làm dữ liệu bị trùng. Sau khi bổ sung bước kiểm tra cặp student_id và course_id, API sẽ ngăn chặn đăng ký trùng
#trả về HTTPException khi phát hiện lỗi và trả về HTTP 201 Created khi đăng ký thành công.