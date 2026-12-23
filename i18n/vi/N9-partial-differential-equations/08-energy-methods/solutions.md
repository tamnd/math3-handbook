---
title: "Lời giải"
source: content/N9-partial-differential-equations/08-energy-methods/solutions.md
source_hash: "ca58c0d9"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pne-opening
1. Chẳng hạn $\partial_\nu w = -a w$ với $a \ge 0$, hoặc $w = 0$ trên một phần của $\partial U$ và $\partial_\nu w = 0$ trên phần còn lại.
2. Đạo hàm đó bằng $-\int_U |\nabla w|^2 \, dx - \int_U w^2 \, dx$, nên năng lượng giảm nhanh hơn so với trường hợp nhiệt.
3. Ở đây $|\nabla w|^2 = x^2 + y^2 = r^2$, và vế trái bằng $2\pi \int_0^1 r^3 \, dr = \frac\pi2$. Khi $r = 1$ ta có $w = \frac12 \sin 2\theta$ và $\partial_\nu w = 2w$. Vế phải bằng $\int_0^{2\pi} \frac12 \sin^2 2\theta \, d\theta = \frac\pi2$.
:::

::: answer chk:pne-laplace
1. Hai, mỗi đĩa một hàm.
2. Đó là hàm điều hòa $u = x$, với $D(u) = 1$. Với $v = x^2$ ta có $D(v) = \frac43$ và $D(v - u) = \int_0^1 (2x - 1)^2 \, dx = \frac13$. Quả thật $\frac43 = 1 + \frac13$.
3. Theo @eq:pne-pythagoras, $\int_U |\nabla v - \nabla u|^2 \, dx = D(v) - D(u) \le \varepsilon$. Các gradient gần nhau theo trung bình bình phương.
:::

::: answer chk:pne-counterexample
1. Tích phân bằng $\pi \sum_k 2^k 2^{-2sk}$, và nó hữu hạn khi và chỉ khi $s > \frac12$.
2. Nghiệm là $u = \frac12 x(1 - x)$. Theo phần 1 của định lý, $D(u) = \int_0^1 u \, dx = \frac{1}{12}$, nên $J(u) = \frac{1}{24} - \frac{1}{12} = -\frac{1}{24}$.
3. Trong phần 1, ở định lý Riesz-Fréchet. Trong một không gian không đầy đủ, một phiếm hàm bị chặn không nhất thiết có dạng $D(u, \cdot)$.
:::

::: answer chk:pne-waves
1. Năng lượng bằng $\frac12 \int_0^\pi (g'^2 + h^2) \, dx = \frac12 \big( 4 \cdot \frac\pi2 + \frac\pi2 \big) = \frac{5\pi}{4}$.
2. Đó là $E + \frac12 \kappa \int_{\partial U} u^2 \, dS$, vì $E' = -\kappa \int_{\partial U} u \, u_t \, dS$. Phần thêm vào là năng lượng của lò xo.
3. Không, trừ khi $u = 0$ tại mọi thời điểm. Ở trạng thái nghỉ với $u = 0$, năng lượng bằng $0$, và nó là hằng số.
:::

::: answer chk:pne-cone
1. Tốc độ là $2$, nên chúng phải trùng nhau trên hình tròn đóng tâm $0$ bán kính $6$.
2. Cho $u = F(x + t) + G(x - t)$. Hàm dưới dấu tích phân là $(u_t - u_x)^2 = 4G'(x - t)^2$ tại đầu phải và $(u_t + u_x)^2 = 4F'(x + t)^2$ tại đầu trái. Tại đầu phải $x - t = x_0 + t_0 - 2t$, và đại lượng này chạy khắp $(x_0 - t_0, x_0 + t_0)$. Vậy $G$ là hằng số ở đó, và tương tự với $F$. Đây là mọi đối số xuất hiện trong nón.
3. Giá trị đó bằng $5$. Hằng số $5$ là một nghiệm có cùng dữ kiện trên hình cầu này.
:::

::: answer chk:pne-heat
1. Ta có $\lambda_1 = \frac{3\pi^2}{a^2}$, nên tốc độ là $\frac{6\pi^2}{a^2}$. Với cạnh $2a$, tốc độ bằng một phần tư giá trị này.
2. Ta có $\frac{d}{dt} \lVert u \rVert^2 = -2D(u) + 6 \lVert u \rVert^2 \le -2(\lambda_1 - 3) \lVert u \rVert^2$. Vậy phương pháp có tác dụng khi $\lambda_1 > 3$.
3. Ở bước cuối: $D(s) \ge D(t)$ khi $\varepsilon \le s \le t$.
:::

::: answer chk:pne-backward
1. Ta có $y = \frac12 e^{-2\pi^2 t}$, $y' = -\pi^2 e^{-2\pi^2 t}$ và $y'' = 2\pi^4 e^{-2\pi^2 t}$. Vậy $(y')^2 = \pi^4 e^{-4\pi^2 t} = y \, y''$, xảy ra dấu bằng.
2. Có. Khi đó $\partial_\nu w = 0$ trên $\partial U$, và mọi tích phân trên biên lại bằng $0$.
3. Cận là $\delta^{t}$. Tại $t = \frac12$ cận bằng $10^{-3}$, và tại $t = \frac{1}{10}$ cận bằng $10^{-0.6} = 0.25$.
:::

::: answer chk:pne-damping
1. Ta có $\lambda_1 = 2\pi^2$, nên $a = 2\sqrt2 \, \pi = 8.89$, và đây cũng là tốc độ tốt nhất (không đạt được, vì nghiệm là nghiệm kép).
2. Hàm này là phần thực của $e^{-zt} \sin \pi x$ với $z = \beta + i\omega$ và $z^2 - 3z + \pi^2 = 0$. Vậy $\beta = \frac32$ và $\omega = \sqrt{\pi^2 - \frac94} = 2.760$. Vì $3 < 2\pi$, tốc độ là $3$.
3. Tại $t = 0$, toàn bộ năng lượng $\frac12 \int h^2$ là động năng. Tại $t = R$, mỗi nửa bằng $\frac14 \int h^2$.
:::

::: answer chk:pne-schemes
1. Tích đó là $\lVert U^{k+1} - U^k \rVert^2 = -\frac\mu2 \langle D(U^{k+1} + U^k), D(U^{k+1} - U^k) \rangle = \frac\mu2 \big( \lVert DU^k \rVert^2 - \lVert DU^{k+1} \rVert^2 \big)$, và nó không nhỏ hơn $0$.
2. Ta có $s = \sin^2 \frac{19\pi}{40} = 0.99384$, nên thừa số là $\frac{1 - 19.877}{1 + 19.877} = -0.904$.
3. Với $V = U_1^k$ và $W = U_1^{k+1}$, năng lượng là $\frac{\delta}{2\tau^2} \big( (W - V)^2 + 2\lambda^2 VW \big) = \frac{\delta}{2\tau^2} \big( V^2 + W^2 - 2(1 - \lambda^2) VW \big)$. Biểu thức này dương khi và chỉ khi $|1 - \lambda^2| < 1$, tức là khi $\lambda < \sqrt2$. Trên một lưới mịn, cận này tiến gần tới $1$.
:::

::: answer chk:pne-n11-link
1. Đúng. Với $0 < x < 1$ ta có $u(x)^2 = \big( \int_0^x u' \, ds \big)^2 \le \int_0^1 u'^2 \, ds$.
2. Bất đẳng thức $B(v, v) \ge a_0 D(v)$ cần $a_0 > 0$. Với $A = 0$ và $f \ne 0$ thì không có nghiệm.
:::

## Bài tập

::: solution exr:pne-sine-energy
Động năng bằng $\frac12 \int_0^\pi \sin^2 x \sin^2 t \, dx = \frac\pi4 \sin^2 t$, và thế năng bằng $\frac12 \int_0^\pi \cos^2 x \cos^2 t \, dx = \frac\pi4 \cos^2 t$. Tổng bằng $\frac\pi4$. Toàn bộ năng lượng là động năng khi $\cos t = 0$, lúc dây thẳng.
:::

::: solution exr:pne-insulated
Ta có $m' = \int_0^1 u_{xx} \, dx = u_x(1, t) - u_x(0, t) = 0$. Hàm $w = u - m$ là nghiệm của cùng bài toán, và theo @eq:pne-heat-energy, $\frac{d}{dt} \frac12 \int_0^1 w^2 \, dx = -\int_0^1 w_x^2 \, dx \le 0$. Hiệu của hai nghiệm có cùng giá trị ban đầu là nghiệm của bài toán với giá trị ban đầu $0$, nên $m = 0$ và $\int_0^1 w^2 \, dx \le 0$. Do đó tích phân này bằng $0$.
:::

::: solution exr:pne-saddle
Ta có $|\nabla u|^2 = 4(x^2 + y^2)$, nên $D(u) = 2\pi \int_0^1 4r^3 \, dr = 2\pi$. Trên đường tròn $x^2 = 1 - y^2$, nên $v = 1 - 2y^2$ có cùng giá trị biên. Ta có $D(v) = 16 \int y^2 = 16 \cdot \frac\pi4 = 4\pi$. Cuối cùng, $v - u = 1 - x^2 - y^2$ có $D(v - u) = 2\pi$, và $4\pi = 2\pi + 2\pi$.
:::

::: solution exr:pne-neumann-condition
Theo định lý divergence, $-\int_U f \, dx = \int_U \Delta u \, dx = \int_{\partial U} \partial_\nu u \, dS = \int_{\partial U} b \, dS$. Ở trạng thái cân bằng, nhiệt sinh ra trong $U$ và nhiệt chảy vào qua $\partial U$ có tổng bằng $0$.
:::

::: solution exr:pne-robin
Hiệu $w$ có $\Delta w = 0$ và $\partial_\nu w = -aw$ trên $\partial U$. Theo @eq:pne-laplace-energy, $\int_U |\nabla w|^2 \, dx = -\int_{\partial U} a w^2 \, dS \le 0$. Vậy cả hai tích phân bằng $0$, và $w$ là một hằng số $c$, vì $U$ liên thông. Khi đó $c^2 \int_{\partial U} a \, dS = 0$. Tích phân này dương, vì $a \ge 0$ liên tục và không đồng nhất bằng $0$. Vậy $c = 0$. Nếu $U$ có một thành phần liên thông mà trên biên của nó $a = 0$ thì ta có thể cộng thêm một hằng số ở đó.
:::

::: solution exr:pne-klein-gordon
Đặt $E = \frac12 \int_U (u_t^2 + |\nabla u|^2 + u^2) \, dx$. Nếu $u_t = 0$ trên $\partial U$ thì theo @eq:pne-by-ut, $E' = \int_U u_t (u_{tt} - \Delta u + u) \, dx = 0$. Hiệu của hai nghiệm có cùng dữ kiện có $E = 0$ tại $t = 0$, nên $E = 0$ với mọi $t$. Số hạng $u^2$ cho ngay rằng hiệu đó bằng $0$.
:::

::: solution exr:pne-heat-decay
Đặt $y(t) = \lVert u(\cdot, t) \rVert^2$ và $D(t) = D(u(\cdot, t))$. Khi $t > 0$, @eq:pne-heat-energy cho $y' = -2D$. Hàm $u(\cdot, t)$ thuộc lớp $C^2$ trên $\bar U$ và bằng $0$ trên $\partial U$, nên nó thuộc $V(U)$ theo @prop:psv-classical. Gọi $c_k$ là các hệ số của nó theo các hàm riêng $\varphi_k$. Khi đó $D = \sum \lambda_k c_k^2 \ge \lambda_1 y$ theo @thm:psv-eigenfunctions. Vậy $(e^{2\lambda_1 t} y)' \le 0$ trên $(0, T]$. Vì $u$ liên tục trên tập compact $\bar U \times [0, T]$, hàm $y$ liên tục tại $0$ với $y(0) = \lVert g \rVert^2$. Điều này cho cận thứ nhất.

Khi $t > 0$ ta có $u_t = 0$ trên $\partial U$. Theo @eq:pne-by-ut, $D' = -2 \int_U u_t \, \Delta u \, dx = -2 \int_U u_t^2 \, dx \le 0$. Với $0 < \varepsilon < t$, điều này cho @eq:pne-heat-balance, nên $2(t - \varepsilon) D(t) \le y(\varepsilon) \le \lVert g \rVert^2$. Cho $\varepsilon \to 0$.
:::

::: solution exr:pne-density
Đặt $E = \frac12 \int_0^L (\rho u_t^2 + u_x^2) \, dx$. Khi đó $E' = \int_0^L (u_t u_{xx} + u_x u_{xt}) \, dx = [u_t u_x]_0^L = 0$. Hiệu $w$ của hai nghiệm có cùng dữ kiện có $E = 0$. Vậy $w_t = 0$, và $w = 0$. Mật độ không nhỏ hơn $\rho_0 = \min \rho > 0$, nên $\int_0^L u_t^2 \, dx \le \frac{2E(0)}{\rho_0}$. Vì $u(0, t) = 0$, ta có $|u(x, t)| \le \int_0^L |u_x| \, dx \le \sqrt{2L \, E(0)}$.
:::

::: solution exr:pne-source
Đặt $\varphi = v - u$, nên $\varphi = 0$ trên $\partial U$. Như trong chứng minh của @thm:pne-dirichlet, $\int_U \nabla u \cdot \nabla\varphi \, dx = -\int_U \varphi \, \Delta u \, dx = \int_U f \varphi \, dx$. Vậy $J(u + \varphi) = J(u) + \int_U \nabla u \cdot \nabla\varphi \, dx - \int_U f\varphi \, dx + \frac12 D(\varphi) = J(u) + \frac12 D(\varphi)$.
:::

::: solution exr:pne-equipartition
Đặt $H(x) = \int_{-R}^x h \, ds$, $F = \frac12 (g + H)$ và $G = \frac12 (g - H)$. Công thức d'Alembert là $u = F(x + t) + G(x - t)$. Theo @cor:pne-support, $u$ bằng $0$ khi $|x| > R + t$, nên các tích phân hữu hạn. Ta có
$$ u_x^2 - u_t^2 = (F' + G')^2 - (F' - G')^2 = 4 F'(x + t) \, G'(x - t) . $$
Vì $F'$ và $G'$ bằng $0$ bên ngoài $(-R, R)$, tích này bằng $0$ trừ khi $|x + t| < R$ và $|x - t| < R$. Khi đó $2t = (x + t) - (x - t) < 2R$. Vậy với $t \ge R$, tích này bằng $0$ với mọi $x$, và hai tích phân bằng nhau. Tổng của chúng bằng $2E$, một hằng số.

Khi $h = 0$, hiệu của hai nửa là $\frac12 \int g'(x + t) \, g'(x - t) \, dx$. Cho $0 < s < R$, và cho $g$ gồm hai bướu hẹp giống nhau với tâm $\pm s$. Tại $t = s$, hiệu này bằng $\frac12 \int \psi'^2 \, dx > 0$, trong đó $\psi$ là một bướu, nếu các bướu hẹp hơn $s$. Vì $s$ có thể gần $R$, không có thời điểm nhỏ hơn nào đúng với mọi dữ kiện.
:::

::: solution exr:pne-cubic
*Phần 1.* Đặt $q = \frac12 u_t^2 + \frac12 |\nabla u|^2 + \frac14 u^4$. Khi đó $q_t = u_t (\Delta u - u^3) + \nabla u \cdot \nabla u_t + u^3 u_t = \operatorname{div}(u_t \nabla u)$. Như trong chứng minh của @thm:pne-cone, đạo hàm bằng $-\int_{\partial B} (q - u_t \, \partial_\nu u) \, dS$ với $B = B_{t_0 - t}$, và nó không lớn hơn $0$ theo @eq:pne-flux và $u^4 \ge 0$.

*Phần 2.* Đặt $w = u - \tilde u$. Khi đó $w_{tt} = \Delta w - pw$ với $p = u^2 + u\tilde u + \tilde u^2$, và $0 \le p \le M$ trong nón. Đặt $e(t) = \frac12 \int_{B_{t_0 - t}} (w_t^2 + |\nabla w|^2 + w^2) \, dx$. Như trước, các số hạng trên mép không lớn hơn $0$, nên với $0 < t < t_0$
$$ e'(t) \le \int_{B_{t_0 - t}} (1 - p) \, w \, w_t \, dx \le (1 + M) \int_{B_{t_0 - t}} |w \, w_t| \, dx \le (1 + M) \, e(t) . $$
Vậy $e^{-(1 + M)t} e(t)$ không tăng. Nó bằng $0$ tại $t = 0$, nên $e = 0$, và $w = 0$ trong nón.
:::

::: solution exr:pne-damped
Đặt $z = u_t + \beta u$. Phương trình cho $z_t = \Delta u - (a - \beta) u_t = \Delta u - (a - \beta) z + \gamma u$. Ngoài ra $z = 0$ trên $\partial U$, và $u_t = z - \beta u$. Vậy
$$ \frac{d}{dt} \, \tfrac12 \lVert z \rVert^2 = -\int_U \nabla z \cdot \nabla u \, dx - (a - \beta) \lVert z \rVert^2 + \gamma \langle z, u \rangle , $$
$$ \frac{d}{dt} \, \tfrac12 \big( D(u) - \gamma \lVert u \rVert^2 \big) = \int_U \nabla u \cdot \nabla z \, dx - \beta D(u) - \gamma \langle u, z \rangle + \beta\gamma \lVert u \rVert^2 . $$
Tổng là $F' = -(a - \beta) \lVert z \rVert^2 - \beta D(u) + \beta\gamma \lVert u \rVert^2 = -2\beta F - (a - 2\beta) \lVert z \rVert^2 \le -2\beta F$. Vậy $F(t) \le e^{-2\beta t} F(0)$.

Bây giờ ta so sánh. Với mỗi $t$ ta có $u \in V(U)$ theo @prop:psv-classical, nên $\lambda_1 \lVert u \rVert^2 \le D(u)$ như trong lời giải của @exr:pne-heat-decay. Đặt $\theta = 1 - \frac{\gamma}{\lambda_1} \in (0, 1)$. Khi đó $F \ge \frac12 \lVert z \rVert^2 + \frac\theta2 D(u)$. Từ $\beta \le a - \beta$ ta được $\beta^2 \le \gamma < \lambda_1$. Vậy $\lVert u_t \rVert^2 \le 2 \lVert z \rVert^2 + 2\beta^2 \lVert u \rVert^2 \le 2 \lVert z \rVert^2 + 2D(u)$, và
$$ E \le \lVert z \rVert^2 + \tfrac32 D(u) \le \tfrac3\theta F . $$
Mặt khác $\frac12 \lVert z \rVert^2 \le \lVert u_t \rVert^2 + \beta^2 \lVert u \rVert^2$ và $\beta^2 - \frac\gamma2 \le \frac{\beta^2}{2} \le \frac{\lambda_1}{2}$. Vậy $F \le \lVert u_t \rVert^2 + \frac12 D(u) + \frac12 D(u) = 2E$. Kết hợp lại, $E(t) \le \frac3\theta F(t) \le \frac3\theta e^{-2\beta t} F(0) \le \frac6\theta e^{-2\beta t} E(0)$.
:::

::: solution exr:pne-caccioppoli
*Phần 1.* Trường $\eta^2 u \nabla u$ bằng $0$ gần biên của $B(x_0, 2R)$, và divergence của nó là $\eta^2 |\nabla u|^2 + 2\eta u \nabla u \cdot \nabla\eta$. Tích phân của divergence bằng $0$, nên
$$ \int \eta^2 |\nabla u|^2 \, dx = -2 \int \eta u \nabla u \cdot \nabla\eta \, dx \le \frac12 \int \eta^2 |\nabla u|^2 \, dx + 2 \int u^2 |\nabla\eta|^2 \, dx . $$
Do đó $\int \eta^2 |\nabla u|^2 \, dx \le 4 \int u^2 |\nabla\eta|^2 \, dx \le \frac{16}{R^2} \int_{B(x_0, 2R)} u^2 \, dx$.

*Phần 2.* Giả sử $|u| \le M$. Mọi đạo hàm của $u$ đều điều hòa. Cho $v$ là một đạo hàm cấp $k$ của $u$. Áp dụng phần 1 cho các đạo hàm cấp $k - 1, \dots, 0$ với các bán kính $R, 2R, \dots, 2^{k-1}R$. Điều này cho
$$ \int_{B(0, R)} v^2 \, dx \le \frac{16^k}{R^{2k}} \int_{B(0, 2^k R)} u^2 \, dx \le 16^k \, M^2 \omega_n 2^{kn} R^{n - 2k} . $$
Khi $2k > n$, vế phải dần tới $0$ khi $R \to \infty$, nên $v = 0$. Mọi đạo hàm cấp $k$ đều bằng $0$, và $u$ là một đa thức. Một đa thức bị chặn là hằng số trên mỗi đường thẳng, nên $u$ là hằng số.
:::

::: solution exr:pne-maxwell
Đặt $q = \frac12 (|E|^2 + |B|^2)$. Khi đó $q_t = E \cdot \operatorname{curl} B - B \cdot \operatorname{curl} E = -\operatorname{div}(E \times B)$. Như trong chứng minh của @thm:pne-cone, tích phân $e(t)$ của $q$ trên $B_{t_0 - t}$ có đạo hàm $-\int_{\partial B_{t_0 - t}} \big( q + (E \times B) \cdot \nu \big) \, dS$. Vì $|E \times B| \le |E| |B| \le q$, ta được $e' \le 0$. Từ $e(0) = 0$ và $e \ge 0$ ta được $e = 0$. Vậy $E = B = 0$ trong nón. Không cần dùng các phương trình $\operatorname{div} E = \operatorname{div} B = 0$.
:::

::: solution exr:pne-weierstrass
*Phần 1.* Đặt $A = \arctan \frac1\varepsilon$. Khi đó $v_\varepsilon(-1) = 0$, $v_\varepsilon(1) = 1$ và $v_\varepsilon' = \frac{1}{2A} \cdot \frac{\varepsilon}{x^2 + \varepsilon^2}$. Với $x^2 \le x^2 + \varepsilon^2$
$$ J(v_\varepsilon) \le \frac{1}{4A^2} \int_{-1}^1 \frac{\varepsilon^2}{x^2 + \varepsilon^2} \, dx = \frac{2 \varepsilon A}{4A^2} = \frac{\varepsilon}{2A} \le \frac{2\varepsilon}{\pi} , $$
vì $A \ge \frac\pi4$. Nếu $J(v) = 0$ thì $v' = 0$ khi $x \ne 0$, và do tính liên tục, điều đó đúng ở mọi nơi. Khi đó $v$ là hằng số, trái với $v(-1) \ne v(1)$.

*Phần 2.* Hiệu bằng $\int_0^l \int_0^{l'} W_y \, dy \, dx$. Từ $\big( |W_y| - \frac12 \big)^2 \ge 0$ ta được $|W_y| \le W_y^2 + \frac14$. Lấy tích phân trên hình chữ nhật, và dùng $\iint W_y^2 \le D$.

*Phần 3.* Trung bình $\frac12 (v_j + v_k)$ thuộc $\mathcal{A}$, nên tích phân Dirichlet của nó không nhỏ hơn $d$. Theo đẳng thức hình bình hành cho dạng $\int \nabla v \cdot \nabla w \, dx$
$$ D(v_j - v_k) = 2D(v_j) + 2D(v_k) - 4D\big( \tfrac12 (v_j + v_k) \big) \le 2D(v_j) + 2D(v_k) - 4d \to 0 . $$
Vậy các gradient tạo thành một dãy Cauchy theo trung bình bình phương. Lớp $\mathcal{A}$ không đầy đủ, và ta phải tìm giới hạn ở nơi khác. Hilbert tìm ra nó bằng các tích phân trên hình chữ nhật. Giới hạn của các hiệu $v_j - v_1$ thuộc không gian $V(U)$ theo chính định nghĩa của không gian này.
:::

::: solution exr:pne-friedrichs-lewy
*Phần 1.* Ta có $2u_t (u_{tt} - u_{xx}) = (u_t^2 + u_x^2)_t - (2u_t u_x)_x$. Miền $G$ nằm giữa đồ thị của $\varphi$ và đồ thị của $t_1 - |x - x_1|$, và vì $|\varphi'| < 1$, mỗi đường thẳng qua $P$ cắt đồ thị đúng một lần. Theo định lý Green (@thm:green-general), với pháp tuyến hướng ra ngoài $(\nu_x, \nu_t)$,
$$ 0 = \int_{\partial G} \big( (u_t^2 + u_x^2) \, \nu_t - 2u_t u_x \, \nu_x \big) \, dS . $$
Trên đồ thị $u = 0$, nên đạo hàm của $u$ dọc theo đồ thị là $u_x + \varphi' u_t = 0$. Cùng với $u_t = 0$, ta được $u_x = 0$, và phần này của tích phân bằng $0$. Trên đường thẳng bên trái, pháp tuyến là $\frac{1}{\sqrt2} (-1, 1)$ và hàm dưới dấu tích phân là $\frac{1}{\sqrt2} (u_t + u_x)^2$. Trên đường thẳng bên phải, hàm đó là $\frac{1}{\sqrt2} (u_t - u_x)^2$. Vậy $u_t + u_x = 0$ trên đường thẳng bên trái. Đây là đạo hàm của $u$ theo hướng $(1, 1)$ của đường thẳng đó. Vậy $u$ là hằng số trên đường thẳng này, và $u(P) = 0$.

*Phần 2.* Đặt $I_t = (x_0 - t_0 + t, x_0 + t_0 - t)$ và $e(t) = \frac12 \int_{I_t} (u_t^2 + u_x^2 + u^2) \, dx$. Như trong @exr:pne-cubic, các số hạng tại hai đầu không lớn hơn $0$. Gọi $M$ là một cận trên của $|\alpha|$, $|\beta|$ và $|\gamma|$. Khi đó
$$ e'(t) \le \int_{I_t} u_t \, (\alpha u_t + \beta u_x + \gamma u + u) \, dx \le (3M + 1) \int_{I_t} (u_t^2 + u_x^2 + u^2) \, dx = (6M + 2) \, e(t) . $$
Vì $e(0) = 0$, suy ra $e = 0$, và $u = 0$ trong tam giác.
:::

::: solution exr:pne-leapfrog-energy
Hãy tính bằng `Energies` trong `examples/N9/energy`. Với $\lambda = 0.9$ năng lượng bằng $2.637867$, và với $\lambda = 1$ nó bằng $2.631111$. Trong $10^5$ bước, cả hai thay đổi ít hơn $10^{-12}$. Với $\lambda = 1.05$ năng lượng bằng $2.627467$ và không đổi tới sai số $10^{-7}$ trong $20$ bước. Sau $40$ bước, chương trình cho năng lượng khoảng $-330$. Giá trị này là sai số làm tròn, nên một thứ tự phép tính khác sẽ cho một giá trị khác. Chẳng bao lâu, các con số trở nên quá lớn đối với máy tính. Năng lượng của các hàng chính xác là hằng số. Nhưng ở đây nó là hiệu của những số lớn, vì các hàng tăng, và sai số làm tròn trong những số này lớn hơn năng lượng. Một năng lượng không đổi chỉ kiểm soát được các hàng khi nó dương.
:::

::: solution exr:pne-lean-energy
Hàm này không tăng trên $[0, \infty)$, vì đạo hàm của nó không lớn hơn $0$ ở phần trong. Vậy $E(t) \le E(0) = 0$.

```lean
import Mathlib.Analysis.Calculus.Deriv.MeanValue

open Set

theorem energy_zero {E : ℝ → ℝ} (hd : Differentiable ℝ E)
    (h0 : E 0 = 0) (hpos : ∀ t, 0 ≤ E t) (h' : ∀ t, 0 < t → deriv E t ≤ 0) :
    ∀ t, 0 ≤ t → E t = 0 := by
  have hanti : AntitoneOn E (Ici 0) :=
    antitoneOn_of_deriv_nonpos (convex_Ici 0) hd.continuous.continuousOn
      hd.differentiableOn fun t ht => h' t (by simpa using ht)
  intro t ht
  have h1 : E t ≤ E 0 := hanti self_mem_Ici ht ht
  exact le_antisymm (h0 ▸ h1) (hpos t)
```
:::
