from math import pi, sin

a = float(input("Nhap canh a: "))
b = float(input("Nhap canh b: "))
c = float(input("Nhap canh c: "))
A = float(input("Nhap goc A: "))
B = float(input("Nhap goc B: "))
C = float(input("Nhap goc C: "))

radian_A = A * (pi/180)
radian_B = B * (pi/180)
radian_C = C * (pi/180)

s1 = 0.5*a*b*sin(radian_C) 
s2 = 0.5*a*c*sin(radian_B) 
s3 = 0.5*c*b*sin(radian_A) 

print("Dien tich hinh tam giac theo cong thuc 1 la", s1)
print("Dien tich hinh tam giac theo cong thuc 2 la", s2)
print("Dien tich hinh tam giac theo cong thuc 3 la", s3)