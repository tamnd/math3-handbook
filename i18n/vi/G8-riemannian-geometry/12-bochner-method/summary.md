---
title: "Tóm tắt"
source: content/G8-riemannian-geometry/12-bochner-method/summary.md
source_hash: "335aa8c9"
translator: agent
reviewed_by: ""
---

- Đối vi phân $\delta\omega = -\sum i_{e_i}\nabla_{e_i}\omega$ là toán tử liên hợp của $d$, cả khi không có định hướng (@prop:boch-adjoint). Ta có $\Delta_H = d\delta + \delta d$, và $\Delta_H f = -\Delta f$ trên các hàm.
- Trên một đa tạp compact $M$, một dạng điều hòa khi và chỉ khi nó đóng và đối đóng (@prop:boch-closed-coclosed). Nó là dạng ngắn nhất duy nhất trong lớp của nó (@prop:boch-shortest). Mỗi lớp có một dạng như vậy (@thm:boch-hodge, sự tồn tại chỉ được phát biểu).
- Với các $1$-dạng, $\Delta_H\omega = \nabla^*\nabla\omega + \operatorname{Ric}(\omega)$ (@thm:boch-weitzenbock). Vậy $\frac12 \Delta|\omega|^2 = |\nabla\omega|^2 - \langle \Delta_H\omega, \omega \rangle + \operatorname{Ric}(\omega^\sharp, \omega^\sharp)$ (@cor:boch-formula).
- Cho $M$ compact và liên thông với $\operatorname{Ric} \ge 0$. Khi đó các $1$-dạng điều hòa là song song và $b_1 \le n$, và đẳng thức chỉ xảy ra với các xuyến phẳng. Nếu $\operatorname{Ric} > 0$ tại một điểm, thì $b_1 = 0$ (@thm:boch-bochner). Đa tạp nil của @ex:boch-nil không có mêtric nào với $\operatorname{Ric} \ge 0$.
- Cho $M$ compact và liên thông với $\operatorname{Ric} \le 0$. Khi đó các trường Killing là song song. Nếu $\operatorname{Ric} < 0$ tại một điểm, thì $\operatorname{Iso}(M)$ hữu hạn (@thm:boch-killing).
- Nếu $M$ compact, liên thông, có số chiều $n \ge 2$ và $\operatorname{Ric} \ge (n-1)k > 0$, thì $\lambda \ge nk$ với mỗi trị riêng $\lambda > 0$ của $-\Delta$ (@thm:boch-lichnerowicz), và đẳng thức chỉ xảy ra với mặt cầu bán kính $1/\sqrt{k}$ (@thm:boch-obata).
- Với các $k$-dạng, số hạng độ cong là $\sum \lambda_\alpha |\Xi_\alpha\omega|^2$ (@prop:boch-forms). Cho $M$ compact và liên thông. Nếu toán tử độ cong không âm khắp nơi và dương tại một điểm, thì $b_k = 0$ với $0 < k < n$ (@thm:boch-meyer). Không gian $\mathbb{C}P^n$ với $n \ge 2$ có $K > 0$ và có một $2$-dạng song song.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\delta$ | đối vi phân | @sec:boch-opening |
| $(\alpha, \beta)$, $\lVert\alpha\rVert$ | tích trong và chuẩn trong $L^2$ | @sec:boch-opening |
| $\Delta_H$ | toán tử Laplace-Hodge $d\delta + \delta d$ | @sec:boch-opening |
| $\mathcal{H}^k(M)$ | không gian các $k$-dạng điều hòa | @sec:boch-harmonic |
| $\nabla^2_{X,Y}$ | đạo hàm hiệp biến cấp hai | @sec:boch-weitzenbock |
| $\nabla^*\nabla$ | toán tử Laplace thô | @sec:boch-weitzenbock |
| $\lambda_1$ | trị riêng dương nhỏ nhất của $-\Delta$ | @sec:boch-eigenvalue |
| $\mathcal{R}(\omega)$ | số hạng độ cong cho các $k$-dạng | @sec:boch-forms |
| $\Xi\omega$ | tác động của $\Xi \in \Lambda^2 T_pM$ lên các dạng | @sec:boch-forms |
