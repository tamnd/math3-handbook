---
title: Bài tập
source: content/N7-functional-analysis/06-lp-duals-reflexivity/exercises.md
source_hash: "e6968ac9"
translator: agent
reviewed_by: ""
---

::: exercise exr:refl-norming-x {level=1}
Trong $L^3[0, 1]$ cho $f(t) = t$. Tìm $\lVert f \rVert_3$ và hàm chuẩn hóa $u_f$ của @def:refl-norming. Kiểm tra rằng $\lVert u_f \rVert_{3/2} = 1$ và $\int_0^1 f u_f = \lVert f \rVert_3$. Sau đó xem $u_f$ như một vectơ của $L^{3/2}$, và tìm hàm chuẩn hóa của nó trong $L^3$.
:::

::: exercise exr:refl-c-attain {level=1}
Cho $\psi(x) = \sum_{k \ge 1} 2^{-k} x_k$.

1. Chứng minh rằng $\psi$ có chuẩn $1$ trên $\ell^\infty$ và trên không gian $c$ các dãy hội tụ, và nó đạt chuẩn của nó trên cả hai không gian.
2. Cho $x_0 = e_1$. Tìm khoảng cách từ $x_0$ tới $\ker \psi$ trong $c$ và trong $c_0$. Trong mỗi không gian, tìm mọi điểm của $\ker \psi$ nằm ở khoảng cách này.
3. Không gian $c$ không phản xạ. Giải thích vì sao phần 1 không mâu thuẫn với định lý James của Mục 6.7.
4. Cho $\chi(x) = \psi(x) - \lim_k x_k$ trên $c$. Chứng minh rằng $\lVert \chi \rVert = 2$, và $\chi$ không đạt chuẩn của nó.
:::

::: exercise exr:refl-finite-dim {level=1}
Cho $X$ là một không gian định chuẩn có số chiều hữu hạn $n$. Chứng minh rằng $X^*$ và $X^{**}$ có số chiều $n$, và phép nhúng chính tắc $J$ là toàn ánh. Vậy $X$ phản xạ.
:::

::: exercise exr:refl-l1-not-attained {level=1}
Cho $\varphi(f) = \int_0^1 t f(t) \, dt$.

1. Trên $L^1[0, 1]$, chứng minh rằng $\lVert \varphi \rVert = 1$, và không có $f$ nào với $\lVert f \rVert_1 \le 1$ cho $\varphi(f) = 1$.
2. Trên $L^p[0, 1]$ với $1 < p < \infty$, tìm $\lVert \varphi \rVert$ và hàm $f$ trong hình cầu đơn vị với $\varphi(f) = \lVert \varphi \rVert$.
:::

::: exercise exr:refl-functional-norms {level=1}
Cho $w(t) = \cos(\pi t)$ và $\varphi(f) = \int_0^1 f w$. Tìm chuẩn của $\varphi$ trên $L^1[0, 1]$, trên $L^2[0, 1]$, trên $L^\infty[0, 1]$ và trên $C[0, 1]$. Trên những không gian nào trong bốn không gian này thì $\varphi$ đạt chuẩn của nó?
:::

::: exercise exr:refl-half-line {level=1}
Trên $(0, \infty)$ với độ đo Lebesgue, cho $\varphi(f) = \int_0^\infty e^{-t} f(t) \, dt$.

1. Với $1 < p < \infty$, tìm $\lVert \varphi \rVert$ trên $L^p(0, \infty)$ và hàm $f$ với $\lVert f \rVert_p = 1$ mà tại đó chuẩn được đạt.
2. Tìm $\lVert \varphi \rVert$ trên $L^1(0, \infty)$ và trên $L^\infty(0, \infty)$. Chuẩn có được đạt không?
:::

::: exercise exr:refl-bidual-c {level=2}
Cho $c$ là không gian các dãy hội tụ với $\lVert \cdot \rVert_\infty$. Theo @exr:bop-dual-c, mỗi $f \in c^*$ có dạng $f_a(x) = a_0 \lim x + \sum_{k \ge 1} a_k x_k$ với đúng một $a = (a_0, a_1, \ldots) \in \ell^1(\mathbb{N}_0)$, và $\lVert f_a \rVert = \lVert a \rVert_1$.

1. Chứng minh rằng $c^{**}$ đẳng cự với $\ell^\infty(\mathbb{N}_0)$, trong đó $b$ tác động theo $f_a \mapsto \sum_{k \ge 0} a_k b_k$.
2. Tìm dãy $b$ ứng với $J x$ với $x \in c$.
3. Chứng minh rằng $J(c)$ là tập các $b$ với $b_k \to b_0$. Tìm một $b$ nằm ngoài $J(c)$, và phiếm hàm trên $c^*$ mà nó cho.
4. Cho $T x = (\lim x, x_1 - \lim x, x_2 - \lim x, \ldots)$ là phép đẳng cấu từ $c$ lên $c_0$ của @prop:bsp-c-c0. Theo phần 1 và @prop:refl-c0-bidual, $T^{**}$ ánh xạ $\ell^\infty(\mathbb{N}_0)$ vào $\ell^\infty$. Tìm $T^{**} b$, và chứng minh rằng $T^{**}$ ánh xạ $J(c)$ lên $J(c_0) = c_0$. Suy ra một lần nữa rằng $c$ không phản xạ.
5. Cho $b = (0, 1, 1, \ldots)$. Chứng minh rằng khoảng cách từ $b$ tới $J(c)$ là $\frac12$. Tìm khoảng cách từ $T^{**} b$ tới $c_0$ trong $\ell^\infty$, và so sánh nó với khoảng cách từ $\mathbf{1}$ tới $c_0$. Suy ra rằng $\lVert T^{**} \rVert \ge 2$.
:::

::: exercise exr:refl-l1-dual {level=2}
Chứng minh @thm:refl-l1-dual cho độ đo Lebesgue trên $[0, 1]$. Cho $\varphi \in L^1[0, 1]^*$.

1. Chứng minh rằng $\nu(A) = \varphi(\mathbf{1}_A)$ là một độ đo có dấu với $\nu \ll m$, và tìm một hàm khả tích $g$ với $\varphi(\mathbf{1}_A) = \int_A g$.
2. Chứng minh rằng $|g| \le \lVert \varphi \rVert$ hầu khắp nơi.
3. Chứng minh rằng $\varphi = \varphi_g$ và $\lVert g \rVert_\infty = \lVert \varphi \rVert$.
4. Cho $\mu$ là độ đo đếm trên các tập Borel của $[0, 1]$, một độ đo không $\sigma$-hữu hạn, và cho $N \subseteq [0, 1]$ là một tập không phải tập Borel. Chứng minh rằng $\varphi(f) = \sum_{t \in N} f(t)$ là một phiếm hàm bị chặn trên $L^1(\mu)$, và nó không bằng $\varphi_g$ với bất kỳ $g \in L^\infty(\mu)$ nào.
:::

::: exercise exr:refl-subspace {level=2}
Chứng minh @thm:refl-subspace. Cho $\Phi \in M^{**}$.

1. Chứng minh rằng $\tilde\Phi(f) = \Phi(f|_M)$ xác định một $\tilde\Phi \in X^{**}$, nên $\tilde\Phi = J x$ với một $x \in X$ nào đó.
2. Chứng minh rằng $x \in M$. Nếu $x \notin M$, hãy dùng @prop:hahn-distance.
3. Chứng minh rằng $\Phi = J_M x$, trong đó $J_M$ là phép nhúng chính tắc của $M$. Mỗi $h \in M^*$ mở rộng được lên $X$ theo @thm:hahn-norming.
:::

::: exercise exr:refl-ell1-explicit {level=2}
Theo @thm:bop-dual-ell1, $(\ell^1)^{**}$ là $(\ell^\infty)^*$, và $J x$ là $\varphi_x(b) = \sum_k x_k b_k$. Theo @exr:hahn-ellinfty-annihilator, mỗi $\Phi \in (\ell^\infty)^*$ viết được thành $\Phi = \varphi_x + \Psi$ theo đúng một cách, với $x_k = \Phi(e_k)$, $x \in \ell^1$, và $\Psi = 0$ trên $c_0$.

1. Chứng minh rằng $\lVert \Phi \rVert = \lVert x \rVert_1 + \lVert \Psi \rVert$.
2. Chứng minh rằng khoảng cách từ $\Phi$ tới $J(\ell^1)$ là $\lVert \Psi \rVert$, và $J x$ là điểm gần nhất duy nhất.
3. Cho $\Phi$ là một giới hạn Banach. Tìm $x$, $\lVert \Phi - J x \rVert$ và khoảng cách từ $\Phi$ tới $J(\ell^1)$. Suy ra rằng $\ell^1$ không phản xạ.
4. Với độ đo đếm trên $\mathbb{N}$, @thm:refl-ba biểu diễn $\Phi$ qua hàm tập $\lambda(A) = \Phi(\mathbf{1}_A)$. Chứng minh rằng $\lambda$ cộng tính đếm được đúng khi $\Psi = 0$.
:::

::: exercise exr:refl-compute {level=2 compute=true}
Dùng gói của @alg:refl-modulus.

1. Tính $\delta_X(\varepsilon)$ cho $\ell^p$ trong mặt phẳng với $p = 3$ và $p = 4$, tại $\varepsilon = \frac12$, $1$ và $\frac32$. So sánh với số $1 - (1 - (\varepsilon/2)^p)^{1/p}$ trong chứng minh của @prop:bsp-clarkson.
2. Làm tương tự với $p = \frac32$, và so sánh với cận suy từ bất đẳng thức Clarkson thứ hai, tức là cùng công thức đó với $q = 3$ thay cho $p$.
3. Tính $\delta_X(1)$ với $p = 1.1$, $1.01$ và $1.001$, và giải thích xu hướng này nhờ không gian $\ell^1$ của @chk:refl-milman-pettis.
:::

::: exercise exr:refl-lean {level=2 lean=true}
Trong Lean với Mathlib, cho `E` là một không gian định chuẩn thực. Phép nhúng chính tắc vào song đối ngẫu là `NormedSpace.inclusionInDoubleDual ℝ E`. Chứng minh rằng nó bảo toàn chuẩn của mỗi `x : E`, như trong @prop:hahn-bidual-isometry, và nó là đơn ánh.
:::

::: lean exr:refl-lean
:::

::: exercise exr:refl-hexagon {level=2}
Trong mặt phẳng cho $\lVert \cdot \rVert_H$ là chuẩn có hình cầu đơn vị là lục giác đều với các đỉnh $(\pm 1, 0)$ và $(\pm \frac12, \pm \frac{\sqrt3}{2})$.

1. Chứng minh rằng mỗi cạnh của lục giác có độ dài $1$ theo chuẩn $\lVert \cdot \rVert_H$.
2. Chứng minh rằng $\delta_X(\varepsilon) = 0$ với $0 < \varepsilon \le 1$ và $\delta_X(\varepsilon) > 0$ với $1 < \varepsilon \le 2$.
3. Cho $x = (1, 0)$ và $y = (-\frac12, -\frac{\sqrt3}{2})$. Chứng minh rằng $\lVert x - y \rVert_H = 2$, và tìm $\lVert \frac12 (x + y) \rVert_H$. Vì sao $\delta_X(2) = 1$ với $\ell^p$ khi $1 < p < \infty$, nhưng ở đây thì không?
4. Không gian này có phản xạ không? Nó có lồi đều không?
:::

::: exercise exr:refl-product {level=2}
Cho $X$ và $Y$ là các không gian định chuẩn, và trang bị cho $X \times Y$ chuẩn $\lVert x \rVert + \lVert y \rVert$.

1. Chứng minh rằng $(f, g) \mapsto \big( (x, y) \mapsto f(x) + g(y) \big)$ là một đẳng cấu đẳng cự từ $X^* \times Y^*$, với chuẩn $\max(\lVert f \rVert, \lVert g \rVert)$, lên $(X \times Y)^*$.
2. Cho $X$ và $Y$ phản xạ. Chứng minh rằng $X \times Y$ phản xạ.
3. Chứng minh rằng $L^2[0, 1] \times \ell^3$ phản xạ, còn $\ell^2 \times c_0$ thì không.
:::

::: exercise exr:refl-kernel-l1 {level=2}
Trong $L^1[0, 1]$ cho $\varphi(f) = \int_0^1 t f(t) \, dt$, như trong @exr:refl-l1-not-attained, và cho $x_0 = 1$. Tìm khoảng cách từ $x_0$ tới $\ker \varphi$. Chứng minh rằng không có $f \in \ker \varphi$ nào đạt khoảng cách đó, và tìm các $f_n \in \ker \varphi$ với $\lVert x_0 - f_n \rVert_1$ dần tới khoảng cách đó.
:::

::: exercise exr:refl-lp-dual-convex {level=3}
Bài tập này chứng minh @thm:refl-lp-dual với $1 < p < \infty$ và mọi độ đo, nhờ tính lồi đều và không dùng định lý Radon-Nikodym. Cho $\varphi \in (L^p)^*$ với $\lVert \varphi \rVert = 1$.

1. Cho $\lVert f_n \rVert_p \le 1$ với $\varphi(f_n) \to 1$. Chứng minh rằng $(f_n)$ là một dãy Cauchy, nhờ @prop:bsp-clarkson. Giới hạn $f$ của nó có $\lVert f \rVert_p = 1$ và $\varphi(f) = 1$.
2. Cho $h \in L^p$. Chứng minh rằng $t \mapsto \lVert f + t h \rVert_p^p$ khả vi tại $t = 0$, với đạo hàm $p \int |f|^{p - 1} \operatorname{sgn} f \, h \, d\mu$. Dùng định lý hội tụ bị trội.
3. Dùng $1 + t \varphi(h) = \varphi(f + t h) \le \lVert f + t h \rVert_p$ để chứng minh rằng $\varphi = \varphi_{u_f}$.
:::

::: exercise exr:refl-helly {level=3}
Chứng minh @lem:refl-helly.

1. Chứng minh rằng điều kiện 1 kéo theo điều kiện 2.
2. Giả sử có điều kiện 2 và $f_1, \dots, f_n$ độc lập tuyến tính. Đặt $T x = (f_1(x), \dots, f_n(x))$, và cho $U$ là ảnh qua $T$ của hình cầu mở bán kính $M + \eta$. Chứng minh rằng $U$ lồi và mở trong $\mathbb{R}^n$. Nếu $c = (c_1, \dots, c_n) \notin U$, hãy tách $c$ khỏi $U$ bằng một phiếm hàm tuyến tính trên $\mathbb{R}^n$, và đi tới một mâu thuẫn.
3. Bỏ giả thiết độc lập tuyến tính.
:::

::: exercise exr:refl-milman-pettis-seq {level=3}
Bài tập này chứng minh lại @thm:refl-milman-pettis, với một dãy vectơ duy nhất thay cho một vectơ cho mỗi $\varepsilon$. Cho $X$ là một không gian Banach lồi đều, cho $\Phi \in X^{**}$ với $\lVert \Phi \rVert = 1$, và chọn $f_n \in X^*$ với $\lVert f_n \rVert = 1$ và $\Phi(f_n) \to 1$.

1. Theo @lem:refl-helly, chọn $x_n$ với $\lVert x_n \rVert \le 1 + \frac1n$ và $f_k(x_n) = \Phi(f_k)$ với $k \le n$. Chứng minh rằng $(x_n)$ là một dãy Cauchy. Xét $f_n \big( \frac12 (x_n + x_m) \big)$ với $m \ge n$.
2. Cho $x$ là giới hạn, và cho $f \in X^*$. Chọn $y_n$ với $\lVert y_n \rVert \le 1 + \frac1n$, $f(y_n) = \Phi(f)$ và $f_k(y_n) = \Phi(f_k)$ với $k \le n$. Chứng minh rằng $\lVert x_n - y_n \rVert \to 0$, và suy ra rằng $\Phi = J x$.
:::

::: exercise exr:refl-strict-not-enough {level=3}
Trên $c_0$ đặt
$$ |||x||| = \lVert x \rVert_\infty + \Big( \sum_{k \ge 1} 2^{-k} x_k^2 \Big)^{1/2} . $$

1. Chứng minh rằng $|||\cdot|||$ là một chuẩn với $\lVert x \rVert_\infty \le |||x||| \le 2 \lVert x \rVert_\infty$.
2. Chứng minh rằng $(c_0, |||\cdot|||)$ lồi ngặt. Dùng trường hợp dấu bằng trong bất đẳng thức tam giác cho số hạng thứ hai.
3. Chứng minh rằng $(c_0, |||\cdot|||)$ không lồi đều.
:::

::: exercise exr:refl-linfty-dual-hb {level=3}
Bài tập này chứng minh bằng định lý Hahn-Banach, và không dùng giới hạn Banach, rằng ảnh của $L^1[0, 1]$ trong $L^\infty[0, 1]^*$ là một không gian con thực sự. Sau đó nó đo xem phiếm hàm $\Lambda$ của Mục 6.3 cách ảnh này bao xa. Xem $C[0, 1]$ như một không gian con đóng của $L^\infty[0, 1]$.

1. Chứng minh rằng khoảng cách từ $\mathbf{1}_{[0, 1/2]}$ tới $C[0, 1]$ trong $L^\infty$ là $\frac12$.
2. Suy ra một $\Theta \in L^\infty[0, 1]^*$ triệt tiêu trên $C[0, 1]$ và có $\Theta(\mathbf{1}_{[0, 1/2]}) = \frac12$.
3. Chứng minh rằng $\Theta \ne \varphi_h$ với mọi $h \in L^1[0, 1]$.
4. Chứng minh rằng $\lVert \Lambda - \varphi_h \rVert = 1 + \lVert h \rVert_1$ với mọi $h \in L^1[0, 1]$. Tìm khoảng cách từ $\Lambda$ tới ảnh của $L^1[0, 1]$.
:::

::: exercise exr:refl-small-p {level=3}
Cho $0 < p < 1$, và cho $L^p[0, 1]$ là không gian các lớp hàm đo được $f$ với $d(f) = \int_0^1 |f|^p < \infty$. Nó là một không gian vectơ, và $d(f - g)$ là một mêtric trên nó. Cho $\varphi \colon L^p[0, 1] \to \mathbb{R}$ tuyến tính và liên tục đối với mêtric này.

1. Chứng minh rằng có một $r > 0$ sao cho $d(f) < r$ kéo theo $|\varphi(f)| < 1$.
2. Cho $\varphi(f) = 1$. Chia $[0, 1]$ tại một điểm $s$ với $\int_0^s |f|^p = \frac12 d(f)$, và chứng minh rằng có một hàm $f_1 \in \{ 2 f \mathbf{1}_{[0, s]}, 2 f \mathbf{1}_{(s, 1]} \}$ với $\varphi(f_1) \ge 1$ và $d(f_1) = 2^{p - 1} d(f)$.
3. Suy ra rằng $\varphi = 0$. Vậy đối ngẫu của $L^p[0, 1]$ là $\{ 0 \}$, và không có chuẩn nào trên $L^p[0, 1]$ cho mêtric này.
:::

::: exercise exr:refl-riesz1910 {level=4 source=riesz1910}
Riesz tìm ra đối ngẫu của $L^p[a, b]$ năm 1910 bằng tích phân của một hàm và các hiệu của nó, không dùng độ đo [@riesz1910]. Bài tập này đi theo con đường của ông trên $[0, 1]$. Cho $1 < p < \infty$, gọi $q$ là số mũ liên hợp của $p$, cho $\varphi \in L^p[0, 1]^*$, và đặt $F(x) = \varphi(\mathbf{1}_{[0, x]})$.

1. Cho $0 = x_0 < x_1 < \dots < x_m = 1$, và đặt $\Delta F_i = F(x_i) - F(x_{i - 1})$ và $\Delta x_i = x_i - x_{i - 1}$. Chứng minh rằng
$$ \sum_{i=1}^m \frac{|\Delta F_i|^q}{(\Delta x_i)^{q - 1}} \le \lVert \varphi \rVert^q . $$
Thử $\varphi$ trên một hàm bậc thang.
2. Chứng minh rằng $F$ liên tục tuyệt đối, nhờ bất đẳng thức Hölder cho tổng.
3. Đặt $g = F'$, như trong @thm:ldiff-ftc. Chứng minh rằng $\lVert g \rVert_q \le \lVert \varphi \rVert$. Dùng các phân hoạch nhị phân, bổ đề Fatou và các điểm Lebesgue của $g$.
4. Chứng minh rằng $\varphi = \varphi_g$.
:::

::: exercise exr:refl-james1951 {level=4 source=james1951}
Cho $Z$ là không gian James của Mục 6.4, với chuẩn cho ở đó.

1. Chứng minh rằng $\lVert \cdot \rVert$ là một chuẩn, và $\lVert x \rVert_\infty \le \lVert x \rVert \le 2 \lVert x \rVert_2$. Vậy $\ell^2 \subseteq Z \subseteq c_0$.
2. Đặt $s_n = e_1 + \dots + e_n$. Chứng minh rằng $\lVert s_n \rVert = 1$, và $\lVert s_m - s_n \rVert = \sqrt2$ với $m > n$.
3. James đã chứng minh rằng $\lim_n f(s_n)$ tồn tại với mỗi $f \in Z^*$. Giả sử điều này, và đặt $\Phi(f) = \lim_n f(s_n)$. Chứng minh rằng $\Phi \in Z^{**}$ và $\Phi \notin J(Z)$.
4. Chứng minh rằng không có dãy con nào của $(s_n)$ hội tụ theo chuẩn.
:::
