---
title: "Lời giải"
source: content/N20-geometric-measure-theory/08-currents/solutions.md
source_hash: "1314f225"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:curr-opening
1. Ước lượng là $k \cdot \pi \cdot \frac1k = \pi$. Nó không tiến tới $0$. Tổng không nhất thiết hội tụ tới $0$: nếu các hình tròn lấp đều một phần cố định của hình vuông, thì giới hạn trên $\omega$ là một tích phân của $d\omega$.
2. Nắp có diện tích bằng diện tích của lỗ đã bị cắt khỏi $D$.
3. Lấy một đường tròn bán kính $k^{-2}$, chạy $k^3$ lần. Độ dài là $2\pi k$, và ước lượng bằng các hình tròn là $k^3 \cdot \pi k^{-4} = \frac{\pi}{k}$.
:::

::: answer chk:curr-comass
1. Cả hai đều là $5$, vì $2 = n - 1$.
2. Không có $2$-vectơ đơn nào có độ dài đơn vị chứa cả hai mặt phẳng. Tích $\frac{1}{\sqrt2}(e_1 \wedge e_2 + e_3 \wedge e_4)$ có độ dài $1$ và cho giá trị $\sqrt2$, nhưng nó không đơn. Tổng $e_1 \wedge e_2 + e_3 \wedge e_4$ có chuẩn khối lượng $2$.
3. Trong cả hai khẳng định. Độ dài của $\Lambda_m L \, \xi$ được ước lượng bằng một tích các độ dài, và điều này cần $\xi = u_1 \wedge \dots \wedge u_m$. Sau đó phần 1 mở rộng cận này cho mọi $\xi$.
:::

::: answer chk:curr-currents
1. Đó là $(\partial [\![0, 1]\!]) \llcorner h = h(1) [\![1]\!] - h(0) [\![0]\!]$. Với một hàm $f$, vế trái của @eq:curr-product-rule là $\int_0^1 h f' \, dx$. Vế phải là $h(1) f(1) - h(0) f(0) - \int_0^1 h' f \, dx$. Đây là tích phân từng phần.
2. Ta có $\mathbf{M}(T) = 1$, độ đo $\lVert T \rVert$ là khối lượng điểm tại $0$, và $\partial T(f) = \frac{\partial f}{\partial x}(0)$. Biên có khối lượng vô hạn, vì $|f| \le 1$ không cho cận nào cho đạo hàm.
3. Trường $\vec{T}$ chỉ là một ánh xạ Borel, và đối vectơ tốt nhất có thể nhảy từ điểm này sang điểm khác. Dạng trong cận trên đúng thì trơn. Vậy chứng minh lấy các đối vectơ hằng gần tốt nhất trên các tập compact.
:::

::: answer chk:curr-pushforward
1. Nửa đường tròn trên chạy từ $(1, 0)$ đến $(-1, 0)$ và nửa đường tròn dưới chạy ngược lại. Các ảnh là $[\![(1, 0), (-1, 0)]\!]$ và $[\![(-1, 0), (1, 0)]\!]$, với tổng $0$. Ngoài ra $f_\#[\![D]\!] = 0$, vì $f^*$ của một $2$-dạng bằng $0$ với một ánh xạ vào một đường thẳng. Vậy $f_\#[\![S]\!] = \partial f_\#[\![D]\!] = 0$.
2. Các dòng $T$, $Q$ và $\partial T$ đổi dấu. Vậy mọi số hạng của @eq:curr-homotopy đổi dấu, và $Q$ có định hướng ngược chiều kim đồng hồ.
3. Với đường tròn bán kính $R$ và tâm của nó: $\frac{R}{2} \cdot 2 \pi R = \pi R^2$ là diện tích, nên ta có đẳng thức. Với hình vuông cạnh $2$: $R = \sqrt2$ và $\frac{\sqrt2}{2} \cdot 8 = 4 \sqrt2 > 4$. Không có đẳng thức.
:::

::: answer chk:curr-normal
1. Hàm $u$ nhảy $1$ tại $0$, nhảy $1$ tại $1$ và nhảy $-2$ tại $3$. Vậy biên là $-[\![0]\!] - [\![1]\!] + 2 [\![3]\!]$, và khối lượng của nó là $4$.
2. Ta có $T = 0$. Theo @cor:curr-constancy, $T = c [\![\mathbb{R}^2]\!]$, và giá chỉ compact khi $c = 0$.
3. Có. Với đường tròn $S$, dòng $[\![S]\!]$ là chuẩn tắc, $\mathcal{H}^1(S) = 2\pi$ hữu hạn, và $\lVert [\![S]\!] \rVert(S) = 2\pi > 0$. Vậy $\mathcal{H}^m(A) < \infty$ là chưa đủ.
:::

::: answer chk:curr-integral
1. Tập $E$ là hợp của bảy cạnh. Ta có $\theta = 3$ trên đoạn thẳng từ $p$ đến $q$ và $\theta = 1$ trên sáu cạnh còn lại. Định hướng $\tau$ là vectơ đơn vị của $q - p$, của $r_i - q$ và của $p - r_i$.
2. Nó là chuẩn tắc, với khối lượng $\pi$ đối với đường tròn đơn vị, và có biên $0$. Nó không phải là dòng nguyên, vì $\theta = \frac12$ không phải là số nguyên, và $\theta$ là duy nhất hầu khắp nơi.
3. Tổng trên hai điểm nằm trên $y$. Các định hướng của hai ảnh ngược nhau, nên tổng là $1 - 1 = 0$.
:::

::: answer chk:curr-slicing
1. Ta có $\langle T, f, r \rangle = [\![(r, 0), (0, r)]\!]$ với $0 < r < 1$: pháp tuyến ngoài là $\frac{1}{\sqrt2}(1, 1)$, và biên chạy ngược chiều kim đồng hồ. Khối lượng là $r \sqrt2$. Theo tính đối xứng, nó là $(2 - r) \sqrt2$ với $1 < r < 2$. Tích phân là $\sqrt2$, và $L \, \mathbf{M}(T) = \sqrt2 \cdot 1$. Ta có đẳng thức.
2. Nó là $0$. Khi đó $T \llcorner \{f \le r\} = T$, và cả hai số hạng là $\partial T$.
3. Toàn bộ lát cắt đổi dấu, vì hai dòng ứng với $\{f \le r\}$ và $\{f > r\}$ có tổng $\partial T - \partial T = 0$.
:::

::: answer chk:curr-flat-norm
1. Cách viết $\partial [\![D]\!] = 0 + \partial [\![D]\!]$ với $B = [\![D]\!]$ có chi phí $\pi r^2$, và $B = 0$ có chi phí $2\pi r$. Hình tròn là lựa chọn tốt hơn với $r < 2$.
2. Đồng luân affine của phép tịnh tiến cho $T_j = \partial B_j$ sai khác dấu, với $\mathbf{M}(B_j) \le \frac1j \cdot 2\pi$ theo @eq:curr-affine-homotopy đối với đường tròn đơn vị. Hai đường tròn chỉ gặp nhau tại hai điểm, nên $\mathbf{M}(T_j) = 4\pi$ với mỗi $j$, và đây là giới hạn.
3. Ta có $u(p) = 1$ và $u(q) = -1$. Vậy $p$ nằm trong $E_0$ và trong $E_1$, còn $q$ không nằm trong tập nào trong hai tập đó.
:::

::: answer chk:curr-computing
1. Ô vuông có chi phí $1$, và bốn cạnh có chi phí $4$. Dạng $w_e = \frac14$ dọc theo biên có tổng $1$ quanh ô vuông. Quanh một ô vuông kề, tổng có giá trị tuyệt đối không quá $\frac14$. Vậy $\sum_e T_e w_e = 1$, và chi phí nhỏ nhất là $1$.
2. Một xích $B$ trên lưới là một dòng $B$, và $T - \partial B$ là một dòng $A$. Chi phí là $\mathbf{M}(A) + \mathbf{M}(B)$, và $\mathbf{F}(T)$ là cận dưới đúng trên nhiều cặp hơn.
3. Cung từ bên ngoài đến $s$ còn chỗ theo cả hai hướng và có lợi ích $0$. Vậy $p(s) \ge p(\text{bên ngoài})$ và $p(\text{bên ngoài}) \ge p(s)$, và $B_s = p(\text{bên ngoài}) - p(s) = 0$.
:::

## Bài tập

::: solution exr:curr-triple-segment
Ta có $\partial T = 3 [\![q]\!] - 3 [\![p]\!]$, $\mathbf{M}(T) = 3 \cdot 2 = 6$ và $\mathbf{M}(\partial T) = 6$. Cho $r$ là một điểm nằm ngoài đoạn thẳng. Dòng $2 [\![p, q]\!] + [\![p, r]\!] + [\![r, q]\!]$ có cùng biên, và khối lượng của nó là $4 + |p - r| + |r - q| > 6$. Không dòng $R$ nào với biên này có khối lượng nhỏ hơn $6$. Đặt $e = \frac{q - p}{2}$ và $f(x) = x \cdot e$, được cắt cụt ở xa nếu $R$ có giá compact. Khi đó $R(df) = \partial R(f) = 3 (f(q) - f(p)) = 6$ và $|df| = 1$.
:::

::: solution exr:curr-boundary-twice
Với $m \ge 2$ và $\omega \in \mathcal{D}^{m-2}(U)$, ta có $\partial \partial T(\omega) = \partial T(d\omega) = T(dd\omega) = 0$. Với $m \le 1$, dòng $\partial \partial T$ bằng $0$ theo định nghĩa. Đặt $V = U \setminus \operatorname{supp} T$, và cho $\omega \in \mathcal{D}^{m-1}(U)$ có giá trong $V$. Khi đó $d\omega$ cũng có giá trong $V$, nên $\partial T(\omega) = T(d\omega) = 0$. Vậy $V$ nằm trong tập mở lớn nhất mà trên đó $\partial T$ triệt tiêu, và $\operatorname{supp} \partial T \subset \operatorname{supp} T$.
:::

::: solution exr:curr-half-discs
Biên của $D^+$ gồm nửa đường tròn trên, chạy ngược chiều kim đồng hồ, và đường kính từ $(-1, 0)$ đến $(1, 0)$. Biên của $D^-$ gồm nửa đường tròn dưới và đường kính từ $(1, 0)$ đến $(-1, 0)$. Vậy $\mathbf{M}(T^+) = \mathbf{M}(T^-) = \pi + 2$. Trong tổng, các đường kính triệt tiêu nhau: $T^+ + T^- = [\![S]\!]$ với khối lượng $2\pi$. Trong hiệu, đường kính có số bội $2$, và hai nửa đường tròn không chồng lên nhau. Vậy $\mathbf{M}(T^+ - T^-) = \pi + \pi + 2 \cdot 2 = 2\pi + 4$.
:::

::: solution exr:curr-comass-one-form
Với $m = 1$, đối khối lượng là chuẩn Euclid, nên $\lVert \omega(x, y) \rVert = \sqrt{x^2 + y^2}$. Nó không quá $1$ trên $D$. Cho $\gamma \colon [0, \ell] \to D$ là một đường cong kín với $|\gamma'| = 1$. Khi đó $\big| \int \omega \big| \le \int_0^\ell \lVert \omega(\gamma) \rVert \, |\gamma'| \, ds \le \ell$.

Đẳng thức đòi hỏi $\lVert \omega(\gamma(s)) \rVert = 1$ với hầu hết mọi $s$, nên đường cong nằm trên $S$. Nó cũng đòi hỏi $\gamma'$ là vectơ đơn vị $(-y, x)$ với hầu hết mọi $s$, hoặc là vectơ đối của nó với hầu hết mọi $s$. Vậy $\gamma$ chạy quanh $S$ với tốc độ $1$ theo một chiều. Một đường cong được chạy một lần và đạt đẳng thức là $S$ với một trong hai định hướng của nó, và $\int \omega = \pm 2\pi$.
:::

::: solution exr:curr-comass-four
Viết $v = (v', v'')$ và $w = (w', w'')$ với các phần trong $\mathbb{R}^2$. Khi đó $\varphi(v, w) = \lambda \det(v', w') + \mu \det(v'', w'')$, và $|\det(a, b)| \le |a| |b|$ trong mặt phẳng. Với $v, w$ trực chuẩn, ta có
$$ \varphi(v, w) \le \lambda |v'| |w'| + \mu |v''| |w''| \le \lambda \big( |v'| |w'| + |v''| |w''| \big) \le \lambda |v| |w| = \lambda . $$
Mặt phẳng của $e_1, e_2$ cho giá trị $\lambda$, nên đây là đối khối lượng.

Giả sử có đẳng thức. Trong bước cuối, tức bất đẳng thức Cauchy-Schwarz, đẳng thức cần $|v'| = |w'|$ và $|v''| = |w''|$, vì cả hai cặp là các vectơ đơn vị của $\mathbb{R}^2$. Với $\lambda > \mu$, bước thứ hai cần $|v''| |w''| = 0$, nên $v'' = w'' = 0$. Mặt phẳng là mặt phẳng của $e_1, e_2$, với định hướng này. Với $\lambda = \mu$, bước thứ nhất cần $\det(v', w') = |v'| |w'|$ và $\det(v'', w'') = |v''| |w''|$. Vậy $w'$ là $v'$ quay một góc vuông ngược chiều kim đồng hồ, và $w''$ là $v''$ quay theo cùng cách đó. Điều này có nghĩa là $w = Jv$ với $J$ của @ex:curr-two-planes. Ngược lại, $w = Jv$ cho giá trị $\lambda$ với mọi vectơ đơn vị $v$. Các mặt phẳng đó là các đường thẳng phức.
:::

::: solution exr:curr-infinite-mass
1. Phiếm hàm $T$ là tuyến tính, và nếu $g_j \to g$ cùng với mọi đạo hàm thì $g_j'(0) \to g'(0)$. Cho $\psi \in C_c^\infty(\mathbb{R})$ với $|\psi| \le 1$ và $\psi'(0) = c > 0$. Các hàm $g_j(x) = \psi(jx)$ thỏa mãn $|g_j| \le 1$ và $T(g_j \, dx) = jc \to \infty$. Vậy $\mathbf{M}(T) = \infty$. Với một hàm $f$, $\partial T(f) = T(f' \, dx) = f''(0)$.
2. Đặt $T_j(g \, dx) = j \big( g(\tfrac1j) - g(0) \big)$. Khi đó $T_j(g \, dx) \to g'(0)$ và $\mathbf{M}(T_j) = 2j$. Theo @eq:curr-lsc, $\liminf_j \mathbf{M}(T_j) = \infty$ với mọi dãy như vậy. Vậy $\mathbf{M}(T_j) \to \infty$.
:::

::: solution exr:curr-semicontinuity
1. Theo @prop:curr-finite-mass, $\lVert T \rVert(V) = \mathbf{M}_V(T)$ với $V$ mở, và khẳng định là @eq:curr-lsc. Với các đường tròn $T_j$ của @fig:curr-opening, giới hạn là $0$, và $\mathbf{M}(T_j) = 2\pi$ với mỗi $j$.
2. Nếu $\mathbf{M}(T) = 0$ thì khẳng định là rõ ràng. Cho $K \subset U$ compact. Theo phần 1 cho $U \setminus K$,
$$ \limsup_j \lVert T_j \rVert(K) = \limsup_j \big( \mathbf{M}(T_j) - \lVert T_j \rVert(U \setminus K) \big) \le \mathbf{M}(T) - \lVert T \rVert(U \setminus K) = \lVert T \rVert(K) . $$
Cho $f \in C_c(U)$ với $f \ge 0$ và có giá trị lớn nhất $M > 0$. Theo @prop:fub-layer-cake, $\int f \, d\lVert T_j \rVert = \int_0^M \lVert T_j \rVert(\{f > t\}) \, dt$. Tập $\{f > t\}$ là mở. Vậy phần 1 và @thm:mct-fatou cho $\int f \, d\lVert T \rVert \le \liminf_j \int f \, d\lVert T_j \rVert$.

Các tập $\{f > t\}$ và $\{f \ge t\}$ khác nhau ở $\{f = t\}$, và tập này có độ đo dương với không quá đếm được giá trị $t$. Vậy $\int f \, d\lVert T_j \rVert = \int_0^M \lVert T_j \rVert(\{f \ge t\}) \, dt$, và tập $\{f \ge t\}$ là compact với $t > 0$. Với $j$ lớn, các hàm dưới dấu tích phân $a_j(t)$ không quá $C = \mathbf{M}(T) + 1$. Vậy @thm:mct-fatou cho $C - a_j$ cho ta $\limsup_j \int f \, d\lVert T_j \rVert \le \int f \, d\lVert T \rVert$. Mọi hàm trong $C_c(U)$ là hiệu của hai hàm $f \ge 0$ trong $C_c(U)$.
:::

::: solution exr:curr-constant-map
1. Với $m \ge 1$, mọi dạng kéo lùi $f^*\omega$ bằng $0$, nên $f_\# T = 0$. Với $m = 0$ và một hàm $\omega$, dạng $f^*\omega$ là hằng số $\omega(c)$. Vậy $f_\# T(\omega) = T(\omega(c)) = \omega(c) \, T(1)$, và $f_\# T = T(1) \, [\![c]\!]$.
2. Ta có $f^*\omega(x)(v_1, \dots, v_m) = \omega(f(x))(Df(x) v_1, \dots, Df(x) v_m)$. Các vectơ $Df(x) v_i$, có $m$ vectơ như vậy, phụ thuộc tuyến tính, nên giá trị này bằng $0$. Vậy $f^*\omega = 0$ và $f_\# T = 0$.
3. Theo @prop:curr-lipschitz-image, $f_\# T$ là một dòng chuẩn tắc có giá trong tập compact $K = f(\operatorname{supp} T)$. Vì $\mathcal{H}^m(K) = 0$ nên @thm:curr-absolute cho $\lVert f_\# T \rVert(K) = 0$. Độ đo này không có khối lượng ở ngoài giá. Vậy $f_\# T = 0$.
:::

::: solution exr:curr-cone-circle
*Đỉnh $0$.* Ánh xạ $(t, \theta) \mapsto t(\cos\theta, \sin\theta, 0)$ là tham số hóa của hình tròn trong tọa độ cực, với định hướng của hình tròn. Vậy $C_0(T) = [\![D]\!]$, xem như một dòng trong mặt phẳng $x_3 = 0$, và khối lượng là $\pi$. Cận là $\frac{1}{2} \cdot 2\pi = \pi$, một đẳng thức.

*Đỉnh $(0, 0, h)$.* Dòng này là mặt của hình nón có đường tròn làm mép. Các đoạn thẳng từ $a$ đến các điểm của đường tròn có độ dài $\sqrt{1 + h^2}$ và vuông góc với tiếp tuyến của đường tròn. Vậy tham số hóa theo $t$ và $\theta$ có nhân tử diện tích $t \sqrt{1 + h^2}$, và diện tích là $\pi \sqrt{1 + h^2}$. Cận là $\frac{\sqrt{1 + h^2}}{2} \cdot 2\pi$, một đẳng thức.

*Đỉnh $(\frac12, 0, 0)$.* Mọi đoạn thẳng nằm trong mặt phẳng, nên $C_a(T)$ là một dòng của mặt phẳng có giá compact và có biên $T$. Dòng $C_a(T) - [\![D]\!]$ có biên $0$. Theo @cor:curr-constancy, nó là một bội của $[\![\mathbb{R}^2]\!]$, và vì giá compact nên nó bằng $0$. Vậy $C_a(T) = [\![D]\!]$ với khối lượng $\pi$. Cận với $R = \frac32$ là $\frac{3\pi}{2}$, một số lớn hơn.
:::

::: solution exr:curr-circle-constancy
1. Theo @prop:curr-finite-mass, $T(g\eta) = \int g \, \langle \eta, \vec{T} \rangle \, d\lVert T \rVert$. Độ đo này sống trên $S$, nơi $g = 0$. Vậy $T(g \eta) = 0$. Với một hàm $\varphi$, $0 = \partial T(g \varphi) = T(\varphi \, dg) + T(g \, d\varphi) = T(\varphi \, dg)$. Ở đây ta dùng việc $T(\omega)$ được xác định với mọi dạng trơn, vì $S$ compact.
2. Theo phần 1, $\int \varphi \, \langle dg, \vec{T} \rangle \, d\lVert T \rVert = 0$ với mọi $\varphi$, nên $\langle dg, \vec{T} \rangle = 0$ hầu khắp nơi. Vì $dg = 2x \, dx + 2y \, dy \ne 0$ trên $S$ nên vectơ đơn vị $\vec{T}$ là $\pm t$ với $t = (-y, x)$. Vậy $T(\omega) = \int_S \langle \omega, t \rangle \, d\sigma$ với độ đo có dấu $\sigma = \langle \vec{T}, t \rangle \, \lVert T \rVert$, trong đó nhân tử là $1$ hoặc $-1$ hầu khắp nơi.

Cho $b(\theta)$ là một hàm trơn trên đường tròn, và $f$ là một hàm trơn trên $\mathbb{R}^2$ với $f = b(\theta)$ ở gần $S$. Khi đó $\langle df, t \rangle = b'(\theta)$ trên $S$, và $0 = \partial T(f) = \int_S b' \, d\sigma$. Cho $a$ là một hàm trơn trên đường tròn có trung bình $\bar{a}$. Khi đó $a - \bar{a} = b'$ với một hàm trơn tuần hoàn $b$. Vậy
$$ \int_S a \, d\sigma = \bar{a} \, \sigma(S) = c \int_0^{2\pi} a \, d\theta \qquad \text{với } c = \frac{\sigma(S)}{2\pi} . $$
Vậy $\sigma = c \, \mathcal{H}^1 \llcorner S$ và $T = c \, [\![S]\!]$.

3. Dòng $\partial R$ có giá trong $S$, và $\partial \partial R = 0$. Đặt $\eta = -y \, dx + x \, dy$. Theo phần 1, một bội của $[\![S]\!]$ bằng $0$ trên $g \eta$. Nhưng $d(g\eta) = dg \wedge \eta + g \, d\eta$, và trên $S$ dạng này là $(2x \, dx + 2y \, dy) \wedge (-y \, dx + x \, dy) = 2(x^2 + y^2) \, dx \wedge dy = 2 \, dx \wedge dy$. Vậy $\partial R(g \eta) = 2 \cdot 2\pi \ne 0$, và $\partial R$ không phải là một bội của $[\![S]\!]$. Khối lượng của nó là vô hạn.
:::

::: solution exr:curr-two-points
Đặt $T = [\![q]\!] - [\![p]\!]$. Với $B = [\![p, q]\!]$ và $A = 0$, ta được $\mathbf{F}(T) \le d$. Với $B = 0$, ta được $\mathbf{F}(T) \le \mathbf{M}(T) = 2$.

Với cận dưới, đặt $a = \min(1, \frac d2)$ và $f(x) = \max(a - |x - q|, 0) - \max(a - |x - p|, 0)$. Hai phần của nó sống trên các hình cầu quanh $q$ và $p$ có phần trong không gặp nhau. Ta có $|f| \le a \le 1$. Mỗi phần có hằng số Lipschitz $1$. Vậy $|f(x) - f(y)| \le |x - y|$ nếu $f(x)$ và $f(y)$ không trái dấu. Nếu $f(x) > 0 > f(y)$ thì $f(x) - f(y) = 2a - |x - q| - |y - p| \le d - |x - q| - |y - p| \le |x - y|$. Gọi $f_\varepsilon$ là các hàm được làm trơn của nó. Chúng trơn và có giá compact, $|f_\varepsilon| \le 1$ và $|df_\varepsilon| \le 1$. Theo @eq:curr-flat-bound, $\mathbf{F}(T) \ge T(f_\varepsilon) \to f(q) - f(p) = 2a = \min(2, d)$.
:::

::: solution exr:curr-segment-slices
Trên đoạn thẳng, $f(x_1, 1) = \sqrt{x_1^2 + 1}$, với các giá trị từ $1$ đến $\sqrt5$. Với $r < 1$ và với $r > \sqrt5$, lát cắt là $0$. Với $1 < r < \sqrt5$, đặt $s = \sqrt{r^2 - 1}$. Khi đó $T \llcorner \{f \le r\} = [\![(-s, 1), (s, 1)]\!]$, và các đầu mút của $T$ không thuộc $\{f \le r\}$. Vậy
$$ \langle T, f, r \rangle = [\![(s, 1)]\!] - [\![(-s, 1)]\!] , \qquad \int \mathbf{M}(\langle T, f, r \rangle) \, dr = 2 (\sqrt5 - 1) \approx 2.47 . $$
Ở đây $L = 1$ và $\mathbf{M}(T) = 4$, nên @thm:curr-slicing cho cận $4$. Gradient dọc theo đoạn thẳng có $|\nabla^E f| = \frac{|x_1|}{\sqrt{x_1^2 + 1}}$, và @prop:curr-integral-slices cho
$$ \int_{-2}^2 \frac{|x_1|}{\sqrt{x_1^2 + 1}} \, dx_1 = 2 \Big[ \sqrt{x_1^2 + 1} \Big]_0^2 = 2 (\sqrt5 - 1) . $$
Định hướng cũng phù hợp: tại $(s, 1)$, hàm tăng theo hướng của $T$, điều này cho dấu $+$, và tại $(-s, 1)$ hàm giảm.
:::

::: solution exr:curr-not-rectifiable
Theo @prop:curr-finite-mass, $\lVert T \rVert$ là $|X|$ nhân với độ đo Lebesgue, nên $\mathbf{M}(T) = \int |X| \, dx$. Với một hàm $f$, $\partial T(f) = \int \langle df, X \rangle \, dx = - \int f \operatorname{div} X \, dx$. Vậy $\partial T$ là phép lấy tích phân đối với $-\operatorname{div} X$, và $\mathbf{M}(\partial T) = \int |\operatorname{div} X| \, dx < \infty$. Vậy $T$ là chuẩn tắc.

Nếu $T$ khả trường thì $\lVert T \rVert$ sống trên một tập $E$ có $\mathcal{H}^1(E) < \infty$. Một tập như vậy có độ đo Lebesgue $0$. Vậy $\mathbf{M}(T) = \int_E |X| \, dx = 0$, và $X = 0$.

Cho $\varphi \in C_c^\infty(\mathbb{R}^2)$ là một hàm của $|x|$ với $\varphi \ne 0$, và đặt $X(x, y) = \varphi \cdot (-y, x)$. Đạo hàm của $\varphi$ theo hướng $(-y, x)$ bằng $0$, và $\operatorname{div} (-y, x)$ cũng vậy. Vậy $\operatorname{div} X = 0$ và $\partial T = 0$. Dòng này là một tích phân của các bội của các đường tròn quanh $0$.
:::

::: solution exr:curr-grid-loops
1. Lấp hình vuông có chi phí $s^2$, và $B = 0$ có chi phí $4s$. Với cận dưới, đặt tâm của hình vuông tại gốc tọa độ. Đặt $c = \min(\frac12, \frac2s)$ và gọi $\kappa(t)$ là số trong $[-1, 1]$ gần $ct$ nhất. Một cạnh theo hướng $e_1$ ở độ cao $y$ nhận $w_e = -\kappa(y)$, và một cạnh theo hướng $e_2$ ở vị trí $x$ nhận $w_e = \kappa(x)$. Vậy $|w_e| \le 1$. Quanh ô vuông có các đỉnh $(x, y)$ và $(x + 1, y + 1)$, tổng là
$$ -\kappa(y) + \kappa(x + 1) + \kappa(y + 1) - \kappa(x) , $$
một số nằm giữa $0$ và $2c \le 1$. Vậy $w$ được phép. Trên mỗi cạnh của $T$, giá trị dọc theo $T$ là $\kappa(\frac s2) = \min(\frac{cs}{2}, 1) = \min(\frac s4, 1)$. Vậy $\sum_e T_e w_e = 4s \cdot \min(\frac s4, 1) = \min(s^2, 4s)$.

2. Chương trình cho $28$. Xích cực tiểu là $B = -1$ trên bốn ô vuông của lỗ và $0$ ở các ô khác. Vậy vòng ngoài được để lại, với độ dài $24$, và lỗ được lấp với chi phí $4$. Lấp hình vành sẽ có chi phí $36 - 4 = 32$, và để lại tất cả có chi phí $24 + 8 = 32$.
:::

::: solution exr:curr-zigzag
Mỗi răng là một tam giác có đáy $\frac1k$ và chiều cao $\frac{1}{2k}$. Đồ thị có độ dài $\sqrt2$. Đặt $T = [\![(0, 0), (1, 0)]\!]$, và gọi $B_k$ là miền giữa đồ thị và đoạn thẳng, với định hướng thỏa mãn $\partial [\![B_k]\!] = T - T_k$. Diện tích là $k \cdot \frac12 \cdot \frac1k \cdot \frac{1}{2k} = \frac{1}{4k}$. Vậy $\mathbf{F}(T_k - T) \le \frac{1}{4k}$, và $T_k \to T$.

Cho $f \in C_c(\mathbb{R}^2)$ và gọi $\zeta_k$ là hàm có đồ thị $\gamma_k$. Khi đó $\int f \, d\lVert T_k \rVert = \int_0^1 f(x, \zeta_k(x)) \sqrt2 \, dx \to \sqrt2 \int_0^1 f(x, 0) \, dx$. Vậy $\lVert T_k \rVert$ hội tụ yếu-sao tới $\sqrt2 \, \lVert T \rVert$. Dòng $T$ có khối lượng $1$. Vậy giới hạn yếu-sao của các độ đo lớn hơn $\lVert T \rVert$. Các phần thẳng đứng của các hướng $\frac{1}{\sqrt2}(1, \pm 1)$ triệt tiêu nhau khi qua giới hạn.
:::

::: solution exr:curr-product-mass
*Các chuẩn.* Cho $\omega \in \Lambda^{m+1}(\mathbb{R} \times \mathbb{R}^n)$ với $\lVert \omega \rVert \le 1$, và gọi $\beta \in \Lambda^m \mathbb{R}^n$ là đối vectơ $\langle \beta, \zeta \rangle = \langle \omega, \partial_t \wedge \zeta \rangle$. Với một $m$-vectơ đơn $\zeta$ của $\mathbb{R}^n$ có độ dài đơn vị, $\partial_t \wedge \zeta$ là một $(m+1)$-vectơ đơn có độ dài đơn vị. Vậy $\lVert \beta \rVert \le 1$ và $\langle \omega, \partial_t \wedge \xi \rangle = \langle \beta, \xi \rangle \le \lVert \xi \rVert$. Điều này cho $\lVert \partial_t \wedge \xi \rVert \le \lVert \xi \rVert$. Với bất đẳng thức còn lại, lấy $\varphi \in \Lambda^m \mathbb{R}^n$ với $\lVert \varphi \rVert \le 1$ và $\langle \varphi, \xi \rangle = \lVert \xi \rVert$. Dạng kéo lùi của $\varphi$ lên $\mathbb{R} \times \mathbb{R}^n$ có đối khối lượng không quá $1$ theo phần 5 của @prop:curr-comass-rules. Theo phần 4, $\lVert dt \wedge \varphi \rVert \le 1$. Ngoài ra $\langle dt \wedge \varphi, \partial_t \wedge \xi \rangle = \langle \varphi, \xi \rangle$, vì các vectơ trong $\xi$ không có thành phần theo hướng $\partial_t$. Vậy $\lVert \partial_t \wedge \xi \rVert \ge \lVert \xi \rVert$.

*Các dòng.* Viết $\omega = \alpha_t + dt \wedge \beta_t$ như trong @eq:curr-product. Khi đó $\langle \omega, \partial_t \wedge \xi \rangle = \langle \beta_t, \xi \rangle$ với $\xi \in \Lambda_m \mathbb{R}^n$, và
$$ ([\![0, 1]\!] \times T)(\omega) = \int_0^1 \int \langle \beta_t, \vec{T} \rangle \, d\lVert T \rVert \, dt = \int \langle \omega, \partial_t \wedge \vec{T} \rangle \, d \big( \mathcal{L}^1 \llcorner [0, 1] \times \lVert T \rVert \big) . $$
Ở đây $\mathcal{L}^1$ là độ đo Lebesgue trên $\mathbb{R}$. Trường $\partial_t \wedge \vec{T}$ có chuẩn khối lượng $1$ hầu khắp nơi. Theo tính duy nhất trong @prop:curr-finite-mass, độ đo tích là độ đo khối lượng. Khối lượng toàn phần của nó là $\mathbf{M}(T)$.
:::

::: solution exr:curr-lean
Đạo hàm ngoài của Mathlib là `extDeriv`. Bổ đề `extDeriv_extDeriv` nói rằng nó bằng $0$ khi được áp dụng hai lần cho một dạng thuộc lớp $C^2$, và `extDeriv_add` là quy tắc tổng của nó tại một điểm. Phần còn lại là việc một ánh xạ tuyến tính biến $0$ thành $0$ và biến tổng thành tổng.

```lean
import Mathlib.Analysis.Calculus.DifferentialForm.Basic

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] {k : ℕ}

/-- The boundary of a function `T` of `(k+1)`-forms, a function of `k`-forms. -/
noncomputable def boundary (T : (E → E [⋀^Fin (k + 1)]→L[ℝ] ℝ) → ℝ)
    (ω : E → E [⋀^Fin k]→L[ℝ] ℝ) : ℝ :=
  T (extDeriv ω)

/-- The boundary of the boundary of a linear functional is `0` on forms of class `C^2`. -/
theorem boundary_boundary (T : (E → E [⋀^Fin (k + 1 + 1)]→L[ℝ] ℝ) →ₗ[ℝ] ℝ)
    {ω : E → E [⋀^Fin k]→L[ℝ] ℝ} (hω : ContDiff ℝ 2 ω) :
    boundary (boundary T) ω = 0 := by
  have h : extDeriv (extDeriv ω) = 0 :=
    extDeriv_extDeriv hω (by simp)
  simp only [boundary]
  rw [h, map_zero]

/-- The boundary of a linear functional is additive on differentiable forms. -/
theorem boundary_add (T : (E → E [⋀^Fin (k + 1)]→L[ℝ] ℝ) →ₗ[ℝ] ℝ)
    {ω η : E → E [⋀^Fin k]→L[ℝ] ℝ}
    (hω : Differentiable ℝ ω) (hη : Differentiable ℝ η) :
    boundary T (ω + η) = boundary T ω + boundary T η := by
  have h : extDeriv (ω + η) = extDeriv ω + extDeriv η := by
    funext x
    exact extDeriv_add (hω x) (hη x)
  simp only [boundary]
  rw [h, map_add]
```
:::

::: solution exr:curr-flat-duality
Gọi $\sigma$ là cận trên đúng. Theo @eq:curr-flat-bound, $\sigma \le \mathbf{F}(T)$. Ta chứng tỏ rằng $\mathbf{F}(T) \le \sigma$.

*Mở rộng.* Gọi $X$ là không gian các cặp $(\alpha, \beta)$ gồm một $m$-dạng liên tục và một $(m+1)$-dạng liên tục trên $\mathbb{R}^n$ triệt tiêu ở vô cực, với chuẩn $\max(\sup \lVert \alpha \rVert, \sup \lVert \beta \rVert)$. Trên không gian con gồm các cặp $(\omega, d\omega)$ với $\omega \in \mathcal{D}^m(\mathbb{R}^n)$, phiếm hàm $\ell(\omega, d\omega) = T(\omega)$ là tuyến tính, và $|\ell| \le \sigma$ nhân với chuẩn. Theo @thm:hahn-norming, nó mở rộng được lên $X$ với cùng cận. Đặt $A(\alpha) = \ell(\alpha, 0)$ và $B(\beta) = \ell(0, \beta)$. Trên các dạng trơn có giá compact, đây là các dòng có khối lượng hữu hạn, và
$$ T(\omega) = A(\omega) + B(d\omega) = (A + \partial B)(\omega) . $$
Cho trước $\varepsilon > 0$, lấy $\alpha$ và $\beta$ với $\sup \lVert \alpha \rVert \le 1$, $\sup \lVert \beta \rVert \le 1$, $A(\alpha) \ge \mathbf{M}(A) - \varepsilon$ và $B(\beta) \ge \mathbf{M}(B) - \varepsilon$. Cặp $(\alpha, \beta)$ có chuẩn không quá $1$, nên $\mathbf{M}(A) + \mathbf{M}(B) - 2\varepsilon \le \ell(\alpha, \beta) \le \sigma$. Vậy $\mathbf{M}(A) + \mathbf{M}(B) \le \sigma$.

*Giá compact.* Cho $R > 0$ và lấy $\chi \in C_c^\infty(\mathbb{R}^n)$ với $0 \le \chi \le 1$, $|d\chi| \le \frac1R$, và $\chi = 1$ ở gần $\operatorname{supp} T$. Hàm $\chi$ như vậy tồn tại: cho nó giảm từ $1$ xuống $0$ trên một khoảng cách $2R$ ở ngoài một hình cầu lớn. Khi đó
$$ T(\omega) = T(\chi \omega) = A(\chi \omega) + B(d\chi \wedge \omega) + B(\chi \, d\omega) . $$
Vậy $T = A' + \partial B'$ với $A' = A \llcorner \chi + B \llcorner d\chi$ và $B' = B \llcorner \chi$. Cả hai có giá compact. Theo phần 4 của @prop:curr-comass-rules, $\mathbf{M}(A') + \mathbf{M}(B') \le \mathbf{M}(A) + \frac1R \mathbf{M}(B) + \mathbf{M}(B) \le (1 + \frac1R) \sigma$. Vậy $\mathbf{F}(T) \le (1 + \frac1R) \sigma$ với mỗi $R$, và $\mathbf{F}(T) \le \sigma$.
:::
