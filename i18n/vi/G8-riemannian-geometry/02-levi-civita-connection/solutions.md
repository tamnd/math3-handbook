---
title: "Lời giải"
source: content/G8-riemannian-geometry/02-levi-civita-connection/solutions.md
source_hash: "1aae0687"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lcc-opening
1. Với $\lvert \cos\varphi \rvert = 1/\sqrt{2}$, tức là $\varphi = 45^\circ$ và $\varphi = 135^\circ$.
2. Ta có $\partial_y = \sin\theta \, \partial_r + \frac{\cos\theta}{r} \, \partial_\theta$. Các thành phần $\sin\theta$ và $\cos\theta/r$ không phải là hằng.
3. Lấy $f = 1 + y$. Khi đó $[fX, Y] = -(Yf) X = -\partial_x$, nhưng $[X, Y] = 0$.
:::

::: answer chk:lcc-connections
1. Ánh xạ thứ nhất là một liên thông, theo @prop:lcc-affine: số hạng thêm vào tuyến tính trên các hàm theo $X$ và $Y$. Ánh xạ thứ hai thì không. Nó có $2(Xf) Y$ trong quy tắc tích.
2. Với $a = e^h$ trong @eq:lcc-change-of-frame, $\omega' = \omega + dh$.
3. Ta có $\partial_r = e_1$ và $\partial_\theta = r e_2$. Vậy $\nabla \partial_r = d\theta \, e_2 = \frac{1}{r} \, d\theta \, \partial_\theta$ và $\nabla \partial_\theta = dr \, e_2 - r \, d\theta \, e_1 = \frac{1}{r} \, dr \, \partial_\theta - r \, d\theta \, \partial_r$. Vậy $\Gamma^\theta_{r\theta} = \Gamma^\theta_{\theta r} = 1/r$ và $\Gamma^r_{\theta\theta} = -r$. Các ký hiệu khác bằng $0$.
:::

::: answer chk:lcc-curves
1. Ta có $D_t s = -(\sin t) u + (\cos t) v$, tức là đạo hàm thông thường trong $E_p$. Các lát cắt song song là các lát cắt hằng.
2. Vectơ quay một góc $-2\pi\cos\varphi$ sau một vòng. Với $0 < \varphi < \pi$, góc này là một bội của $2\pi$ chỉ khi $\varphi = 90^\circ$. Sau hai vòng, điều kiện là $2\cos\varphi \in \mathbb{Z}$, nên $\varphi = 60^\circ$, $90^\circ$ hoặc $120^\circ$.
3. Phương trình $\dot{y} = -\alpha(c') y$ cho $P_c = e^{-\int_c \alpha}$.
:::

::: answer chk:lcc-induced
1. Ánh xạ đồng nhất. Theo quy tắc 4, $(\nabla_X \mathrm{id})(s) = \nabla_X s - \nabla_X s = 0$.
2. Ta có $(\nabla_{\partial_i} dx^k)(\partial_j) = \partial_i(\delta^k_j) - dx^k(\Gamma^l_{ij} \partial_l) = -\Gamma^k_{ij}$. Vậy $\nabla_{\partial_i} dx^k = -\Gamma^k_{ij} \, dx^j$.
3. Ánh xạ $P_c$ trực giao theo @prop:lcc-metric. Lấy một khung trực chuẩn có định hướng dọc theo $c$. Trong khung đó, định thức của phép vận chuyển từ $c(a)$ đến $c(t)$ liên tục theo $t$, bằng $\pm 1$, và bắt đầu từ $1$. Vậy ở cuối đường cong nó bằng $1$. Hai khung tại $c(a) = c(b)$ khác nhau một ánh xạ có định thức $1$, nên $\det P_c = 1$.
:::

::: answer chk:lcc-curvature
1. Ta có $A \wedge A = 0$, vì chỉ $A^1_2$ khác $0$. Vậy $\Omega^1_2 = dx \wedge dy$ và các phần tử khác bằng $0$.
2. Ma trận $\omega$ phản đối xứng, nên $d\omega$ cũng vậy. Hơn nữa, $\omega^i_k \wedge \omega^k_j = \omega^k_i \wedge \omega^j_k = -\omega^j_k \wedge \omega^k_i$, nên $\omega \wedge \omega$ phản đối xứng. Vậy $\Omega$ phản đối xứng.
3. Trong một khung có độ dài $1$, ma trận $\omega$ cỡ $1 \times 1$ phản đối xứng, nên nó bằng $0$.
:::

::: answer chk:lcc-holonomy
1. Đó là $\{ 1 \}$ với liên thông tầm thường. Với dải Möbius, đó là $\{ 1, -1 \}$.
2. Nhóm này sinh bởi $e^{-2\pi ia}$. Nó hữu hạn khi và chỉ khi $a$ là số hữu tỉ.
3. Theo @thm:lcc-flat-bundles, chúng tương ứng với các ma trận $B = \rho(\gamma)$ có $B^2 = 1$, sai khác phép liên hợp. Một ma trận như vậy chéo hóa được với các giá trị riêng $1$ và $-1$. Bội của $-1$ là $0, 1, \dots, r$, nên có $r + 1$ phân thớ.
:::

::: answer chk:lcc-levi-civita
1. Nó là liên thông mêtric, vì $\langle X \times Y, Z \rangle + \langle Y, X \times Z \rangle = 0$. Độ xoắn là $X \times Y - Y \times X = 2 X \times Y$.
2. Chính là liên thông của $g$. Cả hai vế của @eq:lcc-koszul đều được nhân với $c^2$.
3. Hàm $f = r$ cho $\Gamma^r_{\theta\theta} = -r$ và $\Gamma^\theta_{r\theta} = \Gamma^\theta_{\theta r} = 1/r$, giống như trong Mục 2.2.
:::

::: answer chk:lcc-frames
1. Ta có $d\theta^1 = \frac{1}{y^2} \, dx \wedge dy$ và $d\theta^2 = 0$. Dạng $\omega^2_1 = dx/y$ thỏa mãn @eq:lcc-cartan-first: $\omega^2_1 \wedge \theta^2 = \frac{1}{y^2} \, dx \wedge dy$ và $\omega^2_1 \wedge \theta^1 = 0$.
2. Ta có $\operatorname{Hess} f(\partial_r, \partial_r) = 1$, $\operatorname{Hess} f(\partial_r, \partial_\theta) = 0$ và $\operatorname{Hess} f(\partial_\theta, \partial_\theta) = -\Gamma^r_{\theta\theta} \, r = r^2$. Vậy $\operatorname{Hess} f = g$.
3. Tích phân của $\Delta f$ trên $M$ bằng $0$ theo @prop:lcc-divergence, còn tích phân của $1$ là thể tích của $M$, một số dương.
:::

::: answer chk:lcc-computing
1. Kết quả là $\sin x + \varepsilon \cos x$ và $1/x - \varepsilon/x^2$.
2. Sai số giảm khoảng $10^4$ lần, nên nó khoảng $3.9 \cdot 10^{-9}$.
:::

## Bài tập

::: solution exr:lcc-half-space
Ở đây $g_{ij} = \delta_{ij}/z^2$, và chỉ $\partial_z g_{ii} = -2/z^3$ khác $0$. Với $g^{ii} = z^2$,
$$ \Gamma^x_{xz} = \Gamma^x_{zx} = \Gamma^y_{yz} = \Gamma^y_{zy} = \Gamma^z_{zz} = -\frac{1}{z} , \qquad \Gamma^z_{xx} = \Gamma^z_{yy} = \frac{1}{z} , $$
và mọi ký hiệu khác bằng $0$.
:::

::: solution exr:lcc-meridian
Theo @eq:lcc-sphere-forms, $\omega = 0$ trên $\partial_\varphi$, nên dọc theo một kinh tuyến, khung $e_1, e_2$ song song. Trên xích đạo $\cos\varphi = 0$, nên ở đó khung cũng song song. Vậy góc giữa vectơ và hướng nam không đổi trên cả chặng đường. Tại cực, hướng nam của kinh tuyến thứ hai là hướng nam của kinh tuyến thứ nhất sau khi quay góc $\alpha$. Vậy vectơ đã quay góc $\alpha$. Đó là diện tích của tam giác, $\alpha \int_0^{\pi/2} \sin\varphi \, d\varphi = \alpha$.
:::

::: solution exr:lcc-radial-divergence
Ở đây $\sqrt{G} = f$, nên @eq:lcc-divergence cho $\frac{1}{f}(rf)' = 1 + rf'/f$. Ba kết quả là $2$, $1 + r \cot r$ và $1 + r \coth r$. Tại $r = 0.8$, chúng là $2$, $1.776972$ và $2.204753$.
:::

::: solution exr:lcc-three-operators
Toán tử thứ nhất là một liên thông, vì $\langle X, Y \rangle \partial_x$ tuyến tính trên các hàm theo cả hai đối số. Toán tử thứ hai không cộng tính theo $Y$: với $Y = 0$ nó cho $X$ chứ không phải $0$. Toán tử thứ ba không cộng tính theo $X$: với $X$ và $-X$, các số hạng $|X| Y$ cộng lại thành $2|X| Y$ chứ không phải $0$.
:::

::: solution exr:lcc-prove-metric
*1 và 3.* Cho $(s_i)$ là một khung trực chuẩn. Đặt $s = s_j$ và $u = s_i$ trong @eq:lcc-metric. Vế trái bằng $0$, và vế phải là $\langle \omega^k_j(X) s_k, s_i \rangle + \langle s_j, \omega^k_i(X) s_k \rangle = \omega^i_j(X) + \overline{\omega^j_i(X)}$. Vậy 1 kéo theo 3. Nếu 3 đúng, thì @eq:lcc-metric đúng với các lát cắt của khung. Cả hai vế của @eq:lcc-metric thay đổi như nhau khi nhân $s$ hoặc $u$ với một hàm, nên nó đúng với mọi lát cắt.

*3 kéo theo 2.* Cho $y$ và $z$ là các thành phần của hai lát cắt song song dọc theo $c$ trong một khung trực chuẩn, và đặt $B = \omega(c')$. Khi đó $\dot{y} = -By$ và $\dot{z} = -Bz$. Vậy $\frac{d}{dt} \sum_i y^i \bar{z}^i = -\sum_{i,j} (B^i_j + \overline{B^j_i}) \, y^j \bar{z}^i = 0$.

*2 kéo theo 1.* Cho $c$ là một đường cong với $c'(0) = X_p$. Mang một cơ sở trực chuẩn của $E_p$ dọc theo $c$. Theo 2, điều này cho các lát cắt song song trực chuẩn $u_i(t)$. Viết $s = y^i u_i$ và $u = z^i u_i$ dọc theo $c$. Khi đó $\langle s, u \rangle = \sum_i y^i \bar{z}^i$, và $D_t s = \dot{y}^i u_i$, $D_t u = \dot{z}^i u_i$. Đạo hàm của tổng này tại $0$ là @eq:lcc-metric tại $p$.
:::

::: solution exr:lcc-stereographic-frame
1. Viết $\theta^1 = e^u dx$ và $\theta^2 = e^u dy$ với $u = \log 2 - \log(1 + x^2 + y^2)$. Khi đó $d\theta^1 = -u_y e^u \, dx \wedge dy$ và $d\theta^2 = u_x e^u \, dx \wedge dy$. Dạng $\omega^2_1 = u_x \, dy - u_y \, dx$ thỏa mãn @eq:lcc-cartan-first. Vậy
$$ \omega^2_1 = \frac{2(y \, dx - x \, dy)}{1 + x^2 + y^2} , \qquad d\omega^2_1 = (u_{xx} + u_{yy}) \, dx \wedge dy = -\frac{4 \, dx \wedge dy}{(1 + x^2 + y^2)^2} = -\theta^1 \wedge \theta^2 . $$
2. Theo @eq:lcc-sphere-curvature, $d\omega^2_1 = \Omega^2_1 = -\theta^1 \wedge \theta^2$ với mỗi khung trực chuẩn, vì khi đổi định hướng, cả hai vế đều được nhân với $-1$. Giả sử có một khung trên toàn bộ $S^2$. Khi đó $\omega^2_1$ là một $1$-dạng trên $S^2$, và $\int_{S^2} d\omega^2_1 = 0$ theo @thm:stk-stokes. Nhưng $\theta^1 \wedge \theta^2$ là dạng diện tích với dấu $\pm$ không đổi. Vậy tích phân là $\pm 4\pi$, mâu thuẫn.
:::

::: solution exr:lcc-critical-hessian
1. Theo @eq:lcc-hessian, $\operatorname{Hess} f(X, Y) = X(Yf) - df(\nabla_X Y)$, và $df_p = 0$. Vậy tại $p$ nó là $X(Yf)$, trong đó không có mêtric nào.
2. Cho $f(x) = x$. Với mêtric $dx^2$, dạng Hesse bằng $0$. Với $h(x)^2 dx^2$, ký hiệu Christoffel là $h'/h$, nên $\operatorname{Hess} f(\partial_x, \partial_x) = -h'/h$. Các cách chọn $h = e^x$ và $h = e^{-x}$ cho $-1$ và $1$.
:::

::: solution exr:lcc-product
Cho $X, X'$ được nâng từ $M$ và $Y, Y'$ được nâng từ $N$. Mọi móc Lie $[X, Y]$ triệt tiêu, và $\langle X, X' \rangle$ là hằng dọc theo $N$. Theo @eq:lcc-koszul, $\nabla_X X'$ là nâng của trường trên $M$, $\nabla_Y Y'$ là nâng của trường trên $N$, và $\nabla_X Y = \nabla_Y X = 0$. Chẳng hạn, $2 \langle \nabla_X X', Y \rangle = -Y \langle X, X' \rangle = 0$.

Vậy $R(X, Y) X' = \nabla_X \nabla_Y X' - \nabla_Y \nabla_X X' = 0 - 0$, vì $\nabla_X X'$ được nâng từ $M$. Tương tự, $R(X, Y) Y' = 0$. Các trường được nâng sinh ra mỗi không gian tiếp xúc, nên $R(X, Y) = 0$.
:::

::: solution exr:lcc-conformal
1. Trong @eq:lcc-koszul cho $g'$, số hạng đầu là $X(e^{2u} \langle Y, Z \rangle) = e^{2u} \big( X \langle Y, Z \rangle + 2(Xu) \langle Y, Z \rangle \big)$, và cứ thế với các số hạng khác. Chia cho $2e^{2u}$:
$$ \langle \nabla'_X Y, Z \rangle = \langle \nabla_X Y, Z \rangle + (Xu) \langle Y, Z \rangle + (Yu) \langle Z, X \rangle - (Zu) \langle X, Y \rangle . $$
Vì $Zu = \langle \operatorname{grad} u, Z \rangle$, đây là @eq:lcc-conformal.
2. Chỉ với $u$ hằng. Nếu hai liên thông trùng nhau, lấy $X = Y$ với $\langle X, X \rangle = 1$ tại một điểm: $2(Xu) X = \operatorname{grad} u$. Tích trong với $X$ cho $2 Xu = Xu$, nên $Xu = 0$ với mỗi vectơ đơn vị.
:::

::: solution exr:lcc-same-curves
Theo @prop:lcc-affine, $A(X, Y) = \nabla'_X Y - \nabla_X Y$ là một tensor. Hai độ xoắn bằng nhau, nên $A(X, Y) - A(Y, X) = 0$. Cho $v \in T_pM$. Trong một bản đồ, $D_t c' = 0$ là một phương trình vi phân cấp hai cho $c$, nên nó có một nghiệm gần $t = 0$ với $c'(0) = v$. Theo giả thiết, $D'_t c' = 0$ cũng đúng. Theo @eq:lcc-along-chart, $0 = D'_t c' - D_t c' = A(c', c')$. Vậy $A(v, v) = 0$ với mỗi $v$. Khi đó $2A(v, w) = A(v + w, v + w) - A(v, v) - A(w, w) = 0$.
:::

::: solution exr:lcc-parallel-sections
1. Cố định $p$. Một lát cắt song song $s$ thỏa mãn $s(c(1)) = P_c \, s(p)$ với mỗi đường cong $c$ xuất phát từ $p$. Vậy $s \mapsto s(p)$ là một ánh xạ tuyến tính đơn ánh $\mathcal{P} \to E_p$.
2. Nếu $\nabla$ phẳng, thì $E$ cùng với liên thông của nó là $M \times \mathbb{R}^r$ theo @thm:lcc-flat-bundles, vì nhóm cơ bản tầm thường. Các lát cắt hằng cho $\dim \mathcal{P} = r$. Ngược lại, cho $s_1, \dots, s_r$ là một cơ sở của $\mathcal{P}$. Theo phần 1, các giá trị của chúng độc lập tuyến tính tại mỗi điểm. Vậy chúng là một khung song song, và $\nabla$ phẳng theo @thm:lcc-flat.
3. Dải Möbius với $\rho(1) = -1$. Một lát cắt song song sẽ phải có $s(p) = -s(p)$.
:::

::: solution exr:lcc-line-bundle
1. Theo @exr:lcc-parallel-sections, có một lát cắt song song khác $0$. Nó không triệt tiêu tại điểm nào, vì $P_c$ là một đẳng cấu. Một lát cắt như vậy là một khung của phân thớ đường.
2. Độ cong $\Omega$ của một liên thông mêtric trên một phân thớ đường là thuần ảo. Vậy $\Omega = i \, d\beta$ với $1$-dạng thực $\beta = \operatorname{Im} \alpha$. Liên thông $\nabla' = \nabla - i\beta$ là liên thông mêtric, và theo @eq:lcc-structure, độ cong của nó là $\Omega - i \, d\beta = 0$. Áp dụng phần 1.
:::

::: solution exr:lcc-small-square
Dùng các tọa độ $(\sigma, \tau)$ trên mặt phẳng của hình vuông, với $p = (0, 0)$. Lấy một cơ sở của $E_p$, mang nó dọc theo $\tau = 0$, rồi từ mỗi điểm $(\sigma, 0)$ mang tiếp theo hướng $\tau$. Trong khung này $\omega(\partial_\tau) = 0$ ở mọi nơi, và $\omega(\partial_\sigma) = 0$ với $\tau = 0$. Vậy $(\omega \wedge \omega)(\partial_\sigma, \partial_\tau) = 0$, và @eq:lcc-structure cho
$$ \Omega(\partial_\sigma, \partial_\tau) = -\partial_\tau \big( \omega(\partial_\sigma) \big) , \qquad \omega(\partial_\sigma)(\sigma, \tau) = -\int_0^\tau \Omega(\partial_\sigma, \partial_\tau)(\sigma, \tau') \, d\tau' . $$
Vậy trên cạnh $\tau = t$, ta có $\omega(\partial_\sigma) = -t \, \Omega_p(X, Y)$, sai khác các số hạng cấp hai. Trong khung này, phép vận chuyển dọc theo hai cạnh đầu và dọc theo cạnh cuối là ánh xạ đồng nhất. Trên cạnh thứ ba, đường cong có vận tốc $-\partial_\sigma$, nên $\dot{y} = \omega(\partial_\sigma) y$ trong thời gian $s$. Điều này cho $y \mapsto y - st \, \Omega_p(X, Y) y$, sai khác các số hạng cấp ba.

Chiều ngược lại cho ánh xạ nghịch đảo, $1 + st \, R(X, Y)$, sai khác các số hạng cấp ba. Với chiều thứ nhất, trên mặt cầu với $X = \partial_\varphi$ và $Y = \partial_\theta$, @eq:lcc-sphere-curvature cho $e_1 \mapsto e_1 + st \sin\varphi \, e_2$. Đó là phép quay của @fig:lcc-loop.
:::

::: solution exr:lcc-lie-group
1. Với các trường bất biến trái, $\langle Y, Z \rangle$ là hằng, và $c \langle [X, Y], Z \rangle + c \langle Y, [X, Z] \rangle = 0$, như trong chứng minh của @prop:lcc-biinvariant. Vậy $\nabla^c$ là liên thông mêtric. Độ xoắn là $c[X, Y] - c[Y, X] - [X, Y] = (2c - 1)[X, Y]$.
2. Theo đồng nhất thức Jacobi, $[X, [Y, Z]] - [Y, [X, Z]] = [[X, Y], Z]$. Vậy
$$ R(X, Y) Z = c^2 [[X, Y], Z] - c[[X, Y], Z] = (c^2 - c) [[X, Y], Z] . $$
Nó triệt tiêu với $c = 0$ và $c = 1$. Không có $c$ nào khác làm nó triệt tiêu trên mọi $G$, vì $[[X, Y], Z] \ne 0$ với một số $X, Y, Z$ trên $\mathrm{SU}(2)$. Với $c = \frac{1}{2}$, nó là $-\frac{1}{4} [[X, Y], Z]$.
3. Với $c = 0$, một cơ sở gồm các trường bất biến trái là song song. Với $c = 1$, lấy các trường bất biến phải. Cho $Z = h^j E_j$ với các $E_j$ bất biến trái, và cho $X$ bất biến trái. Khi đó $\nabla^1_X Z = (Xh^j) E_j + h^j [X, E_j] = [X, Z]$. Giá trị này bằng $0$ với $Z$ bất biến phải, vì dòng của $X$ gồm các phép nhân phải và dòng của $Z$ gồm các phép nhân trái, và chúng giao hoán với nhau.
:::

::: solution exr:lcc-ambrose-singer
1. Phân thớ $F^*E$ trên hình vuông là tầm thường, với một dạng liên thông $\omega$. Phép vận chuyển quanh biên là $e^{-\int \omega}$ lấy trên biên, và $\int_{\partial} \omega = \int F^* \Omega$ theo định lý Stokes. Ba cạnh là các đường cong hằng với phép vận chuyển $1$. Vậy $P_c^{\pm 1} = \exp \int F^*\Omega$, trong đó dấu phụ thuộc vào chiều của cạnh trên.
2. Đi theo $c$ rồi theo một đường cong xuất phát từ $q$ thì được một đường cong xuất phát từ $p$. Điều này cho khẳng định thứ nhất. Mang một cơ sở của $\mathfrak{h}_q$ dọc theo các tia xuất phát từ $q$ trong một bản đồ. Đó là một khung trơn của các không gian $\mathfrak{h}_x$ gần $q$. Vậy chúng tạo thành một phân thớ con trơn của $\operatorname{End} E$ được phép vận chuyển bảo toàn. Theo @prop:lcc-from-transport, $\nabla_X$ biến các lát cắt của nó thành các lát cắt của nó. Vì thế, với một lát cắt $A$ của nó, độ cong của $\operatorname{End} E$ cho $[R(X, Y), A]$, theo quy tắc 4 của @prop:lcc-induced, với giá trị trong phân thớ con này. Vậy $[R(u, v), A] \in \mathfrak{h}_q$ với $A \in \mathfrak{h}_q$. Lấy liên hợp bởi $P_c$: khi đó $[P_c^{-1} R(u, v) P_c, A] \in \mathfrak{h}_p$ với $A \in \mathfrak{h}_p$.
3. Lấy khung của @exr:lcc-small-square cho liên thông trên $F^*E$, với các tọa độ $(\sigma, \tau) \in [0, 1]^2$. Trong khung đó, $\omega(\partial_\tau) = 0$ và $\omega(\partial_\sigma) = -\int_0^\tau \Omega(\partial_\sigma, \partial_\tau) \, d\tau'$. Khung được mang từ $p$ dọc theo các đường cong, nên trong khung này mỗi giá trị của $\Omega$ là một ánh xạ $P^{-1} R(u, v) P \in \mathfrak{h}_p$. Vậy $\omega(\partial_\sigma) \in \mathfrak{h}_p$. Trên cạnh trên, phép vận chuyển từ $\sigma = 0$ là ma trận $Y(\sigma)$ với $Y' = -\omega(\partial_\sigma) Y$ và $Y(0) = 1$. Theo phần 2 và @prop:lgp-subalgebra, nhóm $H$ tồn tại: nó là lá đi qua $1$ của các mặt phẳng $g \, \mathfrak{h}_p$ (chứng minh đầy đủ có trong [@lee2013]). Nghịch đảo thỏa mãn $(Y^{-1})' = Y^{-1} \omega(\partial_\sigma)$, nên vận tốc của nó nằm trong các mặt phẳng này. Vậy $Y^{-1}$ luôn nằm trong lá $H$, và $Y$ cũng vậy. Các cạnh $\sigma = 0$ và $\sigma = 1$ là các đường cong hằng trong $M$, và khung là hằng dọc theo chúng. Vậy $P_c = Y(1) \in H$.
4. Phần 3 cũng dùng được cho một đường cong trơn từng khúc. Một phép đổi tham số dừng lại ở các góc làm cho đường cong trơn, và $P_c$ không đổi. Ở đây $\mathfrak{h}_p \subseteq \mathfrak{so}(2)$, một không gian có số chiều $1$. Nếu $R = 0$, thì $\operatorname{Hol}_p$ là $\{ 1 \}$. Nếu $R \ne 0$ tại một điểm nào đó, thì $\mathfrak{h}_p = \mathfrak{so}(2)$ và $\operatorname{Hol}_p = \mathrm{SO}(2)$.
:::

::: solution exr:lcc-weyl
1. Đặt $X \langle Y, Z \rangle = \langle \nabla^\varphi_X Y, Z \rangle + \langle Y, \nabla^\varphi_X Z \rangle - 2\varphi(X) \langle Y, Z \rangle$ trong chứng minh của @thm:lcc-levi-civita. Chứng minh vẫn dùng được với $X \langle Y, Z \rangle + 2\varphi(X) \langle Y, Z \rangle$ thay cho $X \langle Y, Z \rangle$. Như trong @exr:lcc-conformal, kết quả là
$$ \nabla^\varphi_X Y = \nabla_X Y + \varphi(X) Y + \varphi(Y) X - \langle X, Y \rangle \varphi^\sharp , $$
trong đó $\varphi^\sharp$ là trường với $\langle \varphi^\sharp, Z \rangle = \varphi(Z)$. Ngược lại, liên thông này có cả hai tính chất.
2. Với $V$ và $W$ song song dọc theo $c$, $\frac{d}{dt} \langle V, W \rangle = -2\varphi(c') \langle V, W \rangle$. Vậy mọi tích trong đều được nhân với $e^{-2\int_c \varphi}$. Các góc không đổi, và các độ dài được nhân với $e^{-\int_c \varphi}$. Ngược lại, giả sử phép vận chuyển của $\nabla'$ nhân $g$ với một hệ số. Theo @prop:lcc-from-transport cho lát cắt $g$ của $T^*M \otimes T^*M$, $\nabla'_X g = \mu(X) \, g$ với một số $\mu(X)$ tại mỗi điểm. Trong một khung trực chuẩn, $\mu(X) = \frac{1}{n} \sum_i (\nabla'_X g)(e_i, e_i)$, nên $\mu$ là một $1$-dạng trơn. Theo phần 1, $\nabla' = \nabla^\varphi$ với $\varphi = -\frac{1}{2} \mu$. Không có $\varphi$ nào khác, vì $\nabla^\varphi g$ xác định $\varphi$.
3. Ta có $\nabla^\varphi_X(e^{2u} g) = (2Xu - 2\varphi(X)) \, e^{2u} g$. Vậy dạng tương ứng là $\varphi - du$, và $d(\varphi - du) = d\varphi$.
4. Nếu $d\varphi = 0$, thì $\varphi = du$ gần mỗi điểm. Theo phần 3, dạng ứng với $e^{2u} g$ bằng $0$. Vậy $\nabla^\varphi$ là liên thông mêtric đối với $e^{2u} g$ và không có độ xoắn. Ngược lại, nếu $\nabla^\varphi$ là liên thông của $e^{2u} g$, thì ở đó $\varphi - du = 0$.
:::

::: solution exr:lcc-ellipsoid
1. Với $300$ bước, hai số khớp nhau đến sáu chữ số thập phân.

| $p$ | Góc | $p$ | Góc |
| --- | --- | --- | --- |
| 0.6 | 0.156850 | 1.6 | 0.907580 |
| 0.8 | 0.267248 | 1.8 | 0.801095 |
| 1.0 | 0.437101 | 2.0 | 0.590360 |
| 1.2 | 0.656210 | 2.2 | 0.380879 |
| 1.4 | 0.847387 | 2.4 | 0.229550 |

2. Góc lớn nhất với $p = 1.6$. Độ cong của ellipsoid lớn nhất tại hai đầu của trục dài nhất, ở $\varphi = \pi/2 = 1.571$ và $\theta = 0$ hoặc $\theta = \pi$. Ở đó $K = 2^2/(1.5^2 \cdot 1^2) = 1.778$. Với tích phân bạn cần thêm lập luận, vì $dA$ cũng thay đổi. Trên ellipsoid này
$$ K \, dA = \frac{\sin\varphi}{3h^3} \, d\varphi \, d\theta , \qquad h^2 = \sin^2\varphi \Big( \frac{\cos^2\theta}{4} + \frac{\sin^2\theta}{2.25} \Big) + \cos^2\varphi . $$
Với mỗi $\theta$, thừa số thứ nhất đối xứng qua $\varphi = \pi/2$ và giảm về cả hai phía, vì $\sin\varphi$ giảm và $h$ tăng. Mười đĩa chỉ khác nhau một phép tịnh tiến theo $\varphi$. Vậy đĩa có $p$ gần $\pi/2$ nhất có góc lớn nhất, và đó là $p = 1.6$.
:::

::: solution exr:lcc-lean
Dùng hai quy tắc sáu lần, luân phiên nhau. Sáu phương trình này cho $S(x, y, z) = -S(x, y, z)$.

```lean
example {V : Type*} [AddCommGroup V] [Module ℝ V] (S : V →ₗ[ℝ] V →ₗ[ℝ] V →ₗ[ℝ] ℝ)
    (h₁ : ∀ x y z, S x y z = S y x z) (h₂ : ∀ x y z, S x y z = -S x z y) : S = 0 := by
  ext x y z
  have a := h₂ x y z
  have b := h₁ x z y
  have c := h₂ z x y
  have d := h₁ z y x
  have e := h₂ y z x
  have f := h₁ y x z
  simp only [LinearMap.zero_apply]
  linarith
```
:::
