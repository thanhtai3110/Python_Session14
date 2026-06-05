grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
]


def display_menu():
    """
    Hiển thị menu
    """
    print("\n=== HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===")
    print("1. Xem bảng điểm học sinh")
    print("2. Thêm hồ sơ học sinh mới")
    print("3. Cập nhật điểm số")
    print("4. Xóa hồ sơ học sinh")
    print("5. Thoát chương trình")
    print("================================")


def find_student(book, student_id):
    """
    Tìm học sinh theo ID
    """
    for student in book:
        if student["id"] == student_id:
            return student

    return None


def display_grades(book):
    """
    Hiển thị bảng điểm
    """

    if len(book) == 0:
        print("Danh sách học sinh đang trống!")
        return

    print("\n--- BẢNG ĐIỂM HỌC SINH ---")
    print(
        f"{'Mã SV':<8}"
        f"| {'Tên Học Sinh':<20}"
        f"| {'Điểm Toán':<10}"
        f"| {'Điểm Anh':<10}"
        f"| {'ĐTB':<10}"
    )

    print("-" * 70)

    for student in book:

        math_score = student["info"][0]
        english_score = student["info"][1]

        average = (math_score + english_score) / 2

        print(
            f"{student['id']:<8}"
            f"| {student['name']:<20}"
            f"| {math_score:<10}"
            f"| {english_score:<10}"
            f"| {average:.2f}"
        )

    print("-" * 70)


def add_student(book):
    """
    Thêm học sinh mới
    """

    while True:

        student_id = input(
            "Nhập mã học sinh mới: "
        ).strip().upper()

        if find_student(book, student_id):
            print(
                f"Lỗi: Mã học sinh "
                f"{student_id} đã tồn tại! "
                f"Vui lòng nhập mã khác."
            )
        else:
            break

    student_name = input(
        "Nhập tên học sinh: "
    ).strip().title()

    math_score = float(
        input("Nhập điểm Toán: ")
    )

    english_score = float(
        input("Nhập điểm Anh: ")
    )

    score_info = (
        math_score,
        english_score
    )

    new_student = {
        "id": student_id,
        "name": student_name,
        "info": score_info
    }

    book.append(new_student)

    print(
        f"Thành công: Đã thêm học sinh "
        f"{student_id} vào hệ thống!"
    )


def update_scores(book):
    """
    Cập nhật điểm học sinh
    """

    student_id = input(
        "Nhập mã học sinh cần cập nhật: "
    ).strip().upper()

    student = find_student(
        book,
        student_id
    )

    if student is None:
        print(
            f"Lỗi: Không tìm thấy học sinh "
            f"{student_id}!"
        )
        return

    math_score = float(
        input("Nhập điểm Toán mới: ")
    )

    english_score = float(
        input("Nhập điểm Anh mới: ")
    )

    # Tạo tuple mới và ghi đè
    student["info"] = (
        math_score,
        english_score
    )

    print(
        f"Thành công: Đã cập nhật điểm "
        f"cho học sinh {student_id}!"
    )


def delete_student(book):
    """
    Xóa học sinh
    """

    student_id = input(
        "Nhập mã học sinh cần xóa: "
    ).strip().upper()

    student = find_student(
        book,
        student_id
    )

    if student is None:
        print(
            f"Lỗi: Không tìm thấy học sinh "
            f"{student_id}!"
        )
        return

    book.remove(student)

    print(
        f"Thành công: Đã xóa hồ sơ học sinh "
        f"{student_id} khỏi hệ thống!"
    )


def main():

    while True:

        display_menu()

        choice = input(
            "Chọn chức năng (1-5): "
        ).strip()

        match choice:

            case "1":
                display_grades(
                    grade_book
                )

            case "2":
                add_student(
                    grade_book
                )

            case "3":
                update_scores(
                    grade_book
                )

            case "4":
                delete_student(
                    grade_book
                )

            case "5":
                print(
                    "Cảm ơn bạn đã sử dụng hệ thống. Hẹn gặp lại!"
                )
                break

            case _:
                print(
                    "Lựa chọn không hợp lệ!"
                )


main()