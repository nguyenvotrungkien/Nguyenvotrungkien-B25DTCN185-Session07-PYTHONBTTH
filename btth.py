raw_input = "   nGuyen vaN aN  ;  2004   "
while True:
    print("hệ thống xử lý thành viên ")
    print("1 hiển thị chuỗi dữ liệu gốc")
    print("2 chuẩn hóa họ tên và tính tuổi")
    print("3 tạo mã id và email tự động")
    print("4 thoát chương trình")
    menu_choice = input("nhập lựa chọn của bạn (1-4): ")
    if menu_choice == "1":
        print(f"chuỗi dữ liệu gốc: {raw_input}")
    elif menu_choice == "2":
        data_parts = raw_input.split(";")
        full_name = data_parts[0].strip()
        birth_year = data_parts[1].strip()
        normalized_name = full_name.title()
        age = 2026 - int(birth_year)
        print("thông tin thành viên")
        print(f"họ tên: {normalized_name}")
        print(f"năm sinh: {birth_year}")
        print(f"tuổi: {age}")
    elif menu_choice == "3":
        data_parts = raw_input.split(";")
        full_name = data_parts[0].strip()
        birth_year = data_parts[1].strip()
        normalized_name = full_name.title()
        name_parts = normalized_name.split()
        last_name = name_parts[0]
        first_name = name_parts[-1]
        middle_name = name_parts[1]
        email = (last_name[0] + middle_name[0] + first_name).lower() + "@company.com"
        member_id = (first_name.upper() + birth_year[-2:])
        print("      thẻ thành viên")
        print(f"họ tên : {normalized_name}")
        print(f"mã id  : {member_id}")
        print(f"email  : {email}")
    elif menu_choice == "4":
        print("tạm biệt người dùng")
        break
    else:
        print("lựa chọn không hợp lệ vui lòng nhập lại")