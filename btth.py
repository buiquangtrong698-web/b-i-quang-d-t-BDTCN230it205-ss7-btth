raw_input = "   nGuyen vaN aN  ;  2004   "

while True :
    choice = int(input("""
    ===== HỆ THỐNG XỬ LÝ THÀNH VIÊN =====
    1. Hiển thị chuỗi dữ liệu gốc
    2. Chuẩn hóa Họ tên và tính Tuổi
    3. Tạo Mã ID và Email tự động
    4. Thoát chương trình
    =====================================
    Nhập lựa chọn của bạn (1-4):
"""))
    match choice:
        case 1:
            print(f"chuỗi dữ liệu gốc : {raw_input}")
        case 2:
            name = raw_input.strip().split(";")[0].title()
            print(f"họ và tên : {name}")
            
            age = 2026 - int(raw_input.strip().split(";")[1])
            print(f"tuổi hiện tại : {age}")
        case 3:
            name = raw_input.strip().split(";")[0].title()
            print(f"họ và tên : {name}")

            id = name.split()[-1].upper() + raw_input.strip().split(";")[-1][-2:]
            print(f"mã ID : {id}")

            email = name.split()[0][0].lower() + name.split()[1][0].lower() + name.split()[-1].lower()+ "@company.com"
            print(f"email : {email}")
        case 4 :
            print("chào tạm biệt")
            break
