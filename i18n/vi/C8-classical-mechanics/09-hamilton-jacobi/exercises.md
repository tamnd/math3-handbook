---
title: "Bài tập"
source: content/C8-classical-mechanics/09-hamilton-jacobi/exercises.md
source_hash: "0ddd987a"
translator: agent
reviewed_by: ""
---

::: exercise exr:hjac-identity {level=1}
Chứng tỏ rằng $S = \sum_i q^iP_i$ sinh ra ánh xạ đồng nhất. $S = \sum_i (q^i + a^i)P_i$ sinh ra ánh xạ nào với một hằng số $a$?
:::

::: exercise exr:hjac-swap {level=1}
Với $n = 1$, chứng tỏ rằng $S_1(q, Q) = qQ$ sinh ra $(q, p) \mapsto (p, -q)$. Ánh xạ này có những loại nào trong bốn loại?
:::

::: exercise exr:hjac-free {level=1}
Viết phương trình @eq:hjac-time cho một hạt tự do có khối lượng $m$ trong $\mathbb{R}^n$. Chứng tỏ rằng $S = m\lvert q - P \rvert^2/(2t)$ là một tích phân đầy đủ với $t > 0$. Ở đây $P$ và $Q$ có nghĩa gì?
:::

::: exercise exr:hjac-generating {level=2}
Chứng minh @prop:hjac-generating. Viết ánh xạ thành $\beta \circ \alpha^{-1}$ với $\alpha(q, P) = (q, \partial S/\partial q)$ và $\beta(q, P) = (\partial S/\partial P, P)$.
:::

::: exercise exr:hjac-oscillator {level=2}
Trong @ex:hjac-oscillator hãy lấy tham số $I = E/\nu$ thay cho $E$. Tìm $S(q, I)$, vị trí mới và $K(I)$. So sánh với @ex:cano-polar khi $\nu = 1$.
:::

::: exercise exr:hjac-falling {level=2}
Một khối lượng đơn vị chuyển động trong mặt phẳng với $U = by$, $b > 0$. Tìm một tích phân đầy đủ với các tham số $P_1 = p_x$ và $E$. Dùng định lý Jacobi chứng tỏ rằng quỹ đạo là một parabol nếu $P_1 \ne 0$.
:::

::: exercise exr:hjac-central {level=2}
1. Dẫn ra phương trình thứ hai trong @eq:hjac-central-motion từ $r' = w_r/m$ và $\theta' = M/(mr^2)$.
2. Trong @eq:hjac-kepler-s cho $\psi \in (-\frac\pi2, \frac\pi2)$ là góc tính từ điểm nút, nên $\cos\vartheta = \sin\iota\sin\psi$. Chứng tỏ rằng tích phân theo $\vartheta$ có các đạo hàm $\psi$ theo $M$ và $-(\varphi - h)$ theo $M_3$.
:::

::: exercise exr:hjac-running {level=2}
Tính $E$, $a$, $\Lambda$ và $\ell'$ với $m = k = 1$, $\mathbf{x} = (1, 0, 0)$ và $\mathbf{p} = (0, 1.2, 0)$. Tại thời điểm nào $\ell = \pi/2$ lần đầu tiên? Khi đó vật đã đi được một phần tư vòng quanh tâm chưa?
:::

::: exercise exr:hjac-compute {level=2 compute=true}
Chạy @alg:hjac-quadrature cho quỹ đạo xuyên suốt với $s_1 = \pi$ và $N = 1, 2, 4, 8$. So sánh $2t$ với chu kỳ và $2\theta$ với $2\pi$. Tại sao $t$ đã chính xác ngay với $N = 1$?
:::

::: exercise exr:hjac-lean {level=2 lean=true}
Chứng minh trong Lean rằng $S(x) = \int_0^xf(s)\,ds$ có đạo hàm $f(x)$ nếu $f$ liên tục.

```lean
example (f : ℝ → ℝ) (hf : Continuous f) (x : ℝ) :
    HasDerivAt (fun u => ∫ s in (0 : ℝ)..u, f s) (f x) x := by
  sorry
```
:::

::: lean exr:hjac-lean
:::

::: exercise exr:hjac-time {level=3}
Chứng minh @prop:hjac-time. Dùng $(q, P, t)$ làm tọa độ, lấy $d$ của $dS$, và đặc trưng các nghiệm bằng dạng $\sum_i dq^i \wedge dp_i + dH \wedge dt$.
:::

::: exercise exr:hjac-jacobi {level=3}
Chứng minh @thm:hjac-jacobi. Với phần 1, lấy đạo hàm của @eq:hjac-jacobi theo $t$, và của @eq:hjac-time theo $P_i$ và theo $q^i$.
:::

::: exercise exr:hjac-principal-function {level=3}
Chứng minh @thm:hjac-principal-function.
:::

::: exercise exr:hjac-turning {level=3}
Chứng minh @lem:hjac-turning. Viết $g = (r - \rho)h$ với một hàm trơn $h$, và đặt $s = \rho + y^2$.
:::

::: exercise exr:hjac-two-centers {level=3}
Chứng minh @prop:hjac-two-centers. Với các phần 1 và 2, dùng $x + iy = c\cosh(\xi + i\eta)$. Với phần 3, trước hết hãy chứng tỏ rằng $\{F, H\} = 0$ trong trường hợp 2 của @prop:hjac-separation, với $F = -(A_1 - HB_1)$.
:::

::: exercise exr:hjac-parabolic {level=3}
Một khối lượng đơn vị chuyển động trong mặt phẳng với $U = -k/r + bx$. Tách biến phương trình Hamilton-Jacobi trong các tọa độ @eq:hjac-parabolic. Chứng tỏ rằng $p_yM - kx/r - \frac12by^2$ không đổi, với $M = xp_y - yp_x$.
:::

::: exercise exr:hjac-optics {level=4 source=hamilton1834}
Phương pháp của Hamilton xét hai đầu của một tia như nhau [@hamilton1834], [@hamilton1835]. Cho $W(q_0, q, E)$ là hàm đặc trưng của một khối lượng $m$ trong $\mathbb{R}^3$, xem như một hàm của cả hai đầu.

1. Chứng tỏ rằng $dW = p\,dq - p_0\,dq_0 + t\,dE$, và viết hai phương trình đạo hàm riêng cho $W$.
2. Trong một môi trường có chiết suất $\mathsf{n}(q)$ các tia sáng là các đường cong dừng của $\int\mathsf{n}\,d\lvert q \rvert$ (nguyên lý Fermat). Với chiết suất nào thì chúng là các quỹ đạo có năng lượng $E$?
3. Cho $m = 1$, $U = by$, $\rho = \lvert q - q_0 \rvert$ và $s = 2E - b(y + y_0) > b\rho$. Chứng tỏ rằng
$$ W = \frac{(s + b\rho)^{3/2} - (s - b\rho)^{3/2}}{3b} $$
là nghiệm của cả hai phương trình.
:::

::: exercise exr:hjac-ellipsoid {level=4 source=jacobi1866}
Cho $a_1 > a_2 > a_3 > 0$. Trên ellipsoid $\sum x_i^2/a_i = 1$ lấy một điểm với mọi $x_i \ne 0$.

1. Chứng tỏ rằng $\sum x_i^2/(a_i - \mu) = 1$ có các nghiệm $0$, $\mu_1 \in (a_3, a_2)$ và $\mu_2 \in (a_2, a_1)$, và tìm $x_i^2$ từ $\mu_1$, $\mu_2$.
2. Chứng tỏ rằng $\mu_1$, $\mu_2$ là các tọa độ trực giao. Với $A(\mu) = -4\prod_i(a_i - \mu)/\mu$, chứng tỏ rằng một khối lượng đơn vị tự do trên ellipsoid có
$$ H = \frac{A(\mu_1)p_1^2 - A(\mu_2)p_2^2}{2(\mu_2 - \mu_1)} . $$
3. Tách biến phương trình Hamilton-Jacobi, và nhờ đó tìm các đường trắc địa bằng các tích phân.
:::
