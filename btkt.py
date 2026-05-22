don_gia = float(input("Nhập đơn giá sản phẩm: "))
so_luong = int(input("Nhập số lượng mua: "))

tong_tien = don_gia * so_luong

if tong_tien >= 1000000:
    tong_tien = tong_tien * 0.9  # giảm 10%

print("Số tiền khách phải thanh toán là:", tong_tien)

# b2
mat_khau_dung = "123456"

so_lan_sai = 0

while so_lan_sai < 3:
    mat_khau = input("Nhập mật khẩu: ")

    if mat_khau == mat_khau_dung:
        print("Đăng nhập thành công!")
        break
    else:
        so_lan_sai += 1
        print("Mật khẩu sai, vui lòng nhập lại!")

if so_lan_sai == 3:
    print("Tài khoản đã bị khóa!")