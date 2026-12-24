---
title: Tóm tắt
source: content/N2-multivariable-calculus/11-change-of-variables/summary.md
source_hash: "436dfb4f"
translator: agent
reviewed_by: ""
---

- Một ánh xạ thuộc lớp $C^1$ biến các tập có thể tích không nằm trong một tập compact thành các tập có thể tích không (@lem:cov-lipschitz-content-zero). Một ma trận $A$ nhân thể tích với $|\det A|$, và $\int_{A(D)} f = |\det A| \int_D f \circ A$ (@thm:linear-change-volume). Một phép trượt giữ nguyên diện tích, và một phép quay giữ nguyên tích phân trên các hình tròn.
- Một vi phôi là một song ánh thuộc lớp $C^1$ giữa các tập mở có ánh xạ ngược thuộc lớp $C^1$ (@def:diffeomorphism). Định thức Jacobi $\det J_{\boldsymbol{\Phi}}$ của nó khác 0 tại mọi điểm (@def:jacobian-determinant).
- Định lý đổi biến: $\int_{\boldsymbol{\Phi}(D)} f = \int_D (f \circ \boldsymbol{\Phi}) \, |\det J_{\boldsymbol{\Phi}}|$ với một vi phôi, một tập $D$ compact đo được Jordan và một hàm $f$ liên tục (@thm:change-of-variables). Chứng minh dựa trên sự kiện các hình lập phương nhỏ biến thành những tập gần với hình bình hành (@lem:cov-near-parallelogram). Ánh xạ có thể không là đơn ánh, hoặc định thức của nó có thể bằng 0, trên biên của $D$ (@cor:cov-boundary), nhưng không được như vậy ở bên trong (@pit:cov-covering-twice).
- Trong tọa độ cực $dA = r \, dr \, d\theta$ (@thm:polar-integral). Đừng quên thừa số $r$ (@pit:cov-forgot-r). Tích phân của $e^{-x^2 - y^2}$ trên mặt phẳng bằng $\pi$, nên $\int e^{-x^2} \, dx = \sqrt\pi$ (@prop:gaussian-integral-polar).
- Trong tọa độ trụ $dV = r \, dr \, d\theta \, dz$, và trong tọa độ cầu $dV = \rho^2 \sin\varphi \, d\rho \, d\varphi \, d\theta$ (@thm:spherical-integral). Hàm $r^{-p}$ khả tích gần gốc tọa độ của mặt phẳng khi và chỉ khi $p < 2$, và $\rho^{-p}$ khả tích gần gốc tọa độ của không gian khi và chỉ khi $p < 3$.
- Thể tích của quả cầu đơn vị thỏa mãn $\omega_n = \frac{2\pi}{n} \omega_{n-2}$, nên $\omega_n = \pi^{n/2} / \Gamma(\frac{n}{2} + 1)$ (@thm:volume-ball). Nó lớn nhất tại $n = 5$ và dần tới 0. Trong số chiều cao, gần như toàn bộ thể tích của một hình lập phương nằm ở các góc của nó, và gần như toàn bộ thể tích của một quả cầu nằm gần bề mặt của nó.
- Với một ma trận đối xứng xác định dương $A$, $\int_{\mathbb{R}^n} e^{-\mathbf{x} \cdot A\mathbf{x}} \, d\mathbf{x} = \pi^{n/2} / \sqrt{\det A}$ (@prop:gaussian-integral-rn). Điều này cho hằng số của hàm mật độ chuẩn trong $n$ chiều. Nếu $A$ không xác định dương, tích phân bằng vô cùng (@pit:cov-gauss-positive).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\frac{\partial(x, y)}{\partial(u, v)}$ | định thức Jacobi của ánh xạ $(u, v) \mapsto (x, y)$, định thức của ma trận Jacobi của nó | @sec:cov-theorem |
| $\omega_n$ | thể tích của quả cầu đơn vị trong $\mathbb{R}^n$ | @sec:cov-ball |
