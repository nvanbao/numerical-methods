def divided_diff_table(xs, ys):
    """Tính bảng sai phân chia Newton và trả về danh sách hệ số đường chéo chính."""
    n = len(xs)
    if n == 0 or n != len(ys):
        raise ValueError("xs và ys phải khác rỗng và cùng độ dài")
    if len(set(xs)) != n:
        raise ValueError("Các giá trị x không được trùng nhau")
    coef = [float(y) for y in ys]
    for j in range(1, n):
        for i in range(n - 1, j - 1, -1):
            coef[i] = (coef[i] - coef[i - 1]) / (xs[i] - xs[i - j])
    return coef


def newton_interpolate(xs, ys, x):
    """Tính giá trị đa thức nội suy Newton tại x."""
    coef = divided_diff_table(xs, ys)
    n = len(coef)
    result = coef[-1]
    for k in range(n - 2, -1, -1):
        result = result * (x - xs[k]) + coef[k]
    return result


if __name__ == "__main__":
    xs = [0, 1, 2, 3]
    ys = [1, 2, 5, 10]  # y = x^2 + 1
    print("f(2.5) =", newton_interpolate(xs, ys, 2.5))
