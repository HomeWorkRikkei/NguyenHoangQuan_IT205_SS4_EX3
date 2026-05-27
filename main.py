so_luong_hoa_don = int(input("Nhập số lượng hóa đơn trong ca: "))

if so_luong_hoa_don > 0:
    hoa_don_dau_tien = float(input("Nhập giá trị hóa đơn thứ 1: "))
    hoa_don_lon_nhat = hoa_don_nho_nhat = hoa_don_dau_tien

    for i in range(2, so_luong_hoa_don + 1):
        hoa_don = float(input(f"Nhập giá trị hóa đơn thứ {i}: "))
        if hoa_don > hoa_don_lon_nhat:
            hoa_don_lon_nhat = hoa_don
        if hoa_don < hoa_don_nho_nhat:
            hoa_don_nho_nhat = hoa_don

    print("\n------- KẾT QUẢ KIỂM TOÁN CA RIKKEI STORE -------")
    print(f"Hóa đơn có giá trị cao nhất: {hoa_don_lon_nhat:,.0f} VND")
    print(f"Hóa đơn có giá trị thấp nhất: {hoa_don_nho_nhat:,.0f} VND")
else:
    print("Số lượng hóa đơn không hợp lệ!")