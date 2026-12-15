def simpson38(f, a, b, n):
    """Tính tích phân xác định của f(x) trên [a, b] bằng quy tắc Simpson 3/8 (n chia hết cho 3)."""
    if n <= 0 or n % 3 != 0:
        raise ValueError("n phải là số nguyên dương chia hết cho 3")
    h = (b - a) / n
    total = f(a) + f(b)
    for i in range(1, n):
        coeff = 2 if i % 3 == 0 else 3
        total += coeff * f(a + i * h)
    return 3 * h * total / 8


if __name__ == "__main__":
    import math

    result = simpson38(math.sin, 0, math.pi, 99)
    print(f"Tích phân sin(x) từ 0 đến pi (n=99): {result:.8f}")
