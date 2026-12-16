---
title: Lời giải
source: content/N3-real-analysis/14-stone-weierstrass/solutions.md
source_hash: "52bb1a59"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:sw-weierstrass
1. $\int_{-1}^{1} (1 - t^2) \, dt = \frac43$, nên $c_1 = \frac34$. Với $\int_0^1 u(1 - u) \, du = \frac16$ và $\int_0^1 u(1 - u)(u - x)^2 \, du = \frac1{20} - \frac x6 + \frac{x^2}6$,
$$ P_1(x) = \frac34 \Big( \frac16 - \frac1{20} + \frac x6 - \frac{x^2}6 \Big) = \frac7{80} + \frac x8 - \frac{x^2}8 . $$
2. Nó cho $f(x) = \int_{-1}^{1} f(x) Q_n(t) \, dt$, nên $P_n(x) - f(x)$ là tích phân của $\big( f(x + t) - f(x) \big) Q_n(t)$. Đây là bước đầu tiên của phép đánh giá trong chứng minh của @thm:sw-weierstrass.
3. Tổng các trọng số $b_{n,k}(x)$ của các điểm $k/n$ với $|k/n - x| \ge \delta$ nhiều nhất là $x(1 - x)/(n\delta^2)$, theo tổng thứ ba của @eq:fs-moments. Cận này tiến tới $0$ đều theo $x$.
:::

::: answer chk:sw-algebras
1. Hàm $x^3$ là đơn ánh, nên các đa thức theo $x^3$ tách điểm. Không có các hằng số, chúng đều triệt tiêu tại $0$.
2. Có, phép cộng, phép nhân với hằng số và phép nhân giữ nguyên $f(0) = f(1)$. Chúng không tách $0$ khỏi $1$. Chúng tách mọi cặp điểm khác.
3. Với $g = h = k = x$, $x_1 = 1$ và $x_2 = 2$: $u = x^2 - x$ với $u(2) = 2$, và $v = x^2 - 2x$. Với $c_1 = 0$ và $c_2 = 1$ ta được $f = \frac12 (x^2 - x)$, và $f(1) = 0$, $f(2) = 1$.
:::

::: answer chk:sw-lattices
1. Từ $p_2(t) = t - \frac{t^2}8$ ta được $p_3(t) = \frac32 t - \frac58 t^2 + \frac18 t^3 - \frac1{128} t^4$. Tại $t = \frac14$: $p_3(\frac14) = 0.33786$, và sai số là $0.5 - 0.33786 = 0.16214$.
2. $\max(f, g, h) = \max\big( \max(f, g), h \big)$. Tại mỗi điểm, $-\max(-a, -b)$ là số đối của số lớn hơn trong hai số $-a$ và $-b$, tức là số nhỏ hơn trong hai số $a$ và $b$.
3. Giá trị lớn nhất và giá trị nhỏ nhất của hai hàm tăng là hàm tăng, nên tập đó là một dàn. Nó không thỏa mãn điều kiện: với $x < y$, không có hàm tăng $h$ nào có $h(x) = 1$ và $h(y) = 0$. Nó không trù mật, vì nó đóng và không chứa $1 - x$.
:::

::: answer chk:sw-theorem
1. Hàm $e^x$ đơn ánh và dương. Vậy đại số do nó sinh ra tách điểm và không triệt tiêu tại điểm nào, và nó trù mật trong $C[0, 1]$. Trên $[0, \pi]$, $\sin \frac\pi4 = \sin \frac{3\pi}4$, nên đại số sinh bởi $\sin x$ không tách hai điểm này, và nó không trù mật.
2. Đường tròn đóng và bị chặn trong $\mathbb{R}^2$, nên nó compact (@thm:cpt-heine-borel). Các đa thức theo $x$ và $y$ chứa $1$, và các tọa độ tách điểm.
3. Mọi phần tử của nó triệt tiêu tại $0$. Bao đóng của nó là $\{ f \in C[0, 1] : f(0) = 0 \}$ theo @exr:sw-vanishing-point.
:::

::: answer chk:sw-complex
1. $\cos^3 \theta = \frac18 (e^{i\theta} + e^{-i\theta})^3 = \frac34 \cos\theta + \frac14 \cos 3\theta$.
2. Có, vì $\cos j\theta \cos k\theta = \frac12 \big( \cos (j + k)\theta + \cos (j - k)\theta \big)$. Trên $[0, \pi]$, hàm $\cos\theta$ đơn ánh, nên đại số tách điểm ở đó. Trên $[0, 2\pi]$, mỗi phần tử nhận cùng một giá trị tại $\theta$ và $2\pi - \theta$.
3. Nếu $P_n \to f$ đều, thì $f(\theta + 2\pi) - f(\theta) = \lim_n \big( P_n(\theta + 2\pi) - P_n(\theta) \big) = 0$.
:::

::: answer chk:sw-applications
1. Hình tròn đóng và bị chặn trong $\mathbb{R}^2$, do đó compact theo @thm:cpt-heine-borel. Các đa thức theo $x$ và $y$ trù mật theo @cor:sw-several-variables.
2. Khi đó $\int_0^1 g p = 0$ với mỗi đa thức chẵn $p$. Các đa thức chẵn trù mật trong $C[0, 1]$ (@ex:sw-weierstrass-again), và chứng minh của @prop:sw-moments dùng được với các đa thức chẵn $p_n \to g$.
3. $t^2 = e^{-2x}$.
:::

::: answer chk:sw-chebyshev
1. Trên $[-1, 2]$, giá trị lớn nhất của $x^2$ là $4$ và giá trị nhỏ nhất là $0$. Hằng số tốt nhất là $2$, với sai số $2$, và sai số $x^2 - 2$ nhận giá trị $-2$ tại $0$ và $2$ tại $2$.
2. $T_4 = 2x T_3 - T_2 = 8x^4 - 8x^2 + 1$. Tại $x = \cos \frac\pi4$, $x^2 = \frac12$, nên $T_4 = 2 - 4 + 1 = -1 = \cos \pi$.
3. Theo @prop:sw-chebyshev-minimal, giá trị nhỏ nhất là $2^{-2} = \frac14$, đạt được với $x^3 - \frac34 x = \frac14 T_3$.
:::

## Bài tập

::: solution exr:sw-separate
1. Một đại số chứa $1$, nên nó không triệt tiêu tại điểm nào. Nó không tách $-\frac12$ khỏi $\frac12$.
2. Trên $[0, \pi]$, đại số không tách $\frac\pi4$ khỏi $\frac{3\pi}4$. Trên $[-\frac\pi2, \frac\pi2]$, hàm $\sin x$ đơn ánh, nên đại số tách điểm. Cả hai đại số đều chứa $1$.
3. Một đại số. Hàm $x - \frac12$ đơn ánh, nên nó tách điểm. Mọi phần tử của nó triệt tiêu tại $\frac12$.
4. Một đại số chứa $1$. Nó không tách $(x, 0)$ khỏi $(x, 1)$.
:::

::: solution exr:sw-chebyshev-small
1. $T_4 = 8x^4 - 8x^2 + 1$ và $T_5 = 2x T_4 - T_3 = 16x^5 - 20x^3 + 5x$. Các nghiệm của $T_4$ là $\cos\frac{(2k - 1)\pi}8$, tức là $\pm 0.9239$ và $\pm 0.3827$. Các điểm cực trị là $\cos\frac{k\pi}4$: $1$, $0.7071$, $0$, $-0.7071$, $-1$, với các giá trị $1, -1, 1, -1, 1$.
2. Đồng nhất thức $T_n(\cos\theta) = \cos n\theta$ đúng với mọi $\theta$ thực, vì hệ thức truy hồi đến từ một công thức đúng với mọi $\theta$. Vậy $T_m(T_n(\cos\theta)) = T_m(\cos n\theta) = \cos mn\theta = T_{mn}(\cos\theta)$, và mỗi $x \in [-1, 1]$ là một $\cos\theta$ nào đó.
3. $T_n(1) = T_n(\cos 0) = 1$. Vì $-\cos\theta = \cos(\pi - \theta)$, ta có $T_n(-\cos\theta) = \cos(n\pi - n\theta) = (-1)^n \cos n\theta$.
:::

::: solution exr:sw-square-root-line
1. Giá trị lớn nhất là $1$ và giá trị nhỏ nhất là $0$, nên hằng số tốt nhất là $\frac12$, với sai số $\frac12$.
2. Đặt $e(x) = \sqrt x - x - \frac18$. Hàm này lõm, và $e'(x) = \frac1{2\sqrt x} - 1$ bằng không tại $x = \frac14$. Vậy giá trị lớn nhất của nó là $e(\frac14) = \frac18$ và giá trị nhỏ nhất là $e(0) = e(1) = -\frac18$. Các giá trị $-\frac18$, $\frac18$, $-\frac18$ tại $0$, $\frac14$, $1$ đổi dấu xen kẽ, và $n + 2 = 3$. Theo @thm:sw-equioscillation, $x + \frac18$ là xấp xỉ tốt nhất.
:::

::: solution exr:sw-even
1. Trên $[0, 1]$, dùng @ex:sw-weierstrass-again. Trên $[-1, 1]$, giả sử một đa thức chẵn $p$ có $\lVert x - p \rVert < 1$. Khi đó $p(1) > 0$ và $p(-1) < 0$, nhưng $p(1) = p(-1)$.
2. Giới hạn đều của các hàm chẵn là hàm chẵn, nên bao đóng nằm trong tập các hàm chẵn. Ngược lại, cho $f$ chẵn và $\varepsilon > 0$. Chọn một đa thức chẵn $p$ với $|f - p| < \varepsilon$ trên $[0, 1]$. Với $x \in [-1, 0]$, $|f(x) - p(x)| = |f(-x) - p(-x)| < \varepsilon$.
3. Các đa thức theo $x^3$ không có hệ số tự do tách điểm, và đều triệt tiêu tại $0$. Theo @exr:sw-vanishing-point, bao đóng của chúng là $\{ f : f(0) = 0 \}$. Khi thêm $1$ vào, đại số trù mật trong $C[-1, 1]$.
:::

::: solution exr:sw-landau-constants
1. Tích phân từng phần $1 \cdot (1 - t^2)^n$:
$$ I_n = \big[ t(1 - t^2)^n \big]_{-1}^{1} + 2n \int_{-1}^{1} t^2 (1 - t^2)^{n-1} \, dt = 2n (I_{n-1} - I_n) , $$
vì $t^2 = 1 - (1 - t^2)$. Vậy $(2n + 1) I_n = 2n I_{n-1}$. Với $I_0 = 2$,
$$ I_n = 2 \prod_{k=1}^{n} \frac{2k}{2k + 1} = \frac{2 \, (2^n n!)^2}{(2n + 1)!} , $$
vì $\prod_{k=1}^{n} (2k + 1) = (2n + 1)!/(2^n n!)$.
2. $I_1 = \frac43$, $I_2 = \frac{16}{15}$ và $I_3 = \frac{32}{35}$, nên $c_1 = 0.75 < 1$, $c_2 = 0.9375 < \sqrt2$ và $c_3 = 1.09375 < \sqrt3$.
3. Với $\int_0^1 \sin \pi u \, du = \frac2\pi$, $\int_0^1 u \sin \pi u \, du = \frac1\pi$ và $\int_0^1 u^2 \sin \pi u \, du = \frac1\pi - \frac4{\pi^3}$,
$$ P_1(x) = \frac34 \int_0^1 \sin(\pi u) \big( 1 - (u - x)^2 \big) \, du = \frac3{4\pi} + \frac3{\pi^3} + \frac3{2\pi} (x - x^2) . $$
Giá trị của nó tại $\frac12$ là $0.455$, còn xa $1$: nhân $Q_1$ rộng.
:::

::: solution exr:sw-exponentials
1. Trong phép đổi biến, $f(\infty) = 0$ nghĩa là $g(0) = 0$, và các tổng $\sum_{k \ge 1} c_k e^{-kx}$ là các đa thức theo $t$ không có hệ số tự do. Các đa thức này trù mật trong $\{ g \in C[0, 1] : g(0) = 0 \}$ theo @exr:sw-vanishing-point, và phép đổi biến giữ nguyên chuẩn.
2. Với $R > 0$, @thm:substitution với $t = e^{-x}$ cho $\int_0^R f(x) e^{-kx} \, dx = \int_{e^{-R}}^{1} g(t) t^{k-1} \, dt$. Cho $R \to \infty$: $\int_0^1 g(t) t^{k-1} \, dt = 0$ với mọi $k \ge 1$. Theo @prop:sw-moments, $g = 0$, nên $f = 0$.
3. Không. Giả sử $|\sin x - s(x)| < \frac12$ với mọi $x \ge 0$, với một tổng $s$ như vậy có giới hạn $c$ tại $\infty$. Với $x$ lớn, $|s(x) - c| < \frac14$, nên $|\sin x - c| < \frac34$. Tại các điểm lớn mà $\sin x = 1$ và tại các điểm lớn mà $\sin x = -1$, điều này cho $|1 - c| < \frac34$ và $|1 + c| < \frac34$, nên $2 < \frac32$.
:::

::: solution exr:sw-vanishing-point
1. $A + \mathbb{R}$ là một không gian con tuyến tính, và $(f + c)(g + d) = fg + dg + cf + cd$ thuộc nó. Nó chứa $1$ và tách điểm, vì $A$ tách điểm.
2. Tập $\{ f : f(x_0) = 0 \}$ đóng và chứa $A$, nên nó chứa $\overline A$. Ngược lại, cho $f(x_0) = 0$ và $\varepsilon > 0$. Theo phần 1 và @thm:sw-stone-weierstrass, có một $g + c$ với $g \in A$ sao cho $\lVert f - g - c \rVert_\infty < \varepsilon$. Tại $x_0$ điều này cho $|c| < \varepsilon$, nên $\lVert f - g \rVert_\infty < 2\varepsilon$.
3. Các đa thức không có hệ số tự do chỉ triệt tiêu tại $0$, và $x$ tách điểm. Bao đóng của chúng là $\{ f \in C[0, 1] : f(0) = 0 \}$.
:::

::: solution exr:sw-cosines
1. Đây là @def:sw-chebyshev-polynomial với $0 \le \theta \le \pi$.
2. Cách thứ nhất: các tổng tạo thành một đại số theo phần 2 của @chk:sw-complex, chúng chứa $1$, và $\cos\theta$ đơn ánh trên $[0, \pi]$. Cách thứ hai: đặt $F(x) = f(\arccos x)$, hàm này liên tục trên $[-1, 1]$. Chọn một đa thức $p$ với $\lVert F - p \rVert < \varepsilon$, và viết nó thành $p = \sum a_k T_k$, điều này làm được vì $T_k$ có bậc $k$. Khi đó $\sum a_k \cos k\theta = p(\cos\theta)$, và $|f(\theta) - p(\cos\theta)| = |F(\cos\theta) - p(\cos\theta)| < \varepsilon$.
3. Không. Mọi tổng như vậy đều triệt tiêu tại $0$ và tại $\pi$.
:::

::: solution exr:sw-abs-best
1. Đặt $e(x) = |x| - x^2 - \frac18$. Hàm này chẵn, và trên $[0, 1]$ nó bằng $x - x^2 - \frac18$, với giá trị lớn nhất $\frac18$ tại $\frac12$ và giá trị nhỏ nhất $-\frac18$ tại $0$ và $1$. Tại $-1$, $-\frac12$, $0$, $\frac12$, $1$ nó nhận các giá trị $-\frac18$, $\frac18$, $-\frac18$, $\frac18$, $-\frac18$. Đó là $5 \ge 2 + 2$ cực trị xen kẽ.
2. Cùng $5 = 3 + 2$ điểm đó dùng được cho $n = 3$.
3. Cho $p$ là xấp xỉ tốt nhất của hàm chẵn $f$, và đặt $q(x) = p(-x)$. Khi đó $|f(x) - q(x)| = |f(-x) - p(-x)|$, nên $\lVert f - q \rVert = \lVert f - p \rVert$, và $q$ cũng là xấp xỉ tốt nhất. Theo @exr:sw-unique, $q = p$.
:::

::: solution exr:sw-abs-weierstrass
Các số $q_n(0)$ tiến tới $|0| = 0$. Vậy $r_n = q_n - q_n(0)$ vẫn tiến tới $|t|$ đều, và nó không có hệ số tự do. Với $f \in A$ và $M = \lVert f \rVert_\infty > 0$, hàm $M r_n(f/M)$ là một đa thức theo $f$ không có hệ số tự do, nên nó thuộc $A$, và $\lVert |f| - M r_n(f/M) \rVert_\infty \le M \lVert |t| - r_n \rVert_{[-1, 1]} \to 0$. Bước đó là cần vì $A$ không nhất thiết chứa các hằng số.
:::

::: solution exr:sw-injective
1. Các đa thức theo $g_1, \dots, g_n$ tạo thành một đại số chứa $1$. Nếu $x \ne y$, thì $g(x) \ne g(y)$, nên một $g_j$ nào đó tách $x$ khỏi $y$. Áp dụng @thm:sw-stone-weierstrass.
2. $g(K)$ compact theo @thm:mcont-compact-image. Với một tập đóng $C \subseteq K$, tập $g(C)$ compact, do đó đóng. Vậy $g^{-1} \colon g(K) \to K$ liên tục, và $F = f \circ g^{-1}$ liên tục. Một đa thức $P$ với $|F - P| < \varepsilon$ trên $g(K)$ cho $|f - P \circ g| < \varepsilon$ trên $K$.
3. Khẳng định thứ nhất là phần 1 với $n = 1$. Trên đường tròn $S$ không có hàm liên tục đơn ánh $h \colon S \to \mathbb{R}$ nào. Đường tròn liên thông, vì là ảnh của $[0, 2\pi]$, nên $h(S)$ là một khoảng compact $[m, M]$ với $m < M$ theo @thm:mcon-image và @thm:mcon-intervals. Lấy $c = h(s)$ với $m < c < M$. Tập $S \setminus \{s\}$ liên thông, vì là ảnh của một khoảng mở, nhưng ảnh của nó $[m, M] \setminus \{c\}$ thì không.
:::

::: solution exr:sw-products
1. Tích của hai tổng như vậy là một tổng các số hạng $f_j f'_k(x) \, g_j g'_l(y)$, nên các tổng tạo thành một đại số. Đại số này chứa $1$ và tách điểm, như @sec:sw-applications cho thấy. Không gian $K \times L$ compact theo @prop:cpt-product-two. Áp dụng @thm:sw-stone-weierstrass.
2. Với $F = f(x) g(y)$, cả hai vế đều bằng $\int_a^b f \cdot \int_c^d g$, và do tính tuyến tính công thức đúng với các tổng của phần 1. Hàm $F$ liên tục đều trên hình chữ nhật compact, nên $\varphi(x) = \int_c^d F(x, y) \, dy$ thỏa mãn $|\varphi(x) - \varphi(x')| \le (d - c) \max_y |F(x, y) - F(x', y)|$ và liên tục. Điều tương tự đúng với tích phân bên trong còn lại. Chọn một tổng $G$ với $\lVert F - G \rVert_\infty < \varepsilon$. Mỗi vế thay đổi nhiều nhất là $(b - a)(d - c)\varepsilon$ khi thay $F$ bằng $G$. Vậy hai vế của công thức cho $F$ chênh nhau nhiều nhất là $2(b - a)(d - c)\varepsilon$, với mỗi $\varepsilon > 0$.
:::

::: solution exr:sw-unique
1. Nếu $p$ và $q$ là tốt nhất với sai số $E$ và $0 \le s \le 1$, thì $\lVert f - sp - (1 - s)q \rVert \le s \lVert f - p \rVert + (1 - s) \lVert f - q \rVert = E$.
2. Theo phần 1, $r$ là tốt nhất, nên @thm:sw-equioscillation cho các điểm $x_i$ với $f(x_i) - r(x_i) = \sigma(-1)^i E$. Đây là trung bình của $(f - p)(x_i)$ và $(f - q)(x_i)$, hai số đều có giá trị tuyệt đối nhiều nhất là $E$. Vậy cả hai bằng $\sigma(-1)^i E$, và $p(x_i) = q(x_i)$ tại $n + 2$ điểm. Đa thức $p - q \in P_n$ có $n + 2$ nghiệm, nên $p = q$.
3. Với $n = 0$ trên $[-1, 1]$, hằng số tốt nhất cho $f$ là $(\max f + \min f)/2$. Với $|x|$ nó là $\frac12$, với $x$ nó là $0$, và với $|x| + x$, có giá trị lớn nhất $2$ và giá trị nhỏ nhất $0$, nó là $1 \ne \frac12 + 0$.
:::

::: solution exr:sw-muntz
1. Với $\lambda, m \ge 0$ ta có $|\lambda - m| < \lambda + m + 1$, nên mỗi thừa số của $D_n$ nhỏ hơn $1$. Với $\lambda_k > m$, thừa số bằng $1 - \frac{2m + 1}{\lambda_k + m + 1}$, và với $k$ lớn, $\lambda_k + m + 1 \le 2\lambda_k$. Vậy lôgarit của thừa số nhiều nhất là $-\frac{2m + 1}{2\lambda_k}$. Tổng các lôgarit này bằng $-\infty$, nên $D_n \to 0$.
2. Vì $m \ge 1$ và $\lambda_k > 1$, hàm $h$ có đạo hàm liên tục trên $[0, 1]$ và $h(0) = 0$. Vậy $|h(x)| = \big| \int_0^x h' \big| \le \int_0^1 |h'|$. Với $c = \int_0^1 |u|$, ta có $0 \le \int_0^1 (|u| - c)^2 = \int_0^1 u^2 - c^2$.
3. Có hữu hạn $\lambda_k$ nhiều nhất là $1$. Bỏ chúng đi: tổng $\sum 1/\lambda_k$ vẫn phân kỳ, và bao tuyến tính nhỏ đi. Nếu $m = \lambda_k$ với một $k$ nào đó, không có gì phải chứng minh. Nếu không, áp dụng phần 1 cho $\mu_k = \lambda_k - 1 > 0$, với $\sum 1/\mu_k = \infty$, và cho $m - 1$. Nó cho $b_1, \dots, b_n$ với $\int_0^1 \big( x^{m-1} - \sum b_k x^{\mu_k} \big)^2 < (\varepsilon/m)^2$. Đặt $a_k = m b_k / \lambda_k$ và $h = x^m - \sum a_k x^{\lambda_k}$. Khi đó $h' = m \big( x^{m-1} - \sum b_k x^{\mu_k} \big)$, và phần 2 cho $\lVert h \rVert_\infty < \varepsilon$. Vậy bao đóng của bao tuyến tính chứa $1$ và mọi $x^m$, do đó chứa mọi đa thức, và nó là $C[0, 1]$ theo định lý Weierstrass.
:::

::: solution exr:sw-c0
1. $p(x) e^{-jx^2} \cdot q(x) e^{-kx^2} = p(x) q(x) e^{-(j + k)x^2}$, và $p(x) e^{-kx^2} \to 0$ khi $x \to \pm\infty$ với mỗi đa thức $p$ và $k \ge 1$.
2. Với $x = \tan(\theta/2)$ và $-\pi < \theta < \pi$, ta có $\phi(x) = (\cos\theta, \sin\theta)$. Trên cung $\{ (\cos\theta, \sin\theta) : |\theta| \le \pi - \delta \}$, ánh xạ ngược của song ánh liên tục $\theta \mapsto (\cos\theta, \sin\theta)$ liên tục, theo lập luận của @sec:sw-complex. Vậy $F(\cos\theta, \sin\theta) = f(\tan(\theta/2))$ liên tục ở đó. Gần $s_0$, góc $\theta$ gần $\pm\pi$, nên $|\tan(\theta/2)|$ lớn và $|F|$ nhỏ. Vậy $F$ liên tục tại $s_0$ với $F(s_0) = 0$.
3. Các hàm $F$ với $f \in A$ tạo thành một đại số $B$ trong $C(S)$, và mọi hàm trong đó triệt tiêu tại $s_0$. Hàm $e^{-x^2}$ dương, nên $B$ không triệt tiêu tại điểm nào khác, và nó tách $s_0$ khỏi các điểm khác. Hai điểm $\phi(x) \ne \phi(y)$ với $|x| \ne |y|$ được tách bởi $e^{-x^2}$, và $x$ được tách khỏi $-x$ bởi $x e^{-x^2}$. Theo @exr:sw-vanishing-point, bao đóng của $B$ là $\{ F : F(s_0) = 0 \}$. Với $f \in C_0(\mathbb{R})$ và $G \in B$, $\sup_{\mathbb{R}} |f - G \circ \phi| \le \lVert F - G \rVert_\infty$.
:::

::: solution exr:sw-heat
1. Phép đổi biến $u = (t - x)/\sqrt s$ cho thấy $\frac1{\sqrt{\pi s}} \int e^{-(x - t)^2/s} \, dt = 1$. Vậy $W_s f(x) - f(x)$ là tích phân của $\big( f(t) - f(x) \big)$ theo nhân này. Hàm $f$ liên tục đều trên $\mathbb{R}$, và $|f| \le M$. Chọn $\delta$ với $|f(t) - f(x)| < \varepsilon/2$ khi $|t - x| < \delta$. Phần ứng với $|t - x| < \delta$ nhiều nhất là $\varepsilon/2$. Phần ứng với $|t - x| \ge \delta$ nhiều nhất là $\frac{2M}{\sqrt\pi} \int_{|u| \ge \delta/\sqrt s} e^{-u^2} \, du$, số này tiến tới $0$ khi $s \to 0$, không phụ thuộc vào $x$.
2. Với $x, t \in [0, 1]$, $u = (x - t)^2/s \le 1/s$. Cho $S_N$ là tổng riêng bậc $N$ của chuỗi của $e^{-u}$, với $|e^{-u} - S_N(u)| \le \eta_N$ khi $0 \le u \le 1/s$ và $\eta_N \to 0$. Khi đó $\frac1{\sqrt{\pi s}} \int_0^1 f(t) S_N\big( (x - t)^2/s \big) \, dt$ là một đa thức theo $x$, và nó khác $W_s f(x)$ nhiều nhất là $M \eta_N / \sqrt{\pi s}$ với $x \in [0, 1]$.
3. Chọn $s$ với $\lVert W_s f - f \rVert < \varepsilon/2$, rồi chọn $N$ với $M \eta_N / \sqrt{\pi s} < \varepsilon/2$. Trường hợp tổng quát suy ra như trong chứng minh của @thm:sw-weierstrass.
:::

::: solution exr:sw-remez-compute
1. Tỉ số của $E_n(e^x)$ với $1/\big(2^n (n + 1)!\big)$ với $n = 1, \dots, 6$ là $1.1152$, $1.0804$, $1.0614$, $1.0496$, $1.0415$ và $1.0357$. Chúng tiến tới $1$. Số hạng $x^{n+1}/(n + 1)!$ chiếm ưu thế so với phần còn lại của chuỗi của $e^x$, và theo @prop:sw-chebyshev-minimal xấp xỉ tốt nhất của nó để lại sai số $2^{-n}/(n + 1)!$.
2. Với $n = 2$, chương trình cho sai số $0.125000$ với tập tham chiếu $-1$, $-0.5$, $0$, $0.5$, và với $n = 3$ cho sai số $0.125000$ với tập tham chiếu $-1$, $-0.5$, $0$, $0.5$, $1$. Cả hai đều khớp với $x^2 + \frac18$.
3. Tập tham chiếu ban đầu đối xứng, với $x_{5-i} = -x_i$. Nếu $(p, E)$ là nghiệm của hệ phương trình cân mức cho hàm chẵn $f = |x|$, thì $(p(-x), -E)$ cũng vậy, vì $(-1)^{5-i} = -(-1)^i$. Nghiệm là duy nhất, theo lập luận của @prop:sw-vallee-poussin, nên $E = 0$, và $p$ nội suy $|x|$ tại sáu điểm. Khi đó các cực trị của bước 4 cho ít hơn $n + 2$ điểm xen kẽ, và chương trình dừng sau một vòng với các cận $0 \le E_4(|x|) \le 0.2$. Với $n = 5$, chương trình cho $E_5(|x|) = 0.067621$ với tập tham chiếu $0$, $\pm 0.28443$, $\pm 0.77708$, $\pm 1$. Xấp xỉ tốt nhất bậc $5$ là chẵn theo @exr:sw-abs-best, nên nó có bậc $4$, và $E_4(|x|) = 0.067621$.
:::

::: solution exr:sw-lean
Phần 1 là định lý Weierstrass trong Mathlib, áp dụng cho hàm liên tục $|x|$. Phần 2 là định lý Stone-Weierstrass, cùng với sự kiện các đa thức tách điểm.

```lean
import Mathlib

open Set

theorem abs_near : ∃ p : Polynomial ℝ, ∀ x ∈ Icc (-1 : ℝ) 1, |p.eval x - abs x| < 1 / 100 :=
  exists_polynomial_near_of_continuousOn (-1) 1 (fun x => |x|) continuous_abs.continuousOn
    (1 / 100) (by norm_num)

theorem poly_dense :
    (polynomialFunctions (Icc (0 : ℝ) 1)).topologicalClosure = ⊤ :=
  ContinuousMap.subalgebra_topologicalClosure_eq_top_of_separatesPoints _
    (polynomialFunctions_separatesPoints _)
```
:::
