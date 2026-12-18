def fixed_point(g, x0, tol=1e-6, max_iter=100):
    """Tìm điểm bất động x = g(x) bắt đầu từ x0 bằng phương pháp lặp đơn."""
    if tol <= 0:
        raise ValueError("tol phải dương")
    x = float(x0)
    for i in range(1, max_iter + 1):
        x_next = g(x)
        if abs(x_next - x) < tol:
            return x_next, i
        x = x_next
    return x, max_iter


if __name__ == "__main__":
    import math

    # Giải cos(x) = x
    root, iters = fixed_point(math.cos, 0.5)
    print(f"Nghiệm cos(x) = x: {root:.6f} sau {iters} lần lặp")
