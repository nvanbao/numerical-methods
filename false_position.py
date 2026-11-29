def false_position(f, a, b, tol=1e-6, max_iter=100):
    """Tìm nghiệm của f(x) = 0 trong [a, b] bằng phương pháp vị trí sai (regula falsi)."""
    if a >= b:
        raise ValueError("Cần a < b")
    if tol <= 0:
        raise ValueError("tol phải dương")
    fa, fb = f(a), f(b)
    if fa * fb > 0:
        raise ValueError("f(a) và f(b) phải trái dấu")
    if fa == 0:
        return a, 0
    if fb == 0:
        return b, 0
    c = a
    for i in range(1, max_iter + 1):
        c = (a * fb - b * fa) / (fb - fa)
        fc = f(c)
        if abs(fc) < tol:
            return c, i
        if fa * fc < 0:
            b, fb = c, fc
        else:
            a, fa = c, fc
    return c, max_iter


if __name__ == "__main__":
    f = lambda x: x**3 - x - 2
    root, iters = false_position(f, 1, 2)
    print(f"Nghiệm: {root:.6f} sau {iters} lần lặp")
    print(f"f(nghiệm) = {f(root):.2e}")
