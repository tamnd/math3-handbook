---
title: "Lời giải"
source: content/N9-partial-differential-equations/02-transport-characteristics/solutions.md
source_hash: "8ed350b6"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pfo-opening
1. $u = \sin(x + 2t)$. Vận tốc là $-2$, nên sóng di chuyển sang trái.
2. $u = e^{-t}(x - 3t)^2$. Khi đó $u_t = -u - 6e^{-t}(x - 3t)$ và $3u_x = 6e^{-t}(x - 3t)$, nên $u_t + 3u_x + u = 0$.
3. Khói tới khi $x - bt < 0$, tức là sau $t = 3$. Số đo không đổi khi $6 - 2t \le -1$, tức là từ $t = 3.5$ trở đi.
:::

::: answer chk:pfo-flow
1. Dòng là $\varphi_t(x, y) = (x + t, ye^{2t})$, nên $u = g(x - t, ye^{-2t})$.
2. Hàm không đổi trên các đường thẳng có hướng $(2, 3)$. Vậy $u = f(3x - 2y)$ với $f \in C^1(\mathbb{R})$.
3. $\omega(1) = 1$, nên góc quay là $\pi$. Hạt nằm ở $(1, 0)$ tại thời điểm $\pi$ đã xuất phát từ $(-1, 0)$, và $u(1, 0, \pi) = -1$.
:::

::: answer chk:pfo-quasilinear
1. $x' = 1$, $y' = z$, $z' = -z$. Vậy $x = x_0 + s$, $z = z_0 e^{-s}$ và $y = y_0 + z_0(1 - e^{-s})$.
2. Trên $y = 1$ tiếp tuyến là $(1, 0)$ và $a = (1, x)$, với định thức $x$. Dữ kiện là không đặc trưng khi $x \ne 0$. Trên $y = x$ tiếp tuyến là $(1, 1)$ và $a = (x, x)$, nên dữ kiện là đặc trưng tại mọi điểm.
3. $x = \xi + s$, $y = s$, $z' = z^2$, $z(0) = 1$ cho $u = \frac{1}{1 - y}$, với $y < 1$.
:::

::: answer chk:pfo-breaking
1. Với $\arctan$ ta có $F' > 0$ và $T = \infty$. Với $-\arctan$ cực tiểu của $F' = -\frac{1}{1 + x^2}$ là $-1$, nên $T = 1$.
2. Tốc độ $F = (1 + x)^{-2}$ dương, nên các giá trị di chuyển sang phải. Nó giảm, nên các giá trị lớn hơn đuổi kịp các giá trị nhỏ hơn, và biên dạng dốc dần lên.
3. Ở đây $F' = -3x^2$ có cận dưới đúng $-\infty$. Vậy $T = 0$, và phần 2 của @thm:pfo-breaking loại trừ mọi $T' > 0$.
:::

::: answer chk:pfo-continuity
1. $\operatorname{div} b = 3$ và $J_t = e^{3t}$. Vậy $\rho = e^{-3t} \rho_0(e^{-t}x)$.
2. Đạo hàm bằng $\int \rho_t \, dx + \rho b \big|_{\varphi_t(\xi_1)}^{\varphi_t(\xi_2)} = \int \big( \rho_t + (\rho b)_x \big) dx = 0$.
3. Có: $\partial_1 x_2 + \partial_2(-\sin x_1) = 0$.
:::

::: answer chk:pfo-population
1. $u = g(a - t)$ khi $a \ge t$, và $u = 0$ khi $a < t$.
2. $P' = u(0, t) - \mu P = (\beta_0 - \mu)P$, nên $P(t) = P(0)e^{(\beta_0 - \mu)t}$.
3. Nói chung là không. $R_0$ tăng gấp đôi, nhưng với các tốc độ hằng thì $r_0$ đổi từ $\beta_0 - \mu$ thành $2\beta_0 - \mu$.
:::

::: answer chk:pfo-generalized
1. Tại mọi điểm có $x \ne bt$.
2. $\int_0^\infty \int \psi_t \, dx \, dt = -\int \psi(x, 0) \, dx$. Mọi $\psi$ có $\int \psi(x, 0) \, dx \ne 0$ đều cho thấy điều đó.
3. $|g_k(x - bt) - g(x - bt)| \le \sup |g_k - g| \to 0$ với mọi $x$ và $t$.
:::

::: answer chk:pfo-upwind
1. $\lambda = 20\tau \le 1$, nên $0 < \tau \le 0.05$.
2. Sau một bước $U_1 = \frac12$, sau hai bước $U_1 = \frac34$ và $U_2 = \frac14$. Các giá trị với $j \le 0$ vẫn là $1$, các giá trị còn lại vẫn là $0$.
3. Với $\lambda = 1$ lược đồ chép lại giá trị của ô kề bên trái, và gió đi được đúng một ô trong một bước thời gian. Nếu $b(x)$ biến thiên thì $\frac{b(x)\tau}{h} = 1$ không thể đúng tại mọi điểm lưới.
:::

## Lời giải

::: solution exr:pfo-gauss-shift
Theo @prop:pfo-constant, $u = e^{-(x - 3t)^2}$. Tại $t = 2$ cực đại bằng $1$, đạt tại $x = 6$.
:::

::: solution exr:pfo-growth-line
Xuất phát tại $(\xi, 0)$. Khi đó $x = \xi + s$, $y = 2s$ và $z = \xi e^s$. Vậy $s = \frac y2$, $\xi = x - \frac y2$ và $u = (x - \frac y2)e^{y/2}$. Thử lại: $u_x = e^{y/2}$ và $2u_y = -e^{y/2} + u$, có tổng bằng $u$. Dữ kiện là không đặc trưng, và mỗi đường đặc trưng cắt $y = 0$ đúng một lần, nên nghiệm là duy nhất.
:::

::: solution exr:pfo-linear-field
Phương trình $x' = x$ cho các đường cong $(\xi e^t, t)$, chúng tỏa ra xa đường thẳng đứng $x = 0$. Nghiệm là $u = g(xe^{-t})$, theo @thm:pfo-transport. Khi $t \to \infty$ nó dần tới $g(0)$, vì $g$ liên tục: các giá trị gần $0$ được trải ra trên toàn đường thẳng.
:::

::: solution exr:pfo-tanh
Hàm $F' = -\cosh^{-2} x$ có cực tiểu $-1$ tại $0$. Vậy $T = 1$. Vì $g(0) = 0$, nghiệm bị vỡ tại $x = 0$.
:::

::: solution exr:pfo-hyperbolas
1. Các đường đặc trưng $(x_0 e^s, y_0 e^{-s})$ là các nhánh của các hyperbol $xy = \text{const}$. Trong góc phần tư mở, đường đi qua $(x, y)$ cắt đường chéo đúng một lần, tại $(\sqrt{xy}, \sqrt{xy})$. Một nghiệm không đổi trên đường đó, nên $u(x, y) = xy$, và đây đúng là một nghiệm.
2. Cả hai hàm đều có dạng $f(xy)$ với $f$ thuộc lớp $C^1$, cụ thể là $f(p) = p$ và $f(p) = p + \min(p, 0)^2$. Vậy $xu_x - yu_y = xyf' - xyf' = 0$. Trên đường chéo $p = x^2 \ge 0$ và $f(p) = x^2$. Các đường đặc trưng với $xy < 0$ không bao giờ cắt đường chéo, nên dữ kiện không nói gì ở đó. Dữ kiện xác định $u$ ở nơi $xy > 0$, như trong phần 1.
:::

::: solution exr:pfo-source
Số hạng thứ nhất $e^{-ct}g(x - bt)$ thuộc lớp $C^1$ và là nghiệm của phương trình với $f = 0$, theo quy tắc đạo hàm của tích. Với số hạng thứ hai, mở rộng $f$ bằng $f(x, s) = f(x, 0)$ khi $s < 0$. Đặt $G(x, t, s) = e^{-c(t - s)} f(x - b(t - s), s)$. Hàm này liên tục, với các đạo hàm liên tục $\nabla_x G$ và
$$ G_t = -cG - b \cdot \nabla_x G . $$
Ở đây $s$ cố định, nên không cần đạo hàm của $f$ theo biến cuối của nó. Đặt $V(x, t, r) = \int_0^r G(x, t, s) \, ds$. Theo @lem:li-differentiate-under trên các hộp compact, các đạo hàm của $V$ theo $x$ và $t$ là tích phân của các đạo hàm của $G$, và chúng liên tục. Ngoài ra $V_r = G(x, t, r)$ liên tục. Vậy $V$ thuộc lớp $C^1$, và theo quy tắc dây chuyền $v(x, t) = V(x, t, t)$ thuộc lớp $C^1$ với
$$ v_t = G(x, t, t) + \int_0^t G_t \, ds = f(x, t) - cv - b \cdot \nabla v . $$
Vậy $v$ là nghiệm của @eq:pfo-source, và $v(x, 0) = 0$. Tổng của hai số hạng có giá trị ban đầu $g$.
:::

::: solution exr:pfo-quasilinear-line
Hệ $x' = z$, $y' = 1$, $z' = 1$ xuất phát từ điểm $(\xi, \xi, \frac\xi2)$ cho $y = \xi + s$, $z = \frac\xi2 + s$ và $x = \xi + \frac{\xi s}{2} + \frac{s^2}{2}$. Với $s = y - \xi$ ta được $x = \xi + \frac{y(y - \xi)}{2}$, nên $\xi = \frac{2x - y^2}{2 - y}$. Khi đó
$$ u = y - \frac\xi2 = \frac{4y - y^2 - 2x}{2(2 - y)} . $$
Trên $y = x$ biểu thức này bằng $\frac{2x - x^2}{2(2 - x)} = \frac x2$. Tiếp tuyến là $(1, 1)$ và hướng là $(\frac\xi2, 1)$. Chúng song song chỉ khi $\xi = 2$, tại điểm $(2, 2)$. Công thức cho một nghiệm khi $y < 2$, và nó vô nghĩa tại $y = 2$, nên $c = 2$.
:::

::: solution exr:pfo-only-zero
Cố định một vectơ đơn vị $\omega$, và đặt $w(r) = r u(r\omega)$ với $0 \le r \le 1$. Khi đó $w' = u + r\omega \cdot \nabla u(r\omega) = 0$. Vậy $w(r) = w(0) = 0$, và $u(r\omega) = 0$ khi $r > 0$. Do tính liên tục, $u(0) = 0$. Khi bỏ đi tâm, cùng phép tính đó cho $u = \frac{f(\omega)}{r}$ với $f$ thuộc lớp $C^1$ trên đường tròn. Các hàm này thuần nhất bậc $-1$, như trong @ex:pfo-euler với $k = -1$. Chúng không bị chặn gần $0$ trừ khi $f = 0$.
:::

::: solution exr:pfo-square-integral
Theo @thm:pfo-transport, $u(x, t) = g(\varphi_{-t}(x))$. Đổi biến $x = \varphi_t(\xi)$, đây là một song ánh lớp $C^1$ với định thức Jacobi $J_t = 1$ theo @eq:pfo-jacobian:
$$ \int u(x, t)^2 \, dx = \int g(\xi)^2 J_t(\xi) \, d\xi = \int g(\xi)^2 \, d\xi . $$
Các tích phân là hữu hạn, vì $g$ liên tục và có giá compact. Cùng chứng minh đó áp dụng được cho mọi $h$ liên tục với $h(0) = 0$, vì khi đó $h \circ g$ cũng có giá compact. Nếu $h(0) \ne 0$, tích phân trên $\mathbb{R}^n$ không hội tụ.
:::

::: solution exr:pfo-characteristic-data
Cho $e \ne 0$ là một vectơ vuông góc với $a$, và viết các điểm dưới dạng $x = x_0 + sa + re$. Trong tọa độ $(s, r)$ phương trình là $u_s + cu = 0$. Các nghiệm $C^1$ của nó là $u = e^{-cs}w(r)$ với $w \in C^1(\mathbb{R})$ tùy ý. Trên $L$, nơi $r = 0$, ta được $u = e^{-cs}w(0)$. Nếu $g' + cg = 0$ thì $g(s) = e^{-cs}g(0)$. Khi đó mọi $w$ với $w(0) = g(0)$ cho một nghiệm, chẳng hạn $w(r) = g(0) + \kappa r$ với mỗi $\kappa \in \mathbb{R}$. Nếu $g' + cg \ne 0$ tại một điểm nào đó thì $g$ không là bội của $e^{-cs}$, và không có nghiệm nào.
:::

::: solution exr:pfo-cube-root
1. Đạo hàm $\Phi_T' = 1 + Tg'$ bằng $0$ tại $\xi_0$. Vì $g'$ đạt cực tiểu tại đó, $g''(\xi_0) = 0$ và do đó $\Phi_T''(\xi_0) = 0$. Đạo hàm cấp ba là $Tg'''(\xi_0)$. Ta có $\Phi_T' \ge 0$, và nó chỉ bằng $0$ tại các điểm cô lập, nên $\Phi_T$ tăng ngặt. Vì $g$ bị chặn, $\Phi_T$ không bị chặn theo cả hai chiều, và nó là một song ánh.
2. Đặt $x = \Phi_T(\xi)$ và $\eta = \xi - \xi_0$. Khi đó $\Phi_T(\xi_0) = x^*$, và công thức Taylor cho $x - x^* = \frac16 Tg'''(\xi_0) \eta^3 (1 + o(1))$. Ánh xạ ngược của $\Phi_T$ liên tục, nên $\eta \to 0$ khi $x \to x^*$, và $\eta = \big( \frac{6(x - x^*)}{Tg'''(\xi_0)} \big)^{1/3}(1 + o(1))$. Bây giờ $u - g(\xi_0) = g(\xi) - g(\xi_0) = -\frac1T \eta (1 + o(1))$.
3. Với cái bướu, $\xi_0 = \frac{1}{\sqrt3}$, $x^* = \sqrt3$ và $g'' = (6\xi^2 - 2)(1 + \xi^2)^{-3}$. Tại $\xi_0$ thừa số thứ nhất bằng $0$, nên $g'''(\xi_0) = 12\xi_0 (1 + \xi_0^2)^{-3} = \frac{12}{\sqrt3} \cdot \frac{27}{64} = \frac{81}{16\sqrt3}$. Khi đó $Tg'''(\xi_0) = \frac{8}{3\sqrt3} \cdot \frac{81}{16\sqrt3} = \frac92$, và
$$ u(x, T) - \tfrac34 \approx -\tfrac{3\sqrt3}{8} \big( \tfrac43 (x - \sqrt3) \big)^{1/3} . $$
Với hàm sin, $\xi_0 = x^* = \pi$, $T = 1$ và $g'''(\pi) = 1$. Các điểm cực tiểu của $g'$ là các điểm cô lập $\pi + 2\pi k$. Ta được $u \approx -\big( 6(x - \pi) \big)^{1/3}$. Trong cả hai trường hợp tiếp tuyến thẳng đứng, như với một căn bậc ba.
:::

::: solution exr:pfo-two-transports
1. $v_t - cv_x = u_{tt} + cu_{xt} - cu_{tx} - c^2 u_{xx} = 0$, theo @thm:schwarz. Vậy $v(x, t) = v_0(x + ct)$ với $v_0 = v(\cdot, 0) = h + cg'$, hàm này thuộc lớp $C^1$.
2. Theo @prop:pfo-source với hệ số tắt dần $0$ và nguồn $v$,
$$ u(x, t) = g(x - ct) + \int_0^t v_0\big( x - c(t - s) + cs \big) \, ds = g(x - ct) + \frac{1}{2c} \int_{x - ct}^{x + ct} (h + cg') \, dy , $$
với $y = x - ct + 2cs$. Phần chứa $g'$ bằng $\frac12 \big( g(x + ct) - g(x - ct) \big)$, và ta suy ra công thức.
:::

::: solution exr:pfo-population
Phần 3. Đặt $\psi(r) = \int_0^A e^{-ra}\beta(a)S(a) \, da$. Vì $\int \beta > 0$ và $\beta$ liên tục từng khúc, ta có $\beta \ge \delta > 0$ trên một khoảng $[\alpha, \alpha']$ nào đó với $0 < \alpha < \alpha'$, và $S > 0$. Vậy $\psi$ giảm ngặt. Hàm này liên tục, vì hàm dưới dấu tích phân bị chặn khi $r$ chạy trong một khoảng bị chặn (@thm:mct-dominated). Với $r > 0$ ta có $\psi(r) \le \frac{\sup \beta}{r} \to 0$ khi $r \to \infty$. Với $r < 0$ ta có $\psi(r) \ge \delta S(\alpha')(\alpha' - \alpha)e^{-r\alpha} \to \infty$ khi $r \to -\infty$. Vậy $\psi(r) = 1$ có đúng một nghiệm $r_0$. Vì $\psi(0) = R_0$ và $\psi$ giảm, $r_0 > 0$ khi và chỉ khi $R_0 > 1$, và $r_0 = 0$ khi và chỉ khi $R_0 = 1$.

Phần 4. Theo phần 2 và tính tuyến tính, $v = u - c_1 e^{r_0 t}w_0$ là một nghiệm $C^1$ của @eq:pfo-age và @eq:pfo-births, và $v(a, 0) = g - c_1 w_0 \ge 0$. Thay @eq:pfo-age-solution cho $v$ vào @eq:pfo-births. Phần tích phân trên $a \ge t$ chỉ chứa $v(a - t, 0) \ge 0$, nên
$$ D(t) \ge \int_0^t \beta(a)S(a)D(t - a) \, da . $$
Đặt $D^- = \max(-D, 0)$ và $K = \sup \beta$. Vì $D \ge -D^-$ và $S \le 1$, ta được $D(t) \ge -K\int_0^t D^-(s) \, ds$, và do đó $D^-(t) \le K\int_0^t D^-(s) \, ds$. Theo bất đẳng thức Grönwall (@thm:dep-gronwall), $D^- = 0$. Vậy $D \ge 0$, và @eq:pfo-age-solution cho $v \ge 0$. Chặn trên có được bằng cùng lập luận cho $c_2 e^{r_0 t}w_0 - u$.
:::

::: solution exr:pfo-spread
1. Bằng quy nạp theo $k$ và $\binom{k}{m} + \binom{k}{m-1} = \binom{k+1}{m}$, ta có $U_j^k = \sum_m w_m U_{j-m}^0$. Ở đây $U_{j-m}^0 = 1$ đúng khi $m \ge j$. Đẳng thức thứ hai là định lý nhị thức cho $\big( \lambda e^s + 1 - \lambda \big)^k$, nhân với $e^{-k\lambda s}$. Đặt $q = \lambda(1 - \lambda)$. Biểu thức trong ngoặc có khai triển
$$ p(s) = 1 + \tfrac{q}{2}s^2 + \tfrac{q(1 - 2\lambda)}{6}s^3 + \tfrac{q(1 - 3q)}{24}s^4 + \dots , $$
vì $\lambda(1 - \lambda)^4 + (1 - \lambda)\lambda^4 = q(1 - 3q)$. Ở vế trái, hệ số của $\frac{s^2}{2}$ và $\frac{s^4}{24}$ là hai tổng cần tìm. Trong $p(s)^k$ chúng bằng $kq = \sigma^2$ và
$$ kq(1 - 3q) + 24 \tbinom k2 \tfrac{q^2}{4} = 3k^2q^2 + kq(1 - 6q) \le 3\sigma^4 + \sigma^2 . $$
2. Với $j > N$ hiệu bằng $\sum_{m \ge j} w_m$, và với $j \le N$ hiệu bằng $1 - \sum_{m \ge j} w_m = \sum_{m < j} w_m$. Trong tổng theo $j > N$ mỗi $w_m$ với $m > N$ xuất hiện $m - N$ lần. Trong tổng theo $j \le N$ mỗi $w_m$ với $m < N$ xuất hiện $N - m$ lần.
3. Đặt $E_p = \sum_m |m - N|^p w_m$. Theo bất đẳng thức Cauchy-Schwarz với $\sum w_m = 1$ ta có $E_1 \le E_2^{1/2} = \sigma$. Sai số không vượt quá $h\sigma = \sqrt{h^2 k\lambda(1 - \lambda)} = \sqrt{(1 - \lambda)bt_k h}$, vì $k\lambda h = bt_k$. Với chặn dưới, bất đẳng thức Hölder với các số mũ $\frac32$ và $3$ cho
$$ E_2 = \sum_m |m - N|^{2/3} |m - N|^{4/3} w_m \le E_1^{2/3} E_4^{1/3} . $$
Vậy $E_1 \ge E_2^{3/2} E_4^{-1/2} \ge \sigma^3 (3\sigma^4 + \sigma^2)^{-1/2} \ge \frac\sigma2$ khi $\sigma \ge 1$. Tại một thời điểm cố định, sai số có cấp đúng bằng $\sqrt h$.
:::

::: solution exr:pfo-lagrange1779
1. Theo quy tắc dây chuyền $PW_x + QW_y + RW_z = 0$, vì $W_x = G_1\varphi_x + G_2\psi_x$, và tương tự cho các đạo hàm khác. Lấy đạo hàm $W(x, y, u) = 0$: $W_x + W_z u_x = 0$ và $W_y + W_z u_y = 0$. Vậy
$$ W_z (Pu_x + Qu_y) = -PW_x - QW_y = RW_z , $$
và ta chia cho $W_z \ne 0$.
2. Đặt $\Phi(x, y) = \varphi(x, y, u(x, y))$. Khi đó $P\Phi_x + Q\Phi_y = P\varphi_x + Q\varphi_y + (Pu_x + Qu_y)\varphi_z = 0$, tại các điểm $z = u(x, y)$. Điều tương tự đúng cho $\Psi(x, y) = \psi(x, y, u(x, y))$. Vậy ma trận với các hàng $\nabla\Phi$ và $\nabla\Psi$ biến vectơ $(P, Q) \ne 0$ thành $0$, và định thức của nó bằng $0$.
3. Với $\varphi = \frac yx$: $x \cdot (-\frac{y}{x^2}) + y \cdot \frac1x = 0$. Với $\psi = z - xy$: $-xy - xy + 2xy = 0$. Nếu $\psi$ là một hàm $f$ của $\varphi$ thì
$$ u = xy + f\big( \tfrac yx \big) , \qquad f \in C^1(\mathbb{R}) , $$
và phần 1 với $G(p, q) = q - f(p)$, $W_z = 1$, cho thấy đây là một nghiệm. Ngược lại, cho $u$ là một nghiệm $C^1$ khi $x > 0$. Dọc theo một tia $s \mapsto (xe^s, ye^s)$ hàm $u - xy$ không đổi, như trong phần 2. Mỗi tia cắt đường thẳng $x = 1$ đúng một lần, tại $(1, \frac yx)$. Vậy $u(x, y) - xy = f(\frac yx)$ với $f(p) = u(1, p) - p$, hàm này thuộc lớp $C^1$.
:::

::: solution exr:pfo-courant1928
1. Lấy $h_k = \frac{bt}{k\lambda}$, khi đó $\tau = \frac tk$ và $(0, t)$ là điểm lưới với $j = 0$ sau $k$ bước. Giá trị $U_0^k$ chỉ phụ thuộc vào $g(ih_k)$ với $|i| \le k$, tức là vào $g$ trên $[-\frac{bt}{\lambda}, \frac{bt}{\lambda}]$. Vì $\lambda > 1$, điểm $-bt$ nằm ngoài khoảng này. Chọn $g \in C^\infty(\mathbb{R})$ có giá compact, với $g(-bt) = 1$ và $g = 0$ trên khoảng đó. Khi đó $U_0^k = 0$ với mọi $k$, nhưng $u(0, t) = g(-bt) = 1$.
2. Theo @prop:pfo-centered, dữ kiện $\cos\frac{j\pi}{2}$ có cận trên đúng bằng $1$. Sau $k$ bước cận trên đúng ít nhất là $\frac{1}{\sqrt2}(1 + \lambda^2)^{k/2}$, và số này không bị chặn theo $k$.
3. Cho $\varepsilon > 0$. Hàm $g_\varepsilon$ thu được khi làm trơn $g$ thuộc lớp $C^\infty$. Nó thỏa mãn $\sup|g - g_\varepsilon| \le \varepsilon$ nếu hàm làm trơn có giá đủ nhỏ, vì $g$ liên tục đều. Đạo hàm cấp hai của nó là tích chập của hàm bị chặn $g$ với một đạo hàm cấp hai của hàm làm trơn. Vậy nó bị chặn bởi một số $M_\varepsilon$ nào đó. Cho $V_j^k$ là các giá trị của lược đồ ứng với $g_\varepsilon$. Lược đồ là tuyến tính, và theo nguyên lý cực đại $|U_j^k - V_j^k| \le \varepsilon$. Các nghiệm chính xác cũng sai khác nhau không quá $\varepsilon$. Với @eq:pfo-upwind-error cho $g_\varepsilon$,
$$ \sup_j |U_j^k - u(jh, t_k)| \le 2\varepsilon + \tfrac12 bt_{\max} M_\varepsilon h . $$
Đại lượng này nhỏ hơn $3\varepsilon$ với mọi $h$ đủ nhỏ.
:::

::: solution exr:pfo-order
Hàm `Errors` trong `examples/N9/transport` cho các giá trị sau. Hai cột đầu là các sai số lớn nhất cho cái bướu, hai cột cuối là các tổng cho bậc thang.

| $h$ | cái bướu, $\lambda = 0.8$ | cái bướu, $\lambda = 0.5$ | bậc thang, $\lambda = 0.8$ | bậc thang, $\lambda = 0.5$ |
| --- | --- | --- | --- | --- |
| $1/20$ | 0.03775 | 0.08729 | 0.0784 | 0.1254 |
| $1/40$ | 0.01942 | 0.04656 | 0.0559 | 0.0889 |
| $1/80$ | 0.00985 | 0.02410 | 0.0397 | 0.0630 |
| $1/160$ | 0.00496 | 0.01227 | 0.0281 | 0.0446 |
| $1/320$ | 0.00249 | 0.00619 | 0.0199 | 0.0315 |

Với cái bướu, thừa số dần tới $2$, ứng với cấp $1$ của @thm:pfo-upwind. Với bậc thang, thừa số gần $\sqrt2 = 1.414$, ứng với cấp $\frac12$ của @exr:pfo-spread. Số Courant nhỏ hơn cho sai số lớn hơn, đúng như thừa số $1 - \lambda$ trong cả hai chặn dự báo.
:::

::: solution exr:pfo-lean
Tính khả vi của $g$ là đủ, vì ta chỉ cần quy tắc dây chuyền tại một điểm.

```lean
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Comp
import Mathlib.Analysis.Calculus.Deriv.Mul

example (g : ℝ → ℝ) (b x t : ℝ) (hg : Differentiable ℝ g) :
    deriv (fun s => g (x - b * s)) t + b * deriv (fun y => g (y - b * t)) x = 0 := by
  have h := (hg (x - b * t)).hasDerivAt
  have h1 : HasDerivAt (fun s => g (x - b * s)) (deriv g (x - b * t) * (-(b * 1))) t :=
    h.comp t (((hasDerivAt_id t).const_mul b).const_sub x)
  have h2 : HasDerivAt (fun y => g (y - b * t)) (deriv g (x - b * t) * 1) x :=
    h.comp x ((hasDerivAt_id x).sub_const (b * t))
  rw [h1.deriv, h2.deriv]
  ring
```

Mã đã được kiểm tra với Lean 4.36.0 và Mathlib.
:::
