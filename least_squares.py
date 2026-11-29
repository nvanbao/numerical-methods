def fit_line(xs, ys):
    """Hồi quy tuyến tính y = a*x + b bằng bình phương tối thiểu. Trả về (a, b, r2)."""
    n = len(xs)
    if n != len(ys):
        raise ValueError("xs và ys phải cùng độ dài")
    if n < 2:
        raise ValueError("Cần ít nhất 2 điểm")
