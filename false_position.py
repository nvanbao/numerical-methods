def false_position(f, a, b, tol=1e-6, max_iter=100):
    """Tìm nghiệm của f(x) = 0 trong [a, b] bằng phương pháp vị trí sai (regula falsi)."""
    if a >= b:
        raise ValueError("Cần a < b")
    if tol <= 0:
        raise ValueError("tol phải dương")
