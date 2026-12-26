---
title: "Bài tập"
source: content/C4-optimization/10-proximal-methods/exercises.md
source_hash: "04acdc9e"
translator: agent
reviewed_by: ""
---

::: exercise exr:prox-abs-values {level=1}
Tính $\operatorname{prox}_{\lambda f}$ với $f(x) = \lvert x \rvert$ và $\lambda = 1$ tại $v = 3$, $0.5$ và $-2$. Kiểm tra mỗi đáp số bằng @eq:prox-characterization.
:::

::: exercise exr:prox-max-subgradient {level=1}
Cho $f(x) = \max(x, 2x - 1)$ trên $\mathbb{R}$. Tìm $\partial f(1)$ từ @def:cvxf-subgradient, và cả $\partial f(0)$ và $\partial f(2)$. Hàm $f$ có điểm cực tiểu không?
:::

::: exercise exr:prox-ista-identity {level=1}
Cho $A = I$, $b = (3, 0.5, -2)$ và $\lambda = 1$ trong @eq:prox-lasso. Chứng minh rằng một bước của @eq:prox-ista từ một $x_0$ bất kỳ cho $S_\lambda(b)$, và rằng điểm này là nghiệm của lasso. Nghiệm của bài toán lasso một biến $\frac12 (x - 3)^2 + \lvert x \rvert$ là gì?
:::

::: exercise exr:prox-ball-box {level=2}
Dùng @prop:prox-indicator-projection để tính $\operatorname{prox}_{\lambda \iota_C}$ cho hộp $C = \{ x : l \le x \le u \}$ và cho quả cầu $C = \{ x : \lVert x \rVert \le r \}$. Kiểm tra công thức cho quả cầu bằng @eq:prox-characterization. Vì sao đáp số không phụ thuộc vào $\lambda$?
:::

::: exercise exr:prox-quadratic-forms {level=2}
Tính toán tử gần kề của $\lambda f$ với:

1. $f(x) = \frac{\mu}{2} \lVert x \rVert^2$ với $\mu > 0$;
2. $f(x) = \frac12 \lVert Ax - b \rVert^2$, từ @eq:prox-quadratic. Vì sao một phân tích Cholesky dùng được cho mọi $v$?
3. $f(x) = \lvert x \rvert + \frac{\mu}{2} x^2$ trên $\mathbb{R}$, hàm phạt của lưới đàn hồi (elastic net). Chứng minh rằng $\operatorname{prox}_{\lambda f}(v) = S_\lambda(v)/(1 + \lambda \mu)$.
:::

::: exercise exr:prox-envelope-interval {level=2}
Suy ra @eq:prox-huber trực tiếp: cực tiểu hóa $\lvert x \rvert + (x - v)^2/(2\lambda)$ trên $x > 0$, trên $x < 0$ và tại $x = 0$, rồi so sánh. Sau đó cho $C = [-1, 1]$. Chứng minh rằng $M_{\lambda \iota_C}(v) = \frac{1}{2\lambda} \operatorname{dist}(v, C)^2$ và tính đạo hàm của nó. Với $\lambda = 1$, chứng minh rằng $M_{\lvert \cdot \rvert}(v) + M_{\iota_C}(v) = \frac12 v^2$ bằng @eq:prox-huber. Đẳng thức này dùng cặp liên hợp nào?
:::

::: exercise exr:prox-lasso-orthonormal {level=2}
Cho các cột $a_j$ của $A$ trực chuẩn. Chứng minh rằng lasso @eq:prox-lasso có nghiệm $S_\lambda(A^{\mathsf T} b)$. Suy ra @prop:prox-lasso-zero cho ma trận $A$ này, và chứng minh rằng các phần tử đi vào nghiệm theo thứ tự của các số $\lvert a_j^{\mathsf T} b \rvert$ khi $\lambda$ giảm. Với một $A$ tổng quát, chứng minh @prop:prox-lasso-zero từ điều kiện tối ưu $A^{\mathsf T}(b - Ax) \in \lambda \partial \lVert x \rVert_1$. Trong @fig:prox-lasso-path các cột không trực chuẩn. Ở đó phần tử nào đi vào trước, và vì sao?
:::

::: exercise exr:prox-interval-firm {level=2}
Chứng minh rằng phép chiếu $x \mapsto \max(a, \min(b, x))$ lên một khoảng $[a, b]$ là không giảm và có độ dốc không quá $1$. Suy ra rằng nó không giãn chặt. Ánh xạ $I - P$ có không giãn chặt không?
:::

::: exercise exr:prox-l1-decomposition {level=2}
Chứng minh rằng liên hợp của $f(x) = \lVert x \rVert_1$ là hàm chỉ thị của hộp $\{ y : \lVert y \rVert_\infty \le 1 \}$. Kiểm tra @eq:prox-moreau-decomposition cho hàm $f$ này theo từng phần tử, và suy ra rằng $v - S_\lambda(v)$ là phép chiếu của $v$ lên hộp $\{ y : \lVert y \rVert_\infty \le \lambda \}$.
:::

::: exercise exr:prox-subgradient-rate-proof {level=3}
Chứng minh @thm:prox-subgradient-rate.
:::

::: exercise exr:prox-firmly-nonexpansive-proof {level=3}
Chứng minh @thm:prox-firmly-nonexpansive.
:::

::: exercise exr:prox-moreau-smooth-proof {level=3}
Chứng minh @thm:prox-moreau-smooth.
:::

::: exercise exr:prox-gradient-rate-proof {level=3}
Chứng minh @thm:prox-gradient-rate.
:::

::: exercise exr:prox-moreau-paper {level=4 source=moreau1965}
J.-J. Moreau đưa ra toán tử gần kề và bao trong một không gian Hilbert [@moreau1965].

1. Cho $K$ là một nón lồi đóng và $K^\circ = \{ y : \langle y, x \rangle \le 0 \text{ for all } x \in K \}$ là nón cực của nó. Chứng minh rằng liên hợp của $\iota_K$ là $\iota_{K^\circ}$. Suy ra từ @eq:prox-moreau-decomposition rằng $v = P_K(v) + P_{K^\circ}(v)$, và chứng minh rằng hai phần này trực giao.
2. Chứng minh rằng $M_f(v) + M_{f^*}(v) = \frac12 \lVert v \rVert^2$ với mọi $v$.
3. Áp dụng phần 1 cho nón các vectơ có các phần tử không âm.
:::

::: exercise exr:prox-point-paper {level=4 source=rockafellar1976}
R. T. Rockafellar nghiên cứu phương pháp điểm gần kề $x_{k+1} = \operatorname{prox}_{\lambda_k f}(x_k)$ với các bước $\lambda_k > 0$ và có sai số [@rockafellar1976].

1. Dùng @eq:prox-basic với phần trơn bằng $0$ để chứng minh rằng $f(x_k) - f^* \le \lVert x_0 - x^* \rVert^2 / (2 \sum_{j<k} \lambda_j)$.
2. Giả sử mỗi bước được tính với một sai số: $\lVert x_{k+1} - \operatorname{prox}_{\lambda_k f}(x_k) \rVert \le \varepsilon_k$ với $\sum_k \varepsilon_k < \infty$. Chứng minh rằng các điểm lặp bị chặn.
3. Rockafellar áp dụng phương pháp cho bài toán đối ngẫu của một bài toán có ràng buộc. Ở đó nó cho phương pháp nào của Chương 9?
:::

::: exercise exr:prox-lasso-counts {level=2 compute=true}
Dựng bài toán lasso của @sec:prox-fista: ma trận $A$ cỡ $50 \times 200$, $10$ phần tử của $x^\circ$ bằng $\pm 1$, và $\lambda = 0.1 \lambda_{\max}$. Đếm số bước mà ISTA với $1/L$, ISTA với tìm kiếm quay lui từ $L_0 = 1$ và $\eta = 2$, FISTA, và FISTA với khởi động lại cần để đạt $F(x_k) - F^* \le 10^{-6}$ từ $x_0 = 0$. Lặp lại với $\lambda = 0.05 \lambda_{\max}$ và $0.2 \lambda_{\max}$ cho ISTA, FISTA và FISTA với khởi động lại. Các số bước thay đổi thế nào, và vì sao?
:::

::: exercise exr:prox-consensus-rho {level=2 compute=true}
Chạy ADMM trên bài toán đồng thuận của @fig:prox-admm, gồm $10$ khối, mỗi khối $5$ phương trình với $3$ ẩn, cho $\rho = 0.1$, $1$ và $10$. Đếm số bước cho đến khi cả hai phần dư không quá $10^{-6}$, và so sánh giới hạn $z$ với nghiệm bình phương tối thiểu của hệ xếp chồng. Phần dư nào lớn hơn khi $\rho = 0.1$, và phần dư nào khi $\rho = 10$?
:::

::: exercise exr:prox-lean-projicc {level=2 lean=true}
Phép chiếu lên $[a, b]$ là không giãn. Hãy chứng minh điều này trong Lean bằng `Set.coe_projIcc`, `abs_le` và xét các trường hợp theo `le_total`.
```lean
import Mathlib
theorem prox_projIcc_nonexpansive (a b : ℝ) (h : a ≤ b) (x y : ℝ) :
    |(Set.projIcc a b h x : ℝ) - Set.projIcc a b h y| ≤ |x - y| := by
  sorry
```
:::

::: lean exr:prox-lean-projicc
:::
