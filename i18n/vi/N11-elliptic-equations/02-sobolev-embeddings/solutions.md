---
title: "Lời giải"
source: content/N11-elliptic-equations/02-sobolev-embeddings/solutions.md
source_hash: "943ca8b3"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:esm-opening
Chỉ với $q = 1^* = \frac{2}{2-1} = 2$. Trong bất đẳng thức thứ hai, số mũ $1 - \frac np + \frac nq$ của $r$ trong chứng minh của @prop:esm-scaling là $1 \ne 0$ khi $p = q = 2$. Vậy bất đẳng thức sai với mọi $C$ và mọi $n$.
:::

::: answer chk:esm-sobolev
$u$ bị chặn và có giá compact. Hàm $u = 1$ không thuộc $L^{p^*}(\mathbb{R}^n)$ nào, nên ta không thể chia. Ngoài ra @eq:esm-lines cũng sai với nó, vì $u$ không tiến tới $0$ dọc theo các đường thẳng.
:::

::: answer chk:esm-morrey
Tích phân của $|z|^{-(n-1)p'}$ trên $B_R$. Khi $p = n$, số mũ là $-n$, và tích phân vô hạn. Điều này không phải ngẫu nhiên: khi $p = n \ge 2$, có những hàm không bị chặn trong $W^{1,n}(\mathbb{R}^n)$, chẳng hạn một hàm cắt nhân với $\log\log \frac{e}{|x|}$ trong mặt phẳng.
:::

::: answer chk:esm-domains
$H^1(U) \subset L^q(U)$ với $1 \le q \le 4$. Với $H^2(U)$, ta có $kp = 4 = n$, nên $H^2(U) \subset L^q(U)$ với mọi $q < \infty$. Với $H^3(U)$, ta có $\frac np = 2$, một số nguyên, và $m = 0$. Vậy $H^3(U) \subset C^{0,\gamma}(\bar U)$ với mỗi $\gamma < 1$.
:::

::: answer chk:esm-compactness
Trong mặt phẳng, $p = n = 2$, và phép nhúng là compact với mọi $q < \infty$. Trong không gian ba chiều, $6 = 2^*$, và phép nhúng không compact: hãy đặt các bong bóng của @eq:esm-bubbles vào một hình cầu nhỏ trong $U$.
:::

::: answer chk:esm-poincare
$C = \frac L\pi$, từ @eq:esm-wirtinger bằng phép thế $x \to \frac{\pi x}{L}$. Tập này là một miền Lipschitz, nhưng nó không liên thông.
:::

::: answer chk:esm-limit
Số mũ $\frac32$. Khi $n \to \infty$, số mũ $\frac{n}{n-1}$ tiến tới $1$.
:::

::: answer chk:esm-best-constant
$\frac{\Gamma(4)}{\Gamma(2)} = 6$ và $\pi n (n-2) = 8\pi$, nên $S_4 = \frac{6^{1/4}}{\sqrt{8\pi}} = \frac{1.5651}{5.0133} = 0.3122$. Hàm đó là $u = (1 + |x|^2)^{-1}$: $a = 1$ và $b = 1$.
:::

::: answer chk:esm-computing
Các điểm là $e^{i/m}$. Giá trị của hàm mới tại điểm có chỉ số $i$ là giá trị của hàm cũ tại điểm có chỉ số $i + 1$. Trong các tổng, chỉ có chỉ số của số hạng thay đổi, và hai tổng nhận các nhân tử giống như trong @eq:esm-scaling: với $t = e^{1/m}$, chúng là $t^{-n}$ và $t^{p-n}$. Căn bậc $p^*$ và căn bậc $p$ của các nhân tử này bằng nhau.
:::

## Bài tập

::: solution exr:esm-pairs
$2$, $\frac32$, $6$, $4$ và $\frac{15}{2}$. Từ $\frac12 = \frac1p - \frac1n$ ta được $p = \frac{2n}{n+2}$. Số này ít nhất là $1$ khi $n \ge 2$.
:::

::: solution exr:esm-holder-plane
$\gamma = 1 - \frac24 = \frac12$. Với $W^{2,4}(U)$, ta có $k - \frac np = 2 - \frac12 = \frac32$, nên $m = 1$ và $\gamma = \frac12$: không gian đó là $C^{1,1/2}(\bar U)$.
:::

::: solution exr:esm-h1-space
Với $2 \le q \le 6$, theo @thm:esm-sobolev và @eq:esm-between.

*$q < 2$.* Đặt $u = (1 + |x|^2)^{-a}$ với $\frac34 < a \le \frac{3}{2q}$. Khi đó $u^2 \le |x|^{-4a}$ với $4a > 3$, nên $u \in L^2$, và gradient còn giảm nhanh hơn. Nhưng $u^q$ có cỡ $|x|^{-2aq}$ khi $|x|$ lớn, với $2aq \le 3$, nên $u \notin L^q$.

*$q > 6$.* Đặt $u = \chi(x) |x|^{-a}$ với một hàm cắt $\chi$ bằng $1$ gần $0$ và $\frac3q \le a < \frac12$ và $a > 0$. Theo @prop:esb-powers và @lem:esb-leibniz, $u \in H^1(\mathbb{R}^3)$, và $aq \ge 3$ cho $u \notin L^q$.
:::

::: solution exr:esm-interval
Cho $u \in H^1(0, L)$ và $v(y) = u(\frac{Ly}{\pi})$ trên $(0, \pi)$. Các trung bình trùng nhau, $\int_0^\pi (v - v_{(0,\pi)})^2 \, dy = \frac\pi L \int_0^L (u - u_U)^2 \, dx$ và $\int_0^\pi v'^2 \, dy = \frac L\pi \int_0^L u'^2 \, dx$. Vậy @eq:esm-wirtinger cho $C = \frac L\pi$. Với $u = \cos \frac{\pi x}{L}$ và các bội của nó, có dấu bằng.
:::

::: solution exr:esm-box
1. Hình chiếu theo hướng $i$ là một hình hộp có thể tích $\prod_{j \ne i} a_j$. Trong tích thể tích của mọi hình chiếu, mỗi $a_j$ xuất hiện $n - 1$ lần. Vậy tích là $(a_1 \cdots a_n)^{n-1} = |E|^{n-1}$.
2. Thể tích là $\frac{4\pi}{3}$ và mỗi hình chiếu là một đĩa có diện tích $\pi$. Vế trái là $\frac{16\pi^2}{9} = 17.55$, và vế phải là $\pi^3 = 31.01$.
:::

::: solution exr:esm-plane
Theo @eq:esm-lines, $|u(x_1, x_2)| \le \frac12 \int |\partial_1 u(s, x_2)| \, ds =: g(x_2)$ và $|u(x_1, x_2)| \le \frac12 \int |\partial_2 u(x_1, t)| \, dt =: f(x_1)$. Vậy $u^2 \le f(x_1) \, g(x_2)$, và theo định lý Tonelli
$$ \int u^2 \, dx \le \int f \, dx_1 \int g \, dx_2 = \frac14 \int |\partial_1 u| \, dx \int |\partial_2 u| \, dx . $$
Với $ab \le \frac14 (a + b)^2$ và $|\partial_1 u| + |\partial_2 u| \le \sqrt2 \, |\nabla u|$, vế phải không vượt quá $\frac{1}{16} \cdot 2 \, \lVert \nabla u \rVert_{L^1}^2 = \frac18 \lVert \nabla u \rVert_{L^1}^2$.
:::

::: solution exr:esm-strip
$S$ nằm giữa hai đường thẳng song song cách nhau $1$, nên @prop:psv-poincare với $d = 1$ cho khẳng định thứ nhất.

*Phép nhúng.* Đặt $Q_j = (j, j+1) \times (0, 1)$. Theo @thm:esm-embedding với $p = n = 2$, ta có $\lVert u \rVert_{L^q(Q_j)} \le C \lVert u \rVert_{H^1(Q_j)}$ với cùng một $C$ cho mọi $j$. Vì $q \ge 2$, một tổng các số hạng $a_j^{q/2}$ với $a_j \ge 0$ không vượt quá $(\sum_j a_j)^{q/2}$. Vậy $\int_S |u|^q \le C^q \sum_j \lVert u \rVert_{H^1(Q_j)}^q \le C^q \lVert u \rVert_{H^1(S)}^q$.

*Không compact.* Lấy một hàm thử $\varphi \ne 0$ trên $Q_0$ và $u_k(x) = \varphi(x_1 - k, x_2)$. Dãy này bị chặn trong $H_0^1(S)$, và $\lVert u_j - u_k \rVert_{L^q}^q = 2 \lVert \varphi \rVert_{L^q}^q$ với $j \ne k$. Không dãy con nào là dãy Cauchy.
:::

::: solution exr:esm-nash
Trong @eq:esm-between, lấy $a = 1$, $q = 2$ và $b = 2^* = \frac{2n}{n-2}$. Từ $\frac12 = \theta + (1 - \theta) \frac{n-2}{2n}$ ta được $\theta = \frac{2}{n+2}$. Với @thm:esm-sobolev
$$ \lVert u \rVert_{L^2} \le \lVert u \rVert_{L^1}^{2/(n+2)} \big( K_{n,2} \lVert \nabla u \rVert_{L^2} \big)^{n/(n+2)} . $$
Nâng bất đẳng thức này lên lũy thừa $\frac{n+2}{n} = 1 + \frac2n$. Với $u(rx)$, vế trái có nhân tử $r^{-\frac n2 (1 + \frac2n)} = r^{-n/2 - 1}$. Vế phải có $r^{1 - n/2} \cdot r^{-n \cdot \frac2n} = r^{-1 - n/2}$.
:::

::: solution exr:esm-zero-set
Trên $Z$, ta có $|u - u_U| = |u_U|$ hầu khắp nơi. Vậy
$$ |Z| \, |u_U|^p = \int_Z |u - u_U|^p \, dx \le \lVert u - u_U \rVert_{L^p(U)}^p . $$
Hàm hằng $u_U$ có chuẩn $|U|^{1/p} |u_U| \le \big( \frac{|U|}{|Z|} \big)^{1/p} \lVert u - u_U \rVert_{L^p(U)}$. Theo bất đẳng thức Minkowski, $\lVert u \rVert_{L^p(U)} \le \lVert u - u_U \rVert_{L^p(U)} + |U|^{1/p} |u_U|$. Bây giờ hãy dùng @eq:esm-poincare-wirtinger.
:::

::: solution exr:esm-differentiable
1. Với mỗi vectơ $c$ có các tọa độ hữu tỉ, @thm:ldiff-lebesgue-differentiation cho hàm khả tích địa phương $|\nabla u - c|^p$ nói rằng với hầu hết mọi $x$, trung bình của $|\nabla u(z) - c|^p$ trên $B_r(x)$ tiến tới $|\nabla u(x) - c|^p$. Lấy một $x$ sao cho điều này đúng với mọi $c$ như vậy. Với $\varepsilon > 0$, chọn $c$ có $|\nabla u(x) - c| < \varepsilon$. Theo $|a + b|^p \le 2^p (|a|^p + |b|^p)$, giới hạn trên của các trung bình của $|\nabla u(z) - \nabla u(x)|^p$ không vượt quá $2^{p+1} \varepsilon^p$. Điều này đúng với mọi $\varepsilon$, và $|B_r| = \omega_n r^n$.
2. Cho $\chi$ là một hàm cắt với $\chi = 1$ trên $B_2(x)$. Khi đó $\chi w \in W^{1,p}(\mathbb{R}^n)$, và với $|y - x| = r < 1$, bất đẳng thức Morrey cho $\chi w$ chỉ dùng $B_{2r}(x)$, nơi $\nabla (\chi w) = \nabla u - \nabla u(x)$. Vì $w(x) = 0$ và $\gamma = 1 - \frac np$,
$$ |w(y)| \le C r^{1 - n/p} \Big( \int_{B_{2r}(x)} |\nabla u(z) - \nabla u(x)|^p \, dz \Big)^{1/p} = C r \Big( r^{-n} \int_{B_{2r}(x)} |\nabla u(z) - \nabla u(x)|^p \, dz \Big)^{1/p} . $$
Theo phần 1, vế phải là $o(r)$, và đây là định nghĩa của đạo hàm.
:::

::: solution exr:esm-radial
1. Cho $u$ là một hàm thử xuyên tâm, một hàm của $r = |x|$. Khi đó $u(r)^2 = -2 \int_r^\infty u u' \, ds$, và $r \le s$ trong tích phân, nên
$$ r^{n-1} u(r)^2 \le 2 \int_r^\infty |u u'| \, s^{n-1} \, ds \le \frac{2}{n \omega_n} \int_{\mathbb{R}^n} |u| \, |\nabla u| \, dx \le \frac{2}{n \omega_n} \lVert u \rVert_{L^2} \lVert \nabla u \rVert_{L^2} . $$
Với $u \in H$, lấy các hàm thử xuyên tâm $u_j \to u$ trong $H^1$ hội tụ hầu khắp nơi.
2. Cho $\lVert u_j \rVert_{H^1} \le M$ với $u_j \in H$. Theo phần 1, $|u_j(x)|^2 \le C M^2 R^{1-n}$ khi $|x| > R$, nên $\int_{|x| > R} |u_j|^q \, dx \le (C M^2 R^{1-n})^{(q-2)/2} M^2$. Số này tiến tới $0$ đều theo $j$ khi $R \to \infty$, vì $q > 2$ và $n \ge 2$. Trên mỗi hình cầu $B_R$ với $R$ nguyên, phép nhúng $H^1(B_R) \to L^q(B_R)$ là compact (@thm:esm-rellich-kondrachov). Một dãy con chéo hội tụ trong $L^q(B_R)$ với mọi $R$ như vậy. Cùng với cận cho phần đuôi, nó là một dãy Cauchy trong $L^q(\mathbb{R}^n)$.
3. Tính đối xứng ngăn chặn sự tịnh tiến ra vô cực. Khi $q = 2$, phép nhúng không compact. Đặt $u_k(x) = k^{-n/2} \varphi(x/k)$ với một hàm thử xuyên tâm $\varphi \ne 0$. Chuẩn trong $L^2$ không đổi và gradient tiến tới $0$, nên dãy bị chặn. Nhưng $\sup |u_k| \to 0$, nên giới hạn duy nhất có thể có là $0$.
:::

::: solution exr:esm-convex
Theo @thm:esb-meyers-serrin, ta có thể lấy $u \in C^\infty(K) \cap W^{1,p}(K)$. Với $x, y \in K$, đoạn thẳng nối chúng nằm trong $K$, và bất đẳng thức Hölder cho $u(y) - u(x) = \int_0^1 (y - x) \cdot \nabla u(x + t(y-x)) \, dt$ cho cận trong bài tập. Theo bất đẳng thức Jensen
$$ \int_K |u - u_K|^p \, dx \le \frac{1}{|K|} \int_K \int_K |u(x) - u(y)|^p \, dy \, dx \le \frac{d^p}{|K|} \int_0^1 \int_K \int_K |\nabla u(x + t(y - x))|^p \, dy \, dx \, dt . $$
Nếu ta đổi chỗ $x$ và $y$ thì $t$ trở thành $1 - t$. Vậy phần với $t \le \frac12$ bằng phần với $t \ge \frac12$. Với $t \ge \frac12$ và $x$ cố định, đặt $z = x + t(y - x) \in K$. Khi đó $dy = t^{-n} dz \le 2^n dz$, và tích phân theo $y$ không vượt quá $2^n \int_K |\nabla u|^p \, dz$. Tích phân theo $x$ cho $|K|$. Gộp lại, vế phải không vượt quá $\frac{d^p}{|K|} \cdot 2 \cdot \frac12 \cdot 2^n |K| \int_K |\nabla u|^p \, dz$.
:::

::: solution exr:esm-iso-constant
1. Tỉ số là $\frac{1}{2\sqrt n} \cdot n \omega_n^{1/n} = \frac{\sqrt n}{2} \, \omega_n^{1/n}$. Với $n = 2$, nó là $\frac{\sqrt{2\pi}}{2} = 1.2533$, và với $n = 3$, nó là $\frac{\sqrt3}{2} \big( \frac{4\pi}{3} \big)^{1/3} = 1.3960$. Theo công thức Stirling cho $\omega_n = \pi^{n/2} / \Gamma(\frac n2 + 1)$, ta có $\sqrt n \, \omega_n^{1/n} \to \sqrt{2\pi e}$. Vậy giới hạn là $\sqrt{\pi e / 2} = 2.0664$.
2. Chứng minh của @thm:esm-sobolev cho $\lVert u \rVert_{L^{n/(n-1)}} \le \frac12 \prod_i \lVert \partial_i u \rVert_{L^1}^{1/n}$. Với $u_\varepsilon$ như trong chứng minh của @prop:esm-isoperimetric, tọa độ $i$ của công thức cho $\nabla u_\varepsilon$ cho $\lVert \partial_i u_\varepsilon \rVert_{L^1} \le \int_{\partial E} |\nu_i| \, dS$. Cho $\varepsilon \to 0$. Với một hình hộp có các cạnh $a_j$ song song với các trục, $\int_{\partial E} |\nu_i| \, dS = 2 \prod_{j \ne i} a_j$. Vế phải là $\big( |E|^{n-1} \big)^{1/n}$, nên có dấu bằng.
:::

::: solution exr:esm-trudinger-sharp
1. Hàm này là hàm Lipschitz và bằng $0$ trên mặt cầu, nên nó thuộc $W_0^{1,n}(B_1)$ (@prop:esb-zero-boundary). Gradient của nó bằng $0$ khi $|x| < \frac1k$ và có độ dài $(n \omega_n \log k)^{-1/n} |x|^{-1}$ khi $|x| > \frac1k$. Tích phân của $|x|^{-n}$ trên $\frac1k < |x| < 1$ là $n \omega_n \log k$.
2. Khi $|x| < \frac1k$, ta có $w_k = (n \omega_n)^{-1/n} (\log k)^{1 - 1/n}$. Vậy
$$ \int_{B_1} \exp(c \, w_k^\beta) \, dx \ge \omega_n \exp \big( c \, (n\omega_n)^{-\beta/n} (\log k)^{\beta(n-1)/n} - n \log k \big) . $$
Vì $\beta \frac{n-1}{n} > 1$, số mũ tiến tới $\infty$.
3. Bây giờ số mũ là $\big( c \, (n\omega_n)^{-1/(n-1)} - n \big) \log k$. Nó tiến tới $\infty$ khi $c > n \, (n \omega_n)^{1/(n-1)}$. Với $n = 2$, đây là $c > 4\pi$. Định lý Moser nói rằng các tích phân bị chặn với mọi $c$ nhỏ hơn và cả khi có đẳng thức.
:::

::: solution exr:esm-talenti
1. Từ $u = e^{-s/2} v$ ta được $r u'(r) = \frac{du}{ds} = e^{-s/2} (v' - \frac v2)$. Với $r^2 \, dr = e^{3s} \, ds$ và $u'^2 = e^{-2s} \cdot e^{-s} (v' - \frac v2)^2$
$$ \int_0^\infty u'^2 r^2 \, dr = \int_{\mathbb{R}} \Big( v' - \frac v2 \Big)^2 ds = \int_{\mathbb{R}} \Big( v'^2 + \frac{v^2}{4} \Big) ds - \int_{\mathbb{R}} v v' \, ds . $$
Tích phân cuối bằng $0$: $v = e^{s/2} u$ tiến tới $0$ khi $s \to -\infty$ và bằng $0$ khi $s$ lớn. Tương tự, $u^6 r^2 \, dr = v^6 \, ds$. Mặt cầu đơn vị cho nhân tử $4\pi$.
2. Ta có $g(v)^2 = \frac{v^2}{4} - \frac{v^6}{4m^4}$. Vậy $A = \int (v'^2 + g(v)^2) \, ds + \frac{B}{4m^4} \ge 2 \int |v'| \, g(v) \, ds + \frac{B}{4m^4}$. Hàm $v$ đi từ $0$ lên tới $m$ rồi trở về $0$. Vậy tích phân ít nhất là $2 \int_0^m g(t) \, dt$. Với $y = t^2/m^2$, số này là $\frac{m^2}{2} \int_0^1 \sqrt{1 - y^2} \, dy = \frac{\pi m^2}{8}$, và hai lần số đó là $\frac{\pi m^2}{4}$.
3. Đặt $z = m^2$. Hàm $\frac{B}{4z^2} + \frac{\pi z}{4}$ đạt giá trị nhỏ nhất trên $z > 0$ tại $z^3 = \frac{2B}{\pi}$. Ở đó $\frac{B}{4z^2} = \frac{\pi z}{8}$, và giá trị là $\frac{3\pi}{8} z$. Vậy $A^3 \ge \frac{27\pi^3}{512} \cdot \frac{2B}{\pi} = \frac{27\pi^2}{256} B$. Do đó
$$ \frac{\lVert u \rVert_{L^6}^6}{\lVert \nabla u \rVert_{L^2}^6} = \frac{4\pi B}{(4\pi A)^3} \le \frac{1}{16\pi^2} \cdot \frac{256}{27\pi^2} = \frac{16}{27\pi^4} . $$
Căn bậc $6$ là $\frac{2^{2/3}}{\sqrt3 \, \pi^{2/3}} = S_3$. Dấu bằng trong phần 2 cần $|v'| = g(v)$. Điều này cho $v = m (\cosh(s - s_0))^{-1/2}$, và khi đó $u$ là một bội của $(1 + b^2 r^2)^{-1/2}$ với $b = e^{-s_0}$. Hàm này không có giá compact, nhưng nó là giới hạn trong @ex:esm-extremal.
:::

::: solution exr:esm-rellich
1. Ta có $\int_Q u^2 = \int_Q (u - u_Q)^2 + |Q| u_Q^2$, và $|Q| u_Q^2 = h^{-n} \big( \int_Q u \big)^2$. Hình lập phương lồi với đường kính $h \sqrt n$, nên @exr:esm-convex với $p = 2$ chặn số hạng thứ nhất bởi $2^n n h^2 \int_Q |\nabla u|^2$.
2. Chỉ hữu hạn hình lập phương của mỗi lưới giao với $\bar U$, nên chỉ cần xét một họ đếm được các hình lập phương. Với mỗi hình lập phương như vậy, các số $\int_Q u_j$ bị chặn, vì $|\int_Q u_j| \le |Q|^{1/2} \lVert u_j \rVert_{L^2}$. Một dãy con chéo hội tụ với tất cả chúng.
3. Cho $\lVert u_j \rVert_{H^1} \le M$. Các hàm được thác triển thuộc $H^1(\mathbb{R}^n)$. Ta dùng phần 1 cho $w = u_j - u_k$ và cộng theo các hình lập phương $Q$ của lưới cạnh $h$ giao với $\bar U$:
$$ \int_U (u_j - u_k)^2 \, dx \le h^{-n} \sum_Q \Big( \int_Q (u_j - u_k) \, dx \Big)^2 + 2^n n h^2 (2M)^2 . $$
Với $\varepsilon > 0$, chọn $h$ nhỏ tới mức số hạng cuối nhỏ hơn $\varepsilon$. Với $h$ này, tổng hữu hạn tiến tới $0$ khi $j, k \to \infty$ dọc theo dãy con.
:::

::: solution exr:esm-compute-dumbbell
`Dumbbell(w, 64).FirstNeumann(6)` trong `examples/N11/embeddings` cho

| $w$ | $\lambda$ | $\lambda^{-1/2}$ | $\frac{4w}{2 + w/3}$ | $\frac{\lambda}{2w}$ |
| --- | --- | --- | --- | --- |
| $\frac14$ | $0.3653$ | $1.655$ | $0.4800$ | $0.731$ |
| $\frac18$ | $0.2014$ | $2.228$ | $0.2449$ | $0.806$ |
| $\frac1{16}$ | $0.1085$ | $3.035$ | $0.1237$ | $0.868$ |

Các trị riêng nằm dưới cận của @eq:esm-dumbbell, đúng như phải vậy. Thương $\frac{\lambda}{2w}$ tăng về phía $1$. Đây là điều mà hàm đơn giản dự đoán khi $w \to 0$: các căn phòng có nhiệt độ $\pm 1$, và toàn bộ năng lượng nằm trong hành lang. Các góc của hành lang làm cho sự hội tụ chậm.
:::

::: solution exr:esm-lean-exponent
Viết vế trái thành một phân số. Phân số này bằng $0$ khi và chỉ khi tử số $pq - nq + np$ của nó bằng $0$, và đây là phương trình $q (n - p) = np$.

```lean
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith

theorem sobolev_exponent (n p q : ℝ) (hp : 0 < p) (hpn : p < n) (hq : 0 < q) :
    1 - n / p + n / q = 0 ↔ q = n * p / (n - p) := by
  have hnp : n - p ≠ 0 := (sub_pos.mpr hpn).ne'
  have hpq : p * q ≠ 0 := (mul_pos hp hq).ne'
  have h : 1 - n / p + n / q = (p * q - n * q + n * p) / (p * q) := by
    field_simp
  rw [h, eq_div_iff hnp, div_eq_zero_iff, or_iff_left hpq]
  constructor <;> intro h1 <;> linarith
```
:::
