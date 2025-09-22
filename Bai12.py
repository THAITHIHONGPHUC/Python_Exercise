chi_phi = float(input("Nhap chi phi bua an: "))

tip = chi_phi*(18/100)
tax = chi_phi*(5/100)

total = tax + tip + chi_phi

print("So tien boa la", round(tip, 2))
print("So tien thue la", round(tax, 2))
print("Tong so tien phai tra cho bua an la", round(total, 2))