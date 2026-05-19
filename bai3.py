# luồng logic:
#        + Đầu vào: là tên bệnh nhân + với tuổi của bệnh nhân
#        + Đầu ra: là thông báo của người bệnh nhân đó
#    TRƯỚC KHI KIỂM TRA:
#        + ta sẽ test xem tên bệnh nhân có hợp lệ 
#        + và check xem tuổi có hợp lệ hay không ?
    
#    Kiểm tra tuổi bệnh nhân đó xét xem có phải cần vào trong bảng
#    xếp hạng hay không ?

#   NẾU TUỔI DƯỚI 6 HOẶC TUỔI TỪ 80 TRỞ NÊN THÌ SẼ ƯU TIÊN
#    CÒN NGƯỢC LẠI SẼ ĐƯỢC KHÁM THƯỜNG



# code
patient_name = input("Nhập họ và tên bệnh nhân: ")
patient_age = int(input("Nhập tuổi bệnh nhân: "))
if patient_name == "" or patient_name == " " or patient_age < 0 or patient_age > 150:
    print("LỖI: Tên không hợp lệ hoặc Tuổi nằm ngoài phạm vi con người (0-150)!")
else:
    if patient_age < 6:
        result = "ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi."
    elif patient_age >= 80:
        result = "ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa."
    else:
        result = "KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh."
    print("=====PHIẾU KHÁM BỆNH ĐIỆN TỬ=====")
    print("Họ và tên:", patient_name)
    print("Tuổi:", patient_age)
    print("Kết quả phân luồng:", result)