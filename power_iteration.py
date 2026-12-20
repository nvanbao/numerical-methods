import math


def power_iteration(A, max_iter=100, tol=1e-8):
    """Tìm trị riêng trội và vector riêng tương ứng của ma trận vuông A bằng phương pháp lũy thừa."""
    n = len(A)
    if n == 0 or any(len(row) != n for row in A):
        raise ValueError("Ma trận A phải vuông và khác rỗng")
    if tol <= 0:
        raise ValueError("tol phải dương")

    v = [1.0 / math.sqrt(n)] * n
    eigenvalue = 0.0

    for _ in range(max_iter):
        Av = [sum(A[i][j] * v[j] for j in range(n)) for i in range(n)]
        norm = math.sqrt(sum(x * x for x in Av))
        if norm == 0:
            return 0.0, v
        v_next = [x / norm for x in Av]
        eigenvalue_next = sum(v_next[i] * sum(A[i][j] * v_next[j] for j in range(n)) for i in range(n))
        if abs(eigenvalue_next - eigenvalue) < tol:
            return eigenvalue_next, v_next
        v = v_next
        eigenvalue = eigenvalue_next

    return eigenvalue, v


if __name__ == "__main__":
    A = [[2, 1], [1, 2]]
    val, vec = power_iteration(A)
    print(f"Trị riêng trội: {val:.6f}, vector riêng: {[round(x, 4) for x in vec]}")
