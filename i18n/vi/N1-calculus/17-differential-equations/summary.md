---
title: Tóm tắt
source: content/N1-calculus/17-differential-equations/summary.md
source_hash: "31e127bb"
translator: agent
reviewed_by: ""
---

- Một phương trình vi phân cấp một là $y' = f(x, y)$ (@def:ode-first-order). Một bài toán giá trị ban đầu thêm điều kiện $y(x_0) = y_0$ (@def:solution-ivp). Trường hướng vẽ hệ số góc $f(x, y)$ tại mỗi điểm, và các nghiệm là những đường cong đi theo nó.
- Các nghiệm của $y' = ky$ đúng là các hàm $Ce^{kx}$ (@thm:exp-ode-unique). Điều này cho sự tăng trưởng mũ với thời gian nhân đôi $(\ln 2)/k$, và sự phân rã với chu kỳ bán rã $(\ln 2)/|k|$.
- Một phương trình tách biến $y' = g(x)h(y)$ với $h(y_0) \ne 0$ được giải bằng $\int_{y_0}^y dt/h(t) = \int_{x_0}^x g(t)\,dt$ (@prop:ode-separable). Các nghiệm hằng tại các không điểm của $h$ có thể bị mất. Phương trình logistic $y' = ry(1 - y/K)$ có các nghiệm hình chữ S @eq:ode-logistic-solution, dần tới $K$.
- Một phương trình tuyến tính $y' + p(x)y = q(x)$ với $p$ và $q$ liên tục có thừa số tích phân $e^{P}$, $P' = p$, và với mỗi giá trị ban đầu có đúng một nghiệm trên toàn bộ khoảng (@thm:linear-first-order).
- Các nghiệm của $y'' + y = 0$ đúng là các hàm $a \cos x + b \sin x$ với $a = y(0)$ và $b = y'(0)$ (@thm:sin-cos-ode). Năng lượng $y^2 + (y')^2$ là hằng số, và tính duy nhất cho một chứng minh khác của các công thức cộng.
- Một bài toán giá trị ban đầu tương đương với một phương trình tích phân (@lem:ode-integral-equation). Nếu $f$ liên tục và thỏa mãn điều kiện Lipschitz theo $y$ (@def:lipschitz), các xấp xỉ Picard hội tụ tới nghiệm duy nhất trên một khoảng ngắn (@thm:picard-lindelof, @thm:gronwall). Không có điều kiện Lipschitz, tính duy nhất có thể không còn đúng.
- Phương pháp Euler đi theo trường hướng với các bước có độ dài $h$ (@def:euler-method, @alg:euler-method). Sai số của nó tại một điểm cố định không vượt quá $\frac{Kh}{2L}(e^{L(x - x_0)} - 1)$ (@prop:euler-method-error), nên phương pháp có cấp 1. Phương pháp Heun (@alg:heun-method) lấy trung bình hai hệ số góc và có cấp 2.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $y'$ | đạo hàm của hàm chưa biết $y$ trong một phương trình $y' = f(x, y)$ | @sec:ode-intro |
| $L$ | một hằng số Lipschitz của $f$ theo $y$ | @sec:ode-picard |
| $\varphi_n$ | xấp xỉ Picard thứ $n$ | @sec:ode-picard |
| $h$ | bước của phương pháp Euler và phương pháp Heun | @sec:ode-euler |
| $y_k$ | giá trị xấp xỉ của $y(x_k)$ tại $x_k = x_0 + kh$ | @sec:ode-euler |
