# 1. Phân tích và thiết kế giải pháp
# 1.1. Phân tích Input / Output
# Dữ liệu lưu trữ
# saving_accounts = [
#     {
#         "account_id": "STK001",
#         "customer_name": "Nguyễn Văn An",
#         "balance": 50000000,
#         "term_months": 6,
#         "interest_rate": 6.5,
#         "status": "active"
#     }
# ]

# Mỗi sổ tiết kiệm là một dictionary.

# Danh sách sổ tiết kiệm là một list.

# Input
# Chức năng	Dữ liệu nhập	Kiểu dữ liệu
# Mở sổ	account_id, customer_name, balance, term_months, interest_rate	str, str, int, int, float
# Cập nhật	account_id và thông tin mới	str, str, int, int, float
# Tất toán	account_id	str
# Tính lãi	account_id	str
# Rút trước hạn	account_id, số tháng thực gửi	str, int
# Menu	lựa chọn 1-7	str
# Output
# Danh sách sổ tiết kiệm.
# Thông báo thêm, sửa, tất toán thành công.
# Tiền lãi dự kiến.
# Tổng tiền nhận được.
# Thông báo lỗi khi dữ liệu không hợp lệ.
# 1.2. Đề xuất giải pháp
# Chức năng 1: Xem danh sách

# Duyệt danh sách:

# for account in saving_accounts:

# In toàn bộ thông tin.

# Nếu danh sách rỗng:

# if not saving_accounts:
# Chức năng 2: Mở sổ mới

# Chuẩn hóa mã:

# account_id = input(...).strip().upper()

# Kiểm tra:

# Không trùng mã
# Tên không rỗng
# Số tiền > 0
# Kỳ hạn > 0
# Lãi suất > 0

# Thêm mới:

# saving_accounts.append({...})
# Chức năng 3: Cập nhật

# Tìm theo mã:

# for account in saving_accounts:

# Kiểm tra:

# account["status"] == "active"

# Sau đó cập nhật dữ liệu mới.

# Chức năng 4: Tất toán

# Không xóa khỏi danh sách.

# Chỉ đổi:

# account["status"] = "closed"

# Ngân hàng cần lịch sử giao dịch. Xóa dữ liệu là cách nhanh nhất để phòng kiểm toán ghé thăm và khiến cả phòng IT mất ngủ.

# Chức năng 5: Tính lãi dự kiến

# Công thức:

# L=P×
# 100
# r
# 	​

# ×
# 12
# t
# 	​


# Trong đó:

# L = tiền lãi
# P = số tiền gửi
# r = lãi suất năm
# t = kỳ hạn tháng

# Tổng tiền:

# tong_tien = balance + lai
# Chức năng 6: Kiểm tra rút trước hạn

# Nếu:

# so_thang_gui < term_months

# => áp dụng lãi suất 0.5%

# Ngược lại:

# interest_rate

# Tiền lãi:

# L=P×
# 100
# r
# 	​

# ×
# 12
# m
# 	​


# 1.3. Pseudocode
# Khởi tạo saving_accounts

# Lặp vô hạn

#     Hiển thị menu

#     Nhập lựa chọn

#     Nếu không thuộc 1-7
#         Báo lỗi

#     Nếu chọn 1
#         Hiển thị danh sách

#     Nếu chọn 2
#         Nhập thông tin
#         Kiểm tra dữ liệu
#         Kiểm tra trùng mã
#         Thêm mới

#     Nếu chọn 3
#         Nhập mã
#         Tìm kiếm

#         Nếu không tồn tại
#             Báo lỗi

#         Nếu closed
#             Báo lỗi

#         Cập nhật dữ liệu

#     Nếu chọn 4
#         Nhập mã

#         Nếu tồn tại
#             status = closed

#     Nếu chọn 5
#         Nhập mã

#         Nếu active
#             Tính lãi dự kiến

#     Nếu chọn 6
#         Nhập mã
#         Nhập số tháng thực gửi

#         Nếu nhỏ hơn kỳ hạn
#             dùng lãi suất 0.5%

#         Ngược lại
#             dùng lãi suất ban đầu

#         Tính tiền lãi

#     Nếu chọn 7
#         Kết thúc
# 2. Code Python hoàn chỉnh
saving_accounts = [
    {
        "account_id": "STK001",
        "customer_name": "Nguyễn Văn An",
        "balance": 50000000,
        "term_months": 6,
        "interest_rate": 6.5,
        "status": "active"
    },
    {
        "account_id": "STK002",
        "customer_name": "Trần Thị Bình",
        "balance": 120000000,
        "term_months": 12,
        "interest_rate": 7.2,
        "status": "active"
    }
]

while True:

    print("\n===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====")
    print("1. Xem danh sách sổ tiết kiệm")
    print("2. Mở sổ tiết kiệm mới")
    print("3. Cập nhật thông tin sổ tiết kiệm")
    print("4. Tất toán sổ tiết kiệm")
    print("5. Tính lãi dự kiến khi đến hạn")
    print("6. Kiểm tra điều kiện rút trước hạn")
    print("7. Thoát chương trình")

    choice = input("Nhập lựa chọn: ").strip()

    if choice not in ["1", "2", "3", "4", "5", "6", "7"]:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại")
        continue

    match choice:

        case "1":
            if not saving_accounts:
                print("Danh sách sổ tiết kiệm hiện đang trống")
            else:
                print("\nDanh sách sổ tiết kiệm:")
                for index, account in enumerate(saving_accounts, start=1):
                    print(
                        f"{index}. Mã sổ: {account['account_id']} | "
                        f"Khách hàng: {account['customer_name']} | "
                        f"Số tiền gửi: {account['balance']:,} | "
                        f"Kỳ hạn: {account['term_months']} tháng | "
                        f"Lãi suất: {account['interest_rate']}%/năm | "
                        f"Trạng thái: {account['status']}"
                    )

        case "2":
            account_id = input("Nhập mã sổ tiết kiệm: ").strip().upper()
            customer_name = input("Nhập tên khách hàng: ").strip()

            if customer_name == "":
                print("Tên khách hàng không được để trống")
                continue

            duplicate = False

            for account in saving_accounts:
                if account["account_id"] == account_id:
                    duplicate = True
                    break

            if duplicate:
                print("Mã sổ tiết kiệm đã tồn tại!")
                continue

            try:
                balance = int(input("Nhập số tiền gửi: "))
                term_months = int(input("Nhập kỳ hạn gửi theo tháng: "))
            except ValueError:
                print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
                continue

            if balance <= 0 or term_months <= 0:
                print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
                continue

            try:
                interest_rate = float(input("Nhập lãi suất năm: "))
            except ValueError:
                print("Lãi suất không hợp lệ!")
                continue

            if interest_rate <= 0:
                print("Lãi suất không hợp lệ!")
                continue

            saving_accounts.append({
                "account_id": account_id,
                "customer_name": customer_name,
                "balance": balance,
                "term_months": term_months,
                "interest_rate": interest_rate,
                "status": "active"
            })

            print("Mở sổ tiết kiệm thành công!")

        case "3":
            account_id = input(
                "Nhập mã sổ tiết kiệm cần cập nhật: "
            ).strip().upper()

            found = None

            for account in saving_accounts:
                if account["account_id"] == account_id:
                    found = account
                    break

            if found is None:
                print("Không tìm thấy mã sổ tiết kiệm!")
                continue

            if found["status"] == "closed":
                print("Không thể cập nhật sổ tiết kiệm đã tất toán!")
                continue

            customer_name = input(
                "Nhập tên khách hàng mới: "
            ).strip()

            if customer_name == "":
                print("Tên khách hàng không được để trống")
                continue

            try:
                balance = int(input("Nhập số tiền gửi mới: "))
                term_months = int(input("Nhập kỳ hạn mới theo tháng: "))
            except ValueError:
                print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
                continue

            if balance <= 0 or term_months <= 0:
                print("Số tiền gửi hoặc kỳ hạn không hợp lệ")
                continue

            try:
                interest_rate = float(
                    input("Nhập lãi suất năm mới: ")
                )
            except ValueError:
                print("Lãi suất không hợp lệ!")
                continue

            if interest_rate <= 0:
                print("Lãi suất không hợp lệ!")
                continue

            found["customer_name"] = customer_name
            found["balance"] = balance
            found["term_months"] = term_months
            found["interest_rate"] = interest_rate

            print("Cập nhật thành công!")

        case "4":
            account_id = input(
                "Nhập mã sổ tiết kiệm cần tất toán/xóa: "
            ).strip().upper()

            found = False

            for account in saving_accounts:
                if account["account_id"] == account_id:
                    account["status"] = "closed"
                    found = True
                    print("Tất toán sổ tiết kiệm thành công!")
                    break

            if not found:
                print("Không tìm thấy mã sổ tiết kiệm")

        case "5":
            account_id = input(
                "Nhập mã sổ tiết kiệm cần tính lãi: "
            ).strip().upper()

            found = None

            for account in saving_accounts:
                if account["account_id"] == account_id:
                    found = account
                    break

            if found is None:
                print("Không tìm thấy mã sổ tiết kiệm")
                continue

            if found["status"] == "closed":
                print("Không thể thao tác với sổ tiết kiệm đã tất toán")
                continue

            interest = (
                found["balance"]
                * found["interest_rate"]
                / 100
                * found["term_months"]
                / 12
            )

            total = found["balance"] + interest

            print(f"Tiền lãi dự kiến: {interest:,.0f} VNĐ")
            print(f"Tổng tiền nhận: {total:,.0f} VNĐ")

        case "6":
            account_id = input(
                "Nhập mã sổ tiết kiệm cần kiểm tra: "
            ).strip().upper()

            found = None

            for account in saving_accounts:
                if account["account_id"] == account_id:
                    found = account
                    break

            if found is None:
                print("Không tìm thấy mã sổ tiết kiệm")
                continue

            if found["status"] == "closed":
                print("Không thể thao tác với sổ tiết kiệm đã tất toán")
                continue

            try:
                actual_months = int(
                    input("Nhập số tháng thực gửi: ")
                )
            except ValueError:
                print("Số tháng thực gửi không hợp lệ!")
                continue

            if actual_months <= 0:
                print("Số tháng thực gửi không hợp lệ!")
                continue

            if actual_months < found["term_months"]:
                applied_rate = 0.5
                print("Khách hàng rút trước hạn.")
            else:
                applied_rate = found["interest_rate"]
                print("Khách hàng đủ điều kiện hưởng lãi đúng hạn.")

            interest = (
                found["balance"]
                * applied_rate
                / 100
                * actual_months
                / 12
            )

            total = found["balance"] + interest

            print(f"Lãi suất áp dụng: {applied_rate}%")
            print(f"Tiền lãi thực nhận: {interest:,.0f} VNĐ")
            print(f"Tổng tiền thực nhận: {total:,.0f} VNĐ")

        case "7":
            print("Thoát chương trình...")
            break