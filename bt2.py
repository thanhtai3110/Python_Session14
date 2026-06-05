# (1) Phân tích lỗi
# Câu 1: total_points là biến Global hay Local?
# total_points = 100

# Đây là biến toàn cục (Global Variable) vì nó được khai báo bên ngoài mọi hàm.

# Biến này có thể được truy cập từ bất kỳ đâu trong chương trình.

# Câu 2: Giải thích lỗi UnboundLocalError

# Code gây lỗi:

# def add_reward_points(points_earned):
#     total_points = total_points + points_earned

# Khi Python thấy phép gán:

# total_points = ...

# nó hiểu rằng:

# "À, total_points trong hàm này là một biến cục bộ (local variable)."

# Do đó Python coi hàm tương đương:

# def add_reward_points(points_earned):
#     # total_points là biến local
#     total_points = total_points + points_earned

# Nhưng trước khi gán giá trị cho biến local total_points, chương trình lại cố đọc giá trị của nó:

# total_points + points_earned

# Lúc này biến local chưa tồn tại nên Python báo lỗi:

# UnboundLocalError:
# local variable 'total_points' referenced before assignment

# Nói đơn giản:

# Python thấy có phép gán ⇒ coi là biến local.
# Biến local chưa có giá trị.
# Lại đem đi cộng.
# Chương trình sập.

# Máy tính đôi khi rất giống một nhân viên mới: thấy tên giống nhau nhưng không tự suy luận đó là cùng một người.

# Câu 3: Nếu chỉ đọc (print) thì có lỗi không?

# Không lỗi.

# Ví dụ:

# total_points = 100

# def show_points():
#     print(total_points)

# show_points()

# Kết quả:

# 100

# Vì:

# Chỉ đọc giá trị.
# Không có phép gán.
# Python sẽ tìm biến ở phạm vi bên ngoài (global scope).
# Câu 4: Cách sửa 1 - Dùng từ khóa gì?

# Dùng từ khóa:

# global

# Ví dụ:

# def add_reward_points(points_earned):
#     global total_points
#     total_points = total_points + points_earned

# Từ khóa này nói với Python:

# "Đừng tạo biến local mới. Hãy dùng biến global ở bên ngoài."

# Câu 5: Cách sửa 2 (Ưu tiên)

# Một hàm tốt nên:

# Nhận dữ liệu đầu vào qua tham số.
# Xử lý.
# Trả kết quả bằng:
# return

# Ví dụ:

# def add_reward_points(current_points, points_earned):
#     return current_points + points_earned

# Ưu điểm:

# Không phụ thuộc biến global.
# Dễ kiểm tra.
# Dễ tái sử dụng.
# Ít lỗi ngầm hơn.
# (2) Source Code Đúng Chuẩn (Cách 2)
def add_reward_points(current_points, points_earned):
    return current_points + points_earned

total_points = 100

total_points = add_reward_points(total_points, 50)

print("Đã cộng thêm 50 điểm.")
print("Tổng điểm hiện tại của khách hàng:", total_points)
# Kết quả
# Đã cộng thêm 50 điểm.
# Tổng điểm hiện tại của khách hàng: 150

# Nếu muốn đúng 1 dòng duy nhất theo yêu cầu:

def add_reward_points(current_points, points_earned):
    return current_points + points_earned

total_points = 100
total_points = add_reward_points(total_points, 50)

print("Đã cộng thêm 50 điểm. Tổng điểm hiện tại của khách hàng:", total_points)