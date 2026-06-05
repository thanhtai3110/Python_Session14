# (1) Phân tích và thiết kế giải pháp
# 1. Phân tích Input/Output của từng hàm
# display_menu()

# Input: Không có

# Output: Không có (None)

# Chức năng: Hiển thị menu.

# validate_score(score_input)

# Input:

# score_input (str)

# Output:

# True  -> Điểm hợp lệ
# False -> Điểm không hợp lệ

# Chức năng:

# Kiểm tra có chuyển được sang số hay không.
# Kiểm tra điểm nằm trong khoảng 0 → 10.
# find_student_by_id(student_list, student_id)

# Input:

# student_list (list)
# student_id (str)

# Output:

# index (int)
# hoặc
# -1

# Chức năng:

# Tìm vị trí học viên trong danh sách.

# display_students(student_list)

# Input:

# student_list (list)

# Output:

# None

# Chức năng:

# Hiển thị danh sách học viên.

# add_student(student_list)

# Input:

# student_list (list)

# Output:

# None

# Chức năng:

# Thêm học viên mới vào danh sách.

# update_score(student_list)

# Input:

# student_list (list)

# Output:

# None

# Chức năng:

# Cập nhật điểm theo mã học viên.

# get_rank(average_score)

# Input:

# average_score (float)

# Output:

# str

# Ví dụ:

# "Giỏi"
# "Khá"
# "Trung bình"
# "Yếu"
# evaluate_students(student_list)

# Input:

# student_list (list)

# Output:

# None

# Chức năng:

# Tính điểm trung bình và xếp loại.

# 2. Vì sao nên tách thành nhiều hàm?

# Nếu viết toàn bộ chương trình trong một while dài vài trăm dòng:

# Khó đọc.
# Khó sửa lỗi.
# Khó tái sử dụng.
# Khó kiểm thử.

# Khi chia thành nhiều hàm:

# Mỗi hàm chỉ làm 1 nhiệm vụ duy nhất.
# Dễ bảo trì.
# Dễ nâng cấp.
# Dễ tìm lỗi.
# Có thể tái sử dụng.

# Ví dụ:

# validate_score()

# được dùng ở:

# Thêm học viên
# Cập nhật điểm

# Thay vì viết lại cùng một đoạn code nhiều lần. Nhân loại đã đủ thích copy-paste bug rồi, không cần khuyến khích thêm.

# (2) Source Code Hoàn Chỉnh
# =========================
# DỮ LIỆU BAN ĐẦU
# =========================

students = [
    {
        "student_id": "RA001",
        "name": "Nguyễn Văn A",
        "math_score": 8.5,
        "english_score": 7.0
    },
    {
        "student_id": "RA002",
        "name": "Trần Thị B",
        "math_score": 9.0,
        "english_score": 9.5
    }
]


# =========================
# HIỂN THỊ MENU
# =========================

def display_menu():
    """
    Hiển thị menu chương trình
    """
    print("\n===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI ACADEMY =====")
    print("1. Hiển thị danh sách học viên")
    print("2. Thêm học viên mới")
    print("3. Cập nhật điểm thi theo mã học viên")
    print("4. Đánh giá học lực của toàn bộ học viên")
    print("5. Thoát chương trình")


# =========================
# KIỂM TRA ĐIỂM
# =========================

def validate_score(score_input):
    """
    Kiểm tra điểm hợp lệ từ 0 đến 10
    """
    try:
        score = float(score_input)

        if 0 <= score <= 10:
            return True

        return False

    except ValueError:
        return False


# =========================
# TÌM HỌC VIÊN THEO MÃ
# =========================

def find_student_by_id(student_list, student_id):
    """
    Trả về index học viên
    Không tìm thấy trả về -1
    """
    for index in range(len(student_list)):
        if student_list[index]["student_id"] == student_id:
            return index

    return -1


# =========================
# HIỂN THỊ DANH SÁCH
# =========================

def display_students(student_list):
    """
    Hiển thị danh sách học viên
    """

    if len(student_list) == 0:
        print("Danh sách học viên hiện đang trống.")
        return

    for index, student in enumerate(student_list, start=1):
        print(
            f"{index}. Mã: {student['student_id']} | "
            f"Tên: {student['name']} | "
            f"Toán: {student['math_score']} | "
            f"Anh: {student['english_score']}"
        )


# =========================
# NHẬP ĐIỂM HỢP LỆ
# =========================

def input_score(subject):
    """
    Nhập điểm hợp lệ
    """
    while True:
        score = input(f"Nhập điểm {subject}: ")

        if validate_score(score):
            return float(score)

        print("Điểm không hợp lệ, phải là số từ 0 đến 10")


# =========================
# THÊM HỌC VIÊN
# =========================

def add_student(student_list):
    """
    Thêm học viên mới
    """

    while True:
        student_id = input("Nhập mã học viên: ").strip().upper()

        if find_student_by_id(student_list, student_id) != -1:
            print("Mã học viên đã tồn tại, vui lòng nhập mã khác!")
        else:
            break

    while True:
        name = input("Nhập tên học viên: ").strip()

        if name:
            name = name.title()
            break

        print("Tên học viên không được để trống!")

    math_score = input_score("Toán")
    english_score = input_score("Anh")

    student = {
        "student_id": student_id,
        "name": name,
        "math_score": math_score,
        "english_score": english_score
    }

    student_list.append(student)

    print("Thêm học viên thành công!")


# =========================
# CẬP NHẬT ĐIỂM
# =========================

def update_score(student_list):
    """
    Cập nhật điểm theo mã học viên
    """

    student_id = input("Nhập mã học viên cần cập nhật: ").strip().upper()

    index = find_student_by_id(student_list, student_id)

    if index == -1:
        print(f"Không tìm thấy học viên mang mã {student_id}!")
        return

    math_score = input_score("Toán mới")
    english_score = input_score("Anh mới")

    student_list[index]["math_score"] = math_score
    student_list[index]["english_score"] = english_score

    print("Cập nhật điểm thành công!")


# =========================
# XẾP LOẠI
# =========================

def get_rank(average_score):
    """
    Trả về học lực
    """

    if average_score >= 8:
        return "Giỏi"

    if average_score >= 6.5:
        return "Khá"

    if average_score >= 5:
        return "Trung bình"

    return "Yếu"


# =========================
# ĐÁNH GIÁ HỌC LỰC
# =========================

def evaluate_students(student_list):
    """
    Hiển thị danh sách và học lực
    """

    if len(student_list) == 0:
        print("Danh sách học viên hiện đang trống.")
        return

    for student in student_list:

        average = (
            student["math_score"] +
            student["english_score"]
        ) / 2

        rank = get_rank(average)

        print(
            f"Mã: {student['student_id']} | "
            f"Tên: {student['name']} | "
            f"ĐTB: {average:.2f} | "
            f"Xếp loại: {rank}"
        )


# =========================
# CHƯƠNG TRÌNH CHÍNH
# =========================

while True:

    display_menu()

    choice = input("Chọn chức năng: ").strip()

    match choice:

        case "1":
            display_students(students)

        case "2":
            add_student(students)

        case "3":
            update_score(students)

        case "4":
            evaluate_students(students)

        case "5":
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")