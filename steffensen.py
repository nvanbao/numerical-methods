def steffensen(f, x0, tol=1e-6, max_iter=100):
    """Tìm nghiệm của f(x) = 0 bằng phương pháp Steffensen (hội tụ bậc 2 không cần đạo hàm)."""
    if tol <= 0:
        raise ValueError("tol phải dương")
    x = float(x0)
    for i in range(1, max_iter + 1):
        fx = f(x)
        if abs(fx) < tol:
            return x, i - 1
        denom = f(x + fx) - fx
        if denom == 0:
            raise ValueError("Mẫu số bằng 0, không thể tiếp tục")
        x_next = x - (fx * fx) / denom
        if abs(x_next - x) < tol:
            return x_next, i
        x = x_next
    return x, max_iter


if __name__ == "__main__":
    root, iters = steffensen(lambda x: x**3 - x - 2, 1.5)
    print(f"Steffensen nghiệm: {root:.6f} sau {iters} lần lặp")
