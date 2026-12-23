def horner_eval(coeffs, x):
    """Tính giá trị đa thức a_n*x^n + ... + a_0 tại x bằng sơ đồ Horner (coeffs từ bậc cao đến thấp)."""
    if not coeffs:
        raise ValueError("Danh sách hệ số không được rỗng")
    result = 0.0
    for c in coeffs:
        result = result * x + c
    return result


if __name__ == "__main__":
    # P(x) = 2x^3 - 6x^2 + 2x - 1 tại x = 3 => 5
    print("P(3) =", horner_eval([2, -6, 2, -1], 3))
