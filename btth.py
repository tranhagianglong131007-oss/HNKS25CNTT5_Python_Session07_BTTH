raw_input = " nGuyen vaN aN  ;  2004  "


while True :
    choice = int(input(""" 
    ===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====
    1. Hiển thị chuỗi dữ liệu gốc
    2. Chuẩn hóa Họ tên và tính Tuổi
    3. Tạo Mã ID và Email tự động
    4. Thoát chương trình
    =====================================
    Nhập lựa chọn của bạn (1-4): """))
    match choice :
        case 1 :
            print("Chuỗi dữ liệu gốc hiện tại :")
            print(raw_input)
        case 2 :
            name_user = raw_input.strip().split(";")[0].strip().title()
            age = 2026 - int(raw_input.strip().split(";")[1].strip())
            print(f"Họ và tên : {name_user}")
            print(f"Tuổi : {age}")
        case 3:

            name_user = raw_input.strip().split(";")[0].strip().title()
            birth_year = raw_input.strip().split(";")[1].strip()

            # Tách họ tên
            name_parts = name_user.split()
            first_name = name_parts[0]
            middle_name = name_parts[1]
            last_name = name_parts[2]

            # Tạo email
            email = (first_name[0] + middle_name[0] + last_name).lower() + "@company.com"

            # Tạo mã ID
            member_id = last_name.upper() + birth_year[-2:]


            print(f"Họ tên : {name_user}")
            print(f"Email  : {email}")
            print(f"Mã ID  : {member_id}")

        case 4 :

            print("Tạm biệt!")
            break