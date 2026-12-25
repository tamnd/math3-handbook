---
title: "Lời giải"
source: content/N9-partial-differential-equations/06-wave-equation/solutions.md
source_hash: "c2cff165"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pwv-opening
1. Tốc độ $c = \sqrt{\tau/\rho}$ tăng gấp đôi, và chu kỳ $\frac{2L}{c}$ giảm một nửa.
2. Hai hàm đầu. Với $(x - ct)^3$ đây là @eq:pwv-two-waves, và với $x^2 + c^2t^2$ cả hai vế đều bằng $2c^2$. Với $\sin x \sin t$ ta có $u_{tt} = -u$ và $c^2 u_{xx} = -c^2 u$, nên nó chỉ là nghiệm khi $c = 1$.
3. Ta có $u(x, t) = v(x, ct) = ct$, với $h = c$.
:::

::: answer chk:pwv-dalembert
1. Ta có $\frac12 \big( (x + 2t)^2 + (x - 2t)^2 \big) = x^2 + 4t^2$ và $\frac14 \int_{x - 2t}^{x + 2t} y \, dy = \frac18 \big( (x + 2t)^2 - (x - 2t)^2 \big) = xt$. Vậy $u = x^2 + 4t^2 + xt$. Kiểm tra lại: ta có $u_{tt} = 8 = 4u_{xx}$, $u(x, 0) = x^2$ và $u_t(x, 0) = x$.
2. Với $h = 0$, điều đó chỉ xảy ra khi $10 - t \in [-1, 1]$, tức là khi $9 \le t \le 11$. Với $h \ne 0$, nó chỉ có thể chuyển động trong cùng khoảng thời gian đó, vì với $t \ge 11$ tích phân của $h$ là hằng số. Nhưng nó có thể dừng lại ở một độ cao khác $0$.
3. Theo @eq:pwv-stability, nhiều nhất là $0.01 + 5 \cdot 0.02 = 0.11$.
:::

::: answer chk:pwv-reflection
1. Ta có $h(0) = 1 \ne 0$. Hai điều kiện kia thỏa mãn, vì $g(0) = 0$ và $g''(0) = 0$. Nếu $u(0, t) = 0$ với mọi $t \ge 0$ thì $u_t(0, 0) = 0$, và giá trị này phải bằng $h(0)$.
2. Ta có $\tilde g(\frac38) = \frac43 \cdot \frac58 = \frac56$ và $\tilde g(\frac18) = \frac12$. Vậy $u = \frac12 \big( \frac56 + \frac12 \big) = \frac23$.
3. Thời điểm đó là $t = \frac Lc$. Khi đó khoảng $[x - L, x + L]$ là một chu kỳ đầy đủ của hàm lẻ $\tilde h$, và tích phân của nó trên khoảng này bằng $0$.
:::

::: answer chk:pwv-spherical-means
1. Trung bình của $|x + rz|^2 = |x|^2 + 2r \, x \cdot z + r^2$ là $M = |x|^2 + r^2$. Khi đó $\Delta_x M = 2n$, và $M_{rr} + \frac{n-1}{r} M_r = 2 + 2(n - 1) = 2n$.
2. Nó là trung bình của $\nabla w(x) \cdot z$ theo mọi hướng $z$, và các giá trị tại $z$ và $-z$ triệt tiêu nhau.
3. Một trung bình của $u(\cdot, t)$ bị chặn khi $r \to 0$. Vậy $F(r - t) = rM \to 0$ khi $r \to 0$, và $F(-t) = 0$ với mỗi $t \in [0, T]$.
:::

::: answer chk:pwv-kirchhoff
1. Ta có $M_h(x, t) = |x|^2 + t^2$, nên $u = t|x|^2 + t^3$. Khi đó $u_{tt} = 6t = \Delta u$, $u(x, 0) = 0$ và $u_t(x, 0) = |x|^2$.
2. Theo Bước 1, $\partial_t^2 N_g = \Delta_x N_g$. Tại $t = 0$ hàm $N_g(\cdot, 0)$ bằng $0$ với mọi $x$, nên Laplacian của nó bằng $0$.
3. Với $t < 1$ toàn bộ mặt cầu nằm trong hình cầu, và $u(0, t) = t$. Với $t > 1$ mặt cầu nằm bên ngoài, và $u(0, t) = 0$. Hàm này không liên tục tại $x = 0$, $t = 1$, và liên tục tại mọi điểm khác.
:::

::: answer chk:pwv-poisson
1. Trong tọa độ cực, $\frac{1}{2\pi} \int_0^t \frac{2\pi r}{\sqrt{t^2 - r^2}} \, dr = \big[ -\sqrt{t^2 - r^2} \, \big]_0^t = t$.
2. Chỉ khi $5 < t < 9$, theo phần 1 của @prop:pwv-huygens.
3. Không. Màng rung là một bài toán trong $\mathbb{R}^2$. Nếu $h$ không đồng nhất bằng $0$, thì @eq:pwv-tail với $x = 0$ cho $u \ge \frac{I}{2\pi t} > 0$ với mọi $t > a$, với $c = 1$. Tâm màng chỉ trở về $0$ ở giới hạn.
:::

::: answer chk:pwv-focus
1. Ta có $\frac{1}{2r} \int_{r-t}^{r+t} s^3 \, ds = \frac{(r + t)^4 - (r - t)^4}{8r} = \frac{8r^3t + 8rt^3}{8r} = r^2t + t^3$, như trong @chk:pwv-kirchhoff.
2. Ta có $u(0, t) = \gamma(t) + t\gamma'(t)$, và $\gamma = 0$ trên $[4, \infty)$.
3. Cận là $\frac15 (0 + 0 + 1) = 0.2$. Giá trị là $0.05$. (Hàm $h$ ở đó có một bước nhảy, nhưng cận vẫn đúng khi qua giới hạn của các $h_k$, với một hình cầu lớn hơn một chút.)
:::

::: answer chk:pwv-sources
1. Ta có $M_1 = 1$, nên $\int_0^t (t - s) \, ds = \frac{t^2}{2}$. Theo dạng kia, $\frac{1}{4\pi} \int_0^t \frac{4\pi r^2}{r} \, dr = \frac{t^2}{2}$.
2. Đó là giá trị tại thời điểm $t - 500 \, \mathrm{s}$, sớm hơn khoảng $8$ phút.
3. Đó là giá trị của hàm dưới dấu tích phân của $u_t$ tại cận trên $s = t$, tức là $N_t(x, 0, t) = f(x, t)$. Đối với $u_t$, giá trị tại cận là $N(x, 0, t) = 0$.
:::

::: answer chk:pwv-leapfrog
1. Gọi điểm đó là $j = 0$. Theo @eq:pwv-leapfrog-start, hàng $U^1$ bằng $\frac12$ tại $j = \pm 1$ và bằng $0$ ở mọi chỗ khác. Khi đó $U_j^2 = U_{j+1}^1 + U_{j-1}^1 - U_j^0$ bằng $\frac12$ tại $j = \pm 2$ và bằng $\frac12 + \frac12 - 1 = 0$ tại $j = 0$. Hàng $U^3$ bằng $\frac12$ tại $j = \pm 3$. Đó là hai xung chạy xa nhau.
2. Ta có $q = (2 + \sqrt 3)^2 = 7 + 4\sqrt 3 = 13.93$.
3. Lược đồ là tuyến tính, nên sai số tự nó là một nghiệm của lược đồ, với $U^0 = 0$. Theo phần 2 của @prop:pwv-leapfrog, chuẩn của nó sau $1000$ bước nhiều nhất là $1000 \cdot 10^{-16} = 10^{-13}$.
:::

## Bài tập

::: solution exr:pwv-sine
Ta có $u = \frac12 \big( \sin(x + ct) + \sin(x - ct) \big) = \sin x \cos ct$. Các điểm $x = m\pi$ với $m \in \mathbb{Z}$ không bao giờ chuyển động.
:::

::: solution exr:pwv-cosine
Ta có $u = \frac{1}{2c} \int_{x - ct}^{x + ct} \cos y \, dy = \frac{1}{2c} \big( \sin(x + ct) - \sin(x - ct) \big) = \frac1c \cos x \sin ct$.
:::

::: solution exr:pwv-domain
Miền phụ thuộc của $(3, 2)$ là $[1, 5]$. Tam giác có các cạnh $x = t$ và $x = 6 - t$, nên với mỗi điểm của nó ta có $[x - t, x + t] \subseteq [0, 6]$, và dữ kiện trên $[0, 6]$ là đủ. Điểm $(3, 3)$ cần toàn bộ dữ kiện này. Dữ kiện trên $[0, 1]$ có thể làm thay đổi $u(4, t)$ nếu $[4 - t, 4 + t]$ giao với $[0, 1]$, tức là khi $t \ge 3$.
:::

::: solution exr:pwv-spherical-waves
1. Với một hàm xuyên tâm trong $\mathbb{R}^3$, ta có $\Delta u = u_{rr} + \frac2r u_r = \frac1r (ru)_{rr}$. Với $ru = F(r - t)$, biểu thức này bằng $\frac1r F''(r - t) = u_{tt}$.
2. Nếu $u(\cdot, t)$ bị chặn gần $0$ thì $F(r - t) = ru \to 0$ khi $r \to 0$. Vậy $F(-t) = 0$ với mỗi $t$, và $F = 0$. Một sóng chỉ chạy ra ngoài cần có một nguồn ở tâm.
3. Không. Trong $\mathbb{R}^2$, $\Delta u = u_{rr} + \frac1r u_r$, và với $u = \frac{F}{r}$
$$ u_{rr} + \frac1r u_r - u_{tt} = \Big( \frac{F''}{r} - \frac{2F'}{r^2} + \frac{2F}{r^3} \Big) + \Big( \frac{F'}{r^2} - \frac{F}{r^3} \Big) - \frac{F''}{r} = \frac{F}{r^3} - \frac{F'}{r^2} . $$
Biểu thức này bằng $0$ với mọi $r > 0$ và mọi $t$ chỉ khi $F(s) = rF'(s)$ với mọi $r > 0$ và mọi $s$, nên $F = 0$.
:::

::: solution exr:pwv-parallelogram
Đặt $u(x, t) = U(\xi, \eta)$ với $\xi = x + ct$ và $\eta = x - ct$. Khi đó $u_x = U_\xi + U_\eta$ và $u_t = c(U_\xi - U_\eta)$, nên $u_{tt} - c^2 u_{xx} = -4c^2 U_{\xi\eta}$. Phương trình nói rằng $U_{\xi\eta} = 0$.

Khi $t$ tăng thêm $\alpha$ và $x$ tăng thêm $c\alpha$, thì $\xi$ tăng thêm $2c\alpha$ và $\eta$ không đổi. Khi $t$ tăng thêm $\beta$ và $x$ giảm đi $c\beta$, thì $\eta$ giảm đi $2c\beta$ và $\xi$ không đổi. Vậy trong các biến mới, hình bình hành đóng là một hình chữ nhật $R = [\xi_0, \xi_1] \times [\eta_1, \eta_0]$, với $\xi_1 = \xi_0 + 2c\alpha$ và $\eta_1 = \eta_0 - 2c\beta$. Dùng định lý cơ bản hai lần, ta được
$$ \int_R U_{\xi\eta} \, d\xi \, d\eta = U(\xi_1, \eta_0) - U(\xi_0, \eta_0) - U(\xi_1, \eta_1) + U(\xi_0, \eta_1) . $$
Trong các biến cũ, đây là các giá trị tại $(x + c\alpha, t + \alpha)$, tại $(x, t)$, tại đỉnh trên cùng và tại $(x - c\beta, t + \beta)$. Nếu $u$ là nghiệm của phương trình thì vế trái bằng $0$, và đó chính là quy tắc.

Ngược lại, giả sử quy tắc đúng với mọi hình bình hành như vậy. Khi đó tích phân của $U_{\xi\eta}$ trên mỗi hình chữ nhật nhỏ bằng $0$. Nếu $U_{\xi\eta}$ khác $0$ tại một điểm, thì vì nó liên tục, nó sẽ có một dấu cố định trên một hình chữ nhật nhỏ quanh điểm đó, và tích phân sẽ khác $0$. Vậy $U_{\xi\eta} = 0$.
:::

::: solution exr:pwv-free-end
1. Từ $u_x(0, t) = 0$ với mọi $t \ge 0$ ta được $g'(0) = u_x(0, 0) = 0$. Giả sử $g'(0) = 0$, và gọi $\tilde g$ là thác triển chẵn. Nó thuộc lớp $C^2$: $\tilde g'$ là thác triển lẻ của $g'$, liên tục vì $g'(0) = 0$, và $\tilde g''$ là thác triển chẵn của $g''$. Gọi $u$ là nghiệm d'Alembert ứng với $\tilde g$ và $h = 0$. Nó chẵn theo $x$, nên $u_x(0, t) = 0$. Do đó
$$ u = \tfrac12 \big( g(x + ct) + g(x - ct) \big) \ (x \ge ct) , \qquad u = \tfrac12 \big( g(ct + x) + g(ct - x) \big) \ (0 \le x \le ct) . $$
Nghiệm này là duy nhất. Nếu $u$ là một nghiệm, thì thác triển chẵn của nó theo $x$ thuộc lớp $C^2$ trên $\mathbb{R} \times [0, \infty)$, vì $u_x$ và $u_{xt}$ bằng $0$ tại $x = 0$. Thác triển này là nghiệm của phương trình với dữ kiện $\tilde g$ và $0$, và @thm:pwv-dalembert áp dụng được cho nó.
2. Xung và ảnh gương của nó cùng dấu và cộng lại tại $x = 0$. Đầu dây nâng lên đến độ cao $2$.
:::

::: solution exr:pwv-right-wave
Nếu $u = G(x - ct)$ thì $g = G$ và $h = -cG' = -cg'$. Ngược lại, giả sử $h = -cg'$. Khi đó @eq:pwv-dalembert cho $\frac12 \big( g(x + ct) + g(x - ct) \big) - \frac12 \big( g(x + ct) - g(x - ct) \big) = g(x - ct)$. Vậy điều kiện là $h = -cg'$.
:::

::: solution exr:pwv-period
Gọi $\tilde g$ và $\tilde h$ là các thác triển lẻ với chu kỳ $2\pi$, và thác triển $u$ theo cùng cách đó. Theo @prop:pwv-reflection, $u$ được cho bởi @eq:pwv-dalembert. Từ $\tilde g(y + 2\pi) = \tilde g(y)$ và $\tilde g(-y) = -\tilde g(y)$ ta được
$$ \tilde g(x + t + \pi) = \tilde g(x + t - \pi) = -\tilde g(\pi - x - t) , \qquad \tilde g(x - t - \pi) = -\tilde g(\pi - x + t) . $$
Trong tích phân của $\tilde h$ trên $[x - t - \pi, x + t + \pi]$, ta đặt $y = \pi - y'$. Khoảng mới là $[-x - t, 2\pi - x + t]$ và $\tilde h(\pi - y') = -\tilde h(y' - \pi) = -\tilde h(y' + \pi)$. Với $y'' = y' + \pi$, tích phân này bằng $-\int_{\pi - x - t}^{3\pi - x + t} \tilde h$. Ta có thể bỏ đi một chu kỳ đầy đủ, vì tích phân trên đó bằng $0$, và còn lại $-\int_{\pi - x - t}^{\pi - x + t} \tilde h$. Vậy $u(x, t + \pi) = -u(\pi - x, t)$. Áp dụng quy tắc này hai lần ta được $u(x, t + 2\pi) = u(x, t)$. Nghiệm $\sin 2x \cos 2t$ có chu kỳ $\pi$.
:::

::: solution exr:pwv-duration
1. Theo @prop:pwv-huygens với $ct$ ở vị trí của $t$, ta có $u = 0$ khi $ct \le d - a$ và khi $ct \ge d + a$. Âm thanh nằm giữa $\frac{d - a}{c}$ và $\frac{d + a}{c}$, và kéo dài nhiều nhất $\frac{2a}{c}$. Khoảng thời gian này không phụ thuộc vào $d$.
2. Từ $\frac{99}{340} = 0.291 \, \mathrm{s}$ đến $\frac{101}{340} = 0.297 \, \mathrm{s}$. Âm thanh kéo dài $\frac{2}{340} \, \mathrm{s}$, tức là $5.9$ mili giây.
:::

::: solution exr:pwv-epd
1. Lấy đạo hàm dưới dấu tích phân, ta có $M_r = \frac{1}{n\omega_n} \int_{S^{n-1}} \nabla w(x + rz) \cdot z \, d\sigma(z)$. Trường $z \mapsto \nabla w(x + rz)$ thuộc lớp $C^1$ trên hình cầu đơn vị đóng $\bar B$ và có divergence bằng $r \, \Delta w(x + rz)$. Trên mặt cầu, $z$ là pháp tuyến đơn vị hướng ra ngoài. Vậy
$$ M_r = \frac{r}{n\omega_n} \int_{\bar B} \Delta w(x + rz) \, dz = \frac{r^{1-n}}{n\omega_n} \int_{B(x, r)} \Delta w \, dy , $$
và trong tọa độ cực, $r^{n-1} M_r = \int_0^r s^{n-1} M_{\Delta w}(x, s) \, ds$. Lấy đạo hàm theo $r$ ta được $M_{rr} + \frac{n-1}{r} M_r = M_{\Delta w} = \Delta_x M$. Với $w = u(\cdot, t)$, biểu thức này là $M_{\Delta u}$, và $u_{tt} = \Delta u$ cho $M_{\Delta u} = M_{u_{tt}} = M_{tt}$.
2. Theo phần 1, vế phải của phương trình đầu tiên trong @eq:pwv-epd bằng $M_{\Delta u}$ với mỗi hàm $u$ thuộc lớp $C^2$ theo $x$. Vế trái bằng $M_{u_{tt}}$. Vậy trung bình của $u_{tt} - \Delta u$ trên mỗi mặt cầu $\partial B(x, r)$ bằng $0$. Khi $r \to 0$, trung bình này dần tới $u_{tt}(x, t) - \Delta u(x, t)$, vì hàm này liên tục.
:::

::: solution exr:pwv-decay
1. Đặt $d = |x|$. Nếu $d = 0$ thì $S$ rỗng khi $t \ge a$, và khi $t < a$ nó là toàn bộ mặt cầu, có diện tích $4\pi t^2 \le 4\pi a^2$. Giả sử $d > 0$, và gọi $\theta$ là góc tại $x$ giữa $y - x$ và $-x$. Với $y \in \partial B(x, t)$, điều kiện $|y| < a$ có nghĩa là $\cos\theta > \kappa$ với $\kappa = \frac{d^2 + t^2 - a^2}{2dt}$. Vậy $S$ hoặc rỗng, hoặc là toàn bộ mặt cầu, hoặc là một chỏm cầu $\theta < \theta_0$ với $0 < \theta_0 < \pi$. Nếu nó là toàn bộ mặt cầu thì hình cầu $\bar B(x, t)$ nằm trong $\bar B(0, a)$, nên $t \le a$. Diện tích của chỏm cầu là $2\pi t^2 (1 - \cos\theta_0)$.

   Giả sử $\theta_0 \le \frac\pi2$. Biên của chỏm cầu là một đường tròn bán kính $t \sin\theta_0$ trên mặt cầu $\partial B(0, a)$, nên $t \sin\theta_0 \le a$. Vì $0 \le \cos\theta_0 \le 1$, ta có $1 - \cos\theta_0 \le 1 - \cos^2\theta_0 = \sin^2\theta_0$. Diện tích nhiều nhất là $2\pi t^2 \sin^2\theta_0 \le 2\pi a^2$. Giả sử $\theta_0 > \frac\pi2$. Khi đó chỏm cầu chứa một đường tròn lớn bán kính $t$, nằm trong $B(0, a)$, nên $t \le a$. Diện tích nhiều nhất là $4\pi t^2 \le 4\pi a^2$.
2. Trong @eq:pwv-kirchhoff-surface, hàm dưới dấu tích phân bằng $0$ bên ngoài $S$, vì $g$, $\nabla g$ và $h$ bằng $0$ khi $|y| \ge a$. Nó không vượt quá $A + tA_1 + tB$. Với $t \ge a$
$$ |u| \le \frac{4\pi a^2}{4\pi t^2} (A + tA_1 + tB) = \frac at \Big( \frac at A + aA_1 + aB \Big) \le \frac at (A + aA_1 + aB) . $$
Với $t < a$, trung bình nhiều nhất là $A + tA_1 + tB \le A + aA_1 + aB$, và $\frac at > 1$.
3. Với $r = |x| = t \ge \frac a2$, @eq:pwv-radial với $\gamma = 0$ trở thành $u = \frac{1}{2t} \int_0^{2t} s \, \eta(s) \, ds$, và $2t \ge a$. Tích phân này dương, vì $\eta \ge 0$ liên tục và không đồng nhất bằng $0$ trên $[0, a]$.
:::

::: solution exr:pwv-telegraph
1. Với $u = e^{-t} v$ ta có $u_t = e^{-t}(v_t - v)$ và $u_{tt} = e^{-t}(v_{tt} - 2v_t + v)$. Vậy $u_{tt} + 2u_t + u = e^{-t} v_{tt}$, và phương trình trở thành $v_{tt} = v_{xx}$. Dữ kiện là $v(x, 0) = g(x)$ và $v_t(x, 0) = h(x) + g(x)$. Do đó
$$ u(x, t) = e^{-t} \Big( \frac{g(x + t) + g(x - t)}{2} + \frac12 \int_{x - t}^{x + t} \big( g(y) + h(y) \big) \, dy \Big) . $$
2. Ta có $v = F(x + t) + G(x - t)$ với $F = \frac12 (g + H)$, $G = \frac12 (g - H)$ và $H(x) = \int_{-\infty}^x (g + h) \, dy$, sai khác một hằng số có thể chuyển từ $F$ sang $G$. Với $x$ lớn, giá trị của $H$ là $I = \int_{\mathbb{R}} (g + h) \, dy$. Vậy $F$ và $G$ có thể cùng bằng $0$ bên ngoài một khoảng bị chặn khi và chỉ khi $I = 0$. Khi $I \ne 0$, mức $\frac12 e^{-t} I$ còn lại giữa hai xung. Cả hai hàm đều bằng $\frac12 g$ khi và chỉ khi $H = 0$, tức là $h = -g$: khi đó $u = \frac12 e^{-t} \big( g(x + t) + g(x - t) \big)$. Sự tắt dần làm một tín hiệu yếu đi theo thừa số $e^{-t}$ nhưng không làm thay đổi hình dạng của nó, vì thừa số này như nhau với mọi phần của tín hiệu. Một bộ khuếch đại có thể khôi phục nó. Oliver Heaviside đã phát hiện rằng một cáp cân bằng không làm méo tín hiệu.
:::

::: solution exr:pwv-five
1. Ta có $\frac1r \partial_r (r^3 M) = \frac1r (3r^2 M + r^3 M_r) = 3rM + r^2 M_r$. Với $n = 5$, @eq:pwv-epd nói rằng $M_{tt} = M_{rr} + \frac4r M_r$. Ta có $v_r = 3M + 5rM_r + r^2 M_{rr}$. Theo phương trình, $r^2 M_{rr} = r^2 M_{tt} - 4rM_r$, nên $v_r = 3M + rM_r + r^2 M_{tt}$ và
$$ v_{rr} = 4M_r + rM_{rr} + 2rM_{tt} + r^2 M_{ttr} = 3rM_{tt} + r^2 M_{ttr} = v_{tt} , $$
vì $rM_{rr} + 4M_r = rM_{tt}$. Các đạo hàm cấp ba tồn tại vì $u \in C^3$.
2. Hàm $v$ thuộc lớp $C^2$ trên $\mathbb{R} \times [0, \infty)$ và lẻ theo $r$. Dữ kiện của nó là $v(r, 0) = \frac1r \partial_r (r^3 M_g) =: \varphi(r)$ và $v_t(r, 0) = \frac1r \partial_r (r^3 M_h) =: \psi(r)$. Theo công thức d'Alembert, $v_r(0, t) = \frac12 \big( \varphi'(t) + \varphi'(-t) \big) + \frac12 \big( \psi(t) - \psi(-t) \big) = \varphi'(t) + \psi(t)$, vì $\varphi'$ chẵn và $\psi$ lẻ. Ngoài ra $v_r(0, t) = 3M(0, t) = 3u(x, t)$. Đây chính là @eq:pwv-five.
3. Các đạo hàm của $g$ đến cấp $2$ và của $h$ đến cấp $1$ xuất hiện. Chỉ có các trung bình trên $\partial B(x, t)$ và các đạo hàm của chúng theo $t$ xuất hiện. Nếu $g$ và $h$ bằng $0$ trên một tập mở chứa mặt cầu này thì $u(x, t) = 0$, nên nguyên lý Huygens đúng. Với $h = |x|^2$, ta có $M_h = |x|^2 + t^2$ và
$$ u = \frac{1}{3t} \, \partial_t \big( t^3|x|^2 + t^5 \big) = t|x|^2 + \frac53 t^3 . $$
Khi đó $u_{tt} = 10t$ và $\Delta u = 2 \cdot 5 \, t = 10t$. Ngoài ra $u = 0$ và $u_t = |x|^2$ tại $t = 0$.
:::

::: solution exr:pwv-wall
1. Đặt $x^* = (x_1, x_2, -x_3)$. Các thác triển lẻ là $\tilde g(x) = g(x) - g(x^*)$ và $\tilde h(x) = h(x) - h(x^*)$, vì $B(p, a)$ nằm trong $x_3 > 0$. Chúng thuộc lớp $C^3$ và $C^2$. Gọi $w$ là nghiệm trên $\mathbb{R}^3$ ứng với $g$ và $h$ từ @thm:pwv-kirchhoff. Khi đó $u(x, t) = w(x, t) - w(x^*, t)$ có dữ kiện $\tilde g$ và $\tilde h$, là nghiệm của phương trình và bằng $0$ khi $x = x^*$. Với $x_3 \ge 0$, dữ kiện là $g$ và $h$.

   Tính duy nhất: gọi $u$ là hiệu của hai nghiệm, thuộc lớp $C^2$ đến tận bức tường. Trên bức tường, $u$ và các đạo hàm của nó dọc theo bức tường và theo $t$ bằng $0$. Vậy tại đó $\partial_3^2 u = u_{tt} - u_{x_1x_1} - u_{x_2x_2} = 0$. Như trong chứng minh của @prop:pwv-reflection, thác triển lẻ theo $x_3$ thuộc lớp $C^2$ trên $\mathbb{R}^3 \times [0, \infty)$. Nó là nghiệm của phương trình với dữ kiện $0$, nên nó bằng $0$ theo @thm:pwv-kirchhoff.
2. Nghiệm là $u(x, t) = w(x, t) + w(x^*, t)$. Nó chẵn theo $x_3$, nên $\partial u / \partial x_3 = 0$ trên bức tường. Với $x_3 \ge 0$, dữ kiện vẫn là $g$ và $h$.
3. Tiếng vọng là $\pm w(x^*, t)$, sóng phát ra từ ảnh gương, bằng $0$ bên ngoài $B(p^*, a)$. Theo @prop:pwv-huygens, âm thanh nằm trong $|x - p| - a < t < |x - p| + a$, và tiếng vọng nằm trong $|x - p^*| - a < t < |x - p^*| + a$. Vậy tiếng vọng bắt đầu tại thời điểm $|x - p^*| - a$ hoặc muộn hơn. Chắc chắn có một khoảng lặng giữa chúng nếu $|x - p^*| - |x - p| > 2a$. Đây là một miền nằm về phía $p$ của một tầng của một hyperboloid với các tiêu điểm $p$ và $p^*$. Miền này khác rỗng, vì tại $x = p$ hiệu này bằng $2b > 2a$.
:::

::: solution exr:pwv-functions
1. Đặt $u(x, t) = U(\xi, \eta)$ như trong @exr:pwv-parallelogram. Quy tắc nói rằng $U(\xi_1, \eta_1) + U(\xi_0, \eta_0) = U(\xi_1, \eta_0) + U(\xi_0, \eta_1)$ với mọi $\xi_0 < \xi_1$ và $\eta_1 < \eta_0$. Đẳng thức không đổi nếu ta hoán đổi $\xi_0$ và $\xi_1$, hoặc $\eta_0$ và $\eta_1$, và nó hiển nhiên đúng nếu hai trong các số đó bằng nhau. Vậy nó đúng với mọi bộ bốn số. Lấy $\xi_0 = \eta_0 = 0$, ta được $U(\xi, \eta) = U(\xi, 0) + U(0, \eta) - U(0, 0)$. Đặt $F(\xi) = U(\xi, 0)$ và $G(\eta) = U(0, \eta) - U(0, 0)$. Cả hai hàm đều liên tục.
2. Đặt $F_k(\xi) = k^2 \int_0^{1/k} \int_0^{1/k} F(\xi + y + z) \, dy \, dz$, và lập $G_k$ theo cùng cách đó. Như trong chứng minh của @prop:pwv-generalized, chúng thuộc lớp $C^2$ và hội tụ đều về $F$ và $G$ trên các khoảng bị chặn. Vậy các hàm $u_k = F_k(x + ct) + G_k(x - ct)$ là các nghiệm thuộc lớp $C^2$, và $u_k \to u$ đều trên các tập bị chặn.
3. Giới hạn là hàm liên tục, vì sự hội tụ là đều trên các tập bị chặn. Mỗi $u_k$ thỏa mãn quy tắc theo @prop:pwv-parallelogram. Quy tắc chỉ chứa bốn giá trị, nên nó được bảo toàn khi qua giới hạn.
4. Quy tắc, hay giới hạn của các nghiệm trơn, cho tổng $F(x + ct) + G(x - ct)$ một ý nghĩa rõ ràng với mọi $F$ và $G$ liên tục. Theo nghĩa này Euler đã đúng: một dây được gảy là được phép, và công thức mô tả nó. D'Alembert đúng ở chỗ tại một điểm gãy, hàm không có đạo hàm cấp hai, nên bản thân phương trình không đúng tại đó. Cuộc tranh luận xoay quanh ý nghĩa của “nghiệm”, và câu trả lời cần một định nghĩa mà cả hai người đều chưa có.
:::

::: solution exr:pwv-light-rays
1. Với $y \ne x$ ta có $|\nabla\varrho| = 1$, $\Delta\varrho = \frac2\varrho$, $\nabla \frac1\varrho = -\frac{1}{\varrho^2} \nabla\varrho$ và $\Delta \frac1\varrho = 0$. Theo quy tắc dây chuyền, $\nabla [\varphi] = [\nabla\varphi] - [\varphi_t] \nabla\varrho$, và theo cùng cách đó $\operatorname{div} [\nabla u] = [\Delta u] - [\nabla u_t] \cdot \nabla\varrho$. Divergence của ba số hạng là
$$ \begin{aligned} \operatorname{div} \Big( \frac1\varrho [\nabla u] \Big) &= -\frac{1}{\varrho^2} \nabla\varrho \cdot [\nabla u] + \frac1\varrho [\Delta u] - \frac1\varrho [\nabla u_t] \cdot \nabla\varrho , \\ -\operatorname{div} \Big( [u] \nabla \frac1\varrho \Big) &= \frac{1}{\varrho^2} \nabla\varrho \cdot [\nabla u] - \frac{1}{\varrho^2} [u_t] , \\ \operatorname{div} \Big( \frac1\varrho [u_t] \nabla\varrho \Big) &= -\frac{1}{\varrho^2} [u_t] + \frac1\varrho [\nabla u_t] \cdot \nabla\varrho - \frac1\varrho [u_{tt}] + \frac{2}{\varrho^2} [u_t] . \end{aligned} $$
Tổng bằng $\frac1\varrho [\Delta u - u_{tt}] = 0$. Mọi số hạng đều liên tục khi $y \ne x$, vì $u \in C^2$.
2. Lấy $\varepsilon > 0$ với $\bar B(x, \varepsilon) \subseteq U$. Theo định lý divergence trên $U \setminus \bar B(x, \varepsilon)$, thông lượng của trường $V$ qua $\partial U$ bằng thông lượng của nó qua $\partial B(x, \varepsilon)$ với pháp tuyến $\nabla\varrho$, hướng ra xa $x$. Trên mặt cầu này
$$ V \cdot \nabla\varrho = \frac1\varepsilon [\nabla u] \cdot \nabla\varrho + \frac{1}{\varepsilon^2} [u] + \frac1\varepsilon [u_t] . $$
Số hạng đầu và số hạng cuối không vượt quá $\frac C\varepsilon$, và diện tích là $4\pi\varepsilon^2$, nên phần đóng góp của chúng dần tới $0$. Số hạng ở giữa cho $4\pi$ nhân với trung bình của $u(y, t - \varepsilon)$ trên mặt cầu, và đại lượng này dần tới $4\pi u(x, t)$. Thông lượng qua $\partial U$ không phụ thuộc vào $\varepsilon$, nên nó bằng $4\pi u(x, t)$.
3. Với $U = B(x, t)$ ta có $\varrho = t$ trên $\partial U$, nên $[u] = u(y, 0) = g(y)$, $[u_t] = h(y)$, $[\partial_\nu u] = \nabla g \cdot \frac{y - x}{t}$, $\partial_\nu \varrho = 1$ và $\partial_\nu \frac1\varrho = -\frac{1}{t^2}$. Tích phân trở thành $\frac{1}{4\pi t^2} \int \big( \nabla g \cdot (y - x) + g + th \big) \, dS$. Đây là công thức Kirchhoff @eq:pwv-kirchhoff-surface.
:::

::: solution exr:pwv-order
1. Sai số tại $t = \frac34$ với $\lambda = \frac12$ là $1.73 \cdot 10^{-2}$, $4.47 \cdot 10^{-3}$, $1.12 \cdot 10^{-3}$ và $2.81 \cdot 10^{-4}$. Thương của các số liền kề là $3.88$, $3.98$ và $3.99$, nên cấp là $2$. Với $\lambda = 1$, mọi sai số đều nhỏ hơn $10^{-14}$: đó là các sai số làm tròn, như phần 1 của @prop:pwv-leapfrog đã nói. Thời điểm $t = 1$ sẽ cho một bức tranh sai. Tại đó $\sin k\pi t = 0$ với cả hai sóng, và một sai số về tốc độ chỉ làm thay đổi giá trị ở cấp hai.
2. Các thương là $1.8678$, $1.8726$ và $1.8742$. Chúng tăng dần đến $q = 1.8773$ từ phía dưới. Bước khởi đầu chứa các sóng với $\theta$ gần $\pi$, có thừa số nhỏ hơn $q$ một chút, và các sóng này chỉ tắt đi tương đối chậm.
:::

::: solution exr:pwv-lean
Các quy tắc cho $F(x - t)$ và $G(x + t)$, xem như hàm theo $t$ hoặc theo $x$, là `HasDerivAt.comp_const_sub`, `comp_const_add`, `comp_sub_const` và `comp_add_const`. Ta dùng chúng một lần cho các đạo hàm cấp một, xem như các hàm, và thêm một lần nữa cho các đạo hàm cấp hai. Dấu $-1$ xuất hiện hai lần theo $t$, và `neg_neg` loại bỏ nó.

```lean
import Mathlib.Analysis.Calculus.Deriv.Shift
import Mathlib.Analysis.Calculus.Deriv.Add

theorem two_waves {F G : ℝ → ℝ} (hF : Differentiable ℝ F) (hG : Differentiable ℝ G)
    (hF' : Differentiable ℝ (deriv F)) (hG' : Differentiable ℝ (deriv G)) (x t : ℝ) :
    deriv (fun s => deriv (fun r => F (x - r) + G (x + r)) s) t =
      deriv (fun y => deriv (fun z => F (z - t) + G (z + t)) y) x := by
  have ht : (fun s => deriv (fun r => F (x - r) + G (x + r)) s) =
      fun s => -deriv F (x - s) + deriv G (x + s) := funext fun s =>
    (((hF (x - s)).hasDerivAt.comp_const_sub x s).add
      ((hG (x + s)).hasDerivAt.comp_const_add x s)).deriv
  have hx : (fun y => deriv (fun z => F (z - t) + G (z + t)) y) =
      fun y => deriv F (y - t) + deriv G (y + t) := funext fun y =>
    (((hF (y - t)).hasDerivAt.comp_sub_const y t).add
      ((hG (y + t)).hasDerivAt.comp_add_const y t)).deriv
  have h₁ := ((hF' (x - t)).hasDerivAt.comp_const_sub x t).neg.add
    ((hG' (x + t)).hasDerivAt.comp_const_add x t)
  have h₂ := ((hF' (x - t)).hasDerivAt.comp_sub_const x t).add
    ((hG' (x + t)).hasDerivAt.comp_add_const x t)
  rw [ht, hx]
  exact (h₁.deriv.trans (by rw [neg_neg])).trans h₂.deriv.symm
```
:::
