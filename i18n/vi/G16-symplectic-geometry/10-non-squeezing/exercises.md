---
title: "Bài tập"
source: content/G16-symplectic-geometry/10-non-squeezing/exercises.md
source_hash: "e940bfa9"
translator: agent
reviewed_by: ""
---

::: exercise exr:nsqz-diagonal {level=1}
Cho $0 < \varepsilon < 1$. Tìm mọi $a, b > 0$ sao cho ánh xạ tuyến tính có ma trận $\operatorname{diag}(a, a, b, b)$ trong các tọa độ $(q_1, p_1, q_2, p_2)$ có định thức $1$ và đặt $B^4(1)$ vào trong $Z(\varepsilon)$. Trục dài nhất của ảnh dài ít nhất là bao nhiêu? Trong các ánh xạ có $ab = 1$, những ánh xạ nào là symplectic?
:::

::: exercise exr:nsqz-sharp {level=1}
Chứng tỏ rằng, không dùng @thm:nsqz-gromov, một hình cầu $B(c, r)$ có tâm $c$ nằm trong $Z(R)$ khi và chỉ khi $r \le R - |c_1|$.
:::

::: exercise exr:nsqz-action {level=1}
Cho $n = 1$, $a > 0$, $k \in \mathbb{Z}$ và $x(t) = ae^{-2\pi ikt}$. Tính $\int_x\lambda$, $\lVert x \rVert$, và $\Phi(x)$ với $K = \pi|z|^2$. Với $k$ nào thì $x$ là một quỹ đạo của $K$? Chu kỳ nhỏ nhất của $x$ là bao nhiêu?
:::

::: exercise exr:nsqz-strip {level=1}
Cho $n = 1$ và $\varepsilon > 0$. Hãy đặt đĩa $B^2(r)$ vào trong dải $\{ |q| < \varepsilon \}$ bằng một ánh xạ tuyến tính giữ nguyên diện tích. Vì sao điều này không mâu thuẫn với @thm:nsqz-gromov?
:::

::: exercise exr:nsqz-ellipsoid {level=1}
Chứng tỏ rằng ellipsoid $E(a, b)$ của @eq:slin-ellipsoid có một phép nhúng symplectic vào $Z(1)$ khi và chỉ khi $\min(a, b) \le \pi$.
:::

::: exercise exr:nsqz-product {level=2}
Cho $n \ge 2$ và $r, R > 0$.

1. Chứng tỏ rằng $\{ |z_2|^2 + \dots + |z_n|^2 < r^2 \}$ có một phép nhúng symplectic vào $Z(R)$ khi và chỉ khi $r \le R$.
2. Chứng tỏ rằng $\{ q_1^2 + q_2^2 < r^2 \}$ không có phép nhúng symplectic nào vào $Z(R)$ với bất kỳ $R$ nào.
:::

::: exercise exr:nsqz-polydisc {level=2}
Cho $P = \{ \pi|z_1|^2 < 1, \ \pi|z_2|^2 < 1 \}$ trong $\mathbb{R}^4$.

1. Giả sử $P$ có một phép nhúng symplectic vào $B^4(r)$. Cận nào cho $\pi r^2$ đến từ thể tích, và cận nào đến từ @thm:nsqz-gromov? Với những $r$ nào thì $P \subseteq B^4(r)$? Ekeland và Hofer đã chứng minh rằng không thể có hình cầu nào nhỏ hơn [@ekelandhofer1990].
2. Trả lời hai câu hỏi đầu cho một phép nhúng symplectic của $B^4(r)$ vào $P$. Cận nào là tốt nhất?
:::

::: exercise exr:nsqz-weights {level=2}
Với $s \ge 2$, cho $W_s = \sum_{k + l = s}\frac1{kl}$ với $k, l \ge 1$, tức là thừa số thứ nhất trong chứng minh của @lem:nsqz-l4. Chứng tỏ rằng $W_2 = W_3 = 1$, rằng $W_{s + 1} < W_s$ với $s \ge 3$, và rằng $W_s \to 0$.
:::

::: exercise exr:nsqz-slow {level=2}
Cho $0 < m < \pi$. Tìm một hàm trơn $H$ có giá compact nằm trong $Z(1)$, với $0 \le H \le m$ và với $H = m$ ở gần $0$, mà không có quỹ đạo nào có chu kỳ $1$ ngoài các quỹ đạo hằng.
:::

::: exercise exr:nsqz-gradient {level=2}
Cho $K = (\pi + \varepsilon)|z|^2$ trên $\mathbb{R}^{2n}$ với $0 < \varepsilon < \pi$. Tính $\nabla\Phi_N$. Với những $k$ nào thì $\Phi_N$ dương trên mọi vòng $x_ke^{-2\pi ikt}$ có $x_k \ne 0$, và với những $k$ nào thì nó âm trên các vòng đó? Tìm số chiều của tổng các không gian này trong cả hai trường hợp.
:::

::: exercise exr:nsqz-outside-orbits {level=2}
Cho $f$ là một hàm trơn một biến, và cho $q$ là dạng @eq:nsqz-q. Với $x(0) \ne 0$, đặt $q_0 = q(x(0))$. Chứng tỏ rằng quỹ đạo của $f(q)$ đi qua $x(0)$ có chu kỳ $1$ khi và chỉ khi $f'(q_0)\mu_j$ là một bội của $\pi$ với mỗi $j$ có $x_j(0) \ne 0$. Chứng tỏ rằng tác dụng của nó là $f'(q_0)q_0 - f(q_0)$. Tìm mọi $q_0$ và các tác dụng với $n = 2$, $f(s) = s^2$ và $M = 2$.
:::

::: exercise exr:nsqz-reverse {level=2}
Với một vòng $x$, cho $y(t) = x(-t)$ và $w(t) = \overline{x(-t)}$. Các ánh xạ $x \mapsto y$ và $x \mapsto w$ làm gì với $E_N^+$, với chuẩn @eq:nsqz-norm và với $\int_x\lambda$? Vòng $w$ thỏa mãn phương trình nào, nếu $x' = X_K(x)$?
:::

::: exercise exr:nsqz-translate {level=2}
Cho $\varphi$ là một phép nhúng symplectic của một lân cận mở của hình cầu *đóng* $|z| \le r$ trong $\mathbb{R}^{2n}$, và cho $\varphi(\{ |z| \le r \}) \subset Z(R)$. Chứng tỏ rằng $r < R$.
:::

::: exercise exr:nsqz-planes {level=3}
Cho $n \ge 2$ và $u, v \in \mathbb{R}^{2n}$, và cho $T(x) = (\langle u, x\rangle, \langle v, x\rangle) \in \mathbb{R}^2$.

1. Cho $u$ và $v$ là các vectơ đơn vị của $q_1$ và $q_2$, và cho $\varepsilon > 0$. Tìm một ánh xạ symplectic tuyến tính $A$ sao cho $T(A(B^{2n}(1)))$ có diện tích nhỏ hơn $\varepsilon$.
2. Chứng tỏ rằng diện tích của $T(A(B^{2n}(1)))$ ít nhất là $\pi|\omega_0(u, v)|$ với mọi $u$, $v$ và mỗi ánh xạ symplectic tuyến tính $A$.
:::

::: exercise exr:nsqz-winding {level=3}
Đây là lập luận móc nối cho @fig:nsqz-linking. Trong $\mathbb{R}^3$ với các tọa độ $(y, s, u)$, cho $\Gamma = \{ y = 0, \ s^2 + u^2 = 1 \}$ và $\Sigma = \{ u = 0, \ |y| \le 2, \ 0 \le s \le 2 \}$. Cho $\psi_\sigma \colon \Sigma \to \mathbb{R}^3$ liên tục theo $(\sigma, x)$ với $0 \le \sigma \le 1$, và cho $\psi_0(x) = x$. Giả sử $\psi_\sigma(\partial\Sigma)$ không cắt $\Gamma$, với mỗi $\sigma$. Chứng tỏ rằng $\psi_1(\Sigma)$ cắt $\Gamma$. Chỉ dùng bậc của các vòng trên đường tròn (@def:fgrp-loop-degree). Cho một ví dụ mà kết luận sai khi không có điều kiện trên $\partial\Sigma$.
:::

::: exercise exr:nsqz-sphere-cylinder {level=4 source=gromov1985}
Cho $n \ge 2$, và cho $S^2$ là mặt cầu tròn có diện tích $a$ cùng với dạng diện tích của nó. Chứng tỏ rằng $B^{2n}(r)$ có một phép nhúng symplectic vào $S^2 \times \mathbb{R}^{2n - 2}$ khi và chỉ khi $\pi r^2 \le a$. Bạn có thể dùng @thm:jhol-spheres-exist, một định lý đã được phát biểu. Vì sao @thm:nsqz-gromov không cho ngay kết quả này?
:::

::: exercise exr:nsqz-compute {level=3 compute=true}
Cho $n = 1$ và $h(t) = \frac{\chi(t)}{\chi(t) + \chi(1 - t)}$, với $\chi(t) = e^{-1/t}$ khi $t > 0$ và $\chi = 0$ khi $t \le 0$. Với $c \in [0, \frac15]$, cho $w = |z|^2(1 + cq)$, và cho $H = 4\bigl(1 - h(\frac{w - .1}{.6})\bigr)$ với $|z| < 1$ và $H = 0$ ở những chỗ khác. Đặt $K = 4 - H$. Tìm một điểm tới hạn của $\Phi_8$ có giá trị dương với $c = \frac15$. Bắt đầu với giá trị lớn nhất của $\Phi(se)$ với $c = 0$, và đi đến $c = \frac15$ trong sáu bước bằng phương pháp Newton. Tính các tích phân với $64$ mẫu. Kiểm tra kết quả bằng một nghiệm số của $x' = X_K(x)$.
:::

::: exercise exr:nsqz-lean {level=2 lean=true}
Chứng minh bất đẳng thức có trọng số @eq:nsqz-weighted-cs trong Lean cho các số thực. Chỉ số $k$ của văn bản là `p.1 + 1`.

```lean
open Finset in
example (s : ℕ) (a : ℕ → ℝ) :
    (∑ p ∈ antidiagonal s, a p.1 * a p.2) ^ 2 ≤
      (∑ p ∈ antidiagonal s, 1 / (((p.1 : ℝ) + 1) * (p.2 + 1))) *
        ∑ p ∈ antidiagonal s,
          ((p.1 : ℝ) + 1) * (p.2 + 1) * (a p.1 ^ 2 * a p.2 ^ 2) := by
  sorry
```
:::
