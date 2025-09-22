C = 4.186

m = float(input("Nhap khoi luong cua nuoc: "))
t = float(input("Nhap nhiet do thay doi: "))

q = m * C * t
q_kWh = q * 2.777 * 10**-7
chi_phi = q_kWh * 8.9

print("Tong nang luong cua nuoc khi thay doi nhiet do la:", q, "J")
print("Chi phi de nuoc dat nhiet do nhu yeu cau la:", chi_phi, "cent")
