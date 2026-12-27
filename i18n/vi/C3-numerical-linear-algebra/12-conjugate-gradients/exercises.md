---
title: Bài tập
source: content/C3-numerical-linear-algebra/12-conjugate-gradients/exercises.md
source_hash: "c74238a4"
translator: agent
reviewed_by: ""
---

::: exercise exr:cgm-hand {level=1}
Cho $A = \begin{pmatrix} 4 & 1 \\ 1 & 3 \end{pmatrix}$ và $b = (1, 2)^{\mathsf T}$.

1. Chạy hai bước của @alg:cgm-cg bằng tay. Chứng minh rằng $\alpha_0 = 5/20$ và $x_2 = (1/11, 7/11)^{\mathsf T}$.
2. Kiểm tra rằng $p_0^{\mathsf T} A p_1 = 0$.
3. Lập $J_2$ theo @thm:cgm-lanczos-cg và so sánh các trị riêng của nó với các trị riêng của $A$.
:::

::: exercise exr:cgm-sigma {level=1}
Chứng minh rằng $\sigma = 9/11$ khi $\kappa = 100$. Tìm $1/T_1(\gamma)$ và so sánh nó với $2/(\sigma + \sigma^{-1})$.
:::

::: exercise exr:cgm-t3 {level=1}
Chứng minh rằng $T_3(x) = 4x^{3} - 3x$. Tìm các điểm xen kẽ của nó trên $[-1, 1]$, và ánh xạ chúng sang $[1, 10]$ như trong @fig:cgm-equioscillation.
:::

::: exercise exr:cgm-gamma {level=2}
Chứng minh rằng $1/T_k((\kappa + 1)/(\kappa - 1)) = 2/(\sigma^{k} + \sigma^{-k})$ trực tiếp từ $T_k(\cosh t) = \cosh k t$.
:::

::: exercise exr:cgm-steps-100 {level=2}
Với $\kappa = 100$ và $\varepsilon = 10^{-6}$, chứng minh rằng @prop:cgm-steps đòi 80 bước, trong khi $2\sigma^{k} \le \varepsilon$ đã đúng với $k = 73$ và sai với $k = 72$.
:::

::: exercise exr:cgm-outliers-m {level=2}
Mở rộng @thm:cgm-outlier cho $m$ trị riêng lớn hơn $b$: chứng minh rằng chúng tốn nhiều nhất $m$ bước. C1 (@exr:itm-cg-cluster) đã gặp phép đếm này; ở đây ta chứng minh nó.
:::

::: exercise exr:cgm-small-outlier {level=2}
Cho $\lambda_1 < a$ và các trị riêng còn lại nằm trong $[a, b]$. Chứng minh rằng $\lVert e_k \rVert_A / \lVert e_0 \rVert_A \le \tfrac{b - \lambda_1}{\lambda_1} \cdot 2 \sigma_{b/a}^{k - 1}$, và ước lượng số bước phải trả thêm.
:::

::: exercise exr:cgm-cgnr {level=2}
Chứng minh rằng $\kappa(A^{\mathsf T} A) = \kappa(A)^{2}$ từ SVD, và rằng tốc độ của CGNR là $1 - 2/(\kappa(A) + 1)$.
:::

::: exercise exr:cgm-conjugate {level=2}
Chứng minh rằng các hướng $p_0, \dots, p_{k - 1}$ của @alg:cgm-cg là các hướng liên hợp, dùng $P_k^{\mathsf T} A P_k = D_k$ từ chứng minh của @thm:cgm-lanczos-cg. Chứng minh rằng các hướng liên hợp độc lập tuyến tính.
:::

::: exercise exr:cgm-stop {level=2}
Chứng minh @eq:cgm-stop. Với $A = \operatorname{diag}(1, 100)$ và $e = A^{-1} r$, tìm các vectơ đơn vị $r$ với $\lVert e \rVert_A = 1$ và với $\lVert e \rVert_A = 1/10$.
:::

::: exercise exr:cgm-minmax-unique {level=3}
Chứng minh tính duy nhất trong @thm:cgm-chebyshev-minmax bằng cách đếm không điểm, như ở bước 2. Cho $\lvert p \rvert \le M$ trên $[a, b]$, và chứng minh rằng $d = p^{*}_k - p$ có $k + 1$ không điểm trong $\{0\} \cup [a, b]$, tính cả bội.
:::

::: exercise exr:cgm-lanczos-cg {level=3}
Chứng minh phần 2 của @thm:cgm-lanczos-cg và các dấu trong phần 1. Dùng $v_{j + 1} = (-1)^j r_j / \lVert r_j \rVert$ và các hệ thức truy hồi của @alg:cgm-cg để viết $A v_{j + 1}$ theo $v_j, v_{j + 1}, v_{j + 2}$.
:::

::: exercise exr:cgm-error-estimate {level=3}
Chứng minh @thm:cgm-error-estimate bằng cầu phương Gauss. Chứng minh rằng $\lVert e_k \rVert_A^{2} = \lVert b \rVert^{2} \bigl( v_1^{\mathsf T} A^{-1} v_1 - e_1^{\mathsf T} J_k^{-1} e_1 \bigr)$, và rằng $\lVert b \rVert^{2} e_1^{\mathsf T} J_k^{-1} e_1 = \sum_{j < k} \alpha_j \lVert r_j \rVert^{2}$.
:::

::: exercise exr:cgm-lsqr-cgls {level=3}
Chứng minh rằng @eq:cgm-gkl cho các $u_j$ và $v_j$ trực chuẩn và cho hệ thức @eq:cgm-gkl-relation. Chứng minh rằng $B_k^{\mathsf T} B_k$ là ma trận Lanczos của $A^{\mathsf T} A$ từ $A^{\mathsf T} b$.
:::

::: exercise exr:cgm-hestenes {level=4 source=hestenes1952}
Hestenes và Stiefel đã chứng minh rằng sai số của CG cũng giảm theo chuẩn 2: $\lVert e_{k + 1} \rVert < \lVert e_k \rVert$ chừng nào $r_k \ne 0$. Hãy chứng minh điều này, theo [@hestenes1952].
:::

::: exercise exr:cgm-greenbaum {level=4 source=greenbaum1989}
Theo [@greenbaum1989], chứng minh rằng $k$ bước của một hệ thức truy hồi Lanczos bị nhiễu có thể được tiếp tục thành một hệ thức truy hồi Lanczos chính xác cho một ma trận lớn hơn có các trị riêng gần các trị riêng của $A$. Suy ra @thm:cgm-greenbaum.
:::

::: exercise exr:cgm-compute {level=2 compute=true}
Dùng `examples/C3/cg` hoặc chương trình của riêng bạn. Với bài toán mẫu và $m = 15, 31, 63, 127, 255$, chạy CG đến $10^{-6}$ theo chuẩn năng lượng và kiểm tra cận của @cor:cgm-kappa-bound ở mỗi bước. Vẽ số bước theo $m$, và so sánh với số bước của cận.
:::

::: exercise exr:cgm-lean {level=2 lean=true}
Trong Lean với Mathlib, chứng minh rằng một đa thức thực $P$ bậc không quá $n$ với $\lvert P(x) \rvert \le 1$ trên $[-1, 1]$ thỏa mãn $P(x) \le T_n(x)$ với $x \ge 1$. Dùng `Polynomial.Chebyshev.eval_iterate_derivative_le_of_forall_abs_le_one` với $k = 0$. Đây là bất đẳng thức trong chứng minh tính duy nhất của @thm:cgm-chebyshev-minmax.
:::

::: lean exr:cgm-lean
:::

## Cùng trao đổi

- Cận của @cor:cgm-kappa-bound là cận tốt nhất mà $\kappa$ có thể cho, và CG thường vượt nó một thừa số hai. Bạn sẽ báo cho người lập kế hoạch tính toán cận đó hay số bước đo được?
- CG trong số học dấu phẩy động mất đi tính chất mà từ đó nó được suy ra, nhưng vẫn hội tụ. Điều này nói gì về các chứng minh trong số học chính xác?
