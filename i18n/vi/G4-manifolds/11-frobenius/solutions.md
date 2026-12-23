---
title: Lời giải
source: content/G4-manifolds/11-frobenius/solutions.md
source_hash: "f82c72b3"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:frb-plane-fields
1. Theo @eq:frb-kernel-frame, $\partial/\partial x$ và $\partial/\partial y + x \, \partial/\partial z$.
2. $(dz - y \, dx)(\partial/\partial z) = 1$. Một vectơ thẳng đứng $c \, \partial/\partial z$ cho $c$, nên chỉ có vectơ không nằm trong mặt phẳng.
3. Theo @prop:vbd-ts3-trivial, $q$, $X_1(q)$, $X_2(q)$, $X_3(q)$ là trực chuẩn.
:::

::: answer chk:frb-involutive
1. Không. $[\partial/\partial x, \partial/\partial y + x \, \partial/\partial z] = \partial/\partial z$, và không có $a$, $b$ nào để tổ hợp $a \, \partial/\partial x + b(\partial/\partial y + x \, \partial/\partial z)$ bằng $\partial/\partial z$.
2. $d\theta = -dx \wedge dy$, nên $\theta \wedge d\theta = -dz \wedge dx \wedge dy = -dx \wedge dy \wedge dz$, một dạng tiếp xúc.
3. $d\theta = df \wedge dz$, nên $\theta \wedge d\theta = f \, dz \wedge df \wedge dz = 0$. Không cần tính: $\ker\theta = \ker dz$, các mặt phẳng nằm ngang, vốn khả tích.
:::

::: answer chk:frb-frobenius
1. $w = z - x^2$ có $dw = dz - 2x \, dx$. Trong bản đồ $(x, y, w)$ các mặt phẳng là $\ker dw$, sinh bởi $\partial/\partial x$ và $\partial/\partial y$.
2. Vì $x > 0$, $X$ và $Y$ sinh ra cùng các mặt phẳng như $\partial/\partial x$ và $\partial/\partial y$, tức là $\ker dz$, vốn đối hợp. Nhưng $[X, Y] = \partial/\partial y \ne 0$, trong khi các trường tọa độ giao hoán. Khung $\partial/\partial x$, $\partial/\partial y$ giao hoán.
3. Cả hai trường đều tuyến tính, $X_1 = I\mathbf{x}$ và $X_2 = J\mathbf{x}$ với $J$ là phép quay một góc vuông, nên $[X_1, X_2] = (JI - IJ)\mathbf{x} = 0$. Ánh xạ $\psi(t_1, t_2) = e^{t_1}(\cos t_2, \sin t_2)$ của chứng minh cho bản đồ với $x^1 = \log r$ và với $x^2$ là góc cực.
:::

::: answer chk:frb-foliations
1. Các mặt phẳng $z = c$ với $c \ne 0$, và mặt phẳng $z = 0$ bỏ đi gốc tọa độ, vốn liên thông.
2. Với $\alpha = 1/2$, @prop:vff-kronecker cho chu kỳ $4\pi$. Lá đi hai vòng theo hướng của $u$ và một vòng theo hướng của $v$.
3. Trên $r = 1$, $\theta = -2(x \, dx + y \, dy)$. Nó cho $-2(-xy + yx) = 0$ trên trường thứ nhất và $0$ trên $\partial/\partial z$.
:::

::: answer chk:frb-pde
1. Không. Với $f = u$ và $g = x$, hai vế của @eq:frb-compatibility là $x$ và $1$.
2. $u(p) = \int_0^1 \omega_{tp}(p) \, dt = \int_0^1 (2t x^2 + 2t y^2) \, dt = x^2 + y^2$.
3. Dọc theo trục $x$, $u' = u$ cho $u(x, 0) = 2e^x$. Dọc theo $y$, phương trình $u' = 0$ không làm thay đổi giá trị đó, nên $u = 2e^x$, và hàm này thỏa mãn cả hai phương trình.
:::

::: answer chk:frb-holonomy
1. Bốn dòng cho $(x + t, y, z + yt)$, $(x + t, y + t, z + yt)$, $(x, y + t, z - t^2)$ và $(x, y, z - t^2)$. Khoảng hở đúng bằng $(0, 0, -t^2) = t^2 [X, Y]$.
2. Độ cao thay đổi một lượng $\oint y \, dx = \int_0^{2\pi} \sin s \, (-\sin s) \, ds = -\pi$, nên đường cong kết thúc tại $(1, 0, -\pi)$.
3. Với $E = [V, S] = (\sin\varphi, -\cos\varphi, 0)$: $[S, E] = \partial E / \partial\varphi = (\cos\varphi, \sin\varphi, 0) = V$. Trong $[V, E] = DE \, V - DV \, E$ cả hai số hạng đều bằng $0$: $E$ và $V$ chỉ phụ thuộc vào $\varphi$, và không trường nào có thành phần theo $\partial/\partial\varphi$. Vậy $[V, [V, S]] = 0$.
:::

## Bài tập

::: solution exr:frb-contact-forms
Với dạng thứ nhất, $d\theta = -dx \wedge dy + dy \wedge dx = -2 \, dx \wedge dy$ và $\theta \wedge d\theta = -2 \, dx \wedge dy \wedge dz$. Với dạng thứ hai, $d\theta = -dx \wedge dy$ và $\theta \wedge d\theta = -dx \wedge dy \wedge dz$. Cả hai đều là dạng tiếp xúc. Trong tọa độ cực $x \, dy - y \, dx = r^2 \, d\varphi$, và một phép quay quanh trục $z$ cộng thêm một hằng số vào $\varphi$ và không làm thay đổi $r$ và $z$. Vậy nó không làm thay đổi dạng thứ hai.
:::

::: solution exr:frb-sphere-rank
$\mathcal{D} = \ker(x_1 dx_1 + \dots + x_n dx_n)$ có hạng $n - 1$. Ở nơi $x_n \ne 0$, @eq:frb-kernel-frame cho khung $\partial/\partial x_i - (x_i / x_n) \, \partial/\partial x_n$, $i < n$.
:::

::: solution exr:frb-which-involutive
$\ker dz$ đối hợp, với các mặt $z = c$. Vì $dz + x \, dx = d(z + x^2/2)$, phân bố thứ hai đối hợp, với các mặt $z + x^2/2 = c$. Với $\theta = dz + x \, dy$, $d\theta = dx \wedge dy$ và $\theta \wedge d\theta = dx \wedge dy \wedge dz \ne 0$, nên nó không đối hợp.
:::

::: solution exr:frb-graph-frame
1. $X$ và $Y$ là các vectơ tiếp xúc của đồ thị theo $x$ và $y$, và chúng độc lập. Các thành phần không hằng duy nhất là các thành phần theo $\partial/\partial z$, nên $[X, Y] = (X h_y - Y h_x) \, \partial/\partial z = (h_{yx} - h_{xy}) \, \partial/\partial z = 0$.
2. Các mặt cầu là các đa tạp tích phân, nên các mặt phẳng đối hợp theo @thm:frb-integrable-involutive. Vậy móc của hai trường bất kỳ nằm trong chúng cũng nằm trong chúng, ở đây $[L_x, L_y] = -L_z$ theo @eq:vff-rotation-brackets, dù nó khác $0$.
:::

::: solution exr:frb-radial-planes
1. Các mặt phẳng là $\ker\theta$ với $\theta = x \, dx + y \, dy + z \, dz = d(r^2/2)$. Khi đó $d\theta = 0$, nên $\theta \wedge d\theta = 0$.
2. Các mặt phẳng là $\ker\theta$ với $\theta = -y \, dx + x \, dy + dz$. Khi đó $d\theta = 2 \, dx \wedge dy$ và $\theta \wedge d\theta = 2 \, dx \wedge dy \wedge dz \ne 0$. Chúng không đối hợp; chúng tạo thành một cấu trúc tiếp xúc.
:::

::: solution exr:frb-steering
Đặt $\sigma = 1/\cos^2\psi$. Vì $S$ là hằng, $[V, S] = -\partial V / \partial\psi = -(\sigma / \ell) \, \partial/\partial\varphi$. Gọi trường này là $E$. Nó chỉ phụ thuộc vào $\psi$, và $V$ không có thành phần theo $\partial/\partial\psi$, nên $DE \, V = 0$ và
$$ [V, E] = -DV \, E = \frac{\sigma}{\ell} \frac{\partial V}{\partial \varphi} = \frac{\sigma}{\ell} \Big( -\sin\varphi \, \frac{\partial}{\partial x} + \cos\varphi \, \frac{\partial}{\partial y} \Big) . $$
$S$ cho hướng của $\psi$, và $E$ cho hướng của $\varphi$. Các phần của $V$ và $[V, E]$ theo $x$, $y$ có định thức $\sigma / \ell \ne 0$. Vậy bốn trường này sinh ra toàn bộ không gian tiếp xúc. Theo @thm:frb-chow chiếc xe đạt tới mọi cấu hình; nó có thể đỗ xe.
:::

::: solution exr:frb-compat-exp
Với $f = g = u$ cả hai vế của @eq:frb-compatibility đều là $u$. Dọc theo $x$, $u(x, 0) = c e^x$, và dọc theo $y$, $u = c e^{x + y}$. Với $g = 2u$ cả hai vế đều là $2u$, nên hệ tương thích, với $u = c e^{x + 2y}$.
:::

::: solution exr:frb-rank-two
1. Lấy một khung $X_1, X_2$ và nắn thẳng $X_1$. Khi đó $Y = X_2 - (X_2 y^1) X_1$ không có thành phần theo $\partial/\partial y^1$, và $(a, b) \ne 0$ vì $Y$ và $X_1$ độc lập.
2. $[\partial/\partial y^1, Y] = a_1 \, \partial/\partial y^2 + b_1 \, \partial/\partial y^3$, với chỉ số dưới $1$ chỉ $\partial/\partial y^1$. Nó nằm trong $\mathcal{D}$ và không có thành phần theo $\partial/\partial y^1$, nên nó bằng $\lambda Y$. Khi đó $(a, b)_1 = \lambda (a, b)$, nên $(a, b)(y^1, u) = e^{\Lambda}(a, b)(0, u)$ với $\Lambda = \int_0^{y^1} \lambda$. Đường thẳng không thay đổi.
3. Theo @thm:vff-flow-box có các tọa độ $(z^2, z^3)$ của mặt phẳng mà trong đó $a(0, u) \, \partial/\partial y^2 + b(0, u) \, \partial/\partial y^3 = \partial/\partial z^2$. Trong bản đồ $(y^1, z^2, z^3)$ các mặt phẳng được sinh bởi $\partial/\partial y^1$ và $Y$, một bội của $\partial/\partial z^2$. Bản đồ này phẳng.
:::

::: solution exr:frb-two-forms
Với $X$, $Y$ trong $\mathcal{D}$, @eq:dfm-invariant-formula cho $d\theta^a(X, Y) = -\theta^a([X, Y])$. Vậy $\mathcal{D}$ đối hợp khi và chỉ khi mỗi $d\theta^a$ triệt tiêu trên $\mathcal{D}_p$ tại mỗi $p$. Lấy một cơ sở của $T_pM$ mà cơ sở đối ngẫu có $e^{n-1} = \theta^1_p$ và $e^n = \theta^2_p$. Viết $d\theta^a_p = \sum_{i < j < n-1} c^a_{ij} \, e^i \wedge e^j + \rho^a$, trong đó mỗi số hạng của $\rho^a$ chứa $e^{n-1}$ hoặc $e^n$. Khi đó $d\theta^a$ triệt tiêu trên $\mathcal{D}_p$ khi và chỉ khi mọi $c^a_{ij} = 0$. Ngoài ra $d\theta^a \wedge \theta^1 \wedge \theta^2 = \sum c^a_{ij} \, e^i \wedge e^j \wedge e^{n-1} \wedge e^n$, vì mỗi số hạng của $\rho^a$ bị triệt tiêu trong tích. Các $4$-đối vectơ $e^i \wedge e^j \wedge e^{n-1} \wedge e^n$ với $i < j < n - 1$ độc lập, nên tổng này bằng $0$ khi và chỉ khi mọi $c^a_{ij} = 0$. Vậy hai điều kiện của bài tập nói cùng một điều. Khi điều kiện đó đúng, $d\theta^a = \rho^a = \beta^a_1 \wedge \theta^1 + \beta^a_2 \wedge \theta^2$, chính là @eq:frb-differential-ideal.
:::

::: solution exr:frb-leaf-space
1. Đặt $\alpha = a/b$ ở dạng tối giản. Hàm $h(u, v) = bv - au$ xác định modulo $2\pi$, và nó là hằng trên các lá. Mỗi tập mức của nó là đúng một đường cong đóng, vì $a$ và $b$ không có ước chung, nên nó là đúng một lá. Ánh xạ cảm sinh $T^2/\mathcal{D} \to S^1$ là một song ánh liên tục. Nó là ánh xạ mở, vì $h$ là một phép ngập và do đó là một ánh xạ mở. Vậy nó là một đồng phôi.
2. Cho $U \subseteq T^2/\mathcal{D}$ mở và khác rỗng. Nghịch ảnh của nó mở, khác rỗng và là một hợp các lá, và phần bù $C$ của nghịch ảnh đó đóng và là một hợp các lá. Nếu $C$ khác rỗng, nó sẽ chứa một lá, vốn trù mật, nên $C = T^2$ và $U$ sẽ rỗng. Vậy $C = \emptyset$, và $U$ là toàn bộ không gian.
3. Một hàm như vậy liên tục và là hằng trên một lá trù mật, nên nó là hằng.
:::

::: solution exr:frb-frobenius1877
1. $d\theta = dg \wedge dh$, nên $\theta \wedge d\theta = g \, dh \wedge dg \wedge dh = 0$.
2. Theo @prop:frb-form-criterion và @thm:frb-frobenius có một bản đồ phẳng với $\ker\theta = \ker dx^n$. Hai $1$-dạng có cùng hạt nhân sai khác một thừa số không triệt tiêu ở đâu, nên $\theta = g \, dx^n$.
3. $\theta \wedge d\theta = dx \wedge dy \wedge dz \ne 0$, nên phần 1 loại trừ $g \, dh$. Với $h_1 = z$, $h_2 = y$, $h_3 = x$, dạng này là $dh_1 - h_2 \, dh_3$. Frobenius chứng minh trong trường hợp tổng quát rằng số hàm cần dùng là một bất biến từng điểm của $\theta$ và $d\theta$, gọi là lớp của nó.
:::

::: solution exr:frb-deahna1840
1. $d\theta = (c_y - b_z) \, dy \wedge dz + (a_z - c_x) \, dz \wedge dx + (b_x - a_y) \, dx \wedge dy$, và $\theta \wedge d\theta = \big( a(c_y - b_z) + b(a_z - c_x) + c(b_x - a_y) \big) \, dx \wedge dy \wedge dz$. Hệ số là $F \cdot \operatorname{curl} F$.
2. $\operatorname{curl} F = (3x - 2x, \, y - 3y, \, 2z - z) = (x, -2y, z)$, và $F \cdot \operatorname{curl} F = xyz - 4xyz + 3xyz = 0$. Với $\mu = 1/(xyz)$, $\mu\theta = dx/x + 2 \, dy/y + 3 \, dz/z = d \log\lvert x y^2 z^3 \rvert$. Các mặt tích phân là các mảnh của các mặt $x y^2 z^3 = c$.
3. Theo @exr:frb-frobenius1877, $\theta = g \, dh$ gần mỗi điểm, và $\mu = 1/g$ làm cho $\mu\theta = dh$ khớp.
:::

::: solution exr:frb-reeb1952
1. Lá với hằng số $c$ là ảnh của đĩa mở qua $(x, y) \mapsto \big( x, y, 1/(1 - r^2) + c \bmod 1 \big)$. Ánh xạ này là một phép dìm đơn ánh, vì nó là một đồ thị hợp với phép phủ $\mathbb{R} \to S^1$, và phép phủ này đơn ánh trên đồ thị. Khi $r \to 1$ dọc theo một tia bất kỳ, độ cao nhận mọi giá trị modulo $1$ vô số lần, nên mỗi điểm của mặt xuyến biên là giới hạn của các điểm của lá.
2. Lá đi qua $(x_0, 0, 0)$ có $c = -1/(1 - x_0^2)$. Lần tiếp theo nó gặp cung là tại điểm mà $1/(1 - x_1^2) = 1/(1 - x_0^2) + 1$, tức là tại $x_1 = 1/\sqrt{2 - x_0^2}$. Vì $(1 - x_0^2)^2 > 0$, $x_1 > x_0$, và các lần quay lại tăng tới $1$: lá xoắn ốc về phía mặt xuyến.
3. Nhóm cơ bản của mặt xuyến là $\mathbb{Z}^2$, một nhóm vô hạn, nên định lý không áp dụng được. Thật vậy, các lá ở gần là các mặt phẳng, vốn không compact.
:::

::: solution exr:frb-chow1939
1. Dọc theo đoạn thẳng $t \mapsto (ta, tb)$ độ cao tăng một lượng $\int_0^1 tb \cdot a \, dt = ab/2$. Tại $(a, b)$ thêm một đường tròn bán kính $\rho$ đi qua $(a, b)$. Đi cùng chiều kim đồng hồ, nó làm độ cao thay đổi $+\pi\rho^2$, và đi ngược chiều kim đồng hồ thì thay đổi $-\pi\rho^2$. Chọn chiều đi và chọn $\pi\rho^2 = \lvert c - ab/2 \rvert$.
2. Cho $\gamma$ tiếp xúc với $\mathcal{D}$ với $\gamma(0) = p$, và cho $T$ là tập các $t$ sao cho $\gamma(t)$ nằm trong lá $L$ đi qua $p$. Trong một bản đồ phẳng tại $\gamma(t)$, $\gamma$ ở lại trong một lát với các thời điểm gần $t$, vì $n - k$ tọa độ cuối của nó có đạo hàm $0$. Lát đó là một đa tạp tích phân liên thông. Nếu nó gặp $L$, nó nằm trong $L$. Vậy $T$ vừa mở vừa đóng, và $T$ là toàn bộ khoảng.
3. Đặt $\phi(x) = e^{-1/x}$ với $x > 0$ và $\phi(x) = 0$ với $x \le 0$, và lấy phân bố sinh bởi $\partial/\partial x$ và $\partial/\partial y + \phi \, \partial/\partial z$. Móc là $\phi' \, \partial/\partial z$. Với $x > 0$ khung và móc sinh ra toàn bộ không gian tiếp xúc. Với $x < 0$ các mặt phẳng nằm ngang, và mọi móc đều nằm trong chúng.
:::

::: solution exr:frb-compute-surface
1. Với $200$ bước trên mỗi chặng, hai thứ tự khớp với $e^{ab}$ tới khoảng $10^{-11}$ trên lưới bước $0.25$. Khi số bước tăng gấp đôi, sai số giảm khoảng $16$ lần, như với một phương pháp cấp $4$, cho tới khi sai số làm tròn lấn át.
2. `SolveXY` cho $0$ và `SolveYX` cho $ab$, chính xác sai khác sai số làm tròn, vì các hệ số góc là các đa thức bậc thấp theo thời gian. Hiệu là $-ab$, và độ lệch tại $0$ là $1$.
3. Đi theo $x$ trước, $u(a, 0) = u_0 e^a$ rồi $u(a, b) = u_0 e^a + ab$. Đi theo $y$ trước, $u(0, b) = u_0$ rồi $u(a, b) = u_0 e^a$. Hiệu là $ab$. Độ lệch là $x - 1$, bằng $-1$ tại $0$, nên hiệu bằng $-ab$ nhân với độ lệch.
:::

::: solution exr:frb-lean
```lean
open VectorField

example {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] {U V W : E → E} {x : E}
    (hU : ContDiffAt ℝ 2 U x) (hV : ContDiffAt ℝ 2 V x) (hW : ContDiffAt ℝ 2 W x) :
    lieBracket ℝ U (lieBracket ℝ V W) x =
      lieBracket ℝ (lieBracket ℝ U V) W x + lieBracket ℝ V (lieBracket ℝ U W) x := by
  exact leibniz_identity_lieBracket (by rw [minSmoothness_of_isRCLikeNormedField]) hU hV hW
```
Bổ đề đòi hỏi độ trơn $n$ của các trường ít nhất là `minSmoothness ℝ 2`. Trên một trường số như $\mathbb{R}$, giá trị này là $2$, theo `minSmoothness_of_isRCLikeNormedField`, và mục tiêu $2 \le 2$ được đóng. Bổ đề dùng quy ước $[V, W] = DW \, V - DV \, W$ của @eq:vff-bracket-coordinates. Tệp đã được kiểm tra với Mathlib.
:::
