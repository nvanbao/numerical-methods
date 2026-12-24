# numerical-methods

![Tests](https://github.com/nvanbao/numerical-methods/actions/workflows/tests.yml/badge.svg)

Các phương pháp số cài đặt bằng Python (môn Numerical Methods).

## Đã có
- Phương pháp chia đôi (`bisection.py`)
- Phương pháp Newton-Raphson (`newton.py`)
- Quy tắc Simpson 1/3 (`simpson.py`)
- Khử Gauss giải hệ phương trình tuyến tính (`gauss.py`)
- Quy tắc hình thang tính tích phân (`trapezoid.py`)
- Runge-Kutta bậc 4 giải phương trình vi phân (`rk4.py`)
- Phương pháp vị trí sai tìm nghiệm (`false_position.py`)
- Hồi quy tuyến tính bằng bình phương tối thiểu (`least_squares.py`)
- Phương pháp lặp Jacobi giải hệ phương trình tuyến tính (`jacobi.py`)
- Tích phân số bằng phương pháp Romberg (`romberg.py`)
- Phương pháp lặp Gauss-Seidel giải hệ phương trình tuyến tính (`gauss_seidel.py`)
- Phương pháp dây cung tìm nghiệm (`secant.py`)
- Phân rã LU giải hệ phương trình tuyến tính (`lu_decomposition.py`)
- Quy tắc Simpson 3/8 tính tích phân (`simpson38.py`)
- Quy tắc điểm giữa tính tích phân (`midpoint.py`)
- Nội suy Newton sai phân chia (`newton_divided_diff.py`)
- Phương pháp lặp điểm bất động (`fixed_point.py`)
- Phương pháp Heun giải phương trình vi phân (`heun.py`)
- Phương pháp lũy thừa tìm trị riêng trội (`power_iteration.py`)
- Đạo hàm số bằng sai phân trung tâm (`central_diff.py`)
- Sơ đồ Horner tính giá trị đa thức (`horner.py`)
- Phương pháp Steffensen tìm nghiệm (`steffensen.py`)
## Cách chạy

    python bisection.py
    python newton.py
    python simpson.py
    python gauss.py
    python trapezoid.py
    python rk4.py
    python false_position.py
    python least_squares.py
    python jacobi.py
    python romberg.py
    python gauss_seidel.py
    python secant.py
    python lu_decomposition.py
    python simpson38.py
    python midpoint.py
    python newton_divided_diff.py
    python fixed_point.py
    python heun.py
    python power_iteration.py
    python central_diff.py
    python horner.py
    python steffensen.py
## Kết quả mẫu

Giải x³ - x - 2 = 0, nghiệm khoảng 1.521380:
- Chia đôi: khoảng 20 lần lặp
- Newton-Raphson: khoảng 3 lần lặp

Tích phân sin(x) từ 0 đến π bằng Simpson (n = 100): 2.000000

Giải hệ 3 phương trình bằng khử Gauss: nghiệm [2.0, 3.0, -1.0]

## Cấu trúc
- `bisection.py`, `newton.py`, `simpson.py`, `gauss.py`: cài đặt các phương pháp
- `test_*.py`: test tương ứng cho từng phương pháp

## Chạy test

    python -m unittest
## Đã có 
    - Nội suy Lagrange (`lagrange.py`)
    - Phương pháp Euler giải phương trình vi phân (`euler.py`)
    python lagrange.py
    python euler.py

## Yêu cầu
- Python 3.9+
