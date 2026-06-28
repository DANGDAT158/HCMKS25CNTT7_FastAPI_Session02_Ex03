# Phần 1: Báo cáo phân tích
# 1. Input của bài toán là gì?

# Input là danh sách sinh viên:

# students = [
#     {"id": 1, "name": "An", "status": "active"},
#     {"id": 2, "name": "Binh", "status": "inactive"},
#     {"id": 3, "name": "Cuong", "status": "active"},
#     {"id": 4, "name": "Dung", "status": "pending"}
# ]

# Người dùng gửi yêu cầu:

# GET /students/active
# 2. Output mong muốn là gì?

# API trả về danh sách các sinh viên có trạng thái "active" theo định dạng JSON.

# Nếu có dữ liệu:

# {
#     "message": "Danh sách sinh viên đang học",
#     "data": [
#         {
#             "id": 1,
#             "name": "An",
#             "status": "active"
#         },
#         {
#             "id": 3,
#             "name": "Cuong",
#             "status": "active"
#         }
#     ]
# }

# Nếu không có sinh viên nào đang học:

# {
#     "message": "Không có sinh viên đang học",
#     "data": []
# }
# 3. Điều kiện xác định sinh viên đang học

# Một sinh viên được xem là đang học khi:

# status == "active"
# 4. Các bước xử lý API GET /students/active
# Client gửi yêu cầu GET /students/active.
# FastAPI gọi hàm xử lý endpoint.
# Duyệt toàn bộ danh sách students.
# Lọc các sinh viên có status == "active".
# Nếu danh sách rỗng:

# Trả về:

# {
#     "message": "Không có sinh viên đang học",
#     "data": []
# }
# Nếu có dữ liệu:

# Trả về:

# {
#     "message": "Danh sách sinh viên đang học",
#     "data": [...]
# }

from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"}
]


@app.get("/students/active")
def get_active_students():
    active_students = []

    for student in students:
        if student["status"] == "active":
            active_students.append(student)

    if len(active_students) == 0:
        return {
            "message": "Không có sinh viên đang học",
            "data": []
        }

    return {
        "message": "Danh sách sinh viên đang học",
        "data": active_students
    }