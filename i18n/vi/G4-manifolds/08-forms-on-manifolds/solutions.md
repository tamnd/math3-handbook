---
title: Lời giải
source: content/G4-manifolds/08-forms-on-manifolds/solutions.md
source_hash: "51575453"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dfm-alternating
1. $(dx \wedge dy)(u, v) = 1 \cdot 1 - 2 \cdot 3 = -5$, và $(dy \wedge dx)(u, v) = 5$. Dấu là âm, nên chiều quay từ $u$ đến $v$ là chiều kim đồng hồ.
2. $\alpha(u, v) = \mathbf{n} \cdot (u \times v)$ với $\mathbf{n} = (2, 0, 1)$. Khi đó $(i_u \alpha)(w) = \mathbf{n} \cdot (u \times w) = (\mathbf{n} \times u) \cdot w$, và biểu thức này bằng $0$ với mọi $w$ đúng khi $u$ là một bội của $(2, 0, 1)$.
3. $\binom{4}{2} = 6$, và $\Lambda^5(V^*) = 0$ vì $5 > 4$.
:::

::: answer chk:dfm-forms
1. Ma trận Jacobi của $(r, t) \mapsto (r\cos t, r\sin t)$ có định thức $r$, nên $dx \wedge dy = r \, dr \wedge dt$.
2. $\omega_p(e_1, e_2) = \det(e_3, e_1, e_2) = 1$, và $\omega_p(e_2, e_1) = -1$.
3. Có. Ánh xạ xuyên tâm đối $a(p) = -p$ cho $a^*(z \, dz) = (-z) \, d(-z) = z \, dz$, nên dạng này nhận cùng một giá trị tại $p$ và $-p$ trên các vectơ mà $da$ cho tương ứng với nhau, và nó hạ xuống được không gian thương.
:::

::: answer chk:dfm-pullback
1. $c^*(x \, dx + y \, dy) = \cos t \, (-\sin t) \, dt + \sin t \cos t \, dt = 0$. Theo quy tắc 4, $x \, dx + y \, dy = d\big( \frac12 (x^2 + y^2) \big)$ kéo lùi thành $d$ của hằng số $\frac12$, tức là $0$.
2. $\det \begin{pmatrix} 1 & 1 \\ v & u \end{pmatrix} = u - v$, nên $F^*(dx \wedge dy) = (u - v) \, du \wedge dv$. Nó bằng $0$ trên đường thẳng $u = v$, nơi $F$ gấp mặt phẳng lại.
3. $da_p(v) = -v$, nên $(a^*\omega)_p(v, w) = \omega_{-p}(-v, -w) = \det(-p, -v, -w) = -\det(p, v, w) = -\omega_p(v, w)$.
:::

::: answer chk:dfm-exterior-derivative
1. $d(xy \, dz) = y \, dx \wedge dz + x \, dy \wedge dz$. Khi đó $d$ của dạng này là $dy \wedge dx \wedge dz + dx \wedge dy \wedge dz = 0$.
2. $d\omega = dx \wedge dy$, nên $d\omega(X, Y) = 1 \cdot x - 0 \cdot 0 = x$. Ở vế phải, $X(\omega(Y)) = \partial_x(x^2) = 2x$ và $Y(\omega(X)) = 0$. Ngoài ra $[X, Y] = \partial_y$, nên $\omega([X, Y]) = x$. Vế phải bằng $2x - 0 - x = x$.
3. Cách thứ nhất: $\eta$ là một $1$-dạng trên một đa tạp $1$ chiều, nên $d\eta$ là một $2$-dạng trên đó, và nó bằng $0$. Cách thứ hai: $d\eta = \iota^* d(x \, dy) = \iota^*(dx \wedge dy)$, và nó bằng $0$ vì $\Lambda^2$ của một đường thẳng bằng $0$.
:::

::: answer chk:dfm-cartan
1. $i_X(dx \wedge dy) = x \, dy$, nên $\mathcal{L}_X(dx \wedge dy) = d(x \, dy) + i_X(0) = dx \wedge dy$. Dòng cho $\theta_t^*(dx \wedge dy) = d(e^t x) \wedge dy = e^t \, dx \wedge dy$, với đạo hàm tại $t = 0$ là $dx \wedge dy$.
2. Trường $(x, -y, 0)$ có độ phân kỳ $1 - 1 + 0 = 0$, nên dòng của nó bảo toàn thể tích theo @prop:dfm-divergence-free. Trường $(x, y, z)$ có độ phân kỳ $3$, và dòng $e^t p$ của nó nhân các thể tích với $e^{3t}$.
3. Nếu $d\omega = 0$, thì công thức Cartan cho $\mathcal{L}_X \omega = d(i_X \omega)$.
:::

::: answer chk:dfm-closed-exact
1. $d\eta = 2 \, dx \wedge dy \ne 0$, nên $\eta$ không đóng. Kéo lùi của nó lên $S^1$ là $d\theta$, một dạng đóng và không khớp theo @prop:dfm-angle-form.
2. Với $\gamma(t) = (\cos t, \sin t)$, dạng $(1 + x) \, d\theta$ kéo lùi thành $dt + \cos t \, dt$. Hàm $f = y$ có $\gamma^* df = \cos t \, dt$. Vậy $f = y$, và $c = 1$.
3. Không. $d(x \, dy \wedge dz) = dx \wedge dy \wedge dz \ne 0$, nên dạng này thậm chí không đóng.
:::

::: answer chk:dfm-maxwell
1. $F = 2 \, dx \wedge dy + dz \wedge dt$. Các hệ số của nó là hằng số, nên $dF = 0$.
2. $A = x \, dy - y \, dx$ có $dA = 2 \, dx \wedge dy$. Thế $A = 2x \, dy$ cũng vậy. Chúng sai khác nhau $d(xy)$, một phép biến đổi chuẩn.
3. ${\star}(dx \wedge dt) = dy \wedge dz$, và ${\star}(dy \wedge dz) = -dx \wedge dt$. Vậy ${\star}{\star}(dx \wedge dt) = -dx \wedge dt$.
:::

::: answer chk:dfm-symplectic
1. $X_H = p \, \partial_q - q \, \partial_p$. Các đường cong tích phân của nó là $q = r\cos(t - t_0)$, $p = -r\sin(t - t_0)$, các đường tròn quanh $0$ được đi theo chiều kim đồng hồ với tốc độ góc $1$.
2. $\omega$ đóng, vì các hệ số của nó là hằng số. Với $v = (a, b, c, e)$, $i_v \omega = a \, dy - b \, dx + c \, dw - e \, dz$, và nó chỉ bằng $0$ khi $v = 0$. Hai số hạng chéo bằng nhau, vì các $2$-dạng giao hoán với nhau, và $\omega \wedge \omega = 2 \, dx \wedge dy \wedge dz \wedge dw$.
3. Phép quay quanh trục $x$, $X = -z \, \partial_y + y \, \partial_z$. Phép đổi vòng $(x, y, z) \mapsto (y, z, x)$ là một phép quay, nên nó bảo toàn $\omega$, và nó chuyển trường hợp $H = z$ của @sec:dfm-symplectic thành trường hợp này.
:::

## Bài tập

::: solution exr:dfm-wedge-compute
1. $(dx + dy) \wedge (dx - dy) = -dx \wedge dy + dy \wedge dx = -2 \, dx \wedge dy$. Gói chương trình in ra `(-2) dx1^dx2` cho tích này.
2. Các số hạng $dy \wedge dy$ và $dz \wedge dz$ bằng $0$, và $dz \wedge dy = -dy \wedge dz$. Vậy tích bằng $dx \wedge dy - dx \wedge dz - 3 \, dy \wedge dz$.
3. Các bình phương $(dx \wedge dy)^2$ và $(dz \wedge dw)^2$ bằng $0$. Hai số hạng chéo bằng nhau, vì các $2$-dạng giao hoán với nhau. Vậy tích bằng $2 \, dx \wedge dy \wedge dz \wedge dw$.
:::

::: solution exr:dfm-wedge-eval
1. $(dx \wedge dy)(u, v) = 1 \cdot 1 - 0 \cdot 0 = 1$ và $(dy \wedge dz)(u, v) = 0 \cdot 1 - 2 \cdot 1 = -2$. Vậy $\alpha(u, v) = 1 - 6 = -5$.
2. Các hệ số của $dy \wedge dz$, $dz \wedge dx$ và $dx \wedge dy$ cho $n = (3, 0, 1)$. Khi đó $u \times v = (-2, -1, 1)$ và $n \cdot (u \times v) = -6 + 0 + 1 = -5$.
3. $\alpha(u, v) = 0$ đúng khi $u \times v$ trực giao với $n$, tức là khi mặt phẳng của $u$ và $v$ chứa $n$. Chẳng hạn $u = (3, 0, 1)$ và $v = (0, 1, 0)$: $\alpha(u, v) = 3 + 3 \cdot (-1) = 0$. Mọi mặt phẳng như vậy đều chứa đường thẳng qua $n$.
:::

::: solution exr:dfm-interior
1. $i_{\partial_x}(dx \wedge dy) = dy$, như gói chương trình xác nhận. Với trường quay, $i_X(dx \wedge dy) = X^x \, dy - X^y \, dx = -y \, dy - x \, dx$.
2. $i_{\partial_x}(dx \wedge dy \wedge dz) = dy \wedge dz$. Với trường xuyên tâm, ta được $x \, dy \wedge dz - y \, dx \wedge dz + z \, dx \wedge dy$, chính là $\Phi$.
3. $i_X(dy \wedge dz) = y \, dz - z \, dy$, $i_X(dz \wedge dx) = z \, dx - x \, dz$ và $i_X(dx \wedge dy) = x \, dy - y \, dx$. Vậy $i_X \Phi = x(y \, dz - z \, dy) + y(z \, dx - x \, dz) + z(x \, dy - y \, dx) = 0$.
:::

::: solution exr:dfm-polar-pullback
Với $P^*dx = \cos t \, dr - r \sin t \, dt$ và $P^*dy = \sin t \, dr + r \cos t \, dt$:
$$ P^*(x \, dy - y \, dx) = r^2 \, dt , \qquad P^*(x \, dx + y \, dy) = r \, dr , \qquad P^*(dx \wedge dy) = r \, dr \wedge dt . $$
Ma trận Jacobi của $P$ có định thức $r \cos^2 t + r \sin^2 t = r$, đúng như @prop:dfm-top-pullback dự đoán.
:::

::: solution exr:dfm-curl-grad
Theo @eq:dfm-grad-curl-div, $df = \omega_{\operatorname{grad} f}$ và $d\omega_F = \Phi_{\operatorname{curl} F}$. Vậy $d(df) = \Phi_{\operatorname{curl} \operatorname{grad} f}$, và một dạng thông lượng chỉ bằng $0$ với trường $0$. Tương tự, $d(\Phi_G) = (\operatorname{div} G) \, \mathrm{vol}$ với $G = \operatorname{curl} F$ cho $\operatorname{div} \operatorname{curl} F = 0$.

Với $f = x^2 y z$, $\operatorname{grad} f = (2xyz, x^2 z, x^2 y)$, và rot của nó là $(x^2 - x^2, 2xy - 2xy, 2xz - 2xz) = 0$. Với $F = (yz, xz^2, x^3)$, $\operatorname{curl} F = (-2xz, y - 3x^2, z^2 - z)$, với độ phân kỳ $-2z + 1 + 2z - 1 = 0$.
:::

::: solution exr:dfm-angle-not-exact
1. Với $r^2 = x^2 + y^2$, $\partial_x(x/r^2) = (y^2 - x^2)/r^4$ và $\partial_y(-y/r^2) = (y^2 - x^2)/r^4$. Hệ số của $dx \wedge dy$ trong $d(d\theta)$ là hiệu của chúng, bằng $0$.
2. $c^* df = d(f \circ c)$, nên $\int_0^{2\pi} c^* df = f(c(2\pi)) - f(c(0)) = 0$. Hình (b) của @fig:dfm-angle cho thấy góc liên tục dọc theo $A$ tăng thêm $2\pi$, nên tích phân của $d\theta$ trên $A$ bằng $2\pi$.
3. Trên $x > 0$, hàm $f = \arctan(y/x)$ có $df = (x \, dy - y \, dx)/(x^2 + y^2)$. Vậy $d\theta$ khớp trên đó, và tích phân của nó trên vòng kín $B$ bằng $0$ theo phần 2.
:::

::: solution exr:dfm-sphere-stereo
1. Tại cực bắc, $\omega = dx \wedge dy$ trên mặt phẳng $(x, y)$, và $d\psi_S$ tại $0$ bằng $2$ lần ánh xạ đồng nhất lên mặt phẳng đó. Vậy $\psi_S^*\omega = 4 \, dw_1 \wedge dw_2$ tại $0$.
2. Ánh xạ chuyển $\tau(u) = u/\lvert u \rvert^2$ là ánh xạ ngược của chính nó, và $\psi_S = \psi_N \circ \tau$ ngoài $0$. Ma trận Jacobi $(I - 2\hat{u}\hat{u}^T)/\lvert u \rvert^2$ của nó có các trị riêng $-\lvert u \rvert^{-2}$ và $\lvert u \rvert^{-2}$, nên $\det D\tau(u) = -\lvert u \rvert^{-4}$. Theo @prop:dfm-top-pullback và @eq:dfm-area-stereo,
$$ \psi_S^*\omega = \tau^*\psi_N^*\omega = \frac{-4}{(1 + \lvert w \rvert^{-2})^2} \cdot \big( -\lvert w \rvert^{-4} \big) \, dw_1 \wedge dw_2 = \frac{4}{(1 + \lvert w \rvert^2)^2} \, dw_1 \wedge dw_2 . $$
Tại $w = 0$, phần 1 cho cùng giá trị đó.
3. Ánh xạ chuyển $\tau$ có định thức Jacobi âm, nên hai bản đồ quay mặt phẳng theo hai chiều ngược nhau so với $\omega$. Chương 9 gọi đây là một cặp bản đồ có định hướng ngược nhau.
:::

::: solution exr:dfm-cartan-functions
1. $i_X f = 0$, nên vế phải là $i_X(df) = Xf = \mathcal{L}_X f$. Với $df$, vế phải là $d(i_X df) + i_X(d \, df) = d(Xf)$, chính là $\mathcal{L}_X df$ theo quy tắc 3.
2. $i_X(x \, dy) = x^2$ và $d(x \, dy) = dx \wedge dy$, với $i_X(dx \wedge dy) = -y \, dy - x \, dx$. Vậy $\mathcal{L}_X(x \, dy) = 2x \, dx - x \, dx - y \, dy = x \, dx - y \, dy$. @eq:dfm-lie-coordinates cho $(Xx) \, dy + x \, dX^y = -y \, dy + x \, dx$, cùng kết quả.
3. $\mathcal{L}_X(dx \wedge dy) = d(-x \, dx - y \, dy) = 0$. Các phép quay của mặt phẳng bảo toàn diện tích.
:::

::: solution exr:dfm-pendulum
1. $dH = \sin q \, dq + p \, dp$, và @eq:dfm-hamilton-equations cho $X_H = p \, \partial_q - \sin q \, \partial_p$. Khi đó $X_H H = p \sin q - \sin q \, p = 0$.
2. Trên đường cong, $\sin(q/2) = k \sin s$, nên $\cos q = 1 - 2k^2 \sin^2 s$ và $\frac12 p^2 = 2k^2 \cos^2 s$. Khi đó $H = 2k^2 - 1$. Trên $p = \pm 2\cos(q/2)$, $\frac12 p^2 = 2\cos^2(q/2) = 1 + \cos q$, nên $H = 1$.
3. $X_H = 0$ tại nơi $p = 0$ và $\sin q = 0$: điểm thấp nhất $q = 0$ với $H = -1$, giá trị nhỏ nhất của $H$, và điểm cao nhất $q = \pi$ với $H = 1$, nằm trên đường phân lưu.
4. $X_H = -z \, \partial_y + y \, \partial_z$, phép quay quanh trục $x$, như trong @chk:dfm-symplectic.
:::

::: solution exr:dfm-torus-forms
1. $F^*d\theta = 2 \, d\theta + d\varphi$ và $F^*d\varphi = d\theta + d\varphi$. Vậy $F^*(d\theta \wedge d\varphi) = (2 \, d\theta + d\varphi) \wedge (d\theta + d\varphi) = 2 \, d\theta \wedge d\varphi + d\varphi \wedge d\theta = d\theta \wedge d\varphi$.
2. Tích phân của $a \, d\theta + b \, d\varphi$ trên đường tròn $\varphi = 0$ bằng $2\pi a$, và trên $\theta = 0$ bằng $2\pi b$. Một dạng khớp có tích phân $0$ trên mọi đường cong kín, nên $a = b = 0$.
3. $F^*d\theta = 2 \, d\theta + d\varphi$ không khớp theo phần 2. Ma trận $\begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$ có định thức $1$, và ma trận nghịch đảo $\begin{pmatrix} 1 & -1 \\ -1 & 2 \end{pmatrix}$ của nó có các phần tử nguyên. Vậy $F$ là một vi phôi, và phần 1 cho thấy nó bảo toàn $d\theta \wedge d\varphi$.
:::

::: solution exr:dfm-prove-d
1. Cho $\tau = \tilde\varphi \circ \varphi^{-1}$ trên $\varphi(U \cap \tilde U)$. Khi đó $(\varphi^{-1})^*\omega = \tau^*(\tilde\varphi^{-1})^*\omega$, và @thm:pullback-commutes-d cho $d\big( (\varphi^{-1})^*\omega \big) = \tau^* d\big( (\tilde\varphi^{-1})^*\omega \big)$. Áp dụng $\varphi^*$, và dùng $\varphi^* \tau^* = (\tau \circ \varphi)^* = \tilde\varphi^*$. Ta được $d_\varphi \omega = d_{\tilde\varphi} \omega$. Vậy các toán tử địa phương trùng nhau trên các phần giao và xác định $d$ trên $M$.
2. Thay $Y$ bởi $fY$. Khi đó $X(\omega(fY)) = (Xf) \, \omega(Y) + f \, X(\omega(Y))$ và $fY(\omega(X)) = f \, Y(\omega(X))$. Ngoài ra $[X, fY] = (Xf) \, Y + f \, [X, Y]$. Các số hạng chứa $Xf$ triệt tiêu nhau, và phần còn lại bằng $f$ nhân với vế phải.
3. Theo tính phản đối xứng, vế phải cũng $C^\infty(M)$-tuyến tính theo $X$. Nếu $Y_p = 0$, viết $Y = \sum_i Y^i \partial_i$ gần $p$ với $Y^i(p) = 0$, và nhân với một hàm bướu bằng $1$ gần $p$. Khi đó tính tuyến tính trên các hàm cho thấy giá trị tại $p$ bằng $0$. Vậy giá trị tại $p$ chỉ phụ thuộc vào $X_p$ và $Y_p$, và nó là một ánh xạ song tuyến tính thay phiên của chúng, tức là một $2$-dạng.
:::

::: solution exr:dfm-prove-cartan
1. $\mathcal{L}_X(f \, dg) = (Xf) \, dg + f \, d(Xg)$. Ở vế kia, $d(i_X(f \, dg)) = d(f \, Xg) = (Xg) \, df + f \, d(Xg)$, và $i_X(df \wedge dg) = (Xf) \, dg - (Xg) \, df$. Tổng bằng $(Xf) \, dg + f \, d(Xg)$.
2. Đặt $D = \mathcal{L}_X i_Y - i_Y \mathcal{L}_X$. Vì $\mathcal{L}_X$ là một đạo hàm và $i_Y$ là một phản đạo hàm bậc $-1$, $D$ là một phản đạo hàm bậc $-1$. Trên một hàm, $D f = 0 - i_Y(Xf) = 0$. Trên $df$, $D(df) = X(Yf) - i_Y d(Xf) = X(Yf) - Y(Xf) = [X, Y] f = i_{[X, Y]} df$. Một phản đạo hàm bậc $-1$ bằng $0$ trên các hàm thì tuyến tính trên các hàm, nên trong một bản đồ nó được xác định bởi các giá trị của nó trên các $dx^i$. Hai vế trùng nhau trên đó.
3. $\mathcal{L}_X \mathcal{L}_Y - \mathcal{L}_Y \mathcal{L}_X$ là một đạo hàm địa phương bậc $0$ giao hoán với $d$. Trên các hàm, nó bằng $X(Yf) - Y(Xf) = [X, Y] f$. Theo lập luận trong chứng minh của @thm:dfm-cartan, nó bằng $\mathcal{L}_{[X, Y]}$.
:::

::: solution exr:dfm-gauge
1. $d(\vec{A} \cdot dx)$ có phần không gian $\Phi_{\operatorname{curl} \vec{A}}$ và phần thời gian $\sum_i \partial_t A_i \, dt \wedge dx^i = -(\partial_t \vec{A} \cdot dx) \wedge dt$. Ngoài ra $d(-\phi \, dt) = -(\nabla\phi \cdot dx) \wedge dt$. So sánh với @eq:dfm-maxwell-form: $B = \operatorname{curl} \vec{A}$ và $E = -\nabla\phi - \partial_t \vec{A}$.
2. $dF = d(dA) = 0$, nên theo @prop:dfm-maxwell, $\operatorname{div} B = 0$ và $\operatorname{curl} E + \partial_t B = 0$. Trực tiếp, đây là $\operatorname{div} \operatorname{curl} \vec{A} = 0$ và $-\operatorname{curl} \operatorname{grad} \phi - \partial_t \operatorname{curl} \vec{A} + \partial_t \operatorname{curl} \vec{A} = 0$.
3. $d(A + df) = dA$. Sự thay đổi là $\phi \mapsto \phi - \partial_t f$ và $\vec{A} \mapsto \vec{A} + \nabla f$.
4. $F = 2 \, dx \wedge dy + dz \wedge dt$, và $A = -y \, dx + x \, dy + z \, dt$ có $dA = F$. Vậy $\phi = -z$ và $\vec{A} = (-y, x, 0)$. Kiểm tra: $-\nabla\phi = (0, 0, 1)$ và $\operatorname{curl}(-y, x, 0) = (0, 0, 2)$.
:::

::: solution exr:dfm-canonical-nondegenerate
1. Một đối vectơ là $\xi = \sum_i p_i \, dq^i = \sum_j \big( \sum_i p_i \, \partial q^i/\partial \tilde{q}^j \big) d\tilde{q}^j$, và điều này cho $\tilde{p}_j$. Trên $T^*M$, $d\tilde{q}^j = \sum_l (\partial \tilde{q}^j / \partial q^l) \, dq^l$. Vậy $\sum_j \tilde{p}_j \, d\tilde{q}^j = \sum_{i, l} p_i \big( \sum_j \frac{\partial q^i}{\partial \tilde{q}^j} \frac{\partial \tilde{q}^j}{\partial q^l} \big) dq^l = \sum_i p_i \, dq^i$, vì hai ma trận Jacobi là nghịch đảo của nhau.
2. Giả sử $\omega(v, \cdot) = 0$ với một $v \ne 0$ nào đó, và bổ sung $v = e_1$ thành một cơ sở $e_1, \dots, e_{2n}$. Theo @eq:dfm-wedge, $\omega^n(e_1, \dots, e_{2n})$ là một tổng các tích của $n$ giá trị $\omega(e_a, e_b)$ lấy trên các cặp của một phân hoạch các chỉ số. Mỗi tích chứa một giá trị $\pm\omega(e_1, e_b) = 0$. Vậy $\omega^n = 0$ trên một cơ sở, và $\omega^n = 0$.
3. Theo @eq:dfm-canonical, $\omega^n$ bằng $\pm n!$ nhân với một $2n$-dạng cơ sở, nên khác $0$. Theo phần 2, $\omega$ không suy biến tại mỗi điểm.
:::

::: solution exr:dfm-cartan1899
1. $d\alpha = df \wedge dg$, nên $\alpha \wedge d\alpha = f \, dg \wedge df \wedge dg = 0$.
2. $d\alpha = -dp \wedge dx = dx \wedge dp$, và $\alpha \wedge d\alpha = dz \wedge dx \wedge dp - p \, dx \wedge dx \wedge dp = dz \wedge dx \wedge dp$, khác $0$ tại mọi điểm. Theo phần 1, $\alpha$ không bằng $f \, dg$ trên bất kỳ tập mở nào.
3. $g_1 = z$, $f = -p$ và $g_2 = x$. Vậy $\alpha$ cần ba hàm, số lớn nhất đối với một $1$-dạng trên $\mathbb{R}^3$.
4. Cartan viết $\omega'$ cho biểu thức dẫn xuất của một biểu thức Pfaff $\omega$, được dựng từ các vi phân của các hệ số của nó. Nó chính là $d\omega$ của ta.
:::

::: solution exr:dfm-maxwell1865
1. $\operatorname{div} B = \partial_y \cos(z - t) = 0$. $\operatorname{curl} E = (0, -\sin(z - t), 0)$ và $\partial_t B = (0, \sin(z - t), 0)$, nên $\operatorname{curl} E + \partial_t B = 0$ và $dF = 0$ theo @eq:dfm-maxwell-df. Với ${\star}F$, thay $E$ bởi $-B$ và $B$ bởi $E$: $\operatorname{div} E = 0$, và $\operatorname{curl} B = (\sin(z - t), 0, 0) = \partial_t E$. Vậy $d{\star}F = 0$.
2. Với $\rho = 0$, $\operatorname{curl} \operatorname{curl} E = \nabla(\operatorname{div} E) - \Delta E = -\Delta E$. Với $J = 0$, $\operatorname{curl} \operatorname{curl} E = -\partial_t \operatorname{curl} B = -\partial_t^2 E$. Vậy $\partial_t^2 E = \Delta E$, một sóng có tốc độ $1$ trong hệ đơn vị của ta.
3. Maxwell so sánh tỉ số giữa các đơn vị điện của Weber và Kohlrausch, $v = 310{,}740{,}000$ mét trên giây, với các tốc độ ánh sáng do Fizeau tìm được, $314{,}858{,}000$, do Foucault tìm được, $298{,}000{,}000$, và từ hiện tượng quang sai của các vì sao, $308{,}000{,}000$.
:::

::: solution exr:dfm-compute
1. Chương trình in ra `(x2) dx1^dx3 + (x1) dx2^dx3 + (-2*x4) dx1^dx4` và `0`. Tính bằng tay, $d(x_1 x_2) \wedge dx_3 = x_2 \, dx_1 \wedge dx_3 + x_1 \, dx_2 \wedge dx_3$, và $d(x_4^2) \wedge dx_1 = 2x_4 \, dx_4 \wedge dx_1 = -2x_4 \, dx_1 \wedge dx_4$.
2. Cả $200$ dạng đều cho $d(dw) = 0$ một cách chính xác, vì các hệ số là đa thức với hệ số nguyên và các đạo hàm riêng hỗn hợp bằng nhau.
3. Cả $100$ lần thử đều cho $\mathcal{L}_X w = d(i_X w) + i_X(dw)$, và cũng cho $\mathcal{L}_X(dw) = d(\mathcal{L}_X w)$.
4. Với $q = (x_1, x_2)$ và $p = (x_3, x_4)$, gói chương trình cho $\omega \wedge \omega = -2 \, dx_1 \wedge dx_2 \wedge dx_3 \wedge dx_4$. Đây là @eq:dfm-canonical với $n = 2$, với $(-1)^1 \, 2! = -2$.
:::

::: solution exr:dfm-lean
Bổ đề `extDeriv_extDeriv` cần độ trơn lớp $C^2$ và điều kiện `minSmoothness ℝ 2 ≤ 2`, điều kiện này được `simp` chứng minh.

```lean
example {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] {k : ℕ}
    (ω : E → E [⋀^Fin k]→L[ℝ] ℝ) (hω : ContDiff ℝ 2 ω) :
    extDeriv (extDeriv ω) = 0 := by
  exact extDeriv_extDeriv hω (by simp)
```
:::
