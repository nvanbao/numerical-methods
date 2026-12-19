def heun(f, x0, y0, h, n):
    """Giải bài toán Cauchy y' = f(x, y), y(x0) = y0 bằng phương pháp Heun (Improved Euler)."""
    if n <= 0:
        raise ValueError("n phải là số nguyên dương")
    x, y = float(x0), float(y0)
    for _ in range(n):
        k1 = f(x, y)
        y_pred = y + h * k1
        k2 = f(x + h, y_pred)
        y = y + 0.5 * h * (k1 + k2)
        x = x + h
    return y


if __name__ == "__main__":
    import math

    # y' = y, y(0) = 1 => y(1) = e
    approx = heun(lambda x, y: y, 0, 1, 0.01, 100)
    print(f"Heun y(1) = {approx:.6f}, e = {math.e:.6f}")
