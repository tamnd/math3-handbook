---
title: Lời giải
source: content/N2-multivariable-calculus/16-differential-forms/solutions.md
source_hash: "d152daee"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:df-why
1. Tập là $M = [a, b]$, và biên của nó là điểm $b$ với dấu $+$ và điểm $a$ với dấu $-$. Dạng là hàm $\omega = G$, và $d\omega = G'(x) \, dx$. Khi đó $\int_M d\omega = \int_a^b G' = G(b) - G(a) = \int_{\partial M} \omega$.
2. Một 2-dạng trên $\mathbb{R}^5$ có $\binom{5}{2} = 10$ thành phần. Phương trình $\binom{n}{2} = n(n - 1)/2 = n$ có nghiệm $n = 3$ với $n \ge 1$. Đây là lý do mà chỉ $\mathbb{R}^3$ có rot là một trường vectơ.
:::

::: answer chk:df-one-forms
1. $\omega(1, 1)(2, 3) = 1 \cdot 3 - 1 \cdot 2 = 1$.
2. $df = e^{yz} \, dx + xz e^{yz} \, dy + xy e^{yz} \, dz$.
3. Với $x = \cos t$, $y = \sin t$ và $z = t$, hàm dưới dấu tích phân là $-t \sin t + \cos^2 t + \sin t$. Ba tích phân trên $[0, 2\pi]$ là $2\pi$, $\pi$ và $0$, nên đáp số là $3\pi$.
:::

::: answer chk:df-k-forms
1. $(dx \wedge dz)(\mathbf{u}, \mathbf{v}) = u_1 v_3 - u_3 v_1 = 1 \cdot (-1) - 3 \cdot 0 = -1$.
2. $(dx + 2 \, dy) \wedge (3 \, dx - dy) = -dx \wedge dy + 6 \, dy \wedge dx = -7 \, dx \wedge dy$.
3. $\binom{5}{3} = 10$.
:::

::: answer chk:df-d
1. $d(xy \, dz + z \, dx) = (y \, dx + x \, dy) \wedge dz + dz \wedge dx = x \, dy \wedge dz + (1 - y) \, dz \wedge dx$.
2. Theo dòng cuối của @eq:df-grad-curl-div với $\mathbf{F} = (x, y, z)$, đáp số là $3 \, dx \wedge dy \wedge dz$.
3. Dạng này là $d(xyz)$, nên nó khớp, và do đó nó đóng.
:::

::: answer chk:df-pullback
1. $\boldsymbol{\varphi}^{*}(x \, dy) = u^2 \, d(uv) = u^2 v \, du + u^3 \, dv$.
2. $(du + dv) \wedge (du - dv) = -du \wedge dv + dv \wedge du = -2 \, du \wedge dv$. Định thức của $D\boldsymbol{\varphi}$ là $-2 < 0$, nên $\boldsymbol{\varphi}$ đảo ngược định hướng.
:::

::: answer chk:df-stokes-cube
1. Ở đây $d\omega = dx \wedge dy$ và $\int_{I^2} d\omega = 1$. Trên các mặt $(2, 0)$ và $(2, 1)$, tọa độ $y$ là hằng số, nên kéo lùi của $dy$ bằng 0. Trên mặt $(1, 0)$, ta có $x = 0$. Trên mặt $(1, 1)$, $t \mapsto (1, t)$, kéo lùi là $dt$, tích phân bằng 1, và dấu là $(-1)^{1+1} = +1$. Cả hai vế đều bằng 1.
2. Một 3-lập phương có $3 \cdot 2 = 6$ mặt. Các dấu $(-1)^{i + \alpha}$ là $-1$ cho $(1, 0)$, $-1$ cho $(2, 1)$ và $+1$ cho $(3, 1)$.
:::

::: answer chk:df-poincare
1. Với $k = 2$, $(K\omega)(\mathbf{x})(\mathbf{v}) = \int_0^1 t \, (dx \wedge dy)(\mathbf{x}, \mathbf{v}) \, dt = \frac{1}{2}(x v_2 - y v_1)$. Vậy $K\omega = \frac{1}{2}(x \, dy - y \, dx)$, và $d(K\omega) = \frac{1}{2}(dx \wedge dy - dy \wedge dx) = dx \wedge dy$.
2. Có. Tập $U$ là hình sao đối với $(1, 0)$, nên bổ đề Poincaré áp dụng được. Một hàm như vậy là góc cực $f$ với giá trị trong $(-\pi, \pi)$, cho bởi $f(x, y) = 2 \arctan\big( y / (x + \sqrt{x^2 + y^2}) \big)$. Bước nhảy của @fig:df-closed-not-exact nằm trên nửa đường thẳng mà $U$ bỏ đi.
:::

## Bài tập

::: solution exr:df-compute-d
1. $d(x^2 y) \wedge dx + d(e^z) \wedge dy = x^2 \, dy \wedge dx + e^z \, dz \wedge dy = -x^2 \, dx \wedge dy - e^z \, dy \wedge dz$.
2. $d(\sin(xy)) \wedge dz \wedge dx = x \cos(xy) \, dy \wedge dz \wedge dx = x \cos(xy) \, dx \wedge dy \wedge dz$. Số hạng chứa $dx$ bằng 0, vì $dx$ xuất hiện hai lần.
3. Kết quả là một 3-dạng trên $\mathbb{R}^2$, nên nó bằng 0. Cụ thể, $f_x \, dx \wedge dx \wedge dy + f_y \, dy \wedge dx \wedge dy = 0$.
4. $dx_1 \wedge dx_2 + dx_3 \wedge dx_4$.
:::

::: solution exr:df-wedge
1. $\alpha \wedge \beta = xz \, dx \wedge dx - x \, dx \wedge dz + yz \, dy \wedge dx - y \, dy \wedge dz = -y \, dy \wedge dz + x \, dz \wedge dx - yz \, dx \wedge dy$.
2. Chỉ còn lại số hạng không chứa $dy$: $\alpha \wedge \beta \wedge \gamma = x \, dz \wedge dx \wedge dy = x \, dx \wedge dy \wedge dz$. Ngoài ra $\beta \wedge \beta = 0$, như với mọi 1-dạng.
3. Tại $(1, 1, 1)$, $\alpha \wedge \beta = -dy \wedge dz + dz \wedge dx - dx \wedge dy$. Trên $\mathbf{u}$, $\mathbf{v}$, ba dạng cơ sở cho $0$, $-1$ và $1$, nên giá trị là $0 - 1 - 1 = -2$. Theo cách thứ hai, $\alpha = dx + dy$ và $\beta = dx - dz$ tại điểm này, với $\alpha(\mathbf{u}) = 1$, $\alpha(\mathbf{v}) = 1$, $\beta(\mathbf{u}) = 1$ và $\beta(\mathbf{v}) = -1$. Định thức là $1 \cdot (-1) - 1 \cdot 1 = -2$.
:::

::: solution exr:df-line-integral-form
1. $\omega = df$ với $f = x^2 y + z$. Đường cong đi từ $(1, 0, 0)$ đến $(-1, 0, \pi)$, nên $\int_{\boldsymbol{\gamma}} \omega = \pi - 0 = \pi$.
2. Hàm dưới dấu tích phân là $-2 \sin^2 t \cos t + \cos^3 t + 1$. Số hạng thứ nhất có nguyên hàm $-\frac{2}{3} \sin^3 t$, bằng 0 tại cả hai đầu mút. Số hạng thứ hai là lẻ đối với $t = \pi/2$, nên tích phân của nó trên $[0, \pi]$ bằng 0. Đáp số là $\pi$.
3. Hàm dưới dấu tích phân là $\sin^2 t + \cos^2 t = 1$, nên tích phân bằng $\pi$.
:::

::: solution exr:df-closed-exact
1. Đóng, với $\eta = xy$.
2. Không đóng: $d\omega = dy \wedge dx - dx \wedge dy = -2 \, dx \wedge dy$.
3. Đóng: $d\omega = \partial_x(yz) \, dx \wedge dy \wedge dz = 0$. Thử $\eta = g \, dz$. Khi đó $d\eta = g_x \, dx \wedge dz + g_y \, dy \wedge dz$, nên ta cần $g_x = 0$ và $g_y = yz$. Hàm $g = y^2 z / 2$ thỏa mãn, và $\eta = \frac{1}{2} y^2 z \, dz$.
4. Không đóng: $d\omega = (1 + 1) \, dx \wedge dy \wedge dz$.
:::

::: solution exr:df-dd-vector
1. Theo dòng thứ nhất của @eq:df-grad-curl-div, $df$ là dạng công của $\nabla f$. Theo dòng thứ hai, $d(df)$ là dạng thông lượng của $\operatorname{curl} \nabla f$. Một dạng thông lượng bằng 0 khi và chỉ khi trường của nó là $\mathbf{0}$, nên $d(df) = 0$ nói rằng $\operatorname{curl} \nabla f = \mathbf{0}$. Tương tự, với dạng công $\omega$ của $\mathbf{F}$, $d\omega$ là dạng thông lượng của $\operatorname{curl} \mathbf{F}$, và $d(d\omega) = \operatorname{div} \operatorname{curl} \mathbf{F} \, dx \wedge dy \wedge dz$.
2. $d(df) = d(f_x \, dx + f_y \, dy) = (f_{yx} - f_{xy}) \, dx \wedge dy = 0$: rot vô hướng của một trường gradient bằng 0.
3. Với một 2-dạng $\omega$ trên $\mathbb{R}^3$, $d(d\omega)$ là một 4-dạng trên $\mathbb{R}^3$, và mỗi 4-dạng trên $\mathbb{R}^3$ đều bằng 0.
:::

::: solution exr:df-polar
1. Với @ex:df-polar-pullback, $\mathbf{P}^{*}(x \, dx + y \, dy) = r \cos\theta (\cos\theta \, dr - r \sin\theta \, d\theta) + r \sin\theta (\sin\theta \, dr + r \cos\theta \, d\theta) = r \, dr$. Tương tự, $\mathbf{P}^{*}(-y \, dx + x \, dy) = r^2 \, d\theta$.
2. Hệ số $1/(x^2 + y^2)$ được kéo lùi thành $1/r^2$. Vậy $\mathbf{P}^{*} d\theta = r^2 \, d\theta / r^2 = d\theta$.
3. Cho $b(t) = (1, 2\pi t)$. Khi đó $c = \mathbf{P} \circ b$ và $c^{*} = b^{*} \mathbf{P}^{*}$, nên $\int_c d\theta = \int_b \mathbf{P}^{*} d\theta = \int_b d\theta = \int_0^1 2\pi \, dt = 2\pi$.
:::

::: solution exr:df-spherical
1. Theo @eq:df-pullback-det với $g = 1$, $\mathbf{S}^{*}(dx \wedge dy \wedge dz) = \det D\mathbf{S} \; d\rho \wedge d\varphi \wedge d\theta$, và định thức bằng $\rho^2 \sin\varphi$.
2. Theo @eq:df-pullback-value và @eq:df-two-form-flux với $\mathbf{F}(\mathbf{x}) = \mathbf{x}$, hệ số của $\boldsymbol{\sigma}^{*} \omega$ là $\boldsymbol{\sigma} \cdot (\boldsymbol{\sigma}_\varphi \times \boldsymbol{\sigma}_\theta)$. Ở đây $\boldsymbol{\sigma}_\varphi = (\cos\varphi \cos\theta, \cos\varphi \sin\theta, -\sin\varphi)$, $\boldsymbol{\sigma}_\theta = (-\sin\varphi \sin\theta, \sin\varphi \cos\theta, 0)$ và $\boldsymbol{\sigma}_\varphi \times \boldsymbol{\sigma}_\theta = \sin\varphi \, \boldsymbol{\sigma}$. Vì $\lVert \boldsymbol{\sigma} \rVert = 1$, hệ số bằng $\sin\varphi$.
3. Cho $L(s, t) = (\pi s, 2\pi t)$, sao cho $c = \boldsymbol{\sigma} \circ L$. Khi đó $c^{*} \omega = L^{*}(\sin\varphi \, d\varphi \wedge d\theta) = 2\pi^2 \sin(\pi s) \, ds \wedge dt$, và $\int_c \omega = 2\pi^2 \int_0^1 \sin(\pi s) \, ds = 2\pi^2 \cdot \frac{2}{\pi} = 4\pi$.
:::

::: solution exr:df-stokes-check
1. $\partial c = -c_{(1,0)} + c_{(1,1)} + c_{(2,0)} - c_{(2,1)}$. Biên của một 1-lập phương $b$ là $b(1) - b(0)$. Vậy
$$ \partial(\partial c) = -\big( c(0,1) - c(0,0) \big) + \big( c(1,1) - c(1,0) \big) + \big( c(1,0) - c(0,0) \big) - \big( c(1,1) - c(0,1) \big) = 0 . $$
2. $d\omega = dz \wedge dx$, và $c^{*}(dz \wedge dx) = (t \, ds + s \, dt) \wedge ds = -s \, ds \wedge dt$. Vậy $\int_c d\omega = -\int_0^1 \int_0^1 s \, ds \, dt = -\frac{1}{2}$. Trên các mặt $(1, 0)$ và $(1, 1)$, tọa độ $x$ là hằng số, và trên mặt $(2, 0)$ ta có $z = 0$, nên các mặt này cho 0. Mặt $(2, 1)$ là $s \mapsto (s, 1, s)$, kéo lùi của $z \, dx$ là $s \, ds$, và dấu của nó là $-1$. Vậy ta cũng có $\int_{\partial c} \omega = -\frac{1}{2}$.
:::

::: solution exr:df-pullback-comp
1. $\boldsymbol{\varphi}^{*} \omega = v \, d(uv) = v^2 \, du + uv \, dv$, và $d(\boldsymbol{\varphi}^{*} \omega) = 2v \, dv \wedge du + v \, du \wedge dv = -v \, du \wedge dv$.
2. $d\omega = dy \wedge dz$, và $\boldsymbol{\varphi}^{*}(dy \wedge dz) = dv \wedge (v \, du + u \, dv) = -v \, du \wedge dv$. Hai kết quả trùng nhau.
3. Kéo lùi là một 3-dạng trên $\mathbb{R}^2$, nên nó bằng 0. Ảnh của $\boldsymbol{\varphi}$ là một mặt, và một mặt không có thể tích.
:::

## Gợi ý

::: hint exr:df-green-cube
1. Ánh xạ $c$ biến biên của hình vuông lên $\partial D$. Với các dấu, các mặt chạy quanh hình vuông ngược chiều kim đồng hồ (@fig:df-cube-boundary), và $\det Dc > 0$ giữ nguyên chiều này.
2. Vế trái là $\int_{[0, 1]^2} c^{*}(d\omega) = \int_D d\omega$ theo @eq:df-cov-forms, và vế phải là tích phân đường quanh $\partial D$.
3. Chứng minh làm việc trên hình vuông bằng định lý Fubini và định lý cơ bản của giải tích, và phép kéo lùi chuyển kết quả sang $c$.
:::

::: hint exr:df-poincare-one
1. Dùng quy tắc dây chuyền, rồi dùng điều kiện đóng $\partial a_i / \partial x_j = \partial a_j / \partial x_i$.
2. Lấy đạo hàm dưới dấu tích phân bằng @lem:li-differentiate-under, và dùng phần 1 cùng định lý cơ bản của giải tích.
:::

::: hint exr:df-annulus
1. Các mặt $(1, 0)$ và $(1, 1)$ là các đường tròn bán kính 1 và 2, ngược chiều kim đồng hồ, với các dấu $-1$ và $+1$. Các mặt $(2, 0)$ và $(2, 1)$ đều là $s \mapsto (1 + s, 0)$, với các dấu ngược nhau.
2. Áp dụng @thm:stokes-cube với $d\omega = 0$.
3. Định lý nói rằng hai tích phân bằng nhau, chứ không nói rằng chúng bằng 0.
:::

::: hint exr:df-sphere-not-exact
1. Trường có độ phân kỳ bằng 0 (@ex:sg-radial). Dùng dòng cuối của @eq:df-grad-curl-div.
2. Các mặt $s = 0$ và $s = 1$ được ánh xạ vào các cực, nên mỗi 1-dạng được kéo lùi thành 0 trên chúng. Các mặt $t = 0$ và $t = 1$ là cùng một nửa kinh tuyến với các dấu ngược nhau.
3. Trên mặt cầu đơn vị $\lVert \mathbf{x} \rVert = 1$, nên @exr:df-spherical cho $\int_c \omega = 4\pi$. Nếu $\omega = d\eta$, thì @thm:stokes-cube và phần 2 cho 0.
:::

::: hint exr:df-lean
1. Một phát biểu là `example {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] (ω : E → E [⋀^Fin 1]→L[ℝ] ℝ) (h : ContDiff ℝ ∞ ω) : extDeriv (extDeriv ω) = 0`. Chứng minh là `extDeriv_extDeriv h _`, trong đó đối số thứ hai chứng minh `minSmoothness ℝ 2 ≤ ∞`. Bổ đề `minSmoothness_of_isRCLikeNormedField` viết lại `minSmoothness ℝ 2` thành `2`, và `norm_cast` hoặc `simp` hoàn tất phần còn lại.
2. Một 1-dạng trên $\mathbb{R}^3$ là dạng công của một trường $\mathbf{F}$, và phát biểu là $\operatorname{div} \operatorname{curl} \mathbf{F} = 0$.
:::

::: hint exr:df-poincare-k
1. Giá trị $dx_I(\mathbf{x}, \mathbf{v}_1, \dots, \mathbf{v}_{k-1})$ là một định thức có cột thứ nhất là $(x_{i_1}, \dots, x_{i_k})$. Khai triển nó theo cột đó.
2. Cho $A(\mathbf{x}) = \int_0^1 t^{k-1} a(t\mathbf{x}) \, dt$ và $B_j(\mathbf{x}) = \int_0^1 t^k \, \partial_j a(t\mathbf{x}) \, dt$, sao cho $\partial_j A = B_j$. Các số hạng của $d(K\omega)$ chứa $dx_{i_l} \wedge dx_{I \setminus i_l}$ cho $k A \, dx_I$. Các số hạng chứa $\partial_j A$ triệt tiêu với các số hạng của $K(d\omega)$ chứa $x_{i_l}$. Phần còn lại là $\big( kA + \sum_j x_j B_j \big) dx_I$, và $\frac{d}{dt}\big( t^k a(t\mathbf{x}) \big)$ là hàm dưới dấu tích phân của hệ số này.
:::
