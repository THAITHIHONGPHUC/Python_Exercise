MAU_ANH = 43.560

cd = float(input("Nhap chieu dai: "))
cr = float(input("nhap chieu rong: "))

dt_mv = cd * cr
dt_MA = dt_mv/MAU_ANH

print("Dien tich canh dong la", dt_MA, "Mau Anh")