---
title: Bài tập
source: content/C3-numerical-linear-algebra/11-gmres/exercises.md
source_hash: "3544d12e"
translator: agent
reviewed_by: ""
---

::: exercise exr:gmr-2x2 {level=1}
Cho $A = \begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}$, $b = (0, 1)^{\mathsf T}$ và $x_0 = 0$.

1. Chạy một bước của @alg:arn-arnoldi và tìm $\tilde{H}_1$.
2. Tìm $c_1$, $s_1$, $\lVert r_1 \rVert$ theo @eq:gmr-sines, và $x_1$. Kiểm tra $\lVert r_1 \rVert$ trực tiếp.
3. Tìm đa thức phần dư $p_1$ và giá trị của nó tại trị riêng 1. Vì sao $\lVert r_1 \rVert$ lớn hơn giá trị này?
:::

::: exercise exr:gmr-rotation-update {level=1}
Ở bước $k$ của @alg:gmr-gmres, cột mới của $\tilde{H}_k$ có $k + 1$ phần tử.

1. Đếm số flop để áp dụng $G_1, \dots, G_{k - 1}$ cho nó và để lập $G_k$.
2. Chứng minh rằng $c_k = 0$ khi và chỉ khi $\lVert r_k \rVert = \lVert r_{k - 1} \rVert$.
3. Với $k = 1$, chứng minh rằng $\lVert r_1 \rVert = \beta \, h_{21} / (h_{11}^2 + h_{21}^2)^{1/2}$.
:::

::: exercise exr:gmr-shift {level=1}
Cho $S$ là phép dịch vòng cấp 4 và $b = e_1$, như trong @prop:gmr-stagnation.

1. Chạy @alg:arn-arnoldi và tìm $\tilde{H}_k$ với $k = 1, 2, 3$ và $H_4$.
2. Tìm các phép quay của @alg:gmr-gmres và các số $\gamma_k$.
3. Tìm các trị riêng của $S$ và đa thức phần dư của bước 4.
:::

::: exercise exr:gmr-disc {level=2}
1. Chứng minh @prop:gmr-disc.
2. Chứng minh rằng mọi $p \in \mathcal{P}_k^0$ có $\max_{\lvert z - c \rvert = \rho} \lvert p(z) \rvert \ge (\rho / \lvert c \rvert)^k$, nên cách chọn $p(z) = (1 - z / c)^k$ là tốt nhất cho cả đĩa.
:::

::: exercise exr:gmr-fom-singular {level=2}
1. Cho $A = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ và $b = e_1$. Chứng minh rằng $H_1$ suy biến, và tìm hai phần dư GMRES đầu tiên.
2. Trong trường hợp tổng quát, cho $h_{j + 1, j} \ne 0$ với $j < k$. Chứng minh rằng $H_k$ suy biến khi và chỉ khi $c_k = 0$, và liên hệ điều này với @eq:gmr-fom.
:::

::: exercise exr:gmr-minres-gmres {level=2}
Cho $A$ đối xứng. Chứng minh rằng quá trình Arnoldi và quá trình Lanczos cho cùng $V_{k + 1}$ và $\tilde{H}_k = \tilde{T}_k$. Kết luận rằng MINRES và GMRES cho cùng các bước lặp, và kiểm tra rằng @eq:gmr-minres-d cho $x_k = x_0 + D_k g$.
:::

::: exercise exr:gmr-bicg-bump {level=2}
Cho $A = \operatorname{diag}(1, -2)$, $b = (1, 1)^{\mathsf T}$, $x_0 = 0$ và $\tilde{r}_0 = r_0$.

1. Chạy hai bước của @alg:gmr-bicg. Chứng minh rằng $\lVert r_1 \rVert = 3 \lVert r_0 \rVert$ và $r_2 = 0$.
2. Tìm $\lVert r_1 \rVert$ của GMRES.
3. Chứng minh rằng $x_1$ của BiCG là bước lặp FOM.
:::

::: exercise exr:gmr-elman-restart {level=2}
1. Một bước của GMRES từ $x$ với phần dư $r$ lấy $x + \alpha r$. Tìm $\alpha$ tốt nhất và chứng minh rằng $\lVert r_{\mathrm{new}} \rVert^2 = \lVert r \rVert^2 - (r^{\mathsf T} A r)^2 / \lVert A r \rVert^2$.
2. Chứng minh rằng @eq:gmr-elman đúng với GMRES($m$) với mọi $m \ge 1$.
:::

::: exercise exr:gmr-qmr-bound {level=2}
1. Cho $V$ có $k + 1$ cột có chuẩn 1. Chứng minh rằng $\lVert V \rVert \le \sqrt{k + 1}$.
2. Chứng minh cận của phần dư QMR trong @sec:gmr-bicg.
3. Chứng minh rằng cận trở thành đẳng thức với thừa số 1 thay cho $\sqrt{k + 1}$ khi các cột của $V_{k + 1}$ trực chuẩn.
:::

::: exercise exr:gmr-chebyshev-interval {level=2}
Cho $A$ chéo hóa được với các trị riêng thực trong $[a, b]$, $0 < a$, và đặt $\kappa = b / a$.

1. Chứng minh rằng $\lVert r_k \rVert / \lVert r_0 \rVert \le 2 \kappa(X) \bigl( (\sqrt{\kappa} - 1) / (\sqrt{\kappa} + 1) \bigr)^k$.
2. Áp dụng điều này cho ma trận của @fig:gmr-pseudospectra. Khi nào cận xuống dưới 1?
:::

::: exercise exr:gmr-any-curve-2x2 {level=2}
Theo chứng minh của @thm:gmr-any-curve với $n = 2$, $W = I$, $f_0 = f_1 = 1$ và các trị riêng 1 và 2. Tìm $g$, $b$ và $A$, và kiểm tra rằng GMRES không tiến chút nào ở bước 1.
:::

::: exercise exr:gmr-pseudo-disc {level=3}
Cho $\Gamma$ là đường tròn $\lvert z - 2 \rvert = \rho$.

1. Chứng minh rằng @eq:gmr-pseudo với $p(z) = (1 - z / 2)^k$ cho $\lVert r_k \rVert / \lVert r_0 \rVert \le (\rho / \varepsilon) (\rho / 2)^k$.
2. Với ma trận của @fig:gmr-pseudospectra, lấy $\varepsilon = 10^{-2}$ và $\rho = 1.93$. Tìm cận tại $k = 30$ và $k$ đầu tiên mà tại đó nó xuống dưới 1.
3. GMRES cho $r_{40} = 0$ với ma trận này. Vì sao cận không cho thấy điều này?
:::

::: exercise exr:gmr-two-sided {level=3}
Cho phép song trực giao hóa Lanczos chạy $k$ bước mà không đổ vỡ, và cho $W_k$ có các cột $w_j$.

1. Chứng minh rằng $\Delta_k = W_k^{\mathsf T} V_k$ là ma trận đường chéo khả nghịch, và $T_k = \Delta_k^{-1} W_k^{\mathsf T} A V_k$ là ma trận ba đường chéo.
2. Chứng minh rằng $A^{\mathsf T} W_k = W_{k + 1} \tilde{S}_k$ với $S_k = \Delta_k^{-1} T_k^{\mathsf T} \Delta_k$.
3. Chứng minh rằng với $n = 2$, một đổ vỡ $w_2^{\mathsf T} v_2 = 0$ buộc $v_2 = 0$ hoặc $w_2 = 0$.
:::

::: exercise exr:gmr-bicgstab-poly {level=3}
Cho $\varphi_k$ và $\pi_k$ là các đa thức BiCG với $r_k = \varphi_k(A) r_0$ và $p_k = \pi_k(A) r_0$ trong @alg:gmr-bicg.

1. Chứng minh rằng $\varphi_{k + 1}(z) = \varphi_k(z) - \alpha_k z \pi_k(z)$ và $\pi_{k + 1} = \varphi_{k + 1} + \beta_k \pi_k$.
2. Chứng minh bằng quy nạp rằng @alg:gmr-bicgstab cho $r_k = \psi_k(A) \varphi_k(A) r_0$ và $p_k = \psi_k(A) \pi_k(A) r_0$.
:::

::: exercise exr:gmr-faber-manteuffel {level=4 source=faber1984}
1. Cho $A^{\dagger} = q(A)$ với $\deg q \le s$. Chứng minh rằng quá trình Arnoldi trong $\langle \cdot , \cdot \rangle$ có $h_{ij} = 0$ với $i < j - s$, nên cơ sở thỏa mãn một hệ thức truy hồi có $s + 2$ số hạng.
2. Chứng minh chiều kia của @thm:gmr-faber-manteuffel, theo [@liesen2013].
:::

::: exercise exr:gmr-mgs-stable {level=4 source=paige2006}
Chứng minh @thm:gmr-mgs-stable. Theo [@paige2006]: trước hết chứng minh rằng Gram-Schmidt cải biên trên $[r_0, A V_k]$ trong dấu phẩy động là một phân tích QR Householder ổn định ngược của ma trận này với một khối không ở trên. Sau đó chặn sự mất tính trực giao của $V_{k + 1}$ bằng số điều kiện của một $[r_0, A V_k]$ đã co giãn, và chứng minh rằng nó chỉ trở nên lớn sau khi sai số ngược đã đạt mức làm tròn.
:::

::: exercise exr:gmr-compute {level=2 compute=true}
Dùng gói `examples/C3/gmres` hoặc chương trình của riêng bạn. Cho $A$ là ma trận đối lưu-khuếch tán của `ConvDiff` trên lưới $30 \times 30$, với mọi phần tử của $b$ bằng $1/30$.

1. Với $w = 0, 10, 50, 200$, đếm số phép nhân mà GMRES đầy đủ, GMRES(20) và GMRES(10) cần để giảm phần dư đi một thừa số $10^{-6}$.
2. Chứng minh rằng phần đối xứng của $A$ không phụ thuộc vào $w$, và tìm $\mu$ và tốc độ của Elman với mỗi $w$.
3. Với $w$ nào thì $w h / 2 > 1$? Điều gì thay đổi trong các kết quả?
:::

::: exercise exr:gmr-lean {level=2 lean=true}
Trong Lean với Mathlib, chứng minh rằng $\lVert (1 - z / 2)^k \rVert \le (1/2)^k$ với mọi số phức $z$ có $\lVert z - 2 \rVert \le 1$ và mọi $k \in \mathbb{N}$. Đây là bước của @prop:gmr-disc với $c = 2$ và $\rho = 1$.
:::

::: lean exr:gmr-lean
:::

## Cùng trao đổi

- Các trị riêng quyết định tốc độ của phương pháp gradient liên hợp, nhưng không quyết định tốc độ của GMRES. Với một ma trận không chuẩn tắc, bạn sẽ tính thông tin nào trước, và nó tốn bao nhiêu?
- GMRES tối ưu nhưng chi phí của nó tăng theo $k$, còn BiCGSTAB rẻ nhưng không có cực tiểu. Khi nào bạn sẽ trả giá cho tính tối ưu?
