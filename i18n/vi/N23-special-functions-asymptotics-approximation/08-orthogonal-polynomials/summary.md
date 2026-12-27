---
title: "Tóm tắt"
source: content/N23-special-functions-asymptotics-approximation/08-orthogonal-polynomials/summary.md
source_hash: "60cac4c2"
translator: agent
reviewed_by: ""
---

- Một độ đo dương $\mu$ có các mômen hữu hạn và giá vô hạn có đúng một dãy đa thức trực chuẩn $p_n$ với các hệ số đầu dương (@def:opol-orthonormal). Các đa thức này thỏa mãn $x p_n = a_{n+1} p_{n+1} + b_n p_n + a_n p_{n-1}$ với $a_n > 0$ và $b_n$ thực (@thm:opol-recurrence).
- Công thức Christoffel-Darboux viết nhân $\sum_{j<n} p_j(x) \, p_j(y)$ chỉ qua $p_n$ và $p_{n-1}$ (@thm:opol-christoffel-darboux). Số $\lambda_n(x) = 1/K_n(x, x)$ là giá trị nhỏ nhất của $\int |p|^2 \, d\mu$ đối với các đa thức bậc nhỏ hơn $n$ có $p(x) = 1$ (@prop:opol-christoffel-function).
- Các không điểm của $p_n$ là thực, đơn, và nằm bên trong khoảng nhỏ nhất chứa giá. Các không điểm của $p_n$ tách các không điểm của $p_{n+1}$ (@thm:opol-zeros). Các không điểm của $p_n$ là các trị riêng của ma trận Jacobi $J_n$ (@prop:opol-jacobi-matrix). Đối với $P_n$, khoảng cách giữa các góc ứng với các không điểm liên tiếp nhỏ hơn $\frac{\pi}{n + 1/2}$ (@prop:opol-legendre-spacing).
- Quy tắc Gauss có các nút là các không điểm của $p_n$ và các trọng số là các số $\lambda_n(x_k)$. Quy tắc này chính xác đến bậc $2n - 1$, và không quy tắc nào với $n$ nút chính xác đến bậc $2n$ (@thm:opol-gauss). Sai số của quy tắc là $\frac{f^{(2n)}(\xi)}{(2n)! \, \kappa_n^2}$ (@thm:opol-gauss-error). Trên một khoảng bị chặn, các quy tắc hội tụ đối với mỗi hàm liên tục (@cor:opol-gauss-convergence).
- Định lý Favard: mỗi cặp dãy $a_n > 0$ và $b_n \in \mathbb{R}$ đến từ một độ đo có khối lượng toàn phần bằng 1. Đối với các dãy bị chặn, chỉ có một độ đo như vậy (@thm:opol-favard). Chứng minh lấy giới hạn của các quy tắc Gauss nhờ một bổ đề chọn (@lem:opol-selection).
- Các hàm trọng $x^{-\ln x} (1 + \varepsilon \sin(2\pi \ln x))$ trên $(0, \infty)$ có cùng các mômen với mọi $\varepsilon \in [-1, 1]$ (@prop:opol-stieltjes).
- Các đa thức trù mật trong $L^2(\mu)$ nếu giá compact (@prop:opol-complete-compact), hoặc nếu $\int e^{c|x|} w \, dx < \infty$ với một số $c > 0$ nào đó (@thm:opol-complete).
- Các đa thức Jacobi, Gegenbauer, Laguerre và Hermite (@def:opol-classical) có các công thức Rodrigues (@thm:opol-rodrigues), các phương trình vi phân cấp hai (@prop:opol-classical-ode) và chuẩn tường minh (@prop:opol-norms). Các sách dùng những thừa số hằng khác nhau (@pit:opol-normalization).
- Các hàm sinh: $\sum C_n^{(\lambda)}(x) \, r^n = (1 - 2xr + r^2)^{-\lambda}$, và các công thức tương tự cho các đa thức Laguerre và Hermite (@thm:opol-generating). Công thức Mehler cho tổng của các tích $H_n(x) \, H_n(y)$ dưới dạng một hàm Gauss hai biến (@thm:opol-mehler).
- Khi $n$ lớn và ở bên trong khoảng, $P_n(\cos\theta) \approx \sqrt{\frac{2}{\pi n \sin\theta}} \, \cos \big( (n + \frac12) \theta - \frac\pi4 \big)$ (@thm:opol-legendre-asymptotic). Ở gần đầu khoảng, $n^{-\alpha} P_n^{(\alpha,\beta)}(\cos\frac zn)$ hội tụ đến $(z/2)^{-\alpha} J_\alpha(z)$ (@thm:opol-mehler-heine).
- Một chương trình tìm các nút dưới dạng các trị riêng của $J_n$ và tìm các trọng số từ các phần tử đầu của các vectơ riêng (@prop:opol-golub-welsch). Các hệ số của $p_n$ là một điểm xuất phát tồi (@pit:opol-coefficients).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mu$ | một độ đo dương trên đường thẳng có các mômen hữu hạn và giá vô hạn | @sec:opol-recurrence |
| $s_n$ | các mômen $\int x^n \, d\mu$ | @sec:opol-recurrence |
| $p_n$, $\kappa_n$ | đa thức trực chuẩn bậc $n$ và hệ số đầu của đa thức này | @sec:opol-recurrence |
| $\pi_n$ | đa thức $p_n/\kappa_n$ có hệ số đầu bằng 1 | @sec:opol-recurrence |
| $a_n$, $b_n$ | các số của hệ thức truy hồi | @sec:opol-recurrence |
| $K_n(x, y)$ | nhân $\sum_{j<n} p_j(x) \, p_j(y)$ | @sec:opol-recurrence |
| $\lambda_n(x)$ | hàm Christoffel | @sec:opol-recurrence |
| $J_n$ | ma trận Jacobi có $n$ hàng | @sec:opol-zeros |
| $x_k$, $w_k$ | các nút và các trọng số của quy tắc Gauss | @sec:opol-quadrature |
| $w_\varepsilon$ | các hàm trọng trong ví dụ của Stieltjes | @sec:opol-favard |
| $P_n^{(\alpha,\beta)}$ | đa thức Jacobi | @sec:opol-classical |
| $C_n^{(\lambda)}$ | đa thức Gegenbauer | @sec:opol-classical |
| $L_n^{(\alpha)}$ | đa thức Laguerre | @sec:opol-classical |
| $H_n$ | đa thức Hermite đối với hàm trọng $e^{-x^2}$ | @sec:opol-classical |
| $P_n$ | đa thức Legendre | @sec:opol-classical |
