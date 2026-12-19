---
title: Lời giải
source: content/C3-numerical-linear-algebra/12-conjugate-gradients/solutions.md
source_hash: "bbf071bf"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cgm-opening
1. $\cot x \approx 1/x$ với $x$ nhỏ, nên $\sqrt{\kappa} \approx 2(m + 1)/\pi$. Theo @prop:cgm-steps, số bước tăng như $\sqrt{\kappa}$, tức là như $m$.
2. $\sqrt{414.3} = 20.35$ và $\sigma = 19.35/21.35 = 0.9063$.
3. Chuẩn năng lượng $\lVert x^{*} - x \rVert_A$.
:::

::: answer chk:cgm-derivation
1. $y^{\mathsf T} J_k y = \lVert V_k y \rVert_A^{2} > 0$ với $y \ne 0$. Vậy $J_k y_k = \lVert b \rVert e_1$ có một nghiệm duy nhất và phân tích $L D L^{\mathsf T}$ tồn tại.
2. $p_k = r_k + \beta_{k - 1} p_{k - 1}$ và $r_k \perp p_{k - 1} \in \mathcal{K}_k$, nên $p_k^{\mathsf T} r_k = r_k^{\mathsf T} r_k$.
3. Hai hướng liên hợp sinh ra mặt phẳng, và @prop:cgm-conjugate-directions cho cực tiểu trên mặt phẳng đó.
:::

::: answer chk:cgm-polynomial
1. $p(\lambda) = 1 - \lambda q(\lambda)$.
2. Các trị riêng lớn: số hạng của chúng mang các trọng số nhỏ $c_i^{2}$.
3. $\delta_1 = v_1^{\mathsf T} A v_1 = 4$, nên $p_1(\lambda) = 1 - \lambda/4$, khớp với $\alpha_0 = 1/4$.
:::

::: answer chk:cgm-chebyshev
1. $x_j = 5 - 4 \cos(j\pi/2)$: 1, 5, 9. Với $\gamma = 5/4$, $T_2(\gamma) = 2\gamma^{2} - 1 = 17/8$ và $M = 8/17$.
2. Khi đó 0 không phải là một trong $k$ nghiệm trong $(a, b)$, nên $d$ có $k + 1$ nghiệm phân biệt.
3. Cả hai số hạng của @eq:cgm-cosh đều dương tại $\gamma$, và số hạng thứ nhất là $\sigma^{-k}$.
:::

::: answer chk:cgm-superlinear
1. Thừa số $1 - x/\lambda_n$ loại bỏ $\lambda_n$ và có độ lớn nhiều nhất là 1 trên $[a, b]$.
2. $(10 - 0.1)/0.1 = 99$.
3. Một điểm khởi đầu trơn có các thành phần nhỏ theo các trị riêng lớn, và các trị riêng nhỏ quyết định $\kappa$ thông qua $\lambda_1$.
:::

::: answer chk:cgm-finite
1. Các giá trị Ritz hội tụ trước ở nơi các trị riêng cách xa nhau, tức là ở đầu lớn.
2. Mỗi số hạng $\alpha_j \lVert r_j \rVert^{2}$ đều dương, và tổng chỉ thiếu $\lVert e_{k + d} \rVert_A^{2} \ge 0$.
3. $\lVert e \rVert_A^{2} = r^{\mathsf T} A^{-1} r$, và các trị riêng của $A^{-1}$ nằm trong $[1/\lambda_n, 1/\lambda_1]$.
:::

::: answer chk:cgm-normal
1. Theo @eq:cgm-ls-pythagoras, hai đại lượng sai khác nhau một hằng số.
2. Tốc độ là tốc độ ứng với $\kappa^{2} = 100$, nên số bước là $\tfrac12 (10 + 1) \ln(2 \cdot 10^{6})$, làm tròn lên thành 80.
3. $B_k^{\mathsf T} B_k = V_k^{\mathsf T} A^{\mathsf T} A V_k$ đối xứng, và tích của một ma trận hai đường chéo dưới với một ma trận hai đường chéo trên là ma trận ba đường chéo.
:::

## Bài tập

::: solution exr:cgm-hand
1. $r_0 = p_0 = (1, 2)$, $A p_0 = (6, 7)$, $\alpha_0 = 5/20 = 1/4$, $x_1 = (1/4, 1/2)$, $r_1 = (-1/2, 1/4)$. Khi đó $\beta_0 = 1/16$, $p_1 = (-7/16, 3/8)$, $A p_1 = (-11/8, 11/16)$, $\alpha_1 = 4/11$, và $x_2 = (1/11, 7/11)$.
2. $(1, 2) \cdot (-11/8, 11/16) = 0$.
3. $\delta_1 = 4$, $\eta_1 = \sqrt{\beta_0}/\alpha_0 = 1$, $\delta_2 = 11/4 + 1/4 = 3$. Vậy $J_2 = A$, với các trị riêng $(7 \pm \sqrt{5})/2$, đúng như tính kết thúc đòi hỏi.
:::

::: solution exr:cgm-sigma
$\sqrt{\kappa} = 10$ cho $9/11$. $T_1(\gamma) = \gamma = 101/99$, và $2/(9/11 + 11/9) = 198/202 = 99/101$.
:::

::: solution exr:cgm-t3
$\cos 3t = 4 \cos^{3} t - 3 \cos t$. Các điểm $\cos(j\pi/3)$ là $1, \tfrac12, -\tfrac12, -1$ với các giá trị $1, -1, 1, -1$. Ánh xạ $x = 5.5 - 4.5 y$ đưa chúng tới 1, 3.25, 7.75 và 10.
:::

::: solution exr:cgm-gamma
Đặt $\gamma = \cosh t$. Bước 4 của chứng minh cho $e^{t} = \gamma + \sqrt{\gamma^{2} - 1} = 1/\sigma$, nên $T_k(\gamma) = \cosh k t = (\sigma^{-k} + \sigma^{k})/2$.
:::

::: solution exr:cgm-steps-100
$\tfrac12 \cdot 11 \cdot \ln(2 \cdot 10^{6}) = 79.8$. Với $\ln(11/9) = 0.20067$, ta có $2\sigma^{73} = 8.7 \cdot 10^{-7}$ và $2\sigma^{72} = 1.06 \cdot 10^{-6}$.
:::

::: solution exr:cgm-outliers-m
Dùng $q(x) = \prod_{i} (1 - x/\lambda_i) \, p^{*}_{k - m}(x)$ trên $m$ giá trị ngoại lai $\lambda_i$. Mỗi thừa số nằm trong $(0, 1)$ trên $[a, b]$, nên chặn là $1/T_{k - m}(\gamma)$.
:::

::: solution exr:cgm-small-outlier
Với $q(x) = (1 - x/\lambda_1) p^{*}_{k - 1}(x)$, ta có $\lvert 1 - x/\lambda_1 \rvert \le (b - \lambda_1)/\lambda_1$ trên $[a, b]$. Thừa số này tốn khoảng $\ln((b - \lambda_1)/\lambda_1) / \ln(1/\sigma_{b/a})$ bước, khoảng 11 bước trong @fig:cgm-outliers.
:::

::: solution exr:cgm-cgnr
$A = U \Sigma V^{\mathsf T}$ cho $A^{\mathsf T} A = V \Sigma^{2} V^{\mathsf T}$. Với $\sqrt{\kappa(A^{\mathsf T} A)} = \kappa(A)$, @eq:cgm-sigma cho $(\kappa - 1)/(\kappa + 1) = 1 - 2/(\kappa + 1)$.
:::

::: solution exr:cgm-conjugate
So sánh $x_{j + 1} = x_j + \zeta_{j + 1} \tilde p_{j + 1}$ trong chứng minh với $x_{j + 1} = x_j + \alpha_j p_j$. Vậy $p_j$ là một bội của $\tilde p_{j + 1}$, và $P_k^{\mathsf T} A P_k = D_k$ là ma trận đường chéo. Nếu $\sum c_j p_j = 0$, nhân với $p_i^{\mathsf T} A$ để được $c_i p_i^{\mathsf T} A p_i = 0$, nên $c_i = 0$.
:::

::: solution exr:cgm-stop
Theo câu hỏi tự kiểm tra thứ ba của @sec:cgm-finite, $\lVert e_k \rVert_A \le \lVert r_k \rVert / \sqrt{\lambda_1}$ và $\lVert e_0 \rVert_A \ge \lVert r_0 \rVert / \sqrt{\lambda_n}$. Chia hai bất đẳng thức cho nhau. Với $r = (1, 0)$, $\lVert e \rVert_A = 1$; với $r = (0, 1)$, $\lVert e \rVert_A = 1/10$.
:::

::: solution exr:cgm-minmax-unique
Tại mỗi $x_j$, $(-1)^j d(x_j) \ge 0$, nên $d$ có một nghiệm trong mỗi $[x_{j - 1}, x_j]$. Nếu $d(x_j) = 0$ tại một $x_j$ ở bên trong, thì cả $p^{*}_k$ và $p$ đều có cực trị địa phương tại đó, nên $d'(x_j) = 0$ và nghiệm đó là nghiệm kép. Đếm theo cách này, $d$ có $k$ nghiệm trong $[a, b]$ kể cả bội, và $d(0) = 0$ cho nghiệm thứ $k + 1$. Vậy $d = 0$.
:::

::: solution exr:cgm-lanczos-cg
Từ @alg:cgm-cg, $A p_j = (r_j - r_{j + 1})/\alpha_j$ và $A r_j = A p_j - \beta_{j - 1} A p_{j - 1}$, nên
$$ A r_j = -\frac{r_{j + 1}}{\alpha_j} + \Bigl( \frac{1}{\alpha_j} + \frac{\beta_{j - 1}}{\alpha_{j - 1}} \Bigr) r_j - \frac{\beta_{j - 1}}{\alpha_{j - 1}} r_{j - 1} . $$
Đặt $r_j = (-1)^j \rho_j v_{j + 1}$ với $\rho_j = \lVert r_j \rVert$. Các hệ số của $v_{j + 2}$ và $v_j$ trở thành $\rho_{j + 1}/(\alpha_j \rho_j) = \sqrt{\beta_j}/\alpha_j$ và $\sqrt{\beta_{j - 1}}/\alpha_{j - 1}$, cả hai đều dương. Đây là hệ thức truy hồi Lanczos từ $v_1$, hệ thức này là duy nhất khi các $\eta_j$ dương.
:::

::: solution exr:cgm-error-estimate
$e_0 = e_k + x_k$ với $x_k^{\mathsf T} A e_k = x_k^{\mathsf T} r_k = 0$, nên $\lVert e_k \rVert_A^{2} = \lVert e_0 \rVert_A^{2} - \lVert x_k \rVert_A^{2}$. Ở đây $\lVert e_0 \rVert_A^{2} = b^{\mathsf T} A^{-1} b$ và $\lVert x_k \rVert_A^{2} = y_k^{\mathsf T} J_k y_k = \lVert b \rVert^{2} e_1^{\mathsf T} J_k^{-1} e_1$, chính là quy tắc Gauss của @thm:arn-gauss-quadrature cho $f(\lambda) = 1/\lambda$. Ngoài ra $x_k = \sum_{j < k} \alpha_j p_j$ với các $p_j$ liên hợp, nên $\lVert x_k \rVert_A^{2} = \sum_{j < k} \alpha_j^{2} p_j^{\mathsf T} A p_j = \sum_{j < k} \alpha_j \lVert r_j \rVert^{2}$. Trừ hai công thức ứng với $k$ và $k + d$.
:::

::: solution exr:cgm-lsqr-cgls
Quy nạp như với Lanczos: $u_{j + 1}^{\mathsf T} u_j = (v_j^{\mathsf T} A^{\mathsf T} u_j - \mu_j)/\nu_{j + 1} = 0$, vì $A^{\mathsf T} u_j = \mu_j v_j + \nu_j v_{j - 1}$; các vectơ cũ hơn bị loại theo cùng cách. Cột $j$ của @eq:cgm-gkl-relation là hệ thức truy hồi thứ nhất. Khi đó $B_k^{\mathsf T} B_k = V_k^{\mathsf T} A^{\mathsf T} A V_k$, và $V_k$ đến từ hệ thức truy hồi ba số hạng trong chứng minh của @thm:cgm-lsqr-cgls.
:::

::: solution exr:cgm-hestenes
Quy nạp trên @alg:cgm-cg cho $p_j = \lVert r_j \rVert^{2} \sum_{i \le j} r_i / \lVert r_i \rVert^{2}$, nên $p_i^{\mathsf T} p_j > 0$ với mọi $i, j$. Nhờ tính kết thúc, $e_k = \sum_{j \ge k} \alpha_j p_j$. Khi đó $\lVert e_k \rVert^{2} - \lVert e_{k + 1} \rVert^{2} = \alpha_k p_k^{\mathsf T} (e_k + e_{k + 1})$, một tổng các số hạng dương.
:::

::: solution exr:cgm-greenbaum
Viết hệ thức truy hồi được tính như quá trình Lanczos chính xác cộng một nhiễu nhỏ. Tiếp tục nó qua bước $k$ với các vectơ trực giao với các vectơ trước, cho đến khi nó dừng; kết quả là một ma trận ba đường chéo chính xác $\hat J$. Phân tích của Paige đặt các trị riêng của $\hat J$ gần các trị riêng của $A$. CG trên $\hat J$ từ $e_1$ tái tạo các hệ số được tính.
:::

::: solution exr:cgm-compute
`CG` với `PoissonKappa` và `ChebyshevBound` cho các đường cong. Số bước xấp xỉ tăng gấp đôi theo $m$, như $\sqrt{\kappa}$: 42, 83 và 166 với ba lưới đầu tiên, như trong @fig:cgm-opening. Chặn cần khoảng $1.8$ lần số bước đó.
:::

::: solution exr:cgm-lean
```lean
import Mathlib

open Polynomial Polynomial.Chebyshev

example {n : ℕ} {P : ℝ[X]} {x : ℝ} (hx : 1 ≤ x) (hdeg : P.degree ≤ n)
    (hbnd : ∀ y ∈ Set.Icc (-1 : ℝ) 1, |P.eval y| ≤ 1) :
    P.eval x ≤ (T ℝ n).eval x := by
  simpa using eval_iterate_derivative_le_of_forall_abs_le_one (k := 0) hx hdeg hbnd
```
:::
