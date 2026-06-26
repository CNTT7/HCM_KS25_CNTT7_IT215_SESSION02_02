# Endpoint hiện tại trong source code là gì?

# Endpoint hiện tại đang được khai báo là: GET /student (danh từ số ít).

# Vì sao khi gọi GET /students lại bị lỗi 404 Not Found?

# Lỗi 404 Not Found xảy ra vì trong mã nguồn hiện tại, decorator @app.get("/student") chỉ định tuyến cho đường dẫn số ít (/student). Hệ thống FastAPI không tìm thấy bất kỳ route nào được định nghĩa với đường dẫn chính xác là /students (số nhiều), dẫn đến việc từ chối phản hồi request.

# Vì sao tên endpoint /student chưa phù hợp với yêu cầu lấy danh sách sinh viên?

# Theo chuẩn thiết kế RESTful API, một danh từ số ít (/student) đại diện cho một tài nguyên cụ thể (thường dùng khi lấy chi tiết, sửa hoặc xóa một sinh viên bằng ID).

# Yêu cầu nghiệp vụ ở đây là lấy danh sách (tập hợp nhiều sinh viên), do đó việc dùng số ít là sai ngữ nghĩa và dễ gây hiểu lầm cho Frontend hoặc Tester.

# Vì sao dòng return students[0] chưa đúng với yêu cầu nghiệp vụ?

# Dòng return students[0] đang thực hiện lấy ra phần tử đầu tiên (vị trí index 0) trong mảng students, tức là chỉ trả về duy nhất thông tin của sinh viên "An".

# Yêu cầu nghiệp vụ của khách hàng yêu cầu API phải trả về toàn bộ danh sách gồm tất cả sinh viên có trong hệ thống.

# API đúng theo yêu cầu khách hàng nên có đường dẫn là gì?

# Đường dẫn chính xác phải là: GET /students

from fastapi import FastAPI

app = FastAPI()

# 1. Sửa lỗi cú pháp: Thêm dấu đóng ngoặc vuông ] cho list sinh viên
students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Cuong"}
]

# 2. Sửa endpoint thành /students theo đúng chuẩn REST và yêu cầu khách hàng
@app.get("/students")
def get_all_students(): # 3. Đổi tên hàm rõ nghĩa hơn (lấy tất cả sinh viên)
    # 4. Trả về toàn bộ danh sách sinh viên thay vì chỉ phần tử đầu tiên
    return students

