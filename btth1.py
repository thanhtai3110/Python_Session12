# 1. Phân tích và thiết kế giải pháp
# 1.1 Input / Output
# Dữ liệu đầu vào

# Giỏ hàng (list chứa các dictionary):

# cart_items = [
#     {
#         "id": "P001",
#         "name": "Dien thoai iPhone 15",
#         "number": 1,
#         "price": 25000000
#     },
#     {
#         "id": "P002",
#         "name": "Op lung Silicon",
#         "number": 2,
#         "price": 150000
#     }
# ]
# Dữ liệu người dùng nhập
# Chức năng	Dữ liệu nhập	Kiểu dữ liệu
# Thêm sản phẩm	id, name, number, price	str, str, int, int
# Cập nhật số lượng	id, number mới	str, int
# Xóa sản phẩm	id	str
# Menu	lựa chọn 1-5	str
# Dữ liệu đầu ra
# Danh sách sản phẩm trong giỏ hàng.
# Tổng số lượng sản phẩm.
# Tổng tiền.
# Thông báo thêm, sửa, xóa thành công.
# Thông báo lỗi khi dữ liệu không hợp lệ.
# 1.2 Đề xuất giải pháp
# Chức năng 1: Xem giỏ hàng

# Duyệt toàn bộ danh sách:

# for item in cart_items:

# Tính:

# tong_so_luong += item["number"]

# tong_tien += item["number"] * item["price"]

# In ra dạng bảng.

# Chức năng 2: Thêm sản phẩm

# Tìm sản phẩm theo mã:

# for item in cart_items:

# Nếu tồn tại:

# item["number"] += so_luong

# Nếu chưa tồn tại:

# cart_items.append(...)
# Chức năng 3: Cập nhật số lượng

# Tìm theo mã sản phẩm.

# Nếu tìm thấy:

# item["number"] = so_luong_moi
# Chức năng 4: Xóa sản phẩm

# Tìm theo mã.

# Nếu tồn tại:

# cart_items.remove(item)
# Validation
# Kiểm tra số lượng

# Không được nhỏ hơn hoặc bằng 0:

# if so_luong <= 0:
# Kiểm tra đơn giá

# Không được âm:

# if don_gia < 0:
# Kiểm tra menu
# if choice not in ["1","2","3","4","5"]:
# 1.3 Thuật toán (Pseudocode)
# Khởi tạo cart_items

# Lặp vô hạn:

#     Hiển thị menu

#     Nhập lựa chọn

#     Nếu không nằm trong 1-5:
#         Báo lỗi

#     Nếu chọn 1:
#         Hiển thị giỏ hàng
#         Tính tổng số lượng
#         Tính tổng tiền

#     Nếu chọn 2:
#         Nhập mã, tên, số lượng, đơn giá

#         Nếu số lượng <= 0 hoặc đơn giá < 0:
#             Báo lỗi

#         Tìm sản phẩm theo mã

#         Nếu tìm thấy:
#             Cộng dồn số lượng

#         Ngược lại:
#             Thêm sản phẩm mới

#     Nếu chọn 3:
#         Nhập mã
#         Nhập số lượng mới

#         Nếu số lượng <= 0:
#             Báo lỗi

#         Tìm mã sản phẩm

#         Nếu tồn tại:
#             Cập nhật số lượng

#         Ngược lại:
#             Báo mã không tồn tại

#     Nếu chọn 4:
#         Nhập mã sản phẩm

#         Tìm mã sản phẩm

#         Nếu tồn tại:
#             Xóa sản phẩm

#         Ngược lại:
#             Báo mã không tồn tại

#     Nếu chọn 5:
#         Kết thúc chương trình
# 2. Source Code Python Hoàn Chỉnh
cart_items = [
    {
        "id": "P001",
        "name": "Dien thoai iPhone 15",
        "number": 1,
        "price": 25000000
    },
    {
        "id": "P002",
        "name": "Op lung Silicon",
        "number": 2,
        "price": 150000
    }
]

while True:
    print("\n===== SHOPEE CART MANAGEMENT =====")
    print("1. Xem chi tiết giỏ hàng và Tổng tiền")
    print("2. Thêm sản phẩm mới hoặc Tăng số lượng")
    print("3. Cập nhật số lượng sản phẩm")
    print("4. Xóa sản phẩm khỏi giỏ hàng")
    print("5. Thoát")
    print("==================================")

    choice = input("Nhập lựa chọn: ").strip()
    match choice:

        # Chức năng 1
        case "1":
            if not cart_items:
                print("Giỏ hàng đang trống!")
                continue

            tong_so_luong = 0
            tong_tien = 0

            print("\n{:<10} {:<25} {:<10} {:<15}".format(
                "Mã SP", "Tên sản phẩm", "SL", "Đơn giá"
            ))
            print("-" * 65)

            for item in cart_items:
                print("{:<10} {:<25} {:<10} {:<15,}".format(
                    item["id"],
                    item["name"],
                    item["number"],
                    item["price"]
                ))

                tong_so_luong += item["number"]
                tong_tien += item["number"] * item["price"]

            print("-" * 65)
            print(f"Tổng số lượng: {tong_so_luong}")
            print(f"Tổng tiền: {tong_tien:,} VNĐ")

        # Chức năng 2
        case "2":
            ma_sp = input("Nhập mã sản phẩm: ").strip()
            ten_sp = input("Nhập tên sản phẩm: ").strip()

            try:
                so_luong = int(input("Nhập số lượng: "))
                don_gia = int(input("Nhập đơn giá: "))
            except ValueError:
                print("Số lượng và đơn giá phải là số!")
                continue

            if so_luong <= 0:
                print("Số lượng phải lớn hơn 0!")
                continue

            if don_gia < 0:
                print("Đơn giá không được âm!")
                continue

            found = False

            for item in cart_items:
                if item["id"] == ma_sp:
                    item["number"] += so_luong
                    found = True
                    print("Đã cộng dồn số lượng sản phẩm.")
                    break

            if not found:
                cart_items.append({
                    "id": ma_sp,
                    "name": ten_sp,
                    "number": so_luong,
                    "price": don_gia
                })
                print("Thêm sản phẩm thành công.")

        # Chức năng 3
        case "3":
            ma_sp = input("Nhập mã sản phẩm cần cập nhật: ").strip()

            try:
                so_luong_moi = int(input("Nhập số lượng mới: "))
            except ValueError:
                print("Số lượng phải là số!")
                continue

            if so_luong_moi <= 0:
                print("Số lượng phải lớn hơn 0!")
                continue

            found = False

            for item in cart_items:
                if item["id"] == ma_sp:
                    item["number"] = so_luong_moi
                    found = True
                    print("Cập nhật số lượng thành công.")
                    break

            if not found:
                print("Mã sản phẩm không tồn tại trong giỏ hàng.")

        # Chức năng 4
        case "4":
            ma_sp = input("Nhập mã sản phẩm cần xóa: ").strip()

            found = False

            for item in cart_items:
                if item["id"] == ma_sp:
                    cart_items.remove(item)
                    found = True
                    print("Xóa sản phẩm thành công.")
                    break

            if not found:
                print("Mã sản phẩm không tồn tại trong giỏ hàng.")

        # Chức năng 5
        case "5":
            print("Thoát chương trình...")
            break
        case _:
            print("Lựa chọn không hợp lệ")