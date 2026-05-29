# ==========================================
# HỆ THỐNG QUẢN LÝ NHÂN SỰ
# ==========================================

raw_data = (
    " eMP-001; nguyen van a ;0987654321;sale | "
    "Emp-002; Tran Thi B; 0912-345-678 ; mkt | "
    "EMP-003 ; le van C ; 0988abc123 ; IT "
)

# ==========================================
# Hàm chuẩn hóa số điện thoại
# ==========================================
def normalize_phone(phone):
    # Xóa khoảng trắng và dấu -
    phone = phone.strip().replace("-", "")

    # Kiểm tra hợp lệ
    if phone.isdigit():
        return "******" + phone[-4:]
    else:
        return "Invalid Format"


# ==========================================
# Hàm lấy danh sách nhân viên đã chuẩn hóa
# ==========================================
def get_employee_list():
    employees = []

    # Tách từng nhân viên
    employee_data = raw_data.split("|")

    for emp in employee_data:

        # Tách từng trường dữ liệu
        parts = emp.split(";")

        emp_id = parts[0].strip().upper()
        full_name = parts[1].strip().title()
        phone = normalize_phone(parts[2])
        department = parts[3].strip().upper()

        employee = {
            "id": emp_id,
            "name": full_name,
            "phone": phone,
            "department": department
        }

        employees.append(employee)

    return employees


# ==========================================
# Chương trình chính
# ==========================================
while True:

    print("\n===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn: ").strip()

    # ======================================
    # CHỨC NĂNG 1
    # ======================================
    if choice == "1":

        print("\n--- DỮ LIỆU GỐC ---")
        print(raw_data)

    # ======================================
    # CHỨC NĂNG 2
    # ======================================
    elif choice == "2":

        employees = get_employee_list()

        print("\n================ BÁO CÁO NHÂN SỰ ================")
        print(f"{'ID':<12}{'HỌ TÊN':<25}{'SỐ ĐIỆN THOẠI':<20}{'PHÒNG BAN':<15}")
        print("-" * 72)

        for emp in employees:
            print(
                f"{emp['id']:<12}"
                f"{emp['name']:<25}"
                f"{emp['phone']:<20}"
                f"{emp['department']:<15}"
            )

    # ======================================
    # CHỨC NĂNG 3
    # ======================================
    elif choice == "3":

        search_id = input("Nhập mã nhân viên cần tìm: ")

        # Chuẩn hóa mã tìm kiếm
        search_id = search_id.strip().upper()

        employees = get_employee_list()

        found = False

        for emp in employees:

            if emp["id"] == search_id:

                print("\n--- THÔNG TIN NHÂN VIÊN ---")
                print(f"ID: {emp['id']}")
                print(f"Họ tên: {emp['name']}")
                print(f"SĐT: {emp['phone']}")
                print(f"Phòng ban: {emp['department']}")

                found = True
                break

        if not found:
            print("Không tìm thấy nhân viên")

    # ======================================
    # CHỨC NĂNG 4
    # ======================================
    elif choice == "4":

        print("Thoát chương trình")
        break

    # ======================================
    # XỬ LÝ LỖI MENU
    # ======================================
    else:

        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")