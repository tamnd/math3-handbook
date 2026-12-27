---
title: "Bài tập"
source: content/G16-symplectic-geometry/09-holomorphic-curves/exercises.md
source_hash: "e07c7fe9"
translator: agent
reviewed_by: ""
---

::: exercise exr:jhol-planes {level=1}
Trong $\mathbb{C}^2$, lấy các mặt phẳng thực sinh bởi các vectơ $(1, 1)$ và $(i, i)$, bởi $(1, 0)$ và $(0, 1)$, và bởi $(1, 0)$ và $(i, 2)$. Mặt phẳng nào trong số đó là đường thẳng phức, và mặt phẳng nào là Lagrange? Tìm giá trị của $\omega_0$ trên một cơ sở trực chuẩn của mỗi mặt phẳng, sai khác dấu.
:::

::: exercise exr:jhol-cube {level=1}
Tìm năng lượng của $\zeta \mapsto \zeta^3$ trên đĩa $|\zeta| < R$, trước hết khi xem nó là một ánh xạ vào $(\mathbb{C}, \omega_0)$, rồi khi xem nó là một ánh xạ vào $\mathbb{C}P^1 = \mathbb{C} \cup \{\infty\}$ với $\omega_{\mathrm{FS}}$. Bạn được gì với $R = 1$ và khi $R \to \infty$?
:::

::: exercise exr:jhol-identity {level=1}
Cho $\Sigma$ là một mặt Riemann liên thông và $u \colon \Sigma \to \mathbb{C}^n$ là một đường cong $J_0$-chỉnh hình không đổi trên một tập mở khác rỗng. Chứng tỏ rằng $u$ không đổi. Suy ra rằng hai đường cong như vậy trên $\Sigma$ bằng nhau nếu chúng trùng nhau trên một tập như thế.
:::

::: exercise exr:jhol-line-ball {level=1}
Cho $L \subset \mathbb{C}^n$ là một đường thẳng phức cách $0$ một khoảng $\delta < r$, không nhất thiết đi qua $0$. Tìm diện tích của $L \cap B^{2n}(r)$. Bất đẳng thức của @thm:jhol-monotonicity đúng với những đường thẳng nào, và vì sao định lý không áp dụng được cho những đường thẳng còn lại?
:::

::: exercise exr:jhol-surface {level=2}
Cho $\Sigma$ là một mặt định hướng với một mêtric Riemann $g$, và cho $J$ là phép quay một góc vuông theo chiều dương.

1. Chứng tỏ rằng $J$ là một cấu trúc hầu phức trơn tương thích với dạng diện tích, và $g_J = g$.
2. Chứng tỏ rằng hai mêtric $g$ và $g'$ cho cùng một $J$ khi và chỉ khi $g' = fg$ với một hàm dương $f$.
:::

::: exercise exr:jhol-s6 {level=2}
Cho $e_1, \dots, e_7$ là cơ sở chính tắc của $\mathbb{R}^7$, với các chỉ số lấy theo modulo $7$. *Tích có hướng* của $\mathbb{R}^7$ là song tuyến tính và phản đối xứng. Với mỗi $k$ và $(a, b, c) = (k, k + 1, k + 3)$, nó có $e_a \times e_b = e_c$, $e_b \times e_c = e_a$ và $e_c \times e_a = e_b$.

1. Chứng tỏ rằng điều này xác định $e_i \times e_j$ với mọi $i \ne j$, và $\langle x \times y, z\rangle$ đổi dấu khi hai đối số đổi chỗ cho nhau.
2. Chứng tỏ rằng $x \times (x \times y) = \langle x, y\rangle x - |x|^2y$.
3. Chứng tỏ rằng $J_xy = x \times y$ là một cấu trúc hầu phức trên $S^6$. Một dạng symplectic có thể thuần hóa nó không?
:::

::: exercise exr:jhol-product {level=2}
Cho $(M_1, J_1)$ và $(M_2, J_2)$ là các đa tạp hầu phức, và $J = J_1 \oplus J_2$ trên $M_1 \times M_2$. Chứng tỏ rằng $u = (u_1, u_2)$ là $J$-chỉnh hình khi và chỉ khi $u_1$ và $u_2$ là chỉnh hình đối với $J_1$ và $J_2$. Chứng tỏ rằng $N_J = 0$ khi và chỉ khi $N_{J_1} = 0$ và $N_{J_2} = 0$.
:::

::: exercise exr:jhol-tensor {level=2}
1. Chứng tỏ rằng $N_J(JX, Y) = -JN_J(X, Y) = N_J(X, JY)$.
2. Cho $J\partial_j = \sum_k J^k_j\,\partial_k$ trong một bản đồ. Biểu diễn $N_J(\partial_i, \partial_j)$ qua các hàm $J^k_j$ và các đạo hàm cấp một của chúng.
3. Cho $M$ có số chiều $4$, và cho $v, w \in T_xM$ độc lập trên $\mathbb{C}$. Chứng tỏ rằng $N_J = 0$ tại $x$ nếu $N_J(v, w) = 0$.
:::

::: exercise exr:jhol-lagrangian {level=2}
Cho $\omega$ thuần hóa $J$ trên một không gian vectơ, và cho $L$ là một không gian con Lagrange. Chứng tỏ rằng $L \cap JL = 0$, nên $L$ không chứa đường thẳng phức nào. Hãy đưa ra một $J$ trên $(\mathbb{R}^4, \omega_0)$ với $J^2 = -1$ sao cho một mặt phẳng Lagrange nào đó là một đường thẳng phức.
:::

::: exercise exr:jhol-coordinates {level=2}
Cho $J$ là một cấu trúc hầu phức ở gần $0$ trong $\mathbb{R}^4 = \mathbb{C}^2$ với $J(0) = J_0$. Với một ánh xạ $u$ vào $\mathbb{C}^2$, đặt $u_\zeta = \frac12(u_s - iu_t)$ và $u_{\bar\zeta} = \frac12(u_s + iu_t)$. Chứng tỏ rằng ở gần $0$ phương trình @eq:jhol-curve là
$$ u_{\bar\zeta} + Q(u)\,\overline{u_\zeta} = 0 $$
với một ma trận phức $2 \times 2$ trơn $Q$ và $Q(0) = 0$. Phương trình là gì khi $Q = 0$?
:::

::: exercise exr:jhol-harmonic {level=2}
Cho $u \colon \Sigma \to \mathbb{C}^n$ là $J_0$-chỉnh hình, và cho $\Delta = \partial_s^2 + \partial_t^2$ trong một bản đồ.

1. Chứng tỏ rằng phần thực và phần ảo của các tọa độ $u_k$ là các hàm điều hòa, tức là $\Delta = 0$ trên chúng, và $\Delta|u|^2 = 4|u_s|^2$.
2. Cho $\Sigma$ liên thông và không có biên, và cho $|u|$ có một cực đại. Chứng tỏ rằng $u$ không đổi.
3. Cho $\Sigma$ compact và liên thông với biên khác rỗng. Chứng tỏ rằng $u(\Sigma)$ nằm trong mỗi hình cầu đóng chứa $u(\partial\Sigma)$.
:::

::: exercise exr:jhol-torus {level=2}
Cho $T = \mathbb{R}^{2n}/L\mathbb{Z}^{2n}$ với dạng $\omega_T$ mà $\omega_0$ cảm sinh, và cho $\omega_T$ thuần hóa $J$. Chứng tỏ rằng mỗi $J$-mặt cầu trong $T$ là hằng. Với $J = J_0$, tìm một đường cong chỉnh hình khác hằng trong $T$ trên một mặt Riemann đóng.
:::

::: exercise exr:jhol-critical {level=3}
Cho $\Sigma$ là một mặt Riemann liên thông, và cho $u \colon \Sigma \to \mathbb{C}^n$ là một đường cong $J_0$-chỉnh hình khác hằng. Chứng tỏ rằng các điểm có $du = 0$ là cô lập. Cũng chứng tỏ rằng $u$ là đơn ánh ở gần một điểm $p$ có $du_p \ne 0$, và đưa ra một ví dụ $u$ đơn ánh có $du = 0$ tại một điểm.
:::

::: exercise exr:jhol-soap {level=3}
Cho $S$ là một mặt định hướng, được nhúng trong hình cầu mở $B^m(r)$ thành một tập con đóng, với $0 \in S$. Với một trường vectơ $X$, đặt $\operatorname{div}_SX = \sum_{i=1}^2 \langle D_{e_i}X, e_i\rangle$, trong đó $e_1, e_2$ là một cơ sở trực chuẩn của $T_xS$. Ta gọi $S$ là *cực tiểu* nếu $\int_S \operatorname{div}_SX \, dA = 0$ với mỗi $X$ trơn có giá compact trong hình cầu.

1. Cho $m = 2n$, và cho $S$ là một đường cong $J_0$-chỉnh hình. Chứng tỏ rằng $S$ là cực tiểu.
2. Cho $S$ là cực tiểu, và cho $a(s)$ là diện tích của $S \cap B^m(s)$. Chứng tỏ rằng $a(s)/s^2$ không giảm, và nó tiến tới $\pi$ khi $s \to 0$. Dùng $X = \varphi(|x|/s)\,x$.
3. So sánh chứng minh này với chứng minh của @thm:jhol-monotonicity.
:::

::: exercise exr:jhol-double-line {level=3}
Cho $u_\varepsilon(\zeta) = [\varepsilon\zeta : \zeta^2 : 1]$ với $\varepsilon > 0$, và $u_\varepsilon(\infty) = [0 : 1 : 0]$.

1. Chứng tỏ rằng $u_\varepsilon$ là một mặt cầu chỉnh hình đơn ánh, và tìm phương trình, năng lượng và giới hạn của nó khi $\varepsilon \to 0$.
2. Chứng tỏ rằng các ánh xạ này hội tụ cùng với mọi đạo hàm trên $S^2$, nên không có bong bóng nào hình thành. Điều gì bị mất đi trong giới hạn?
:::

::: exercise exr:jhol-rational-curves {level=4 source=wendl2010}
Cho $u = [P_0 : P_1 : P_2]$ với các đa thức $P_k$ theo $\zeta$ có bậc nhiều nhất là $d \ge 1$. Chúng không có không điểm chung, và ít nhất một đa thức có bậc $d$.

1. Chứng tỏ rằng $u$ là một mặt cầu chỉnh hình trong $\mathbb{C}P^2$ với năng lượng $d\pi$ và $c_1(u) = 3d$.
2. Đếm số tham số phức của các ánh xạ này, và trừ đi số tham số của các ánh xạ Möbius. So sánh với @eq:jhol-dimension.
3. Một đường cong đi qua một điểm cho trước thỏa mãn một điều kiện phức. Bao nhiêu điểm thì sẽ xác định hữu hạn đường cong bậc $d$? Chứng minh rằng với $d = 1$, hai điểm xác định đúng một đường thẳng. Chứng minh rằng với $d = 2$, năm điểm, trong đó không có ba điểm nào nằm trên một đường thẳng, xác định đúng một đường cônic, và đường cônic này là ảnh của một ánh xạ $u$ như trên.
:::

::: exercise exr:jhol-hyperbola {level=2 compute=true}
Tham số hóa phần của $xy = \varepsilon$ trong hình cầu đơn vị của $(\mathbb{C}^2, \omega_0)$ bằng $x = \zeta$, và dùng $\sigma = \log|\zeta|$. Tính diện tích của nó bằng công thức Simpson với $200$ khoảng theo $\sigma$, với $\varepsilon = 0.1$, $0.01$ và $0.001$. So sánh với một công thức đóng với sai số đến $10^{-6}$. Giới hạn khi $\varepsilon \to 0$ là gì, và mặt nào có diện tích đó?
:::

::: exercise exr:jhol-lean {level=2 lean=true}
Chứng minh bất đẳng thức của @lem:jhol-wirtinger trong $\mathbb{R}^4$ với các tọa độ $(q_1, q_2, p_1, p_2)$, ở dạng bình phương.

```lean
example (v w : Fin 4 → ℝ) :
    (v 0 * w 2 + v 1 * w 3 - v 2 * w 0 - v 3 * w 1) ^ 2 ≤
      (∑ i, v i ^ 2) * (∑ i, w i ^ 2) - (∑ i, v i * w i) ^ 2 := by
  sorry
```
:::
