def gauss_seidel(A, b, x0=None, tol=1e-6, max_iter=100):
    """Giải hệ phương trình tuyến tính Ax = b bằng phương pháp lặp Gauss-Seidel.

    Trả về (x, iters) với x là nghiệm xấp xỉ và iters là số bước lặp.
    """
    n = len(A)
    if n == 0 or any(len(row) != n for row in A):
        raise ValueError("A phải là ma trận vuông không rỗng")
    if len(b) != n:
        raise ValueError("Kích thước vector b phải khớp với ma trận A")
    if any(A[i][i] == 0 for i in range(n)):
        raise ValueError("Các phần tử trên đường chéo chính không được bằng 0")
    if tol <= 0:
        raise ValueError("tol phải dương")

    x = [0.0] * n if x0 is None else [float(v) for v in x0]
    if len(x) != n:
        raise ValueError("Kích thước vector x0 phải khớp với ma trận A")

    for k in range(1, max_iter + 1):
        max_diff = 0.0
        for i in range(n):
            s = sum(A[i][j] * x[j] for j in range(n) if j != i)
            new_val = (b[i] - s) / A[i][i]
            max_diff = max(max_diff, abs(new_val - x[i]))
            x[i] = new_val
        if max_diff < tol:
            return x, k
    return x, max_iter


if __name__ == "__main__":
    A = [[10, 1, 2], [1, 10, 3], [2, 2, 10]]
    b = [10, 18, -4]
    sol, iters = gauss_seidel(A, b)
    print(f"Nghiệm: {[round(v, 6) for v in sol]} sau {iters} lần lặp")
