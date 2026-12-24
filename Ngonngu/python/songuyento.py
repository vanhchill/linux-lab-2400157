import math

def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(math.isqrt(n)) + 1, 2):
        if n % i == 0:
            return False
    return True

try:
    n = int(input("Nhap mot so nguyen: "))
    if is_prime(n):
        print(f"{n} la so nguyen to.")
    else:
        print(f"{n} khong phai la so nguyen to.")
except ValueError:
    print("Vui long nhap dung mot so nguyen.")
