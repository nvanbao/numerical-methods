def midpoint_rule(f, a, b, n):
    """Tính tích phân xác định của f(x) trên [a, b] bằng quy tắc điểm giữa (midpoint rule)."""
    if n <= 0:
        raise ValueError("n phải là số nguyên dương")
    h = (b - a) / n
    total = sum(f(a + (i + 0.5) * h) for i in range(n))
    return h * total


if __name__ == "__main__":
    import math

    result = midpoint_rule(math.sin, 0, math.pi, 100)
    print(f"Tích phân sin(x) từ 0 đến pi (n=100): {result:.8f}")
