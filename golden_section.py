import math


def golden_section_search(f, a, b, tol=1e-6, max_iter=100):
    """Tìm điểm cực tiểu của hàm đơn đỉnh f trên [a, b] bằng phương pháp tỷ lệ vàng."""
    if a >= b:
        raise ValueError("Cần a < b")
    if tol <= 0:
        raise ValueError("tol phải dương")

    phi = (math.sqrt(5) - 1) / 2
    c = b - phi * (b - a)
    d = a + phi * (b - a)
    fc, fd = f(c), f(d)

    for _ in range(max_iter):
        if abs(b - a) < tol:
            break
        if fc < fd:
            b, d, fd = d, c, fc
            c = b - phi * (b - a)
            fc = f(c)
        else:
            a, c, fc = c, d, fd
            d = a + phi * (b - a)
            fd = f(d)

    x_min = (a + b) / 2
    return x_min, f(x_min)


if __name__ == "__main__":
    x_min, f_min = golden_section_search(lambda x: (x - 2) ** 2 + 1, 0, 5)
    print(f"Cực tiểu tại x = {x_min:.6f}, f(x) = {f_min:.6f}")
