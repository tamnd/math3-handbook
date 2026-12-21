---
title: "Tóm tắt"
source: content/C4-optimization/10-proximal-methods/summary.md
source_hash: "bc55bc2a"
translator: agent
reviewed_by: ""
---

- Phương pháp dưới gradient $x_k = x_{k-1} - \alpha_k g_{k-1}$ không phải là một phương pháp giảm. Với bước cố định $R/(G\sqrt{k})$ cho một số bước $k$ chọn trước, giá trị tốt nhất cách $f^*$ không quá $RG/\sqrt{k}$. Không phương pháp nào chỉ dùng dưới gradient có thể làm tốt hơn một hằng số nhân với đại lượng này (@def:cvxf-subgradient, @alg:prox-subgradient, @thm:prox-subgradient-rate).
- Toán tử gần kề $\operatorname{prox}_{\lambda f}(v)$ cực tiểu hóa $f(x) + \lVert x - v \rVert^2/(2\lambda)$. Nó được đặc trưng bởi $(v - p)/\lambda \in \partial f(p)$, và các điểm bất động của nó là các điểm cực tiểu của $f$. Với một hàm chỉ thị nó là phép chiếu, và với chuẩn 1 nó là ngưỡng mềm (@def:prox-operator, @prop:prox-well-defined, @prop:prox-characterization, @prop:prox-fixed-points, @prop:prox-indicator-projection, @def:prox-soft-thresholding, @prop:prox-soft-thresholding, @prop:prox-separable).
- Các toán tử gần kề là không giãn chặt. Bao Moreau $M_{\lambda f}$ là $\frac{1}{\lambda}$-trơn với gradient $(v - \operatorname{prox}_{\lambda f}(v))/\lambda$ và có cùng các điểm cực tiểu với $f$. Ngoài ra $v = \operatorname{prox}_f(v) + \operatorname{prox}_{f^*}(v)$ (@def:prox-firmly-nonexpansive, @thm:prox-firmly-nonexpansive, @def:prox-moreau-envelope, @thm:prox-moreau-smooth, @prop:prox-huber, @prop:prox-moreau-decomposition).
- Với $F = f + g$ trong đó $f$ là L-trơn, phương pháp gradient gần kề thực hiện một bước gradient trên $f$ và một bước gần kề trên $g$, với tốc độ $L \lVert x_0 - x^* \rVert^2/(2k)$. Với lasso nó là ISTA, và nghiệm bằng $0$ khi và chỉ khi $\lambda \ge \lambda_{\max}$ (@def:prox-gradient-method, @thm:prox-gradient-rate, @def:prox-lasso, @prop:prox-lasso-zero, @alg:prox-ista, @alg:prox-lasso-path).
- FISTA thêm động lượng của Nesterov và có tốc độ $2L \lVert x_0 - x^* \rVert^2/(k + 1)^2$, bậc tốt nhất có thể (@def:prox-fista, @thm:prox-fista-rate, @alg:prox-fista).
- ADMM cực tiểu hóa $f(x) + g(z)$ với ràng buộc $Ax + Bz = c$ bằng một lượt quét qua $x$ và $z$ và một lần cập nhật nhân tử. Nó hội tụ với mọi $\rho > 0$ khi hàm Lagrange có một điểm yên ngựa (@def:prox-admm, @prop:prox-scaled-admm, @thm:prox-admm-convergence, @alg:prox-admm).
- Với các cột trực chuẩn, hồi quy ridge nhân ước lượng bình phương tối thiểu với $1/(1 + \lambda)$, còn lasso áp dụng $S_\lambda$ vào ước lượng đó và nhờ vậy chọn biến.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\alpha_k$ | bước $\alpha_k$ của phương pháp dưới gradient ở bước $k$ | @sec:prox-subgradient |
| $\operatorname{prox}_{\lambda f}$ | toán tử gần kề của $\lambda f$, điểm cực tiểu của $f(x) + \lVert x - v \rVert^2/(2\lambda)$ | @sec:prox-operator |
| $S_\lambda$ | ngưỡng mềm tại $\lambda$, $S_\lambda(v) = \operatorname{sign}(v) \max(\lvert v \rvert - \lambda, 0)$ | @sec:prox-operator |
| $H_\lambda$ | ngưỡng cứng $H_\lambda(v)$, bằng $v$ khi $\lvert v \rvert > \lambda$ và bằng $0$ trong trường hợp còn lại | @sec:prox-operator |
| $M_{\lambda f}$ | bao Moreau của $f$ với tham số $\lambda$ | @sec:prox-moreau |
| $G_{1/L}(x)$ | ánh xạ gradient $L (x - \operatorname{prox}_{g/L}(x - \nabla f(x)/L))$ của phương pháp gradient gần kề | @sec:prox-gradient |
| $\lambda_{\max}$ | trọng số nhỏ nhất của lasso có nghiệm $0$, $\lVert A^{\mathsf T} b \rVert_\infty$ | @sec:prox-gradient |
| $x^\circ$ | vectơ $x^\circ$ có ít phần tử khác không, sinh ra dữ liệu $b$ của một bài toán lasso | @sec:prox-gradient |
| $t_k$ | dãy $t_k$ của FISTA, $t_0 = 1$ và $t_{k+1} = (1 + \sqrt{1 + 4 t_k^2})/2$ | @sec:prox-fista |
| $E_k$ | năng lượng $E_k$ của phương pháp Nesterov từ Chương 7 | @sec:prox-fista |
| $\rho$ | tham số $\rho > 0$ của hàm Lagrange tăng cường trong ADMM | @sec:prox-admm |
| $\mathcal{L}_\rho$ | hàm Lagrange tăng cường $\mathcal{L}_\rho(x, z, y)$ của bài toán ADMM, và $\mathcal{L}_0$ là hàm Lagrange của nó | @sec:prox-admm |
| $u_k$ | nhân tử co giãn $u_k = y_k/\rho$ của ADMM | @sec:prox-admm |
| $r_k$ | phần dư gốc $r_k = Ax_k + Bz_k - c$ của ADMM | @sec:prox-admm |
| $s_k$ | phần dư đối ngẫu $s_k = \rho A^{\mathsf T} B (z_k - z_{k-1})$ của ADMM | @sec:prox-admm |
| $V_k$ | năng lượng $V_k$ trong chứng minh hội tụ của ADMM | @sec:prox-admm |
