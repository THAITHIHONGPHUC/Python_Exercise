from math import log10

a = int(input("Nhap so nguyen a: "))
b = int(input("Nhap so nguyen b: "))

print("Tong cua", a, "va", b, "la", a+b)
print("Hieu cua", a, "va", b, "la", a-b)
print("Tich cua", a, "va", b, "la", a*b)
print("Thuong cua", a, "va", b, "la", a/b)
print("Phan con lai khi", a, "chia cho", b, "la", a%b)
print("Ket qua cua log10(a) la", log10(a))
print("Ket qua cua", a,"^",b, "la", a**b)