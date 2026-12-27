---
title: Lời giải
source: content/N7-functional-analysis/07-weak-topologies/solutions.md
source_hash: "2f2d4588"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:wtop-examples
1. $\langle e_n, y \rangle = y_n = (-\frac12)^{n-1}$, dần tới $0$.
2. $\int_0^{2\pi} \sin(n x) \, dx = 0$ và $\int_0^{2\pi} \sin(n x)^2 \, dx = \pi$. Vậy $\lVert \sin(n x) \rVert_2 = \sqrt{\pi}$ với mỗi $n$, và dãy không dần tới $0$ theo chuẩn.
3. Giới hạn là $\sum_k (-1)^{k+1}/k = \log 2$.
:::

::: answer chk:wtop-weak
1. Với $f \in X^*$, $f(x_n + t y_n) = f(x_n) + t f(y_n) \to f(x) + t f(y) = f(x + t y)$.
2. Vectơ $100 \, e_3$ có $f_1 = f_2 = 0$ trên nó, nên nó nằm trong $U(0; f_1, f_2; \varepsilon)$ với mỗi $\varepsilon > 0$.
3. Không. Các chuẩn $\sqrt{n}$ của nó không bị chặn, nên @prop:wtop-bounded loại trừ một giới hạn yếu.
:::

::: answer chk:wtop-mazur
1. Nửa không gian lồi và đóng theo chuẩn, nên nó đóng yếu. Mặt cầu đơn vị không đóng yếu: bao đóng yếu của nó là hình cầu, theo @prop:wtop-sphere-dense.
2. Có, vì các trung bình $\frac1n (e_1 + \dots + e_n)$ có chuẩn $1/\sqrt{n}$. Không, vì mỗi tổ hợp lồi của hữu hạn các $e_n$ có tổng các tọa độ bằng $1$.
3. $x_n \rightharpoonup e_1 = x$. Khi đó $\lVert x_n \rVert = \sqrt2$ với $n \ge 2$, nên giới hạn của các chuẩn là $\sqrt2$, và $\lVert x \rVert = 1 < \sqrt2$.
:::

::: answer chk:wtop-weak-star
1. Không. Điểm $x \in c_0$ với $x_n = 1/\sqrt{n}$ cho $f_n(x) = \sqrt{n}$, dãy này không hội tụ. Dãy không bị chặn, vì $\lVert f_n \rVert_1 = n$.
2. $\int u \, d\nu_n = n \int_0^{1/n} u$ nằm giữa giá trị nhỏ nhất và giá trị lớn nhất của $u$ trên $[0, \frac1n]$, nên nó dần tới $u(0)$. Giới hạn yếu-sao là $\delta_0$.
3. Tập cực là hình vuông $\{ (a, b) : |a| \le 1, |b| \le 1 \}$.
:::

::: answer chk:wtop-alaoglu
1. Mỗi $f \in X^*$ có dạng $f(x) = a x$, với $\lVert f \rVert = |a|$, nên $\overline{B}_{X^*}$ là $[-1, 1]$. Tập $P$ là hình chữ nhật $[-1, 1] \times [-2, 2]$, và hình cầu là đoạn thẳng gồm các điểm $(a, 2a)$ với $|a| \le 1$, một đường chéo của hình chữ nhật.
2. Có, theo @thm:wtop-alaoglu. Nó không compact theo chuẩn, vì $\lVert e_n - e_m \rVert_1 = 2$ với $n \ne m$ (@cor:nsp-compact-ball).
3. $\tau$ có các điểm bất động $0$ và $1$. Vậy $\delta_0$ và $\delta_1$ là các độ đo xác suất bất biến.
:::

::: answer chk:wtop-reflexive
1. Khi đó $J$ là toàn ánh lên $X^{**}$, vì hai không gian có cùng số chiều, và $J(\overline{B}_X) = \overline{B}_{X^{**}}$. Định lý không cho điều gì mới.
2. Không. Giới hạn yếu của một dãy con sẽ phải là $0$, vì mỗi tọa độ dần tới $0$, và theo định lý Schur dãy con đó sẽ dần tới $0$ theo chuẩn. Nhưng $\lVert e_n \rVert_1 = 1$. Hình cầu không compact yếu, theo @thm:wtop-reflexive-ball hoặc theo @thm:refl-not-reflexive.
3. $\varphi(x) = \lVert x - e_1 \rVert^2 - 1$. Giá trị nhỏ nhất của nó là $-1$, tại điểm $e_1$.
:::

::: answer chk:wtop-krein-milman
1. Các điểm cực biên của tam giác là ba đỉnh của nó, và của hình vuông là bốn đỉnh.
2. Không. Mỗi điểm của hình tròn mở là trung điểm của một đoạn thẳng ngắn nằm trong hình tròn, nên hình tròn không có điểm cực biên nào. Hình tròn không đóng, nên nó không compact.
3. Hình cầu là hình vuông với các đỉnh $\pm (1, 0)$ và $\pm (0, 1)$, xoay đi $45$ độ. Các đỉnh của nó là $\pm \delta_1$ và $\pm \delta_2$, như @prop:wtop-extreme-ck khẳng định.
:::

## Bài tập

::: solution exr:wtop-unit-vectors
1. Theo @thm:bop-dual-ellp mỗi $f \in (\ell^p)^*$ có dạng $f(x) = \sum_k b_k x_k$ với $b \in \ell^q$. Vậy $f(e_n) = b_n \to 0$, vì $\sum_k |b_k|^q < \infty$.
2. Mỗi $f \in c_0^*$ có dạng $f(x) = \sum_k a_k x_k$ với $a \in \ell^1$, nên $f(e_n) = a_n \to 0$.
3. Phiếm hàm của $b$ cho $b(e_n) = (-1)^{n+1}$, dãy này không hội tụ. Vậy $(e_n)$ không có giới hạn yếu trong $\ell^1$.
:::

::: solution exr:wtop-operators
1. $T x \in U(T x_0; g_1, \dots, g_n; \varepsilon)$ đúng khi $|g_i(T x) - g_i(T x_0)| < \varepsilon$ với mỗi $i$. Vậy nghịch ảnh là $U(x_0; g_1 \circ T, \dots, g_n \circ T; \varepsilon)$, và $g_i \circ T \in X^*$. Nghịch ảnh của các tập cơ sở là mở yếu, nên $T$ liên tục.
2. Với $g \in Y^*$, $g(T x_n) = (g \circ T)(x_n) \to (g \circ T)(x) = g(T x)$.
3. $\lVert T^n x \rVert^2 = \sum_{k > n} x_k^2 \to 0$, nên $T^n x \to 0$ theo chuẩn và theo tôpô yếu. Nhưng $T^n e_{n+1} = e_1$ với mỗi $n$, nên giới hạn của nó là $e_1$.
:::

::: solution exr:wtop-dirac-sequence
1. $|u(1/n) - u(0)| \le L/n$. Với $u(x) = \sqrt{x}$ hiệu này bằng $1/\sqrt{n}$, không bị chặn bởi một hằng số nhân với $1/n$. Vậy tốc độ của $\delta_{1/n}(u) \to \delta_0(u)$ phụ thuộc vào $u$.
2. $\eta_n(u) = \big( u(1/n) - u(0) \big) / (1/n) \to u'(0)$ theo định nghĩa đạo hàm. Với $u(x) = \sqrt{x}$, $\eta_n(u) = \sqrt{n}$, không hội tụ. Vậy $(\eta_n)$ không có giới hạn yếu-sao.
3. Cho $N = \{ \frac1n, \frac2n, \dots, 1 \}$. Khi đó $\mu_n$ tập trung trên $N$, và $\lambda(N) = 0$. Theo @def:radn-total-variation với phân hoạch $\{ N, [0, 1] \setminus N \}$,
$$ |\mu_n - \lambda|([0, 1]) \ge |\mu_n(N) - \lambda(N)| + |\mu_n([0, 1] \setminus N) - \lambda([0, 1] \setminus N)| = 1 + 1 = 2 . $$
Bất đẳng thức tam giác cho $\lVert \mu_n - \lambda \rVert \le 2$. Sự hội tụ yếu-sao đúng theo @prop:rmk-riemann-sums.
:::

::: solution exr:wtop-plane-balls
Hình cầu của $\lVert \cdot \rVert_1$ là một hình vuông với các đỉnh $\pm e_1$, $\pm e_2$. Hình cầu của $\lVert \cdot \rVert_\infty$ là hình vuông với các đỉnh $(\pm 1, \pm 1)$. Trong cả hai trường hợp các điểm cực biên là bốn đỉnh: một điểm trong hoặc một điểm nằm bên trong một cạnh là trung điểm của một đoạn thẳng ngắn trong hình vuông. Hình cầu của $\lVert \cdot \rVert_2$ là hình tròn, và mỗi điểm của đường tròn là điểm cực biên. Nếu $u = \frac12 (y + z)$ với $\lVert y \rVert, \lVert z \rVert \le 1$ và $\lVert u \rVert = 1$ thì đẳng thức hình bình hành cho $\lVert y - z \rVert^2 = 2 \lVert y \rVert^2 + 2 \lVert z \rVert^2 - 4 \lVert u \rVert^2 \le 0$, nên $y = z$. Mỗi hình vuông là bao lồi của các đỉnh của nó, và mỗi điểm của hình tròn nằm trên một dây cung nối hai điểm của đường tròn.
:::

::: solution exr:wtop-norms
1. Vì $x_n \rightharpoonup x$ nên $\langle x_n, x \rangle \to \langle x, x \rangle = \lVert x \rVert^2$. Vậy
$$ \lVert x_n - x \rVert^2 = \lVert x_n \rVert^2 - 2 \langle x_n, x \rangle + \lVert x \rVert^2 \to \lVert x \rVert^2 - 2 \lVert x \rVert^2 + \lVert x \rVert^2 = 0 . $$
2. Cho $y \in \ell^2$. Khi đó $\langle x_n, y \rangle = y_1 + t_n y_n$. Nếu $(t_n)$ bị chặn thì $t_n y_n \to 0$ và $x_n \rightharpoonup e_1$. Nếu $x_n \rightharpoonup e_1$ thì các chuẩn $\lVert x_n \rVert = \sqrt{1 + t_n^2}$ bị chặn theo @prop:wtop-bounded. Vậy $x_n \rightharpoonup e_1$ đúng khi $(t_n)$ bị chặn. Cả $\lVert x_n \rVert \to 1$ và $\lVert x_n - e_1 \rVert = |t_n| \to 0$ đều đúng khi và chỉ khi $t_n \to 0$, như phần 1 dự đoán.
3. Cho $f \in c_0^*$ được cho bởi $a \in \ell^1$. Khi đó $f(x_n) = a_1 + a_n \to a_1 = f(e_1)$, nên $x_n \rightharpoonup e_1$. Với $n \ge 2$, $\lVert x_n \rVert_\infty = 1$. Nhưng $\lVert x_n - e_1 \rVert_\infty = \lVert e_n \rVert_\infty = 1$.
:::

::: solution exr:wtop-ball-c
1. Cho $\lVert x \rVert_\infty \le 1$. Nếu $|x_N| < 1$ với một $N$ nào đó, đặt $\varepsilon = 1 - |x_N|$. Khi đó $x \pm \varepsilon e_N$ nằm trong $\overline{B}_c$ và có trung điểm $x$, nên $x$ không phải điểm cực biên. Nếu $|x_k| = 1$ với mỗi $k$ thì $|x_k - x_m|$ bằng $0$ hoặc $2$, và $x$ là một dãy Cauchy, nên $x_k = x_m$ với mọi $k$ và $m$ đủ lớn. Ngược lại, cho $x_k \in \{ -1, 1 \}$ với mỗi $k$, và cho $x = \frac12 (y + z)$ trong hình cầu. Khi đó $|y_k|, |z_k| \le 1$ và $\frac12 (y_k + z_k) = x_k = \pm 1$ cho $y_k = z_k = x_k$. Vậy $x$ là điểm cực biên. Một đẳng cấu đẳng cự biến các điểm cực biên của hình cầu lên các điểm cực biên của hình cầu. Hình cầu của $c$ có điểm cực biên, chẳng hạn $(1, 1, \ldots)$, còn hình cầu của $c_0$ không có điểm cực biên nào (@prop:wtop-c0-not-dual).
2. Cùng lập luận đó cho thấy các điểm cực biên của $\overline{B}_{\ell^\infty}$ là mọi dãy với $x_k \in \{ -1, 1 \}$ với mỗi $k$.
3. Cho $\lVert x \rVert_1 \le 1$. Nếu $\lVert x \rVert_1 < 1$ thì $x$ là trung điểm của $x \pm \varepsilon e_1$ với $\varepsilon = 1 - \lVert x \rVert_1$. Cho $\lVert x \rVert_1 = 1$, và cho $x_j \ne 0$ và $x_k \ne 0$ với $j \ne k$. Đặt $\varepsilon = \min(|x_j|, |x_k|)$ và $d = \varepsilon (\operatorname{sign}(x_j) \, e_j - \operatorname{sign}(x_k) \, e_k)$. Khi đó $\lVert x + d \rVert_1 = \lVert x - d \rVert_1 = 1$, và $x$ là trung điểm của $x \pm d$. Vậy một điểm cực biên chỉ có một tọa độ khác $0$, và nó là $\pm e_n$. Ngược lại, cho $e_n = \frac12 (y + z)$ trong hình cầu. Khi đó $y_n = z_n = 1$, nên các tọa độ khác của $y$ và $z$ bằng $0$, và $y = z = e_n$. Điều tương tự đúng với $-e_n$. Một điểm $x$ có hữu hạn tọa độ khác $0$ và $\lVert x \rVert_1 \le 1$ là tổ hợp lồi $\sum_k |x_k| \operatorname{sign}(x_k) \, e_k + (1 - \lVert x \rVert_1) \big( \frac12 e_1 + \frac12 (-e_1) \big)$ của các $\pm e_k$. Các điểm này trù mật trong hình cầu. Điều này phù hợp với @thm:wtop-krein-milman, vì hình cầu của $\ell^1 = c_0^*$ compact yếu-sao, và bao đóng yếu-sao chứa bao đóng theo chuẩn.
:::

::: solution exr:wtop-not-norm
1. Tích phân từng phần cho
$$ \nu_n(u) = \frac{u(0) - u(1)}{2 \pi n} + \frac{1}{2 \pi n} \int_0^1 u'(x) \cos(2 \pi n x) \, dx , $$
nên $|\nu_n(u)| \le (2 \lVert u \rVert_\infty + \lVert u' \rVert_\infty) / (2 \pi n) \to 0$.
2. Theo @prop:radn-density-parts, $|\nu_n|$ có mật độ $|\sin(2 \pi n x)|$. Phép đổi biến $y = n x$ và chu kỳ $1$ cho $\int_0^1 |\sin(2 \pi n x)| \, dx = \int_0^1 |\sin(2 \pi y)| \, dy = 2 \int_0^{1/2} \sin(2 \pi y) \, dy = \frac{2}{\pi}$.
3. Cho $u \in C[0, 1]$ và $\varepsilon > 0$. Theo @thm:sw-weierstrass có một đa thức $p$ với $\lVert u - p \rVert_\infty < \varepsilon$. Khi đó $|\nu_n(u)| \le \lVert \nu_n \rVert \, \varepsilon + |\nu_n(p)| < \varepsilon + |\nu_n(p)|$, và $\nu_n(p) \to 0$ theo phần 1. Vậy $\nu_n \to 0$ yếu-sao. Một giới hạn theo chuẩn cũng sẽ là một giới hạn yếu-sao, nên nó sẽ bằng $0$. Nhưng $\lVert \nu_n \rVert = 2/\pi$.
:::

::: solution exr:wtop-sphere-l2
1. Theo @thm:hahn-norming, $\lVert x \rVert = \sup \{ |f(x)| : f \in X^*, \lVert f \rVert \le 1 \}$. Vậy $\overline{B}_X$ là giao của các tập đóng yếu $\{ x : |f(x)| \le 1 \}$, và nó đóng yếu. Nó chứa $S$, nên nó chứa bao đóng yếu của $S$. Ngược lại, cho $\lVert x_0 \rVert < 1$, và cho $U = U(x_0; f_1, \dots, f_n; \varepsilon)$. Như trong Mục 7.2, có một $y \ne 0$ với $f_i(y) = 0$ với mỗi $i$, nên $x_0 + t y \in U$ với mỗi $t \in \mathbb{R}$. Hàm $t \mapsto \lVert x_0 + t y \rVert$ liên tục, nhỏ hơn $1$ tại $t = 0$, và ít nhất bằng $t \lVert y \rVert - \lVert x_0 \rVert$. Vậy nó nhận giá trị $1$ tại một $t > 0$ nào đó, và $x_0 + t y \in U \cap S$. Do đó mỗi lân cận yếu của $x_0$ đều gặp $S$, và bao đóng yếu của $S$ là $\overline{B}_X$. Nếu $B_X$ mở yếu thì nó sẽ là một lân cận yếu của $0$ không gặp $S$.
2. $\lVert x + t e_n \rVert^2 = \lVert x \rVert^2 + 2 t x_n + t^2$, nên $t_n = -x_n + \sqrt{x_n^2 + 1 - \lVert x \rVert^2}$ là một nghiệm dương. Vì $x_n \to 0$ nên $t_n \to \sqrt{1 - \lVert x \rVert^2}$, và $(t_n)$ bị chặn. Với $y \in \ell^2$, $\langle t_n e_n, y \rangle = t_n y_n \to 0$. Vậy $x + t_n e_n \rightharpoonup x$.
3. Theo định lý Schur, $x_n \to x$ theo chuẩn, nên $\lVert x \rVert = \lim_n \lVert x_n \rVert = 1$. Trong $\ell^1$ các giới hạn yếu của các dãy trong $S$ nằm trong $S$, nhưng bao đóng yếu của $S$ là toàn bộ hình cầu. Vậy bao đóng yếu của một tập có thể lớn hơn tập các giới hạn yếu của các dãy trong nó. Cần đến lưới để mô tả bao đóng yếu.
:::

::: solution exr:wtop-direct-nearest
1. $\lVert (1, t) \rVert_\infty = \max(1, |t|) \ge 1$, với dấu bằng đúng khi $|t| \le 1$. Vậy mỗi điểm $(1, t)$ với $|t| \le 1$ là một điểm gần $0$ nhất.
2. Cho $g(f) = \int_0^1 t f(t) \, dt$, một phiếm hàm bị chặn trên $L^1[0, 1]$ với $|g(f)| \le \lVert f \rVert_1$. Khi đó $A = \{ g = 1 \}$ đóng và lồi. Nếu $f \in A$ thì $1 = g(f) \le \int_0^1 t |f(t)| \, dt \le \lVert f \rVert_1$. Dấu bằng ở bước thứ hai đòi hỏi $\int_0^1 (1 - t) |f(t)| \, dt = 0$, nên $f = 0$ hầu khắp nơi, điều này sai với $f \in A$. Vậy mỗi điểm của $A$ có chuẩn lớn hơn $1$. Đặt $f_m = a_m m \mathbb{1}_{[1 - 1/m, 1]}$, với $a_m = (1 - \frac{1}{2m})^{-1}$. Khi đó $g(f_m) = a_m (1 - \frac{1}{2m}) = 1$, và $\lVert f_m \rVert_1 = a_m \to 1$. Vậy khoảng cách là $1$.
3. Cho $g(x) = \sum_k (1 - 2^{-k}) x_k$ trên $\ell^1$. Nếu $g(x) = 1$ thì $1 \le \sum_k (1 - 2^{-k}) |x_k| < \lVert x \rVert_1$, vì $x \ne 0$. Các điểm $e_k / (1 - 2^{-k})$ nằm trong $A$, với chuẩn dần tới $1$. Vậy khoảng cách là $1$ và không đạt được. Cả $L^1[0, 1]$ lẫn $\ell^1$ đều không phản xạ, và @prop:wtop-direct-method không áp dụng được.
:::

::: solution exr:wtop-mazur
1. Cho $C_n = \overline{\operatorname{conv}} \{ x_n, x_{n+1}, \ldots \}$. Nó lồi và đóng theo chuẩn, nên nó đóng yếu theo phần 1. Nếu $x \notin C_n$ thì phần bù của $C_n$ là một lân cận yếu của $x$, nên nó chứa $x_m$ với mọi $m$ đủ lớn, điều này sai. Vậy $x \in C_n$, và có một $y_n \in \operatorname{conv} \{ x_n, x_{n+1}, \ldots \}$ với $\lVert y_n - x \rVert < \frac1n$.
2. Cho $|u_n| \le M$. Theo @thm:rmk-dual mỗi $f \in C[0, 1]^*$ có dạng $f(u) = \int u \, d\nu$ với một độ đo Radon có dấu $\nu = \nu^+ - \nu^-$. Hằng số $M$ khả tích đối với các độ đo hữu hạn $\nu^\pm$, nên định lý hội tụ bị trội cho $\int u_n \, d\nu^\pm \to 0$. Vậy $f(u_n) \to 0$.
3. Các hàm lều $u_n$ bằng $0$ ngoài $[\frac{1}{n+1}, \frac1n]$, và các khoảng này chỉ gặp nhau tại đầu mút, nơi các hàm lều bằng $0$. Vậy $y_n = \frac1n (u_n + u_{n+1} + \dots + u_{2n-1})$ có $\lVert y_n \rVert_\infty = \frac1n \to 0$. Theo phần 2, $u_n \rightharpoonup 0$, và $y_n$ là một tổ hợp lồi của $u_n, u_{n+1}, \ldots$.
4. Mỗi tập $\{ \varphi \le c \}$ lồi và đóng theo chuẩn, nên nó đóng yếu theo @thm:wtop-mazur. Cho $x_n \rightharpoonup x$, và giả sử $\varphi(x) > c > \liminf_n \varphi(x_n)$ với một $c \in \mathbb{R}$ nào đó. Vô hạn số $x_n$ nằm trong $\{ \varphi \le c \}$, và chúng tạo thành một dãy con hội tụ yếu tới $x$, nên $\varphi(x) \le c$, điều này sai. Với $\varphi(x) = \sum_k k x_k^2$, mỗi tổng riêng $\varphi_N(x) = \sum_{k \le N} k x_k^2$ lồi và liên tục, và $\varphi = \sup_N \varphi_N$, vì các số hạng đều ít nhất bằng $0$. Vậy $\varphi$ lồi, và $\{ \varphi \le c \} = \bigcap_N \{ \varphi_N \le c \}$ đóng. Các điểm $e_n / \sqrt{n}$ dần tới $0$ theo chuẩn, và $\varphi(e_n / \sqrt{n}) = 1$ với mỗi $n$, trong khi $\varphi(0) = 0$. Vậy $\varphi$ không liên tục tại $0$, và @cor:wtop-lower-semicontinuous không áp dụng được. Nếu $x_n \rightharpoonup x$ và $\varphi(x_n) \le C$ thì $\varphi(x) \le \liminf_n \varphi(x_n) \le C$.
:::

::: solution exr:wtop-polar-compact
1. Cho $f \in U^\circ$. Nếu $\lVert x \rVert < r$ thì $x \in U$ và $|f(x)| \le 1$. Vậy $\lVert f \rVert \le 1/r$. Như trong Mục 7.4, $U^\circ$ đóng yếu-sao. Nó là một tập con đóng yếu-sao của $\frac1r \overline{B}_{X^*}$, tập này compact yếu-sao theo @thm:wtop-alaoglu, nên nó compact yếu-sao.
2. Với mỗi $x$, ánh xạ $f \mapsto f(x)$ liên tục yếu-sao trên tập compact $C$, nên $\sup_{f \in C} |f(x)| < \infty$. Theo @thm:baire-uniform-boundedness, $\sup_{f \in C} \lVert f \rVert < \infty$.
3. Cho $M$ là bao tuyến tính của $x_1, \dots, x_n$. Nó có số chiều hữu hạn, nên nó đóng (@cor:nsp-finite-dim), và $M \ne X$. Lấy $x \notin M$. Theo @cor:hahn-closed-convex có một $f \in X^*$ với $\sup_M f < f(x)$. Vì $M$ là một không gian con nên $f = 0$ trên $M$. Vậy $t f$ nằm trong tập cực của $\{ x_1, \dots, x_n \}$ với mỗi $t \in \mathbb{R}$. Ánh xạ liên tục yếu-sao $g \mapsto g(x)$ nhận các giá trị $t f(x)$ trên tập cực, và chúng không bị chặn. Vậy tập cực không compact yếu-sao.
4. $X^*$ là một không gian Banach (@prop:bop-dual-complete). Theo @thm:wtop-reflexive-ball áp dụng cho $X^*$, hình cầu của nó compact yếu đúng khi $X^*$ phản xạ. Theo @thm:refl-dual-reflexive, điều này đúng khi và chỉ khi $X$ phản xạ.
:::

::: solution exr:wtop-sequential
1. Mỗi số hạng của chuỗi nhiều nhất là $2^{-k} \cdot 2$, nên $d$ hữu hạn. Nó đối xứng và thỏa mãn bất đẳng thức tam giác, theo từng số hạng. Nếu $d(f, g) = 0$ thì $f = g$ trên tập trù mật các $x_k$ trong $\overline{B}_X$, nên $f = g$ trên $\overline{B}_X$ do tính liên tục, và trên $X$ do tính tuyến tính.
2. Cố định $g$. Mỗi tổng hữu hạn $\sum_{k \le N} 2^{-k} |f(x_k) - g(x_k)|$ liên tục yếu-sao theo $f$, và phần còn lại của chuỗi nhiều nhất là $2^{1-N}$. Vậy $f \mapsto d(f, g)$ là giới hạn đều của các hàm liên tục yếu-sao, và nó liên tục yếu-sao. Do đó mỗi hình cầu của $d$ là mở yếu-sao, và ánh xạ đồng nhất liên tục. Miền xác định của nó compact theo @thm:wtop-alaoglu, và miền giá trị của nó là một không gian mêtric, nên là Hausdorff. Theo @thm:tcpt-homeomorphism nó là một phép đồng phôi.
3. Một dãy bị chặn nằm trong một $r \overline{B}_{X^*}$ nào đó, tập này là ảnh của $\overline{B}_{X^*}$ qua phép đồng phôi yếu-sao $f \mapsto r f$. Vậy dãy nằm trong một không gian mêtric compact, và @thm:cpt-sequential-equivalence cho một dãy con hội tụ.
:::

::: solution exr:wtop-minkowski
1. Trường hợp $n = 1$ là một đoạn thẳng, bao lồi của hai đầu mút của nó. Cho $n \ge 2$ và $p \in A$. Nếu $p$ nằm trên biên của $A$, lấy $q_j \notin A$ với $q_j \to p$. Theo @thm:hahn-separation-strict có các phiếm hàm tuyến tính $\psi_j$ có chuẩn $1$ với $\psi_j(q_j) > \max_A \psi_j$. Một dãy con của $(\psi_j)$ dần tới một $\psi$ nào đó có chuẩn $1$, và $\psi(p) \ge \max_A \psi$. Mặt $A_\psi$ compact và lồi, và nằm trong siêu phẳng $\{ \psi = \psi(p) \}$, một bản sao của $\mathbb{R}^{n-1}$. Theo quy nạp $p \in \operatorname{conv}(\operatorname{ext} A_\psi)$, và $\operatorname{ext} A_\psi \subseteq \operatorname{ext} A$, như trong bước 3 của chứng minh @thm:wtop-krein-milman. Nếu $p$ là một điểm trong thì một đường thẳng qua $p$ cắt $A$ theo một đoạn thẳng có hai đầu mút $a$, $b$ là các điểm biên, và $p \in \operatorname{conv} \{ a, b \}$. Mỗi điểm $a$ và $b$ là một tổ hợp lồi của các điểm cực biên.
2. Các điểm $(0, 0, \pm 1)$ và các điểm của đường tròn khác $0$ là điểm cực biên. Với một điểm $c$ của đường tròn, phiếm hàm $\psi(x, y, z) = (c_1 - 1) x + c_2 y$ đạt giá trị lớn nhất trên $A$ chỉ tại $c$, khi $c \ne 0$. Nhưng $0$ là trung điểm của $(0, 0, 1)$ và $(0, 0, -1)$, nên nó không phải điểm cực biên, và nó là giới hạn của các điểm của đường tròn.
3. Cho $E$ là không gian cùng với tôpô của nó, như trong chứng minh của @thm:wtop-krein-milman, và cho $u \in \operatorname{ext} A \setminus F$. Các tập cơ sở của các Mục 7.2 và 7.4 với $\le$ thay cho $<$ là các lân cận lồi đóng của $0$. Vì $F$ đóng nên một trong số chúng, $V$, có $(u + V) \cap F = \emptyset$, và $V = -V$. Khi đó $u \notin F + V$: nếu $u = x + v$ với $x \in F$ và $v \in V$ thì $x = u - v \in u + V$. Tập $F$ compact, nên nó nằm trong hữu hạn tập $x_i + V$ với $x_i \in F$, $i = 1, \dots, m$. Cho $A_i$ là bao đóng của $\operatorname{conv}(F \cap (x_i + V))$. Nó lồi và compact, và $A_i \subseteq A \cap (x_i + V)$, vì $x_i + V$ đóng và lồi. Bao lồi của $A_1 \cup \dots \cup A_m$ là ảnh của tập compact gồm các điểm $(a_1, \dots, a_m, t_1, \dots, t_m)$ với $a_i \in A_i$, $t_i \ge 0$ và $\sum_i t_i = 1$ qua ánh xạ liên tục tới $\sum_i t_i a_i$. Vậy nó compact, và nó đóng. Nó lồi, chứa $F$, và nằm trong $A$, nên nó là $A$. Do đó $u = \sum_i t_i a_i$ với $a_i \in A_i$. Vì $u$ là điểm cực biên nên $u = a_i$ với mỗi $i$ có $t_i > 0$, theo quy nạp trên số các chỉ số $i$ đó. Vậy $u \in A_i \subseteq x_i + V \subseteq F + V$, điều này sai.
:::

::: solution exr:wtop-not-metrizable
1. Đặt $Q x = (f_1(x), \dots, f_n(x))$. Hạt nhân của $Q$ nằm trong hạt nhân của $f$, nên $f = g \circ Q$ với một $g$ tuyến tính trên $Q(X) \subseteq \mathbb{R}^n$. Mở rộng $g$ một cách tuyến tính lên $\mathbb{R}^n$, khi đó $g(y) = \sum_i c_i y_i$, và $f = \sum_i c_i f_i$.
2. Cho $f \in X^*$. Tập $\{ |f| < 1 \}$ là một lân cận yếu của $0$, nên nó chứa một hình cầu tâm $0$ bán kính $\frac1m$, và tập cơ sở $U_m = U(0; f_{m, 1}, \dots, f_{m, k_m}; \varepsilon_m)$ nằm trong hình cầu đó. Nếu $f_{m, i}(x) = 0$ với mỗi $i$ thì $t x \in U_m$ với mỗi $t \in \mathbb{R}$, nên $|t f(x)| < 1$ với mỗi $t$, và $f(x) = 0$. Theo phần 1, $f$ là một tổ hợp tuyến tính của các $f_{m, i}$.
3. Vậy $X^*$ là hợp của các bao tuyến tính $F_m$ của $f_{m, 1}, \dots, f_{m, k_m}$. Mỗi $F_m$ đóng (@cor:nsp-finite-dim), và $X^*$ đầy đủ (@prop:bop-dual-complete). Theo @thm:baire-category một $F_m$ nào đó chứa một hình cầu, và một không gian con chứa một hình cầu là toàn bộ không gian. Vậy $X^*$ có số chiều hữu hạn $d$. Nếu $g_1, \dots, g_d$ là một cơ sở thì ánh xạ $x \mapsto (g_1(x), \dots, g_d(x))$ là đơn ánh theo @cor:hahn-separates-points, nên $X$ có số chiều nhiều nhất là $d$. Điều này mâu thuẫn với giả thiết.
:::

::: solution exr:wtop-alaoglu-1940
1. Theo @prop:fil-image-ultrafilter, ảnh của $\mathcal{U}$ là một siêu lọc trên đoạn compact $I_x = [-\lVert x \rVert, \lVert x \rVert]$. Theo @thm:fil-compact-ultrafilters nó hội tụ, và giới hạn của nó là duy nhất vì $I_x$ là Hausdorff.
2. Mỗi tập $\{ g : |g(z) - f(z)| < \varepsilon \}$ với $z = x, y, x + y$ thuộc $\mathcal{U}$, theo phần 1. Giao của chúng thuộc $\mathcal{U}$, nên nó chứa một $g$ nào đó. Vì $g$ tuyến tính nên $|f(x + y) - f(x) - f(y)| < 3 \varepsilon$. Vậy $f$ cộng tính, và tương tự $f(t x) = t f(x)$. Ngoài ra $|f(x)| \le \lVert x \rVert$, vì $f(x) \in I_x$.
3. Một tập cơ sở $V(f; x_1, \dots, x_n; \varepsilon)$ là giao của $n$ tập thuộc $\mathcal{U}$, nên nó thuộc $\mathcal{U}$. Vậy $\mathcal{U}$ hội tụ tới $f$. Mỗi siêu lọc trên $\overline{B}_{X^*}$ đều hội tụ, và $\overline{B}_{X^*}$ compact theo @thm:fil-compact-ultrafilters. Chứng minh này dùng siêu lọc thay cho định lý Tychonoff. Cả hai đều dựa trên tiên đề chọn.
:::

::: solution exr:wtop-de-branges-1959
1. Như trong chứng minh của @thm:wtop-de-branges, $|\mu|(K) = 1$, và với mỗi $h \in \mathcal{A}$ có $\lVert h \rVert_\infty \le 1$, độ đo $|\mu|$ bằng $0$ trên $\{ h \ne r_h \}$. Tập $P$ của chứng minh đó có $|\mu|(K \setminus P) = 0$, và mỗi $h \in \mathcal{A}$ là hằng trên $P$, vì một bội của $h$ có chuẩn nhiều nhất là $1$. Vậy không có $h \in \mathcal{A}$ nào tách hai điểm của $P$, và $u$ là hằng trên $P$, với một giá trị $b$. Khi đó $\int u \, d\mu = b \, \mu(P) = b \int 1 \, d\mu = 0$, vì $1 \in \mathcal{A}$.
2. Ánh xạ $\nu \mapsto \int u \, d\nu$ tuyến tính và liên tục yếu-sao trên $C(K)^*$. Nó bằng $0$ trên $\operatorname{ext} W$ theo phần 1, nên nó bằng $0$ trên $\operatorname{conv}(\operatorname{ext} W)$ và trên bao đóng yếu-sao của tập này, mà bao đóng đó là $W$ theo @thm:wtop-krein-milman.
3. Nếu $u \notin \overline{\mathcal{A}}$ thì chứng minh của @thm:wtop-de-branges cho một điểm $\nu \in W$ với $\int u \, d\nu \ne 0$, trái với phần 2. Vậy $\overline{\mathcal{A}}$ là tập mọi $u \in C(K)$ là hằng trên mỗi tập $\{ s : h(s) = h(t) \text{ với mỗi } h \in \mathcal{A} \}$. Giới hạn đều của các hàm như vậy lại là một hàm như vậy, nên tập này đúng bằng bao đóng. Nếu $\mathcal{A}$ tách điểm thì các tập này chỉ gồm một điểm, và $\overline{\mathcal{A}} = C(K)$.
:::

::: solution exr:wtop-empirical-compute
1. Chương trình cho các giá trị sau, với các cận của @eq:wtop-geometric trong ngoặc.

| $n$ | $c_1$ | $c_2$ | $c_3$ | $c_4$ | $c_5$ |
| --- | --- | --- | --- | --- | --- |
| $10^2$ | $0.01006$ $(0.01037)$ | $0.00923$ $(0.01948)$ | $0.01066$ $(0.01448)$ | $0.00944$ $(0.01135)$ | $0.01477$ $(0.04516)$ |
| $10^3$ | $0.00052$ $(0.00104)$ | $0.00058$ $(0.00195)$ | $0.00041$ $(0.00145)$ | $0.00041$ $(0.00114)$ | $0.00095$ $(0.00452)$ |
| $10^4$ | $0.00003$ $(0.00010)$ | $-0.00003$ $(0.00019)$ | $0.00012$ $(0.00014)$ | $0.00011$ $(0.00011)$ | $-0.00013$ $(0.00045)$ |

Mỗi giá trị nằm trong cận của nó, và các cận giảm như $1/n$.

2. Dán hai đầu mút của $[0, 1]$ thành một đường tròn. Theo @prop:wtop-sequential, mỗi dãy con của các độ đo thực nghiệm có một dãy con của nó hội tụ yếu-sao tới một độ đo xác suất $\mu$. Các tích phân của $\cos(2 \pi k x)$ và $\sin(2 \pi k x)$ theo độ đo này bằng $0$ với $k \ge 1$, như với độ đo Lebesgue $\lambda$. Các đa thức lượng giác tạo thành một đại số chứa các hàm hằng và tách các điểm của đường tròn, nên chúng trù mật trong các hàm liên tục trên đường tròn theo @thm:sw-stone-weierstrass. Vậy $\mu = \lambda$. Mỗi dãy con có một dãy con của nó dần tới $\lambda$, nên cả dãy dần tới $\lambda$ trong mêtric của @prop:wtop-sequential.
3. Quỹ đạo là $0, \frac25, \frac45, \frac15, \frac35$, với chu kỳ $5$. Các giá trị chính xác là $c_1 = c_2 = c_3 = c_4 = 0$ và $c_5 = 1$, vì các điểm $e^{2 \pi i k x_j}$ chạy qua các căn bậc năm của đơn vị, mỗi căn một lần, với $k = 1, \dots, 4$. Chương trình in $0.00000$ cho $c_1$ và $c_2$, $-0.00000$ cho $c_3$ và $c_4$, ở đó sai số làm tròn để lại một giá trị âm rất nhỏ, và $1.00000$ cho $c_5$. Các độ đo thực nghiệm dần tới $\frac15 (\delta_0 + \delta_{1/5} + \delta_{2/5} + \delta_{3/5} + \delta_{4/5})$.
:::

::: solution exr:wtop-lean
```lean
import Mathlib.Analysis.Normed.Module.WeakDual

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]

example : IsCompact (WeakDual.toStrongDual ⁻¹' Metric.closedBall (0 : StrongDual ℝ E) 1) :=
  WeakDual.isCompact_closedBall (𝕜 := ℝ) 0 1
```

`WeakDual ℝ E` là đối ngẫu với tôpô yếu-sao, và `WeakDual.toStrongDual` là ánh xạ đồng nhất tới đối ngẫu với chuẩn. Vậy tập này là hình cầu đơn vị đóng của đối ngẫu, xét trong tôpô yếu-sao. Mathlib chứng minh định lý bằng định lý Tychonoff, như trong Mục 7.5.
:::
