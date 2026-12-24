import math

try:
    a = float(input("Nhap a: "))
    b = float(input("Nhap b: "))
    c = float(input("Nhap c: "))
except ValueError:
    print("Vui long nhap so hop le.")
    raise SystemExit(1)

if a == 0:
    if b == 0:
        print("Phuong trinh vo nghiem." if c != 0 else "Phuong trinh vo so nghiem.")
    else:
        x = -c / b
        print(f"Phuong trinh bac nhat co nghiem: x = {x}")
else:
    delta = b**2 - 4*a*c
    if delta < 0:
        print("Phuong trinh vo nghiem thuc.")
    elif delta == 0:
        x = -b / (2*a)
        print(f"Phuong trinh co nghiem kep: x1 = x2 = {x}")
    else:
        sqrt_delta = math.sqrt(delta)
        x1 = (-b + sqrt_delta) / (2*a)
        x2 = (-b - sqrt_delta) / (2*a)
        print(f"Phuong trinh co 2 nghiem phan biet: x1 = {x1}, x2 = {x2}")
