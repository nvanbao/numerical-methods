def secant(f, x0, x1, tol=1e-6, max_iter=100):
    """Tìm nghiệm của f(x) = 0 bằng phương pháp dây cung (secant method)."""
    if tol <= 0:
        raise ValueError("tol phải dương")
    f0, f1 = f(x0), f(x1)
    if abs(f0) < tol:
        return x0, 0
    if abs(f1) < tol:
        return x1, 0
    for i in range(1, max_iter + 1):
        denom = f1 - f0
        if denom == 0:
            raise ValueError("Mẫu số bằng 0, không thể tiếp tục")
        x2 = x1 - f1 * (x1 - x0) / denom
        f2 = f(x2)
        if abs(f2) < tol:
            return x2, i
        x0, f0 = x1, f1
        x1, f1 = x2, f2
    return x1, max_iter


if __name__ == "__main__":
    f = lambda x: x**3 - x - 2
    root, iters = secant(f, 1, 2)
    print(f"Nghiệm: {root:.6f} sau {iters} lần lặp")
    print(f"f(nghiệm) = {f(root):.2e}")
