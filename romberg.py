def romberg(f, a, b, max_steps=10, tol=1e-8):
    """Tính tích phân xác định của f(x) trên [a, b] bằng phương pháp Romberg.

    Trả về (value, steps) với value là giá trị gần đúng và steps là số bước lưới đã dùng.
    """
    if tol <= 0:
        raise ValueError("tol phải dương")
    if max_steps < 1:
        raise ValueError("max_steps phải >= 1")
    if a == b:
        return 0.0, 0

    R = [[0.0] * max_steps for _ in range(max_steps)]
    h = b - a
    R[0][0] = 0.5 * h * (f(a) + f(b))

    for i in range(1, max_steps):
        h *= 0.5
        subtotal = sum(f(a + (2 * k - 1) * h) for k in range(1, 2 ** (i - 1) + 1))
        R[i][0] = 0.5 * R[i - 1][0] + h * subtotal

        for j in range(1, i + 1):
            factor = 4 ** j
            R[i][j] = R[i][j - 1] + (R[i][j - 1] - R[i - 1][j - 1]) / (factor - 1)

        if abs(R[i][i] - R[i - 1][i - 1]) < tol:
            return R[i][i], i + 1

    return R[max_steps - 1][max_steps - 1], max_steps


if __name__ == "__main__":
    import math

    val, steps = romberg(math.sin, 0, math.pi)
    print(f"Tích phân sin(x) trên [0, π] ≈ {val:.10f} sau {steps} bước")
