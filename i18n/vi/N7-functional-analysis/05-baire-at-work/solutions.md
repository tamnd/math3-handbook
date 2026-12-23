---
title: Lời giải
source: content/N7-functional-analysis/05-baire-at-work/solutions.md
source_hash: "2057f47e"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:omap-examples
1. $|\delta_k f| = |f(1/k)| \le \lVert f \rVert_\infty$, với dấu bằng khi $f = 1$. Vậy $\lVert \delta_k \rVert = 1$, và họ này bị chặn tại mỗi điểm và bị chặn theo chuẩn.
2. $T_k f = k \cdot \frac1k \sin k = \sin k$, bị chặn bởi $1$. Nó không hội tụ. Nếu $\sin k \to L$ thì $2 \sin 1 \cos k = \sin(k + 1) - \sin(k - 1) \to 0$, nên $\cos k \to 0$. Khi đó $\cos(k + 1) = \cos k \cos 1 - \sin k \sin 1 \to -L \sin 1$ phải bằng $0$, nên $L = 0$, mâu thuẫn với $\sin^2 k + \cos^2 k = 1$. Vậy các tỉ số bị chặn không nhất thiết hội tụ, và $f$ không có đạo hàm tại $0$.
3. Phần 2 không còn đúng trên $C[0, 1]$: với $f = \sqrt{x}$, các số $T_k f = \sqrt{k}$ không bị chặn. Khi đó nguyên lý bị chặn đều không cho ra mâu thuẫn nào.
:::

::: answer chk:omap-banach-steinhaus
1. $\lVert T_n x \rVert = |x_n| \to 0$, nên $T_n \to 0$ theo nghĩa mạnh. Vì $T_n e_n = e_1$ nên $\lVert T_n \rVert = 1$, và không có hội tụ theo chuẩn.
2. Có. Điều kiện 1 của @prop:omap-quadrature đúng với cận $3$. Với một đa thức $p$ bậc $d$, $Q_n p = \int_0^1 p$ với mọi $n \ge d$, nên điều kiện 2 đúng.
3. Không. Các chuẩn $n$ của nó không bị chặn, nên @prop:omap-weakly-bounded cho thấy nó không bị chặn yếu. Trực tiếp hơn, $y_n = n^{-3/4}$ xác định $y \in \ell^2$ với $\langle y, n e_n \rangle = n^{1/4}$.
:::

::: answer chk:omap-open-mapping
1. Không. Tập $x y = 1$ đóng, còn ảnh $\mathbb{R} \setminus \{0\}$ của nó không đóng.
2. $\lVert x \rVert \le \sum_k \lVert x_k \rVert$, và tổng này nhỏ hơn $\sum_k 2^{1-k} = 2$, vì mỗi số hạng nhỏ hơn $2^{1-k}$.
3. $T(B_X)$ là hình elip mở $a^2 + (b/0.5)^2 < 1$. Nó chứa $B(0, 0.5)$ và không chứa hình cầu nào lớn hơn, nên $\delta = 0.5$ và $c = 4/\delta = 8$. Mỗi $y$ có đúng một nghịch ảnh $T^{-1} y$, và $\lVert T^{-1} \rVert = 2$. Vậy $c$ nhỏ nhất là $2$, và chứng minh mất một thừa số $4$.
:::

::: answer chk:omap-bounded-inverse
1. $V$ không là toàn ánh lên $L^2[0, 1]$, và ảnh $R$ của nó không đóng (@prop:bop-volterra-range). Vậy không phần nào của định lý áp dụng được.
2. $x = e_1 + \dots + e_n$ có $\lVert x \rVert_\infty = 1$ và $\lVert x \rVert_1 = n$. Chuẩn $\lVert \cdot \rVert_1$ đầy đủ trên $\ell^1$, nên theo @prop:omap-equivalent-norms, không gian $(\ell^1, \lVert \cdot \rVert_\infty)$ không đầy đủ.
3. $D x = 0$ cho $x = 0$. Ảnh chứa $c_{00}$, vì $D (k y_k) = y$, nên nó trù mật. Nó không là toàn ánh: nếu ngược lại thì $D^{-1} x = (k x_k)$ sẽ bị chặn theo @thm:omap-bounded-inverse, nhưng $\lVert D^{-1} e_k \rVert = k$.
:::

::: answer chk:omap-closed-graph
1. Cho $x_n \in \ker T$ và $x_n \to x$. Khi đó $T x_n = 0 \to 0$, nên $x \in \operatorname{dom} T$ và $T x = 0$. Chiều ngược lại sai. Cho $f$ là một phiếm hàm không bị chặn trên $\ell^2$ (@exr:bop-unbounded-functional), và thay nó bằng $f - f(e_1) \langle e_1, \cdot \rangle$, để $f(e_1) = 0$. Đặt $T x = x + f(x) e_1$. Nếu $T x = 0$ thì $x = c e_1$ và $f(x) = 0$, nên $x = 0$. Nhưng $T$ xác định trên toàn bộ $\ell^2$ và không bị chặn, nên theo @thm:omap-closed-graph nó không đóng.
2. Cho $x^{(n)} \to x$ và $M x^{(n)} \to y$ trong $\ell^2$. Ở mỗi tọa độ, $k x^{(n)}_k \to k x_k$ và $k x^{(n)}_k \to y_k$. Vậy $y = (k x_k) \in \ell^2$, $x$ nằm trong miền xác định, và $M x = y$. Vì $M e_k = k e_k$ nên $M$ không bị chặn.
3. Nó cần $T y$ với mỗi $y \in H$ để chuyển $T$ sang vế kia của tích vô hướng, và @thm:omap-closed-graph cần miền xác định là toàn bộ $H$.
:::

::: answer chk:omap-complemented
1. $(x, y) = (x - y/2, 0) + (y/2, y)$, nên $P(x, y) = (x - y/2, 0)$. Với $|x|, |y| \le 1$ thì $|x - y/2| \le \frac32$, với dấu bằng tại $(1, -1)$. Vậy $\lVert P \rVert = \frac32$.
2. $(I - P)^2 = I - 2P + P^2 = I - P$, và $I - P$ bị chặn. $P (I - P) = P - P^2 = 0$, nên ảnh của nó nằm trong hạt nhân của $P$. Nếu $P x = 0$ thì $x = (I - P) x$ nằm trong ảnh.
3. Chỉ qua @thm:omap-closed-graph, định lý này cần đồ thị của $P$ là một không gian Banach. Phần đại số và tính đóng của đồ thị đúng trong mọi không gian định chuẩn.
:::

::: answer chk:omap-inverse-function
1. $G(a + h) - G(a) = h + V(3 a^2 h + 3 a h^2 + h^3)$, nên $D G(a) h = h + 3 V(a^2 h)$.
2. $A(x) = c x$, nên $w(x) = c \int_0^x e^{-2c(x - t)} k(t) \, dt$ và $h(x) = k(x) - 2c \int_0^x e^{-2c(x - t)} k(t) \, dt$.
3. Trong @thm:omap-bounded-inverse, áp dụng cho $D f(a) \colon X \to Y$.
:::

::: solution exr:omap-difference-norm
Cận $\lVert T_k \rVert \le 2k$ đúng như trong @prop:omap-polynomials. Cho $g(0) = -1$, cho $g$ tuyến tính trên $[0, 1/k]$, và cho $g = 1$ trên $[1/k, 1]$. Khi đó $\lVert g \rVert_\infty = 1$ và $T_k g = k (1 + 1) = 2k$. Vậy $\lVert T_k \rVert = 2k$ trên $C[0, 1]$. Trên các đa thức, cho $\varepsilon > 0$, và chọn một đa thức $p$ với $\lVert p - g \rVert_\infty < \varepsilon$ (@thm:sw-weierstrass). Khi đó $\lVert p \rVert_\infty < 1 + \varepsilon$ và $T_k p \ge T_k g - 2k \varepsilon = 2k (1 - \varepsilon)$. Vậy $\lVert T_k \rVert \ge 2k (1 - \varepsilon)/(1 + \varepsilon)$ với mỗi $\varepsilon$, và $\lVert T_k \rVert = 2k$.
:::

::: solution exr:omap-projection-norms
$(x, y) = (x - y, 0) + (y, y)$, nên $P(x, y) = (x - y, 0)$, và $\lVert P(x, y) \rVert = |x - y|$ trong mỗi chuẩn.

- $\lVert \cdot \rVert_2$: $|x - y| \le \sqrt2 \, \lVert (x, y) \rVert_2$ theo bất đẳng thức Cauchy-Schwarz, với dấu bằng tại $(1, -1)/\sqrt2$. Vậy $\lVert P \rVert = \sqrt2$.
- $\lVert \cdot \rVert_\infty$: $|x - y| \le 2$ với $|x|, |y| \le 1$, với dấu bằng tại $(1, -1)$. Vậy $\lVert P \rVert = 2$.
- $\lVert \cdot \rVert_1$: $|x - y| \le |x| + |y|$, với dấu bằng tại $(1, 0)$. Vậy $\lVert P \rVert = 1$.

Chuẩn phụ thuộc vào hạt nhân, không chỉ vào ảnh. Với $\lVert \cdot \rVert_2$, phép chiếu trực giao lên trục có chuẩn $1$, như @exr:hahn-projection-norm dự đoán, nhưng hạt nhân của nó là trục thứ hai.
:::

::: solution exr:omap-c1-norms
$|f(0)| \le \lVert f \rVert_\infty$ cho $\lVert f \rVert_b \le \lVert f \rVert_a$. Từ $f(x) = f(0) + \int_0^x f'$ ta có $\lVert f \rVert_\infty \le |f(0)| + \lVert f' \rVert_\infty = \lVert f \rVert_b$, nên $\lVert f \rVert_a \le \lVert f \rVert_b + \lVert f' \rVert_\infty \le 2 \lVert f \rVert_b$. Vì cả hai chuẩn đều đầy đủ, @prop:omap-equivalent-norms cho sự tương đương từ $\lVert f \rVert_b \le \lVert f \rVert_a$.
:::

::: solution exr:omap-trapezoid
1. Các trọng số dương với tổng bằng $1$, nên điều kiện 1 của @prop:omap-quadrature đúng. Công thức này là trung bình của tổng Riemann trái và tổng Riemann phải với $n$ khoảng, nên $Q_n p \to \int_0^1 p$ với mỗi đa thức, và điều kiện 2 đúng.
2. Trên một khoảng $I$ độ dài $\frac1n$, công thức $9$ điểm có các trọng số $\frac1n w_j$, và tổng các giá trị tuyệt đối của chúng là $\frac1n \cdot 1.4512$. Vậy $\sum_j |w_{n, j}| \le 1.4512$ với mọi $n$. Với điều kiện 2, cho $p$ là một đa thức, cho $c \in I$, và cho $\omega$ là môđun liên tục của $p$. Công thức tính đúng tích phân của hằng số $p(c)$ trên $I$, nên sai số của nó trên $I$ không vượt quá $(1.4512 + 1) \frac1n \, \omega(\frac1n)$. Tổng trên $n$ khoảng không vượt quá $2.4512 \, \omega(\frac1n) \to 0$. Cùng ước lượng này đúng với mỗi $f$ liên tục.
:::

::: solution exr:omap-derivative-closed
Cho $x \in [0, 1]$. Khi đó $f_n(x) = f_n(0) + \int_0^x f_n'$, và $\big| \int_0^x f_n' - \int_0^x g \big| \le \lVert f_n' - g \rVert_\infty \to 0$. Qua giới hạn, $f(x) = f(0) + \int_0^x g$. Vì $g$ liên tục, định lý cơ bản của giải tích cho $f \in C^1[0, 1]$ và $f' = g$. Vậy đồ thị của $D$ đóng.
:::

::: solution exr:omap-weakly-bounded
Mỗi $J x$ là một phiếm hàm bị chặn trên không gian đối ngẫu $X^*$, là một không gian Banach theo @prop:bop-dual-complete. Với mỗi $f \in X^*$, $\sup_{x \in A} |(J x)(f)| = \sup_{x \in A} |f(x)| < \infty$. Vậy @thm:baire-uniform-boundedness trên $X^*$ cho $\sup_{x \in A} \lVert J x \rVert < \infty$. Theo @prop:hahn-bidual-isometry, $\lVert J x \rVert = \lVert x \rVert$, nên $A$ bị chặn. Chứng minh cần tính đầy đủ của $X^*$, điều này đúng vì $\mathbb{R}$ đầy đủ. Lập luận Baire diễn ra trong $X^*$, nên $X$ không cần đầy đủ. Các phiếm hàm đạt chuẩn của @thm:hahn-norming đi vào chứng minh qua đẳng thức $\lVert J x \rVert = \lVert x \rVert$.
:::

::: solution exr:omap-inverse-closed
1. Đồ thị của $T^{-1}$ là $\{ (T x, x) : x \in X \}$, ảnh của $\Gamma_T$ qua phép đẳng cự $(x, y) \mapsto (y, x)$ từ $X \times Y$ lên $Y \times X$. Vì $T$ bị chặn nên $\Gamma_T$ đóng, và do đó đồ thị của $T^{-1}$ cũng đóng.
2. $V$ bị chặn và là đơn ánh, và $V^{-1} F = F'$ trên $R$ theo @prop:bop-volterra-range. Vậy $D$ đóng theo phần 1. Với $f_n(x) = \sqrt2 \cos(n \pi x)$, $F_n = V f_n$ có $\lVert F_n \rVert = 1/(n \pi)$ và $\lVert D F_n \rVert = 1$, nên $D$ không bị chặn.
:::

::: solution exr:omap-c0-multipliers
1. $f_N$ là một phiếm hàm bị chặn trên $c_0$ với $|f_N(x)| \le \sum_{n \le N} |a_n| \, \lVert x \rVert_\infty$, và dấu bằng xảy ra với $x = (\operatorname{sign} a_1, \dots, \operatorname{sign} a_N, 0, \ldots)$. Vậy $\lVert f_N \rVert = \sum_{n \le N} |a_n|$. Theo giả thiết, $f_N(x)$ hội tụ với mỗi $x$, nên @thm:omap-banach-steinhaus cho $\sup_N \sum_{n \le N} |a_n| < \infty$, và $a \in \ell^1$.
2. Trên $\ell^1$, $\lVert f_N \rVert = \max_{n \le N} |a_n|$, với dấu bằng tại vectơ đơn vị $e_n$ ứng với $|a_n|$ lớn nhất. Cùng lập luận đó cho $\sup_n |a_n| < \infty$.
:::

::: solution exr:omap-hamel-graph
Nếu đồ thị đóng thì @thm:omap-closed-graph sẽ làm cho $f$ bị chặn. Đồ thị là hạt nhân của $\varphi(x, t) = f(x) - t$, một phiếm hàm tuyến tính trên $X \times \mathbb{R}$, không bị chặn vì $f(x) = \varphi(x, 0)$. Bao đóng của hạt nhân $K$ là một không gian con chứa $K$. Vì $K$ có đối chiều $1$, bao đóng là $K$ hoặc toàn bộ $X \times \mathbb{R}$. Nếu nó là $K$ thì $K$ đóng. Chọn $z$ với $\varphi(z) = 1$ và cho $d > 0$ là khoảng cách từ $z$ tới $K$. Mỗi $w$ với $\varphi(w) \ne 0$ có $z - w/\varphi(w) \in K$, nên $\lVert w \rVert / |\varphi(w)| \ge d$, và $\varphi$ sẽ bị chặn. Vậy đồ thị trù mật.
:::

::: solution exr:omap-bilinear-c00
Với một $y \in c_{00}$ cố định có $y_k = 0$ khi $k > N$, $|b(x, y)| \le \big( \sum_{k \le N} k |y_k| \big) \lVert x \rVert_\infty$, và tương tự với một $x$ cố định. Vậy $b$ bị chặn theo từng biến. Nhưng $u_k = e_k / \sqrt{k}$ có $\lVert u_k \rVert_\infty \to 0$ và $b(u_k, u_k) = 1$, nên $b$ không liên tục tại $(0, 0)$. Không gian $c_{00}$ không đầy đủ, nên @prop:omap-bilinear không áp dụng được.
:::

::: solution exr:omap-partial-sums
1. $\lVert E_n x - x \rVert^2 = \sum_{k > n} x_k^2 \to 0$. Ngoài ra $\lVert (I - E_n) x \rVert \le \lVert x \rVert$, và $(I - E_n) e_{n+1} = e_{n+1}$, nên $\lVert I - E_n \rVert = 1$.
2. Trong $c_0$, $\lVert E_n x - x \rVert_\infty = \sup_{k > n} |x_k| \to 0$, nên câu trả lời là có. Trong $\ell^\infty$, $x = (1, 1, \ldots)$ có $\lVert E_n x - x \rVert_\infty = 1$ với mọi $n$, nên câu trả lời là không.
:::

::: solution exr:omap-l1-incomplete
Nếu $\lVert \cdot \rVert_1$ đầy đủ thì $\lVert f \rVert_1 \le \lVert f \rVert_\infty$ và @prop:omap-equivalent-norms sẽ làm cho hai chuẩn tương đương. Các hàm $x^n$ có $\lVert x^n \rVert_\infty = 1$ và $\lVert x^n \rVert_1 = 1/(n + 1)$, nên hai chuẩn không tương đương. Để có một dãy cụ thể, cho $f_n = 0$ trên $[0, \frac12 - \frac1n]$, $f_n = 1$ trên $[\frac12, 1]$, và $f_n$ tuyến tính ở giữa, với $n \ge 3$. Khi đó $\lVert f_n - f_m \rVert_1 \le 1/\min(m, n)$, nên dãy này là một dãy Cauchy. Giới hạn của nó trong $L^1[0, 1]$ là hàm chỉ thị của $[\frac12, 1]$. Một giới hạn liên tục $f$ sẽ bằng hàm này hầu khắp nơi, nên $f = 0$ trên $[0, \frac12)$ và $f = 1$ trên $(\frac12, 1]$, điều này không thể xảy ra.
:::

::: solution exr:omap-lebesgue-compute
1. $D_1(t) = 1 + 2 \cos t$ có nghiệm $\frac{2\pi}{3}$ trong $[0, \pi]$. Vậy $\pi L_1 = \big[ t + 2 \sin t \big]_0^{2\pi/3} - \big[ t + 2 \sin t \big]_{2\pi/3}^{\pi} = \frac{\pi}{3} + 2\sqrt3$, và $L_1 = \frac13 + \frac{2 \sqrt3}{\pi} = 1.435991$. Chương trình cho cùng giá trị đó.
2. $L_{10} = 2.223357$, $L_{100} = 3.138780$ và $L_{1000} = 4.070164$. Các hiệu $L_n - \frac{4}{\pi^2} \log n$ là $1.2902$, $1.2724$ và $1.2706$. Chúng giảm như $1/n$ về một giới hạn gần $1.2703$.
3. Với $n = 1000$, chương trình cho $4.070187$ với $m = 16$, $4.070165$ với $m = 32$ và $4.070164$ với $m = 64$. Vậy $m = 32$ cho sáu chữ số đúng. Sai số giảm khoảng $16$ lần khi $m$ tăng gấp đôi, như với công thức Simpson.
:::

::: solution exr:omap-lean
```lean
import Mathlib.Analysis.Normed.Operator.Banach

variable {E F : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] [CompleteSpace E]
  [NormedAddCommGroup F] [NormedSpace ℝ F] [CompleteSpace F]

example (T : E →L[ℝ] F) (h : Function.Surjective T) : IsOpenMap T :=
  T.isOpenMap h

example (T : E →L[ℝ] F) (hinj : Function.Injective T) (hsurj : Function.Surjective T) :
    ∃ S : F →L[ℝ] E, ∀ y, T (S y) = y :=
  ⟨(ContinuousLinearEquiv.ofBijective T (LinearMap.ker_eq_bot.mpr hinj)
      (LinearMap.range_eq_top.mpr hsurj)).symm.toContinuousLinearMap,
    fun y => ContinuousLinearEquiv.ofBijective_apply_symm_apply T _ _ y⟩
```

`ContinuousLinearMap.isOpenMap` là định lý ánh xạ mở, và `ContinuousLinearEquiv.ofBijective` biến một song ánh bị chặn thành một đẳng cấu có nghịch đảo bị chặn.
:::

::: solution exr:omap-open-from-inverse
1. $\tilde T$ xác định tốt vì $T$ bằng $0$ trên $M$, và nó tuyến tính. Nó là toàn ánh vì $T$ là toàn ánh, và là đơn ánh vì hạt nhân của nó là $\pi(M) = \{0\}$. Nó bị chặn: $\lVert T x \rVert = \lVert T(x - m) \rVert \le \lVert T \rVert \lVert x - m \rVert$ với mọi $m \in M$, nên $\lVert \tilde T [x] \rVert \le \lVert T \rVert \lVert [x] \rVert$. Theo @thm:bsp-quotient-banach, $X/M$ là một không gian Banach.
2. $\lVert [x] \rVert \le \lVert x \rVert$, nên $\pi$ biến $B_X$ vào hình cầu đơn vị mở của $X/M$. Nếu $\lVert [x] \rVert < 1$ thì có $m \in M$ với $\lVert x - m \rVert < 1$, và $\pi(x - m) = [x]$. Vậy $\pi(B_X)$ là hình cầu đơn vị mở. Nếu $U$ mở và $x + \varepsilon B_X \subseteq U$ thì $\pi(U)$ chứa hình cầu tâm $[x]$ bán kính $\varepsilon$. Vậy $\pi$ là ánh xạ mở.
3. Theo phần 1 của @thm:omap-bounded-inverse, $\tilde T^{-1}$ bị chặn. Vậy $\tilde T$ biến tập mở thành tập mở, và $T(U) = \tilde T(\pi(U))$ mở với mỗi tập mở $U$.
:::

::: solution exr:omap-hellinger-ubp
$|f_x(y)| = |\langle x, T y \rangle| \le \lVert x \rVert \lVert T y \rVert \le \lVert T y \rVert$. Mỗi $f_x$ là một phiếm hàm bị chặn, với $\lVert f_x \rVert = \lVert T x \rVert$ theo bất đẳng thức Cauchy-Schwarz và cách chọn $y = T x$. Họ $(f_x)_{\lVert x \rVert \le 1}$ bị chặn tại mỗi điểm $y$ của không gian Banach $H$, nên @thm:baire-uniform-boundedness cho $\sup_{\lVert x \rVert \le 1} \lVert T x \rVert < \infty$.
:::

::: solution exr:omap-fourier-injective
1. $G$ là tích phân của một hàm khả tích, nên nó liên tục tuyệt đối với $G' = f$ hầu khắp nơi (@thm:ldiff-lebesgue-differentiation). $G(-\pi) = 0$ và $G(\pi) = \int f = \pi a_0(f) = 0$. Với $k \ge 1$, tích phân từng phần cho
$$ a_k(G) = \frac{1}{\pi} \Big[ G(t) \frac{\sin k t}{k} \Big]_{-\pi}^{\pi} - \frac{1}{k \pi} \int_{-\pi}^{\pi} f(t) \sin k t \, dt = -\frac{b_k(f)}{k} = 0 , $$
và tương tự $b_k(G) = a_k(f)/k = 0$, vì các số hạng biên triệt tiêu khi $G(\pm \pi) = 0$.
2. Với $n \ge 1$, $\int (G - c) e^{i n x} \, dx = \pi \big( a_n(G) + i b_n(G) \big) = 0$, và trường hợp $n \le -1$ là liên hợp phức của nó. Ngoài ra $\int (G - c) = \pi a_0 - 2 \pi c = 0$. Theo @thm:hilb-trig-complete, $G - c = 0$ trong $L^2$, và vì $G$ liên tục nên $G = c$ tại mọi điểm. Khi đó $c = G(-\pi) = 0$.
3. $f = G' = 0$ hầu khắp nơi.
:::

::: solution exr:omap-quotient-isometric
1. Chứng minh đã chỉ ra rằng bao đóng của $T(B_{\ell^1})$ chứa $B_X$. Nhân với $t$, vì $T$ tuyến tính.
2. Theo phần 1, có $b_1$ với $\lVert b_1 \rVert_1 < 1$ và $\lVert y - T b_1 \rVert < \eta$. Sau đó có $b_2$ với $\lVert b_2 \rVert_1 < \eta$ và $\lVert y - T b_1 - T b_2 \rVert < \eta/2$, và bằng quy nạp có $b_k$ với $\lVert b_k \rVert_1 < \eta \, 2^{2-k}$ khi $k \ge 2$ và sai số nhỏ hơn $\eta \, 2^{1-k}$. Tổng $b = \sum_k b_k$ hội tụ trong $\ell^1$, $T b = y$, và $\lVert b \rVert_1 < 1 + 2 \eta$.
3. Cho $y = T a \ne 0$ và $s > \lVert y \rVert$. Phần 2 áp dụng cho $y/s$ cho $b$ với $T(s b) = y$ và $\lVert s b \rVert_1 < s (1 + 2\eta)$. Khi đó $s b - a \in M$, nên $\lVert [a] \rVert \le \lVert s b \rVert_1$. Cho $s \to \lVert y \rVert$ và $\eta \to 0$, ta được $\lVert [a] \rVert \le \lVert T a \rVert$. Chứng minh đã cho $\lVert T a \rVert \le \lVert [a] \rVert$, nên $\lVert \tilde T [a] \rVert = \lVert [a] \rVert$.
:::

::: solution exr:omap-condensation-1927
1. Với mỗi $m$, phần 2 của @thm:baire-uniform-boundedness cho thấy tập $R_m$ gồm các $x$ với $\sup_n \lVert T_{m, n} x \rVert = \infty$ là tập phần dư. Phần bù của $\bigcap_m R_m$ là hợp của các phần bù của các $R_m$, một hợp đếm được của các tập gầy, nên nó là tập gầy. Vậy $\bigcap_m R_m$ là tập phần dư, và nó trù mật theo @cor:baire-category.
2. Cho $r_1, r_2, \ldots$ liệt kê các bội hữu tỉ của $\pi$ trong $[-\pi, \pi]$, và cho $T_{m, n} f = S_n f(r_m)$ trên $X = C_{2\pi}$. Phép tịnh tiến $f \mapsto f(\cdot + r_m)$, lấy theo chu kỳ $2\pi$, là một phép đẳng cự của $C_{2\pi}$, và $S_n f(r_m)$ là giá trị tại $0$ của tổng riêng của hàm đã tịnh tiến. Vậy $\lVert T_{m, n} \rVert = L_n$ theo @prop:baire-lebesgue-constants, và $\sup_n L_n = \infty$. Phần 1 cho một tập phần dư, nói riêng là một tập khác rỗng, gồm các hàm có tổng riêng không bị chặn tại mỗi $r_m$.
:::

::: solution exr:omap-polya-1933
1. $\ell_j$ có bậc $n - 1$, nên $\ell_j^2$ có bậc $2n - 2 < 2n$, và công thức đúng với nó. Vì $\ell_j(x_i) = 1$ khi $i = j$ và bằng $0$ trong các trường hợp khác, $\int_0^1 \ell_j^2 = \sum_i w_i \ell_j(x_i)^2 = w_j$. Hàm $\ell_j^2$ liên tục, lớn hơn hoặc bằng $0$ và không đồng nhất bằng $0$, nên $w_j > 0$. Công thức đúng với $1$, nên $\sum_j |w_j| = \sum_j w_j = 1$, và điều kiện 1 của @prop:omap-quadrature đúng. Một đa thức bậc $d$ được tích phân đúng khi $2n > d$, nên điều kiện 2 đúng, và các công thức Gauss hội tụ.
2. Cho $|f| \le C$. Theo định nghĩa tích phân Riemann, có các hàm bậc thang $s \le f \le S$ với $\int_0^1 (S - s) < \varepsilon/2$. Hàm $s$ chỉ có hữu hạn bước nhảy, và gần mỗi bước nhảy, ta thay $s$ trên một khoảng độ dài $\eta$ bằng một đoạn tuyến tính đi xuống tới $-C$ rồi đi lên lại. Ta được một hàm liên tục $g \le s$ với $\int (s - g) < \varepsilon/4$ khi $\eta$ nhỏ. Tương tự, có một hàm liên tục $h \ge S$ với $\int (h - S) < \varepsilon/4$. Các trọng số dương, nên $Q_n g \le Q_n f \le Q_n h$. Khi $n \to \infty$, $Q_n g \to \int g > \int f - \varepsilon$ và $Q_n h \to \int h < \int f + \varepsilon$. Vậy mọi điểm giới hạn của $Q_n f$ đều có khoảng cách không quá $\varepsilon$ tới $\int_0^1 f$, với mỗi $\varepsilon > 0$.
:::
