def central_diff(f, x, h=1e-5):
    """Tính đạo hàm gần đúng của f tại x bằng sai phân trung tâm bậc 2."""
    if h <= 0:
        raise ValueError("h phải dương")
    return (f(x + h) - f(x - h)) / (2 * h)


def second_derivative(f, x, h=1e-4):
    """Tính đạo hàm cấp 2 gần đúng của f tại x bằng sai phân trung tâm."""
    if h <= 0:
        raise ValueError("h phải dương")
    return (f(x + h) - 2 * f(x) + f(x - h)) / (h * h)


if __name__ == "__main__":
    import math

    print("d/dx sin(0) =", round(central_diff(math.sin, 0), 8))
    print("d2/dx2 sin(pi/2) =", round(second_derivative(math.sin, math.pi / 2), 6))
