# (1) Phân tích thiết kế hàm
# Hàm 1: calculate_average(student)
# Input
# student: dict
# Output
# float
# Chức năng

# Tính điểm trung bình của một sinh viên.

# Pseudocode
# Lấy điểm Toán
# Lấy điểm Lý
# Lấy điểm Hóa

# average = (toán + lý + hóa) / 3

# Trả về average
# Hàm 2: get_rank(average)
# Input
# average: float
# Output
# str
# Chức năng

# Xếp loại học lực.

# Pseudocode
# Nếu average >= 8:
#     trả về "Giỏi"

# Nếu average >= 6.5:
#     trả về "Khá"

# Nếu average >= 5:
#     trả về "Trung bình"

# Ngược lại:
#     trả về "Yếu"
# Hàm 3: display_grades(records)
# Input
# records: list
# Output
# None
# Chức năng

# Hiển thị bảng điểm và học lực.

# Pseudocode
# Nếu danh sách rỗng:
#     thông báo chưa có dữ liệu
#     kết thúc

# Duyệt từng sinh viên

# Tính ĐTB bằng calculate_average()

# Xếp loại bằng get_rank()

# In thông tin sinh viên
# Hàm 4: update_student_score(records)
# Input
# records: list
# Output
# None
# Chức năng

# Cập nhật điểm thi.

# Pseudocode
# Nhập mã sinh viên

# Chuẩn hóa mã

# Tìm sinh viên

# Nếu không tìm thấy:
#     báo lỗi

# Nếu tìm thấy:
#     chọn môn học

# Nhập điểm mới

# Kiểm tra điểm hợp lệ

# Cập nhật điểm

# Thông báo thành công
# Hàm 5: generate_report(records)
# Input
# records: list
# Output
# None
# Chức năng

# Thống kê Đỗ/Trượt.

# Pseudocode
# Nếu danh sách rỗng:
#     thông báo chưa có dữ liệu

# Đếm tổng sinh viên

# Duyệt từng sinh viên

# Tính ĐTB

# Nếu ĐTB >= 5:
#     tăng số lượng đỗ

# Ngược lại:
#     tăng số lượng trượt

# Tính %

# In báo cáo
# Hàm 6: find_valedictorian(records)
# Input
# records: list
# Output
# None
# Chức năng

# Tìm thủ khoa.

# Pseudocode
# Nếu danh sách rỗng:
#     thông báo chưa có dữ liệu

# Giả sử sinh viên đầu tiên là thủ khoa

# Duyệt danh sách

# Nếu tìm thấy ĐTB cao hơn:
#     cập nhật thủ khoa

# In thông tin thủ khoa
# Hàm phụ trợ: find_student_by_id(records, student_id)
# Input
# records: list
# student_id: str
# Output
# dict hoặc None
# Chức năng

# Tìm sinh viên theo mã.

# (2) Source Code Hoàn Chỉnh
student_records = [
    {
        "student_id": "SV001",
        "name": "Nguyễn Văn A",
        "math": 8.5,
        "physics": 7.0,
        "chemistry": 9.0
    },
    {
        "student_id": "SV002",
        "name": "Trần Thị B",
        "math": 4.0,
        "physics": 5.5,
        "chemistry": 5.0
    },
    {
        "student_id": "SV003",
        "name": "Lê Văn C",
        "math": 9.5,
        "physics": 9.0,
        "chemistry": 8.5
    }
]


def calculate_average(student):
    """
    Tính điểm trung bình của sinh viên
    """
    return (
        student["math"]
        + student["physics"]
        + student["chemistry"]
    ) / 3


def get_rank(average):
    """
    Xếp loại học lực
    """
    if average >= 8:
        return "Giỏi"
    elif average >= 6.5:
        return "Khá"
    elif average >= 5:
        return "Trung bình"
    else:
        return "Yếu"


def find_student_by_id(records, student_id):
    """
    Tìm sinh viên theo mã
    """
    for student in records:
        if student["student_id"] == student_id:
            return student

    return None


def input_valid_score():
    """
    Nhập điểm hợp lệ từ 0 đến 10
    """
    while True:
        try:
            score = float(input("Nhập điểm mới: "))

            if 0 <= score <= 10:
                return score

            print("Điểm số không hợp lệ. Vui lòng nhập từ 0 đến 10!")

        except ValueError:
            print("Điểm số không hợp lệ. Vui lòng nhập từ 0 đến 10!")


def display_grades(records):
    """
    Hiển thị bảng điểm
    """

    if len(records) == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    print("\n--- BẢNG ĐIỂM SINH VIÊN ---")

    for index, student in enumerate(records, start=1):

        average = calculate_average(student)
        rank = get_rank(average)

        print(
            f"{index}. "
            f"[{student['student_id']}] "
            f"{student['name']} | "
            f"Toán: {student['math']} | "
            f"Lý: {student['physics']} | "
            f"Hóa: {student['chemistry']} | "
            f"ĐTB: {average:.2f} - {rank}"
        )

    print("---------------------------")


def update_student_score(records):
    """
    Cập nhật điểm sinh viên
    """

    student_id = input(
        "Nhập mã sinh viên cần cập nhật: "
    ).strip().upper()

    student = find_student_by_id(records, student_id)

    if student is None:
        print(
            f"Không tìm thấy sinh viên mang mã "
            f"{student_id} trong hệ thống!"
        )
        return

    print("1. Toán")
    print("2. Lý")
    print("3. Hóa")

    subject = input(
        "Chọn môn học (1-Toán, 2-Lý, 3-Hóa): "
    ).strip()

    score = input_valid_score()

    match subject:

        case "1":
            student["math"] = score
            print(
                f">> Đã cập nhật điểm Toán của sinh viên "
                f"'{student['name']}' thành {score}."
            )

        case "2":
            student["physics"] = score
            print(
                f">> Đã cập nhật điểm Lý của sinh viên "
                f"'{student['name']}' thành {score}."
            )

        case "3":
            student["chemistry"] = score
            print(
                f">> Đã cập nhật điểm Hóa của sinh viên "
                f"'{student['name']}' thành {score}."
            )

        case _:
            print("Lựa chọn môn học không hợp lệ!")


def generate_report(records):
    """
    Thống kê đỗ trượt
    """

    if len(records) == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    total = len(records)

    passed = 0
    failed = 0

    for student in records:

        average = calculate_average(student)

        if average >= 5:
            passed += 1
        else:
            failed += 1

    pass_percent = passed / total * 100
    fail_percent = failed / total * 100

    print("\n--- BÁO CÁO HỌC VỤ ---")
    print(f"Tổng số sinh viên: {total}")
    print(
        f"Số lượng qua môn (ĐTB >= 5.0): "
        f"{passed} sinh viên "
        f"(Chiếm {pass_percent:.2f}%)"
    )
    print(
        f"Số lượng trượt (ĐTB < 5.0): "
        f"{failed} sinh viên "
        f"(Chiếm {fail_percent:.2f}%)"
    )
    print("----------------------")


def find_valedictorian(records):
    """
    Tìm thủ khoa
    """

    if len(records) == 0:
        print("Hệ thống chưa có dữ liệu sinh viên.")
        return

    top_student = records[0]
    highest_average = calculate_average(top_student)

    for student in records[1:]:

        average = calculate_average(student)

        if average > highest_average:
            highest_average = average
            top_student = student

    print("\n--- VINH DANH THỦ KHOA ---")
    print(
        f" Sinh viên: {top_student['name']} "
        f"(Mã: {top_student['student_id']})"
    )
    print(
        f" Điểm Trung Bình: "
        f"{highest_average:.2f}"
    )
    print(
        "Chúc mừng sinh viên đã đạt "
        "thành tích xuất sắc nhất khóa!"
    )
    print("--------------------------")


def display_menu():
    """
    Hiển thị menu
    """
    print("\n===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI UNIVERSITY =====")
    print("1. Xem bảng điểm và học lực")
    print("2. Cập nhật điểm thi sinh viên")
    print("3. Báo cáo thống kê (Đỗ/Trượt)")
    print("4. Tìm sinh viên Thủ khoa")
    print("5. Thoát chương trình")
    print("======================================================")


def main():

    while True:

        display_menu()

        choice = input(
            "Chọn chức năng (1-5): "
        ).strip()

        match choice:

            case "1":
                display_grades(student_records)

            case "2":
                update_student_score(student_records)

            case "3":
                generate_report(student_records)

            case "4":
                find_valedictorian(student_records)

            case "5":
                print(
                    "Cảm ơn bạn đã sử dụng hệ thống!"
                )
                break

            case _:
                print(
                    "Lựa chọn không hợp lệ!"
                )


main()