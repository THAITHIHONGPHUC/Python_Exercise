t = float(input("Nhap nhiet do khong khi: "))
v = float(input("Nhap toc do gio: "))

wci = 13.12 + (0.6215 * t) - (11.37 * v**0.16) + (0.3965 * t * v**0.16)

print("Chi so gio lanh la", round(wci))