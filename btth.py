raw_input = " nGuyen vaN aN ; 2004 "

while True:
    print("\n===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa Họ tên và tính Tuổi")
    print("3. Tạo Mã ID và Email tự động")
    print("4. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn (1-4): ")

    if choice == "1":
        print("\nChuỗi dữ liệu gốc hiện tại:")
        print(raw_input)

    elif choice == "2":
        data = raw_input.split(";")

        full_name = data[0].strip().title()
        birth_year = int(data[1].strip())

        age = 2026 - birth_year

        print("\n[KẾT QUẢ CHUẨN HÓA DỮ LIỆU]:")
        print(f"- Họ và tên: {full_name}")
        print(f"- Tuổi hiện tại: {age} tuổi")

    elif choice == "3":
        data = raw_input.split(";")

        full_name = data[0].strip().title()
        birth_year = data[1].strip()

        name_parts = full_name.split()

        first_name = name_parts[-1]
        middle_name = "".join(name_parts[:-1]).lower()

        email = middle_name + first_name.lower() + "@company.com"

        member_id = first_name.upper() + birth_year[-2:]

        print("\n========== THẺ THÀNH VIÊN MỚI ==========")
        print(f"Họ và tên : {full_name}")
        print(f"Mã ID     : {member_id}")
        print(f"Email     : {email}")

    elif choice == "4":
        print("\nCảm ơn bạn đã sử dụng chương trình!")
        break

    else:
        print("\nLựa chọn không hợp lệ, vui lòng nhập lại!")