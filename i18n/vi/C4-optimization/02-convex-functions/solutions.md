---
title: "Lời giải"
source: content/C4-optimization/02-convex-functions/solutions.md
source_hash: "1ba83ab3"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cvxf-definition
Có: nó là cực đại của ba hàm afin, và mỗi hàm afin là lồi. Tập mức dưới của nó tại 0 là $\{ (x, y) : x + y \le 0 , \ 2x - y \le 0 \}$, phần của mặt phẳng với $2x \le y \le -x$. Đó là giao của hai nửa mặt phẳng, nên nó lồi, như mọi tập mức dưới của một hàm lồi.
:::

::: answer chk:cvxf-operations
Chuẩn $\lVert x \rVert$ lồi và $1 - x_1$ là afin, nên cực đại của chúng lồi theo @prop:cvxf-supremum. Ánh xạ $x \mapsto x_1 + x_2$ tuyến tính và $t \mapsto t^2$ lồi, nên $(x_1 + x_2)^2$ lồi theo phép thế afin của @prop:cvxf-operations. Tổng của hai hàm lồi là lồi.
:::

::: answer chk:cvxf-first-order
Ma trận Hesse là ma trận với các hàng $(2, 1)$ và $(1, 2)$, có các giá trị riêng $1$ và $3$. Nó xác định dương, nên $f$ lồi ngặt. Gradient $(2x + y - 3, \ x + 2y)$ bằng không tại $(2, -1)$, và $f(2, -1) = 4 - 2 + 1 - 6 = -3$ là giá trị cực tiểu.
:::

::: answer chk:cvxf-strong-smooth
Ma trận Hesse có các hàng $(4, 2)$ và $(2, 4)$ và các giá trị riêng $2$ và $6$. Vậy $\mu = 2$, $L = 6$ và $\kappa = 3$. Tại $x = (1, 0)$, $f(x) = 2$ và $\nabla f(x) = (4, 2)$. Bổ đề giảm nói rằng $f(0, 0) \le 2 + \langle (4, 2), (-1, 0) \rangle + 3 \cdot 1 = 1$, và quả thật $f(0, 0) = 0$.
:::

::: answer chk:cvxf-subgradients
Với $\lvert x \rvert + x^2$, quy tắc 2 của @prop:cvxf-subdifferential-rules cho $\partial f(0) = [-1, 1] + \{ 0 \} = [-1, 1]$. Với $\max(x, 2x, 0)$, cả ba hàm bằng $0$ tại $0$, nên theo quy tắc 3, $\partial f(0)$ là bao lồi của $\{ 1, 2, 0 \}$, tức khoảng $[0, 2]$. Cả hai đều chứa $0$, nên $0$ là điểm cực tiểu của cả hai hàm. Với hàm thứ hai, mọi $x \le 0$ là điểm cực tiểu.
:::

::: answer chk:cvxf-conjugate
Với $\lvert x \rvert$, liên hợp bằng $0$ trên $[-1, 1]$ và $+\infty$ bên ngoài, theo mục 5 của @sec:cvxf-conjugate. Với $-\log x$, hàm $yx + \log x$ không bị chặn khi $y \ge 0$. Với $y < 0$, cực đại của nó nằm tại $x = -1/y$, nên $f^*(y) = -1 - \log(-y)$. Tại $x = 2$, $y = -1$: $f(2) + f^*(-1) = -\log 2 - 1 \approx -1.693$, không nhỏ hơn $\langle 2, -1 \rangle = -2$.
:::

::: answer chk:cvxf-quasiconvex
Không. Các điểm $(1, 0)$ và $(0, 1)$ nằm trong tập mức dưới tại 0, nhưng trung điểm của chúng có $f = \frac14$. Trên góc phần tư nó cũng không tựa lồi: $(4, \frac14)$ và $(\frac14, 4)$ có $f = 1$, và trung điểm của chúng có $f = 2.125^2 > 1$. Nó lõm loga ở đó, vì $\log f = \log x_1 + \log x_2$ lõm.
:::

## Bài tập

::: solution exr:cvxf-normal-cone
1. $g \in \partial \iota_C(x)$ nghĩa là $\iota_C(y) \ge \langle g, y - x \rangle$ với mọi $y$. Với $y \notin C$ điều này đúng, và với $y \in C$ nó nói rằng $\langle g, y - x \rangle \le 0$. Với mỗi $y$, tập các $g$ như vậy là một nửa không gian đóng qua 0, nên giao của chúng là một nón lồi đóng.
2. Tại tâm, $\{ 0 \}$. Tại $(1, \frac12)$, tia $\{ (t, 0) : t \ge 0 \}$. Tại $(1, 1)$, góc phần tư $\{ (s, t) : s, t \ge 0 \}$.
3. Tia $\{ t x : t \ge 0 \}$: theo bất đẳng thức Cauchy-Schwarz, $\langle g, y - x \rangle \le 0$ với mọi $y$ trong hình tròn khi và chỉ khi $g$ là một bội không âm của $x$.
:::

::: solution exr:cvxf-quasiconvex-line
Trên $\mathbb{R}$, các tập lồi là các khoảng. Nếu $f$ có một trong ba dạng và $s < t < u$ thì $f(t) \le \max(f(s), f(u))$, nên mỗi tập mức dưới là một khoảng. Ngược lại, cho $f$ tựa lồi và cho $c$ là một điểm cực tiểu của $f$ trên một đoạn $[a, b]$. Nếu $f$ không phải là không tăng trên $[a, c]$ thì sẽ có $s < t \le c$ với $f(s) < f(t)$; khi đó $s$ và $c$ nằm trong tập mức dưới tại $\max(f(s), f(c)) < f(t)$ nhưng $t$ thì không, điều này không thể xảy ra. Tương tự, $f$ không giảm trên $[c, b]$. Bây giờ cho $c_k$ cực tiểu hóa $f$ trên $[-k, k]$. Nếu một dãy con hội tụ về $c$ thì $f$ không tăng trên $[-k, c_k]$ và không giảm trên $[c_k, k]$ với các $k$ đó, và theo tính liên tục, $f$ giảm cho đến $c$ và tăng sau $c$. Nếu $c_k \to +\infty$ thì $f$ không tăng trên $[-k, c_k]$ với mọi $k$ lớn, nên $f$ đơn điệu; trường hợp $c_k \to -\infty$ tương tự.
:::

::: solution exr:cvxf-monotone-convex
Đặt $z_t = x + t(y - x)$. Với $s < t$, $\varphi'(t) - \varphi'(s) = \langle \nabla f(z_t) - \nabla f(z_s), y - x \rangle = \frac{1}{t - s} \langle \nabla f(z_t) - \nabla f(z_s), z_t - z_s \rangle \ge 0$. Vậy $\varphi$ lồi với mỗi đường thẳng, và khi đó $f$ lồi: bất đẳng thức của tính lồi cho $x, y$ chính là bất đẳng thức của $\varphi$ tại $0$ và $1$.
:::

::: solution exr:cvxf-logistic
1. $\nabla \ell(x) = -b \sigma(-u) a$, vì $\frac{d}{du} \log(1 + e^{-u}) = -\sigma(-u)$. Lấy đạo hàm lần nữa, với $\sigma' = \sigma (1 - \sigma)$ và $b^2 = 1$, ta được $\sigma(-u)(1 - \sigma(-u)) a a^{\mathsf T} = \sigma(u) \sigma(-u) a a^{\mathsf T}$.
2. Thừa số $p(1 - p)$ với $p = \sigma(u)$ nằm trong $(0, \frac14]$, và $a a^{\mathsf T}$ có các giá trị riêng $\lVert a \rVert^2$ và 0. Vậy $0 \preceq \nabla^2 \ell \preceq \frac14 \lVert a \rVert^2 I$, và @prop:cvxf-hessian-bounds cho $L = \frac14 \lVert a \rVert^2$. Tại $x = 0$ cận đạt được, nên không có $L$ nhỏ hơn nào dùng được.
3. Với $n \ge 2$, ma trận Hesse có giá trị riêng $0$ theo các hướng trực giao với $a$. Với $n = 1$, $\sigma(u) \sigma(-u) \to 0$ khi $u \to \infty$. Trong cả hai trường hợp, không có $\mu > 0$ nào chặn dưới ma trận Hesse. Với số hạng ridge, $\mu = \lambda$ và $L = \frac14 \lVert a \rVert^2 + \lambda$.
:::

::: solution exr:cvxf-self-conjugate
Với $y = x$, @eq:cvxf-fenchel-young cho $2 f(x) \ge \lVert x \rVert^2$, nên $f \ge q$ với $q = \frac12 \lVert \cdot \rVert^2$. Nếu $g \le h$ thì $\langle y, x \rangle - h(x) \le \langle y, x \rangle - g(x)$, nên $h^* \le g^*$. Do đó $f = f^* \le q^* = q$, và $f = q$.
:::

::: solution exr:cvxf-norm-conjugate
1. Nếu $\lVert y \rVert_* \le 1$ thì $\langle y, x \rangle \le \lVert x \rVert$ với mọi $x$, nên cận trên đúng bằng $0$, đạt tại $x = 0$. Nếu $\lVert y \rVert_* > 1$ thì có $x$ với $\lVert x \rVert \le 1$ và $\langle y, x \rangle > 1$. Khi đó $\langle y, tx \rangle - \lVert tx \rVert \ge t (\langle y, x \rangle - 1) \to \infty$.
2. Một hàm tuyến tính trên quả cầu đơn vị của $\lVert \cdot \rVert_1$ đạt cực đại tại một đỉnh $\pm e_i$, nên chuẩn đối ngẫu là $\max_i \lvert y_i \rvert$. Với chuẩn Euclid, bất đẳng thức Cauchy-Schwarz cho $\langle y, x \rangle \le \lVert y \rVert$, với dấu bằng tại $x = y / \lVert y \rVert$.
3. Viết $x$ thành $r u$ với $r \ge 0$ và $\lVert u \rVert_1 = 1$. Khi đó $\sup_x (\langle y, x \rangle - \frac12 \lVert x \rVert_1^2) = \sup_{r \ge 0} (r \lVert y \rVert_\infty - \frac12 r^2) = \frac12 \lVert y \rVert_\infty^2$.
:::

::: solution exr:cvxf-subdifferential-sum
Với $g_i \in \partial f_i(x)$, cộng hai bất đẳng thức @eq:cvxf-subgradient. Với $g \in \partial f_1(Ax + b)$, $f_1(Ay + b) \ge f_1(Ax + b) + \langle g, A(y - x) \rangle = h(x) + \langle A^{\mathsf T} g, y - x \rangle$. Với cực đại $f$, nếu $g_i \in \partial f_i(x)$ thì $f(y) \ge f_i(y) \ge f(x) + \langle g_i, y - x \rangle$, vì $f_i(x) = f(x)$. Tổ hợp hai bất đẳng thức với các trọng số $1 - t$ và $t$. Vì cả hai dưới vi phân đều lồi, các tổ hợp này tạo thành toàn bộ bao lồi.
:::

::: solution exr:cvxf-linear-fractional
Với $x \in P$, cặp $s = 1/(c^{\mathsf T} x + d) > 0$ và $z = sx$ thỏa mãn $Gz = s Gx \le hs$ và $c^{\mathsf T} z + ds = 1$, và $a^{\mathsf T} z + bs$ là giá trị của tỉ số tại $x$. Ngược lại, cho $(z, s)$ chấp nhận được. Nếu $s > 0$ thì $x = z / s$ thuộc $P$ và cho cùng giá trị. Nếu $s = 0$ thì $Gz \le 0$ và $c^{\mathsf T} z = 1$, nên $z \ne 0$ và $x + tz \in P$ với mọi $x \in P$ và $t \ge 0$; điều này không thể xảy ra với $P$ bị chặn. Vậy hai bài toán có cùng các giá trị.
:::

::: solution exr:cvxf-legendre-compute
1. Sai số lớn nhất cỡ $5 \cdot 10^{-5}$, gần $y = \pm 4$. Điểm cực đại $x^* = \operatorname{sign}(y) \sqrt{\lvert y \rvert}$ của $yx - f(x)$ cách lưới không quá $h/2$, với $h = 0.01$, nên sai số không vượt quá $\frac12 f''(x^*) (h/2)^2 = \lvert x^* \rvert h^2 / 4$, lớn nhất tại $\lvert x^* \rvert = 2$.
2. Song liên hợp là bao lồi của $\cos$ trên $[0, 4\pi]$. Nó bằng $-1$ trên $[\pi, 3\pi]$, và trên $[0, \pi]$ nó là đường thẳng từ $(0, 1)$ tiếp xúc với đồ thị tại nghiệm $x_0 \approx 2.331$ của $1 - \cos x = x \sin x$, tiếp theo là chính $\cos$. Hai hàm trùng nhau trên $[x_0, \pi]$, trên $[3\pi, 4\pi - x_0]$ với $4\pi - x_0 \approx 10.235$, và tại hai đầu mút $0$ và $4\pi$.
:::

::: solution exr:cvxf-lean-convex
```lean
import Mathlib

theorem convexOn_sq_add_norm :
    ConvexOn ℝ Set.univ (fun x : ℝ => x ^ 2 + ‖x‖) :=
  (Even.convexOn_pow even_two).add convexOn_univ_norm
```

`Even.convexOn_pow` nói rằng $x^n$ lồi trên $\mathbb{R}$ với $n$ chẵn, `convexOn_univ_norm` nói rằng một chuẩn là lồi, và `ConvexOn.add` nói rằng tổng của hai hàm lồi là lồi.
:::

::: solution exr:cvxf-first-order-proof
1. Bất đẳng thức ngặt cho $f(x) > f(z) + \langle \nabla f(z), x - z \rangle$ và $f(y) > f(z) + \langle \nabla f(z), y - z \rangle$. Tổng có trọng số là $(1 - t) f(x) + t f(y) > f(z) + \langle \nabla f(z), (1 - t) x + t y - z \rangle = f(z)$.
2. Phần 1 của định lý cho $f(m) \ge f(x) + \frac12 \langle \nabla f(x), y - x \rangle$. Cùng với $f(m) < \frac12 f(x) + \frac12 f(y)$, điều này cho $f(y) > f(x) + \langle \nabla f(x), y - x \rangle$.
3. Với $x \ne y$, $y^4 - x^4 - 4x^3 (y - x) = (y - x)^2 (y^2 + 2xy + 3x^2)$, và $y^2 + 2xy + 3x^2 = (y + x)^2 + 2x^2 > 0$ trừ khi $x = y = 0$. Vậy bất đẳng thức ngặt của phần 2 đúng, và $x^4$ lồi ngặt, dù $f''(0) = 0$. Một ma trận Hesse xác định dương là đủ cho tính lồi ngặt nhưng không cần thiết.
:::

::: solution exr:cvxf-continuity-proof
Bước 1. Mỗi điểm của đa diện chéo $S$ với các đỉnh $x \pm \delta e_i$ là một tổ hợp lồi của các đỉnh, nên theo bất đẳng thức Jensen, $f \le M$ trên $S$, với $M$ là giá trị lớn nhất tại một đỉnh. Nó chứa quả cầu $B(x, \delta / \sqrt{n})$; lấy $2r = \delta / \sqrt{n}$. Bước 2. Với $\lVert h \rVert < 2r$, $f(x) \le \frac12 f(x + h) + \frac12 f(x - h)$, nên $f(x + h) \ge 2 f(x) - M$. Vậy $\lvert f \rvert$ bị chặn trên $B(x, 2r)$, và $f$ biến thiên không quá $2(M - f(x))$ ở đó. Bước 3. Điểm $w$ nằm trong $B(x, 2r)$, và $z = (1 - \theta) y + \theta w$ với $\theta = \lVert z - y \rVert / (\lVert z - y \rVert + r)$. Tính lồi cho $f(z) - f(y) \le \theta (f(w) - f(y)) \le \frac{\lVert z - y \rVert}{r} \cdot 2 (M - f(x))$. Đổi chỗ $y$ và $z$ ta được cận Lipschitz.
:::

::: solution exr:cvxf-cocoercive-proof
1. $g$ khác $f$ một hàm tuyến tính, nên nó lồi và L-trơn với $\nabla g(z) = \nabla f(z) - \nabla f(x)$, bằng không tại $z = x$. Theo @thm:cvxf-first-order, $x$ cực tiểu hóa $g$.
2. Theo @eq:cvxf-sufficient-decrease cho $g$ tại $y$, $g(x) \le g\big(y - \frac1L \nabla g(y)\big) \le g(y) - \frac{1}{2L} \lVert \nabla f(y) - \nabla f(x) \rVert^2$. Viết ra $g(x)$ và $g(y)$.
3. Làm tương tự khi đổi chỗ $x$ và $y$ ta được $f(y) \le f(x) - \langle \nabla f(y), x - y \rangle - \frac{1}{2L} \lVert \nabla f(x) - \nabla f(y) \rVert^2$. Tổng của hai bất đẳng thức là @eq:cvxf-cocoercive.
:::

::: solution exr:cvxf-fenchel-history
1. Với $y$ cố định, hàm $xy - f(x)$ lõm ngặt với đạo hàm $y - f'(x)$, bằng không tại $x = (f')^{-1}(y)$. Vậy $g(y) = f^*(y)$. Vì $f'' > 0$, hàm ngược $x(y)$ khả vi. Lấy đạo hàm $g(y) = x(y) y - f(x(y))$ ta được $g'(y) = x(y) + (y - f'(x(y))) x'(y) = x(y)$. Vậy $g' = (f')^{-1}$, và phép biến đổi của $g$ là $f$, theo cùng phép tính đó hoặc theo @thm:cvxf-biconjugate.
2. $L'(v) = mv = p$, nên $v = p/m$ và $H(p) = pv - \frac12 m v^2 = \frac{p^2}{2m}$, tức động năng.
:::
