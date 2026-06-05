# (1) Phân tích lỗi
# Câu 1: Tham số nào nhận giá trị nào?

# Hàm được định nghĩa:

# def calculate_final_price(price, discount, shipping_fee):

# Thứ tự tham số là:

# price
# discount
# shipping_fee

# Nhưng khi gọi:

# calculate_final_price(100000, 15000, 0.1)

# thì Python gán như sau:

# price = 100000
# discount = 15000
# shipping_fee = 0.1

# => Giá trị 15000 đang được gán cho discount.

# => Giá trị 0.1 đang được gán cho shipping_fee.

# Câu 2: Vì sao kết quả thành số âm?

# Công thức trong hàm:

# total = price - (price * discount) + shipping_fee

# Thay giá trị thực tế đã bị gán sai:

# total = 100000 - (100000 * 15000) + 0.1

# Tính toán:

# 100000 * 15000 = 1,500,000,000

# Nên:

# total = 100000 - 1,500,000,000 + 0.1
#       = -1,499,900,000 + 0.1
#       = -1499899999.9

# Do 15000 bị hiểu là tỷ lệ giảm giá thay vì phí ship nên phép nhân:

# price * discount

# trở thành:

# 100000 * 15000

# làm số tiền bị trừ cực lớn và cho ra kết quả âm.

# Câu 3: Vì sao dòng này gây lỗi?
# final_payment = order_total + 5000

# Lỗi:

# TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'

# xuất hiện vì:

# order_total = None

# Python không thể cộng:

# None + 5000
# Câu 4: Biến order_total đang mang giá trị gì?

# order_total nhận giá trị:

# None

# Vì hàm:

# def calculate_final_price(...):
#     ...
#     print(...)

# không có lệnh:

# return

# Trong Python, nếu một hàm không trả về gì thì mặc định:

# return None
# Câu 5: Khác nhau giữa print() và return
# print()	return
# Chỉ hiển thị dữ liệu ra màn hình	Trả kết quả về nơi gọi hàm
# Không lưu được kết quả để tính tiếp	Có thể lưu vào biến và tiếp tục xử lý
# Dùng để quan sát dữ liệu	Dùng để tạo giá trị đầu ra của hàm

# Ví dụ:

# def test():
#     print(100)

# x = test()
# print(x)

# Kết quả:

# 100
# None
# def test():
#     return 100

# x = test()
# print(x)

# Kết quả:

# 100
# Câu 6: Cần sửa hàm như thế nào?

# Thay:

# print("Đã tính xong tổng tiền:", total)

# bằng:

# return total

# để hàm trả kết quả về cho biến:

# order_total

# Ngoài ra cần truyền đúng thứ tự tham số:

# calculate_final_price(100000, 0.1, 15000)
# (2) Source code đúng chuẩn
def calculate_final_price(price, discount, shipping_fee):
    total = price - (price * discount) + shipping_fee
    return total

order_total = calculate_final_price(100000, 0.1, 15000)

final_payment = order_total + 5000

print("Khách hàng cần thanh toán:", final_payment)
