---
title: Bài tập
source: content/N3-real-analysis/10-arzela-ascoli/exercises.md
source_hash: "909f211b"
translator: agent
reviewed_by: ""
---

::: exercise exr:asc-equicontinuous-or-not {level=1}
Với mỗi họ dưới đây, hãy xác định những điểm mà tại đó họ đồng liên tục, và họ có đồng liên tục đều hay không.

1. Các hàm $f_n(x) = x^n$ trên $[0, \tfrac12]$ với $n \ge 1$.
2. Các hàm $f_n(x) = \sin(nx)$ trên $[0, \pi]$ với $n \ge 1$. Dùng các giá trị của $f_n$ tại $x$, $x \pm \frac{\pi}{2n}$ và $x \pm \frac{\pi}{n}$.
3. Các hàm $f_n(x) = \arctan(nx)$ trên $\mathbb{R}$ với $n \ge 1$.
:::

::: exercise exr:asc-lipschitz-bound {level=1}
1. Chứng minh rằng các hàm $f_c(x) = \sqrt{x + c}$ trên $[0, \infty)$ với $c \ge 1$ có chung một hằng số Lipschitz, và tìm hằng số nhỏ nhất.
2. Chứng minh rằng $|\sqrt{u} - \sqrt{v}| \le \sqrt{|u - v|}$ với $u, v \ge 0$. Suy ra rằng các hàm $\sqrt{x + c}$ trên $[0, 1]$ với $c > 0$ tạo thành một họ đồng liên tục đều, mặc dù chúng không có hằng số Lipschitz chung.
3. Tìm một hằng số Lipschitz cho mọi đa thức $p(x) = \sum_{k = 0}^{d} a_k x^k$ trên $[0, 1]$ với $|a_k| \le 1$.
:::

::: exercise exr:asc-sin-nx {level=1}
1. Chứng minh rằng $\int_0^{2\pi} (\sin nx - \sin mx)^2 \, dx = 2\pi$ với các số nguyên $n \ne m$ và $n, m \ge 1$.
2. Suy ra rằng $\lVert \sin nx - \sin mx \rVert_\infty \ge 1$ trên $[0, 2\pi]$ với $n \ne m$, và không có dãy con nào của $(\sin nx)$ hội tụ đều.
3. Chứng minh rằng tập $\{ \sin nx : n \ge 1 \}$ đóng và bị chặn trong $C[0, 2\pi]$, nhưng không compact.
:::

::: exercise exr:asc-convergent-equicontinuous {level=2}
1. Cho $K$ là một không gian mêtric compact, và cho $f_n \to f$ đều trong $C(K)$. Chứng minh trực tiếp rằng $\{ f_n : n \ge 1 \}$ đồng liên tục đều. Lấy $N$ với $\lVert f_n - f \rVert_\infty < \varepsilon/3$ với $n \ge N$, và xét riêng $f_1, \dots, f_{N-1}$ và $f$.
2. Cho một chứng minh thứ hai bằng @thm:asc-arzela-ascoli, dùng tập $\{ f \} \cup \{ f_n : n \ge 1 \}$.
3. Chứng minh rằng các hàm $f_n(x) = \max(0, 1 - n|x - \tfrac1n|)$ trên $[0, 1]$ hội tụ tới $0$ tại mỗi điểm nhưng không hội tụ đều, và không đồng liên tục tại $0$.
:::

::: exercise exr:asc-unit-ball {level=2}
Cho $B$ là hình cầu đơn vị đóng của $C[0, 1]$.

1. Cho $f_n$ là hàm lều cao $1$ trên $[\frac{1}{n+1}, \frac1n]$, bằng không bên ngoài khoảng này. Chứng minh rằng $\lVert f_n - f_m \rVert_\infty = 1$ với $n \ne m$. Kết luận rằng $B$ không compact.
2. Chứng minh rằng $B$ không đồng liên tục tại $0$, và tìm các điểm mà tại đó nó đồng liên tục.
3. Chứng minh rằng tập các $f \in B$ với $f(0) = 0$ và $|f(x) - f(y)| \le |x - y|$ là compact.
:::

::: exercise exr:asc-sqrt-solutions {level=2}
Cho $y \colon \mathbb{R} \to \mathbb{R}$ là một nghiệm của $y' = \sqrt{|y|}$ với $y(0) = 0$.

1. Chứng minh rằng $y(s) \le y(t)$ với $s \le t$, và tập $Z = \{ t : y(t) = 0 \}$ là một khoảng đóng chứa $0$.
2. Trên một khoảng mà $y > 0$, chứng minh rằng $(2\sqrt{y})' = 1$. Trên một khoảng mà $y < 0$, chứng minh rằng $(2\sqrt{-y})' = -1$.
3. Suy ra rằng $y$ là một trong các hàm @eq:asc-sqrt-solutions, trong đó cho phép $c_1 = -\infty$ hoặc $c_2 = +\infty$.
:::

::: exercise exr:asc-euler-compute {level=2 compute=true}
Dùng gói `examples/N3/peano` hoặc chương trình của riêng bạn.

1. Với $y' = \sqrt{|y|}$ trên $[0, 2]$, $y(0) = 10^{-k}$ và $k = 2, 4, 6, 8, 10, 12$, tính các đa giác Euler với $m = 10 \cdot 2^l$ bước với $l = 0, 4, 11$. So sánh các giá trị cuối với giá trị cuối $(1 + 10^{-k/2})^2$ của nghiệm.
2. Với một $m$ cố định, các giá trị cuối giảm khi $k$ tăng. Giải thích điều này từ các bước đầu của đa giác.
3. Nghiệm nào của $y' = \sqrt{|y|}$, $y(0) = 0$ là giới hạn của các nghiệm xuất phát từ $y(0) = 10^{-k}$ khi $k \to \infty$?
:::

::: exercise exr:asc-pointwise-uniform {level=2}
Cho $K$ là một không gian mêtric compact, và cho $(f_n)$ là một dãy đồng liên tục trong $C(K)$.

1. Giả sử $f_n \to f$ tại mỗi điểm của $K$. Chứng minh trực tiếp từ định nghĩa rằng $f$ liên tục.
2. Chứng minh rằng không thể bỏ giả thiết đồng liên tục trong @lem:asc-dense-convergence, bằng các hàm lều của @exr:asc-convergent-equicontinuous.
3. Chứng minh rằng các hàm $f_n(x) = \arctan(x - n)$ trên $\mathbb{R}$ tạo thành một dãy đồng liên tục đều hội tụ tại mỗi điểm, nhưng không hội tụ đều trên $\mathbb{R}$.
4. Giả sử $(f_n)$ bị chặn tại mỗi điểm, và mỗi dãy con hội tụ đều đều có cùng giới hạn $f$. Chứng minh rằng $f_n \to f$ đều trên $K$.
:::

::: exercise exr:asc-lean {level=2 lean=true}
Trong Lean với Mathlib, họ $F \colon \iota \to (\beta \to \alpha)$ là đồng liên tục đều khi `UniformEquicontinuous F` đúng.

1. Phát biểu và chứng minh rằng một họ hàm $\mathbb{R} \to \mathbb{R}$ có chung một hằng số Lipschitz $K$ là đồng liên tục đều. Dùng `LipschitzWith.uniformEquicontinuous`.
2. Áp dụng nó cho họ hằng $n \mapsto \sin$, với `Real.lipschitzWith_sin`.
3. Tìm phát biểu của `BoundedContinuousFunction.arzela_ascoli`, và so sánh các giả thiết của nó với các giả thiết của @thm:asc-arzela-ascoli.
:::

::: lean exr:asc-lean
:::

::: exercise exr:asc-total-boundedness {level=3}
Bài tập này cho một chứng minh thứ hai rằng một tập bị chặn và đồng liên tục $A \subseteq C(K)$ thì hoàn toàn bị chặn. Cho $|f| \le C$ với $f \in A$, và cho $\varepsilon > 0$.

1. Lấy $\delta$ từ @thm:asc-uniform-equicontinuity ứng với $\varepsilon$, và một $\delta$-lưới hữu hạn $\{ d_1, \dots, d_p \}$ của $K$. Với mỗi $f \in A$, gán các số nguyên $j_i = \lfloor f(d_i)/\varepsilon \rfloor$. Chứng minh rằng chỉ có hữu hạn bộ $(j_1, \dots, j_p)$ xuất hiện.
2. Chứng minh rằng hai hàm của $A$ có cùng bộ thì có khoảng cách nhỏ hơn $3\varepsilon$.
3. Kết luận rằng $A$ hoàn toàn bị chặn, và nó compact tương đối.
:::

::: exercise exr:asc-tonelli {level=3}
Cho $f$, $R$, $M$ và $h$ như trong @thm:asc-peano. Với $m \ge 1$, đặt $\tau = h/m$, và định nghĩa $y_m$ trên $J = [a, a + h]$ bởi $y_m(t) = y_0$ với $t \le a + \tau$ và
$$ y_m(t) = y_0 + \int_a^{t - \tau} f(s, y_m(s)) \, ds \qquad (a + \tau \le t \le a + h) . $$

1. Chứng minh rằng điều này định nghĩa $y_m$ từng bước trên các khoảng $[a + j\tau, a + (j + 1)\tau]$, với $|y_m(t) - y_0| \le M (t - a)$ và độ dốc nhiều nhất là $M$.
2. Chứng minh rằng một dãy con của $(y_m)$ hội tụ đều trên $J$ tới một nghiệm của $y' = f(t, y)$, $y(a) = y_0$.
3. Chứng minh rằng với $y' = \sqrt{|y|}$, $y(0) = 0$, mỗi $y_m$ đều bằng $0$. Nghiệm nào là giới hạn?
:::

::: exercise exr:asc-volterra-compact {level=3}
Đặt $(Vf)(x) = \int_0^x f(t) \, dt$ trên $C[0, 1]$.

1. Chứng minh rằng $V$ biến hình cầu đơn vị đóng thành một tập các hàm có hằng số Lipschitz $1$ và giá trị $0$ tại $0$. Kết luận rằng $V$ compact.
2. Chứng minh rằng $\lVert V^n \rVert = 1/n!$.
3. Chứng minh rằng $V$ không có hạng hữu hạn, và $V$ là giới hạn theo chuẩn toán tử của các toán tử hạng hữu hạn. Cho $L_m g$ là đa giác trùng với $g$ tại các điểm $j/m$, và so sánh $L_m V$ với $V$.
:::

::: exercise exr:asc-lp-compact {level=3}
Cho $1 \le p < \infty$.

1. Cho $A \subseteq \ell^p$ bị chặn, và giả sử với mỗi $\varepsilon > 0$ có một $N$ sao cho $\sum_{n > N} |x_n|^p < \varepsilon^p$ với mọi $x \in A$. Chứng minh rằng $A$ hoàn toàn bị chặn. Kết luận rằng $A$ compact tương đối.
2. Chứng minh chiều ngược lại: một tập compact tương đối $A \subseteq \ell^p$ có tính chất này.
3. Xác định xem tập các $x \in \ell^2$ với $\sum_n n x_n^2 \le 1$ có compact trong $\ell^2$ hay không.
:::

::: exercise exr:asc-no-inverse {level=3}
Cho $T$ là toán tử tích phân trên $C[0, 1]$ với nhân $k(x, y) = \min(x, y) - xy$, như trong @fig:asc-integral-operator.

1. Chứng minh rằng $u = Tf$ khả vi hai lần với $-u'' = f$ và $u(0) = u(1) = 0$. Suy ra rằng $T$ là đơn ánh.
2. Tính $T f_n$ với $f_n(x) = \sin(n \pi x)$.
3. Cho $g = Tf$. Tìm các hàm $g_n = T(f + f_n)$ với $\lVert g_n - g \rVert_\infty \to 0$ trong khi $\lVert (f + f_n) - f \rVert_\infty = 1$. Giải thích vì sao không có ánh xạ bị chặn $g \mapsto f$ nào giải $Tf = g$ trên tập giá trị của $T$.
:::

::: exercise exr:asc-peano-rn {level=4 source=teschl2012}
Cho $f \colon R \to \mathbb{R}^n$ liên tục trên $R = [a, a + \alpha] \times \overline{B}(y_0, r)$, trong đó $\overline{B}(y_0, r)$ là hình cầu đóng của $\mathbb{R}^n$, và cho $|f| \le M$ trên $R$.

1. Định nghĩa các đa giác Euler như trong @eq:asc-euler-step với giá trị trong $\mathbb{R}^n$, và chứng minh rằng chúng nằm trong hình cầu với $t \le a + h$, trong đó $h = \min(\alpha, r/M)$.
2. Chứng minh rằng bài toán $y' = f(t, y)$, $y(a) = y_0$ có một nghiệm trên $[a, a + h]$. Dùng @thm:asc-arzela-ascoli với giá trị trong $\mathbb{R}^n$.
3. Giả sử $f$ liên tục và bị chặn trên $[a, b] \times \mathbb{R}^n$. Chứng minh rằng có một nghiệm trên toàn bộ $[a, b]$.
:::

::: exercise exr:asc-compact-range {level=4 source=dieudonne1960}
Cho $X$ và $Y$ là các không gian mêtric compact, và cho $C(X, Y)$ là tập các ánh xạ liên tục $X \to Y$ với khoảng cách $d(f, g) = \max_x d_Y(f(x), g(x))$.

1. Chứng minh rằng $C(X, Y)$ là một không gian mêtric đầy đủ.
2. Chứng minh rằng một tập $A \subseteq C(X, Y)$ compact tương đối khi và chỉ khi nó đồng liên tục. Điều chỉnh lập luận đường chéo: một dãy trong không gian compact $Y$ có một dãy con hội tụ.
3. Chứng minh rằng tập các ánh xạ $f \colon [0, 1] \to [0, 1]$ với $|f(x) - f(y)| \le |x - y|$ là compact, và một hàm liên tục trên tập đó đạt giá trị lớn nhất của nó.
:::
