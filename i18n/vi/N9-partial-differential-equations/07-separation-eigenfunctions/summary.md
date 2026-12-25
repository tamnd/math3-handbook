---
title: "Tóm tắt"
source: content/N9-partial-differential-equations/07-separation-eigenfunctions/summary.md
source_hash: "e169b43f"
translator: agent
reviewed_by: ""
---

- Phương pháp tách biến tìm các nghiệm dạng tích rồi cộng chúng lại (@def:psv-separation). Với một thanh, tổng là một nghiệm với mọi dữ kiện liên tục bằng không ở hai đầu (@thm:psv-rod). Với một dây, tổng thuộc lớp $C^2$ nếu dữ kiện trơn và thỏa mãn các điều kiện góc (@prop:psv-string).
- Trên một hộp, các tích của sin và côsin là đầy đủ (@prop:psv-rectangle). Trên một hình tròn, các tích của $J_m(j_{m,k} r)$ với $\cos m\theta$ và $\sin m\theta$ là đầy đủ, với các trị riêng $j_{m,k}^2$ (@thm:psv-disc).
- Các đa thức điều hòa bậc $l$ trên mặt cầu có số chiều $2l + 1$ và trị riêng $l(l+1)$ (@prop:psv-dimension), và chúng là đầy đủ (@thm:psv-spherical-harmonics). Tích phân Poisson trên hình cầu bằng $\sum r^l Y_l$ (@prop:psv-laplace-series).
- Trên mọi tập mở bị chặn có một hệ trực chuẩn đầy đủ gồm các hàm riêng trong không gian năng lượng. Chúng trơn ở bên trong, và $\lambda_k \to \infty$ (@thm:psv-eigenfunctions). Trên một tập liên thông, $\lambda_1$ là trị riêng đơn và $\varphi_1$ không có không điểm (@prop:psv-first).
- Chuỗi $\sum c_k e^{-\lambda_k t} \varphi_k$ giải phương trình truyền nhiệt với mọi dữ kiện trong $L^2(U)$, trơn khi $t > 0$, và suy giảm như $e^{-\lambda_1 t}$ (@prop:psv-heat-general).
- Số $\lambda_k$ là một min-max của thương Rayleigh (@thm:psv-minmax). Vậy tập lớn hơn có các trị riêng nhỏ hơn (@cor:psv-monotone), và mỗi hàm thử nghiệm cho một cận trên của $\lambda_1$.
- Nếu biên là một tập có độ đo không thì $N(\lambda) \lambda^{-n/2} \to \frac{\omega_n |U|}{(2\pi)^n}$ (@thm:psv-weyl).
- Ma trận năm điểm cùng phép lặp nghịch đảo tính được $\lambda_1$ (@alg:psv-inverse-iteration). Một góc lõm hoặc một biên cong làm sai số lớn hơn.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $J_m$ | hàm Bessel cấp nguyên $m$ | @sec:psv-disc |
| $j_{m,k}$ | không điểm dương thứ $k$ của hàm Bessel $J_m$ | @sec:psv-disc |
| $\mathcal{H}_l$ | các đa thức thuần nhất điều hòa bậc $l$ trên $\mathbb{R}^3$ | @sec:psv-sphere |
| $P_l$ | đa thức Legendre bậc $l$ | @sec:psv-sphere |
| $Y_l$ | phần bậc $l$ của một hàm trên mặt cầu | @sec:psv-sphere |
| $V(U)$ | không gian năng lượng của tập mở $U$ | @sec:psv-general |
| $D(u, v)$ | tích phân của tích các gradient của $u$ và $v$ | @sec:psv-general |
| $\lambda_k$ | trị riêng Dirichlet thứ $k$, theo thứ tự tăng dần, kể cả bội | @sec:psv-general |
| $\varphi_k$ | hàm riêng ứng với trị riêng Dirichlet thứ $k$, có chuẩn 1 | @sec:psv-general |
| $e^{t\Delta}$ | ánh xạ từ giá trị ban đầu đến nghiệm của phương trình truyền nhiệt tại thời điểm $t$ | @sec:psv-evolution |
| $N(\lambda)$ | số các trị riêng Dirichlet không vượt quá $\lambda$ | @sec:psv-minmax |
| $\lambda_1^h$ | trị riêng nhỏ nhất của ma trận năm điểm với bước lưới $h$ | @sec:psv-computing |
