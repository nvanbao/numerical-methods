def fit_line(xs, ys):
    """Hồi quy tuyến tính y = a*x + b bằng bình phương tối thiểu. Trả về (a, b, r2)."""
    n = len(xs)
    if n != len(ys):
        raise ValueError("xs và ys phải cùng độ dài")
    if n < 2:
        raise ValueError("Cần ít nhất 2 điểm")
    mean_x = sum(xs) / n
    mean_y = sum(ys) / n
    sxx = sum((x - mean_x) ** 2 for x in xs)
    if sxx == 0:
        raise ValueError("Các giá trị x không được giống hệt nhau")
    sxy = sum((x - mean_x) * (y - mean_y) for x, y in zip(xs, ys))
    a = sxy / sxx
    b = mean_y - a * mean_x
    ss_tot = sum((y - mean_y) ** 2 for y in ys)
    ss_res = sum((y - (a * x + b)) ** 2 for x, y in zip(xs, ys))
    r2 = 1.0 if ss_tot == 0 else 1 - ss_res / ss_tot
    return a, b, r2


if __name__ == "__main__":
    xs = [1, 2, 3, 4, 5]
    ys = [2.2, 2.8, 3.6, 4.5, 5.1]
    a, b, r2 = fit_line(xs, ys)
    print(f"y = {a:.4f}x + {b:.4f}  (R^2 = {r2:.4f})")
