---
title: Bài tập
source: content/N2-multivariable-calculus/16-differential-forms/exercises.md
source_hash: "a4f98ab1"
translator: agent
reviewed_by: ""
---

::: exercise exr:df-compute-d {level=1}
Tính đạo hàm ngoài của mỗi dạng.

1. $x^2 y \, dx + e^z \, dy$ trên $\mathbb{R}^3$.
2. $\sin(xy) \, dz \wedge dx$ trên $\mathbb{R}^3$.
3. $f(x, y) \, dx \wedge dy$ trên $\mathbb{R}^2$, với một hàm trơn $f$.
4. $x_1 \, dx_2 + x_3 \, dx_4$ trên $\mathbb{R}^4$.
:::

::: exercise exr:df-wedge {level=1}
Trên $\mathbb{R}^3$, cho $\alpha = x \, dx + y \, dy$, $\beta = z \, dx - dz$ và $\gamma = dy$.

1. Tính $\alpha \wedge \beta$ và viết nó theo cơ sở $dy \wedge dz$, $dz \wedge dx$, $dx \wedge dy$.
2. Tính $\alpha \wedge \beta \wedge \gamma$ và $\beta \wedge \beta$.
3. Tại điểm $(1, 1, 1)$, tính $(\alpha \wedge \beta)(\mathbf{u}, \mathbf{v})$ với $\mathbf{u} = (1, 0, 0)$ và $\mathbf{v} = (0, 1, 1)$ theo hai cách: từ phần 1, và từ phần 3 của @prop:df-wedge-rules.
:::

::: exercise exr:df-line-integral-form {level=1}
Cho $\boldsymbol{\gamma}(t) = (\cos t, \sin t, t)$ với $0 \le t \le \pi$.

1. Chứng tỏ rằng $\omega = 2xy \, dx + x^2 \, dy + dz$ là vi phân của một hàm $f$, và tính $\int_{\boldsymbol{\gamma}} \omega$ bằng @eq:df-gradient-theorem.
2. Tính cùng tích phân đó bằng @eq:df-line-integral.
3. Tính $\int_{\boldsymbol{\gamma}} (-y \, dx + x \, dy)$.
:::

::: exercise exr:df-closed-exact {level=1}
Xác định xem mỗi dạng trên $\mathbb{R}^3$ có đóng không. Với mỗi dạng đóng, tìm một dạng $\eta$ với $d\eta = \omega$.

1. $\omega = y \, dx + x \, dy$.
2. $\omega = y \, dx - x \, dy$.
3. $\omega = yz \, dy \wedge dz$.
4. $\omega = x \, dy \wedge dz + y \, dz \wedge dx$.
:::

::: exercise exr:df-dd-vector {level=2}
1. Dùng @eq:df-grad-curl-div để chứng tỏ rằng @thm:d-squared-zero cho các 0-dạng trên $\mathbb{R}^3$ là đồng nhất thức $\operatorname{curl} \nabla f = \mathbf{0}$, và cho các 1-dạng là $\operatorname{div} \operatorname{curl} \mathbf{F} = 0$.
2. @thm:d-squared-zero nói gì cho các 0-dạng trên $\mathbb{R}^2$, trong ngôn ngữ của Chương 13?
3. Vì sao @thm:d-squared-zero không nói gì cho các 2-dạng trên $\mathbb{R}^3$?
:::

::: exercise exr:df-polar {level=2}
Cho $\mathbf{P}(r, \theta) = (r \cos\theta, r \sin\theta)$ trên $(0, \infty) \times \mathbb{R}$.

1. Tính $\mathbf{P}^{*}(x \, dx + y \, dy)$ và $\mathbf{P}^{*}(-y \, dx + x \, dy)$.
2. Chứng tỏ rằng $\mathbf{P}^{*} d\theta = d\theta$, trong đó $d\theta$ ở vế trái là dạng góc @eq:df-angle-form và ở vế phải là vi phân của tọa độ $\theta$.
3. Cho $c(t) = (\cos 2\pi t, \sin 2\pi t)$. Viết $c = \mathbf{P} \circ b$ với một 1-lập phương $b$ trong mặt phẳng $(r, \theta)$, và tính $\int_c d\theta$ dưới dạng $\int_b \mathbf{P}^{*} d\theta$.
:::

::: exercise exr:df-spherical {level=2}
Cho $\mathbf{S}(\rho, \varphi, \theta) = (\rho \sin\varphi \cos\theta, \ \rho \sin\varphi \sin\theta, \ \rho \cos\varphi)$ là ánh xạ tọa độ cầu của @def:spherical-map. Trong bài tập này, ta dùng công thức của nó cho mọi $\varphi$ và $\theta$ thực.

1. Dùng @eq:df-pullback-det và @prop:chain-spherical-determinant để chứng tỏ rằng $\mathbf{S}^{*}(dx \wedge dy \wedge dz) = \rho^2 \sin\varphi \, d\rho \wedge d\varphi \wedge d\theta$.
2. Cho $\boldsymbol{\sigma}(\varphi, \theta) = \mathbf{S}(1, \varphi, \theta)$ và $\omega = x \, dy \wedge dz + y \, dz \wedge dx + z \, dx \wedge dy$. Chứng tỏ rằng $\boldsymbol{\sigma}^{*} \omega = \sin\varphi \, d\varphi \wedge d\theta$.
3. Cho $c(s, t) = \boldsymbol{\sigma}(\pi s, 2\pi t)$. Tính $\int_c \omega$.
:::

::: exercise exr:df-stokes-check {level=2}
1. Cho $c$ là một 2-lập phương kỳ dị. Viết $\partial c$ thành một xích gồm bốn 1-lập phương, và chứng tỏ rằng $\partial(\partial c) = 0$: mỗi đỉnh của hình vuông xuất hiện hai lần, với các dấu ngược nhau.
2. Cho $c(s, t) = (s, t, st)$ và $\omega = z \, dx$ trên $\mathbb{R}^3$. Tính $\int_c d\omega$ và $\int_{\partial c} \omega$, và kiểm tra rằng chúng bằng nhau.
:::

::: exercise exr:df-pullback-comp {level=2}
Cho $\boldsymbol{\varphi}(u, v) = (u^2, v, uv)$ từ $\mathbb{R}^2$ vào $\mathbb{R}^3$, và cho $\omega = y \, dz$.

1. Tính $\boldsymbol{\varphi}^{*} \omega$ và $d(\boldsymbol{\varphi}^{*} \omega)$.
2. Tính $d\omega$ và $\boldsymbol{\varphi}^{*}(d\omega)$, và kiểm tra @thm:pullback-commutes-d.
3. Tính $\boldsymbol{\varphi}^{*}(dx \wedge dy \wedge dz)$ mà không cần tính toán, và giải thích câu trả lời của bạn.
:::

::: exercise exr:df-green-cube {level=3}
Cho $c$ là một 2-lập phương kỳ dị trong $\mathbb{R}^2$ là một vi phôi từ một tập mở chứa $[0, 1]^2$ lên ảnh của nó, với $\det Dc > 0$. Cho $D = c([0, 1]^2)$ và $\omega = P \, dx + Q \, dy$.

1. Chứng tỏ rằng bốn mặt của $c$, với các dấu của @eq:df-cube-boundary, chạy quanh $\partial D$ một lần, ngược chiều kim đồng hồ.
2. Suy ra @eq:df-stokes-cube cho $c$ và $\omega$ từ định lý Green cho $D$.
3. Giải thích vì sao chứng minh của @thm:stokes-cube không cần định lý Green.
:::

::: exercise exr:df-poincare-one {level=3}
Cho $U \subseteq \mathbb{R}^n$ là tập mở và hình sao đối với $\mathbf{0}$, và cho $\omega = a_1 \, dx_1 + \dots + a_n \, dx_n$ là một 1-dạng đóng trên $U$. Cho $f = K\omega$ như trong @eq:df-cone, nên $f(\mathbf{x}) = \int_0^1 \sum_i a_i(t\mathbf{x}) \, x_i \, dt$.

1. Chứng tỏ rằng $\frac{\partial}{\partial x_j} \big( \sum_i a_i(t\mathbf{x}) \, x_i \big) = \frac{d}{dt} \big( t \, a_j(t\mathbf{x}) \big)$.
2. Kết luận rằng $df = \omega$.
:::

::: exercise exr:df-annulus {level=3}
Cho $c(s, t) = \big( (1 + s) \cos 2\pi t, \ (1 + s) \sin 2\pi t \big)$, một 2-lập phương kỳ dị có ảnh là hình vành khăn $1 \le \lVert \mathbf{x} \rVert \le 2$.

1. Tính bốn mặt của $c$ và $\partial c$. Chứng tỏ rằng các mặt $(2, 0)$ và $(2, 1)$ là cùng một 1-lập phương.
2. Cho $\omega$ là một 1-dạng đóng trên $\mathbb{R}^2 \setminus \{\mathbf{0}\}$. Chứng tỏ rằng tích phân của nó quanh đường tròn bán kính 2 bằng tích phân của nó quanh đường tròn bán kính 1, cả hai đều ngược chiều kim đồng hồ.
3. Dạng góc cho $2\pi$ quanh cả hai đường tròn. Giải thích vì sao điều này không mâu thuẫn với @thm:stokes-cube, mặc dù hình vành khăn có một lỗ.
:::

::: exercise exr:df-sphere-not-exact {level=3}
Cho $\omega = (x \, dy \wedge dz + y \, dz \wedge dx + z \, dx \wedge dy) / \lVert \mathbf{x} \rVert^3$ trên $\mathbb{R}^3 \setminus \{\mathbf{0}\}$, dạng thông lượng của trường nghịch đảo bình phương.

1. Chứng tỏ rằng $\omega$ đóng.
2. Cho $c(s, t) = \mathbf{S}(1, \pi s, 2\pi t)$, mặt cầu đơn vị xem như một 2-lập phương kỳ dị. Chứng tỏ rằng $\int_{\partial c} \eta = 0$ với mỗi 1-dạng $\eta$.
3. Tính $\int_c \omega$, và kết luận rằng $\omega$ không khớp.
:::

::: exercise exr:df-lean {level=3 lean=true}
Trong Mathlib, một $k$-dạng trên một không gian định chuẩn thực $E$ là một ánh xạ `ω : E → E [⋀^Fin k]→L[ℝ] ℝ`, ánh xạ này cho tại mỗi điểm một ánh xạ thay phiên liên tục của $k$ vectơ. Đạo hàm ngoài là `extDeriv`, và bổ đề `extDeriv_extDeriv` nói rằng `extDeriv (extDeriv ω) = 0` dưới các giả thiết `ContDiff ℝ r ω` và `minSmoothness ℝ 2 ≤ r`.

1. Phát biểu trong Lean: với mỗi 1-dạng `ω` trên $E$ thuộc lớp $C^\infty$, `extDeriv (extDeriv ω) = 0`. Chứng minh nó bằng `extDeriv_extDeriv`.
2. Với $E = \mathbb{R}^3$, phát biểu này là đồng nhất thức nào của Chương 15?
:::

::: lean exr:df-lean
:::

::: exercise exr:df-poincare-k {level=4 source=spivak1965}
Chứng minh @eq:df-homotopy-formula. Cho $U$ là tập mở và hình sao đối với $\mathbf{0}$, và cho $\omega = a \, dx_I$ với $I = (i_1, \dots, i_k)$.

1. Dùng @eq:df-dx-list để viết $K\omega$ theo tọa độ:
$$ K\omega(\mathbf{x}) = \sum_{l=1}^{k} (-1)^{l-1} \Big( \int_0^1 t^{k-1} a(t\mathbf{x}) \, dt \Big) \, x_{i_l} \, dx_{i_1} \wedge \dots \wedge \widehat{dx_{i_l}} \wedge \dots \wedge dx_{i_k} . $$
2. Tính $d(K\omega)$ và $K(d\omega)$, và chứng tỏ rằng tổng của chúng bằng $\omega$.
:::
