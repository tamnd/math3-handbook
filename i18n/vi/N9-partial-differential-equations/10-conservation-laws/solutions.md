---
title: "Lời giải"
source: content/N9-partial-differential-equations/10-conservation-laws/solutions.md
source_hash: "14a55c5a"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pcs-opening
1. Giá trị của một hàng xe kín là $u = 1$, và tốc độ của nó là $1 - 2u = -1$. Tín hiệu chạy ngược lại nhanh bằng tốc độ một chiếc xe chạy trên đường trống.
2. $g' = \frac14 \cos x$ có giá trị lớn nhất $\frac14$. Vậy $T = \frac{1}{2 \cdot 1/4} = 2$.
3. Đặt $w(x, t) = v(x - ct, t) + c$. Khi đó $w_t = v_t - cv_x$ và $ww_x = (v + c)v_x$. Tổng là $v_t + vv_x = 0$.
:::

::: answer chk:pcs-integral
1. Với $\frac12 u^2$, tốc độ là $\frac{2 - 1}{2} = \frac12$. Với $u^3$, tốc độ là $\frac{8 + 1}{2 + 1} = 3$.
2. Chỉ có $s = b$, với mọi $u_-$ và $u_+$. Bước nhảy di chuyển cùng các đường đặc trưng, như trong @ex:pfo-jump.
3. Có. Tốc độ $\frac12 = \frac{0 + 1}{2}$ là đúng, và dữ kiện được nhận. Mục tiếp theo cho thấy đó không phải là nghiệm mà ta muốn.
:::

::: answer chk:pcs-nonunique
1. $f'(u) = e^u$, nên $\varphi(\xi) = \log \xi$. Quạt là $u = 0$ khi $x \le t$, $u = \log \frac xt$ khi $t \le x \le et$, và $u = 1$ khi $x \ge et$.
2. Mọi bước nhảy, vì $f'(u_-) = s = f'(u_+) = b$. Các đường đặc trưng song song với bước nhảy.
3. Quạt liên tục và thỏa mãn phương trình. Mép của nó có tốc độ $c < \frac{1 + c}{2}$, nên bước nhảy nằm bên phải mép này. Tốc độ của bước nhảy là trung bình của $c$ và $1$. Dữ kiện được nhận, vì $u = g$ khi $x \le 0$ và khi $x \ge t$.
:::

::: answer chk:pcs-entropy
1. $Q(u, 0) = \operatorname{sgn}(u) \cdot \frac12 u^2 = \frac12 u|u|$.
2. Tất cả. Theo @prop:pfo-integrated, chúng là $u = g(x - bt)$ hầu khắp nơi. Chúng nhận dữ kiện như trong @eq:pcs-data theo @prop:lsp-translation, áp dụng cho $g$ trên một khoảng bị chặn. Khi đó $|u - k|$ là nghiệm với dữ kiện $|g - k|$, và $Q(u, k) = b|u - k|$. Vậy @eq:pcs-entropy đúng với dấu bằng.
3. Dây cung từ $(0, 0)$ tới $(1, 0)$ là trục hoành, và $k(1 - k) \ge 0$. Tốc độ là $0$. Đó là đầu của một hàng xe ở đèn đỏ.
:::

::: answer chk:pcs-contraction
1. Ở đây $M = 1$. Theo @eq:pcs-contraction, chúng bằng nhau hầu khắp nơi trong tam giác $|x| < 1 - t$, $0 < t < 1$.
2. Các sóng xung kích nằm tại $\frac t2$ và $d + \frac t2$. Vậy tích phân bằng $d$ tại mọi thời điểm, và hằng số $1$ trong định lý là tốt nhất.
3. Ở Bước 1. Ở đó $k = v(y, s)$ nhận mọi giá trị của $v$.
:::

::: answer chk:pcs-lax-oleinik
1. $A = \frac{(x - y)^2}{2t} + \frac{y^2}{2}$ có điểm cực tiểu $y = \frac{x}{1 + t}$. Vậy $u = \frac{x - y}{t} = \frac{x}{1 + t}$, và $u_x = \frac{1}{1 + t} < \frac1t$. Hàm $g$ này không bị chặn, nhưng phép tính vẫn như vậy.
2. $G(y) = \min(y, 0)$. Với $y \ge 0$, giá trị tốt nhất là $0$ tại $y = x$ nếu $x \ge 0$. Với $y \le 0$, giá trị đó là $x - \frac t2$ tại $y = x - t$ nếu $x \le t$. Vậy $U = \min(0, x - \frac t2)$, và có hai điểm cực tiểu trên đường thẳng $x = \frac t2$.
3. Tính lồi của $f$ cho $r_\varepsilon \ge 0$. Chặn @eq:pcs-one-sided được dùng cho $(u_\varepsilon)_x \le \frac{1}{\theta t_0}$ trong số hạng $-r_\varepsilon \eta''(u_\varepsilon)(u_\varepsilon)_x\psi$. Tại những nơi $u$ giảm, số hạng này dương và không gây hại gì.
:::

::: answer chk:pcs-riemann
1. $f(u) = u^4$ lồi ngặt theo nghĩa của ta, vì $f' = 4u^3$ tăng ngặt. Từ $1$ xuống $0$, có một sóng xung kích với tốc độ $1$. Từ $0$ lên $1$, có quạt $u = (\frac{x}{4t})^{1/3}$ khi $0 \le x \le 4t$.
2. $\sqrt{2/t} = \frac12$ cho $t = 8$.
3. Sóng xung kích nằm tại $\sqrt{16} = 4$. Khi $0 < x < 4$, giá trị $\frac xt$ đến từ $y = 0$, còn khi $x > 4$ và $x < 0$ thì đến từ $y = x$. Mọi giá trị của $g$ trên $(0, 4)$ đều bị mất, trong đó có toàn bộ khoảng mà trên đó $g = 1$. Chỉ còn lại diện tích $1$.
:::

::: answer chk:pcs-burgers
1. Tốc độ là $0$. Ta cần $\varepsilon w' = \frac12 (w^2 - 4)$, nên $w(\xi) = -2\tanh \frac{\xi}{\varepsilon}$. Thật vậy, $\varepsilon w' = -2(1 - \tanh^2 \frac\xi\varepsilon) = \frac12 (w^2 - 4)$.
2. Đặt $E = e^{(t/4 - x/2)/\varepsilon}$. Khi đó $\phi_x = -\frac{E}{2\varepsilon}$ và $u^\varepsilon = \frac{E}{1 + E} = \frac{1}{1 + e^{(x - t/2)/(2\varepsilon)}}$, chính là sóng chạy @eq:pcs-traveling.
3. Không có $\kappa > 0$ nào trong @eq:pcs-laplace-lower với $r$ nhỏ, vì $A - A_0 = 0$ tại điểm cực tiểu thứ hai. Cả hai điểm đều giữ một phần trọng số.
:::

::: answer chk:pcs-godunov
1. $F(1, 1) = \frac12$, $F(1, 0) = \max(\frac12, 0) = \frac12$ và $F(0, 0) = 0$. Ô bên phải bước nhảy nhận giá trị $0 - \frac12 (0 - \frac12) = \frac14$, và mọi giá trị khác không đổi. Tổng lượng đã tăng thêm $\frac14 h = \frac12 \tau$, đúng bằng lượng cần có.
2. $F(-1, 1) = f(0) = 0$, vì quạt có giá trị $0$ tại $x = 0$. $F(1, -1) = \frac12$, vì sóng xung kích đứng yên và cả hai phía đều có thông lượng $\frac12$.
3. Phần 1. Nếu dữ kiện nằm giữa $0$ và $1$ thì mọi giá trị cũng vậy. Phần 2 cũng loại trừ các dao động giữa hai chặn này.
:::

## Bài tập

::: solution exr:pcs-first-shock
Dữ kiện đi xuống, nên có một sóng xung kích với tốc độ $\frac{3 + 1}{2} = 2$: $u = 3$ khi $x < 2t$ và $u = 1$ khi $x > 2t$. Điểm $(1.9, 1)$ nằm bên trái $x = 2$, nên $u = 3$.
:::

::: solution exr:pcs-first-fan
Dữ kiện đi lên, nên có một quạt: $u = 0$ khi $x \le 0$, $u = \frac xt$ khi $0 \le x \le 2t$, và $u = 2$ khi $x \ge 2t$. Tại $x = 1$, giá trị là $2$ khi $t \le \frac12$ và $\frac1t$ khi $t \ge \frac12$.
:::

::: solution exr:pcs-queue
Mật độ của các xe đang tới là $\alpha = \frac{30}{150} = 0.2$, tính theo đơn vị của hàng xe kín. Cuối hàng xe có tốc độ $-0.2$, tính theo đơn vị tốc độ trên đường trống. Tức là $12$ km/h theo chiều ngược lại. Sau một phút, hàng xe có độ dài $\frac{12}{60} = 0.2$ km và chứa $150 \cdot 0.2 = 30$ xe.

Kiểm tra: các xe tới với tốc độ $(1 - 0.2) \cdot 60 = 48$ km/h, nên $30 \cdot 48 = 1440$ xe mỗi giờ, tức $24$ xe mỗi phút, đi qua một điểm. Trên đoạn $0.2$ km, lúc đầu có $6$ xe. Tổng là $30$.
:::

::: solution exr:pcs-two-fluxes
Với thông lượng lồi $\frac12 u^2$, bước nhảy đi lên không được phép, và nghiệm là quạt $u = \frac xt$ khi $0 \le x \le t$. Với thông lượng lõm, một bước nhảy đi lên là một sóng xung kích. Tốc độ của nó là $\frac{f(1) - f(0)}{1} = 0$, nên $u = g$ tại mọi thời điểm. Các xe ở $x > 0$ đứng trong một hàng xe và không thể di chuyển, còn phía sau chúng đường trống.
:::

::: solution exr:pcs-standing
Cho $\psi$ như trong định nghĩa. Với mỗi $x \ne 0$, giá trị $u(x, t) = g(x)$ không phụ thuộc vào $t$, nên $\int_0^\infty u\psi_t \, dt = -g(x)\psi(x, 0)$. Số hạng này triệt tiêu tích phân chứa dữ kiện. Với số hạng còn lại, ta lấy tích phân theo $x$ trước:
$$ \iint f(u)\psi_x \, dx \, dt = \int_0^\infty \big( f(u_-)\psi(0, t) - f(u_+)\psi(0, t) \big) \, dt = \big( f(u_-) - f(u_+) \big) \int_0^\infty \psi(0, t) \, dt . $$
Đại lượng này bằng $0$ với mọi $\psi$ khi và chỉ khi $f(u_-) = f(u_+)$.
:::

::: solution exr:pcs-other-law
Đại lượng được bảo toàn là $\frac12 u^2$ và thông lượng của nó là $\frac13 u^3$. Phương trình cân bằng qua bước nhảy là $s[\frac12 u^2] = [\frac13 u^3]$, nên
$$ s = \frac23 \cdot \frac{u_+^3 - u_-^3}{u_+^2 - u_-^2} = \frac23 \cdot \frac{u_-^2 + u_-u_+ + u_+^2}{u_- + u_+} \qquad (u_+ \ne -u_-) . $$
Với $u_+ = -u_- \ne 0$, không có tốc độ nào khả dĩ. Từ $1$ xuống $0$, tốc độ này là $\frac23$, còn với phương trình Burgers thì là $\frac12$.
:::

::: solution exr:pcs-green-light
Thông lượng lõm ngặt và bước nhảy đi xuống, nên có một quạt theo @thm:pcs-riemann. Giá trị $u$ có tốc độ $1 - 2u = \frac xt$. Vậy $u = 1$ khi $x \le -t$, $u = \frac12 (1 - \frac xt)$ khi $-t \le x \le t$, và $u = 0$ khi $x \ge t$.

Chiếc xe tại $-d$ đứng yên cho tới $t = d$, khi mép của quạt tới nơi. Sau đó tốc độ của nó là $1 - u$, nên
$$ x'(t) = \tfrac12 \Big( 1 + \frac{x}{t} \Big) , \qquad x(d) = -d . $$
Đặt $x = ty$. Khi đó $ty' = \frac12 (1 - y)$, nên $1 - y = Ct^{-1/2}$. Tại $t = d$, ta có $y = -1$, nên $C = 2\sqrt d$ và $x = t - 2\sqrt{dt}$. Chiếc xe đi qua đèn khi $\sqrt t = 2\sqrt d$, tức là tại $t = 4d$.
:::

::: solution exr:pcs-join
Các sóng xung kích là $x = \frac{u_1 + u_2}{2} t$ và $x = d + \frac{u_2 + u_3}{2} t$. Chúng gặp nhau khi $\frac{u_1 - u_3}{2} t = d$, nên
$$ t_* = \frac{2d}{u_1 - u_3} , \qquad x_* = \frac{(u_1 + u_2) \, d}{u_1 - u_3} . $$
Thời điểm này không phụ thuộc vào $u_2$, chỉ có vị trí là phụ thuộc. Cho tới $t_*$, các giá trị giữa các sóng xung kích là $u_1$, $u_2$, $u_3$. Sau đó có một sóng xung kích từ $u_1$ tới $u_3$, $x = x_* + \frac{u_1 + u_3}{2}(t - t_*)$. Mọi bước nhảy đều đi xuống, nên đây là nghiệm entropy. Với $u = 2, 1, 0$ và $d = 1$, đây chính là @ex:pcs-merge.
:::

::: solution exr:pcs-four-pieces
Có ba bước nhảy. Từ $0$ tới $-a$, tốc độ là $-\frac a2$, từ $-a$ tới $a$ là $0$, và từ $a$ tới $0$ là $\frac a2$. Đây là tốc độ của ba đường thẳng. Theo @thm:pcs-rankine-hugoniot, phương trình tích phân đúng với các hàm thử trên $t > 0$ gần mỗi đường thẳng, do đó đúng với mọi hàm thử có giá nhỏ. Mọi hàm thử là tổng hữu hạn của những hàm như vậy. Dữ kiện được nhận, vì $\int |u(x, t)| \, dx = a^2t \to 0$. Vậy $u$ là một nghiệm tích phân theo @lem:pcs-start. Các bước nhảy tại $x = \pm\frac{at}{2}$ đi xuống. Bước nhảy tại $x = 0$ đi lên từ $-a$ tới $a$ và không được phép. Nghiệm entropy là $0$, theo @cor:pcs-unique.
:::

::: solution exr:pcs-energy
1. Cho $|u| \le B$. Với $u$ cố định, ta có $\int_{-B}^B |u - k| \, dk = \frac12 (u + B)^2 + \frac12 (B - u)^2 = u^2 + B^2$ và
$$ \int_{-B}^B Q(u, k) \, dk = \int_{-B}^u \tfrac12 (u^2 - k^2) \, dk - \int_u^B \tfrac12 (u^2 - k^2) \, dk = \tfrac23 u^3 . $$
Ta lấy tích phân @eq:pcs-entropy theo $k$ từ $-B$ tới $B$ và đổi thứ tự lấy tích phân. Kết quả là $\iint \big( (u^2 + B^2)\psi_t + \frac23 u^3\psi_x \big) \ge 0$. Hằng số $B^2$ đóng góp $0$. Chia cho $2$ ta được khẳng định.
2. Đặt $\eta = \frac12 u^2$ và $q = \frac13 u^3$. Như trong @ex:pcs-entropy-loss, lượng mất đi trên mỗi đơn vị thời gian là $q(u_-) - q(u_+) - s\big( \eta(u_-) - \eta(u_+) \big)$ với $s = \frac12 (u_- + u_+)$. Lượng này bằng
$$ (u_- - u_+) \Big( \frac{u_-^2 + u_-u_+ + u_+^2}{3} - \frac{(u_- + u_+)^2}{4} \Big) = \frac{(u_- - u_+)^3}{12} . $$
Trong @ex:pcs-box với $t > 2$, năng lượng là $\int_0^{\sqrt{2t}} \frac{x^2}{2t^2} \, dx = \frac{(2t)^{3/2}}{6t^2} = \frac{\sqrt2}{3} t^{-1/2}$. Nó giảm với tốc độ $\frac{\sqrt2}{6} t^{-3/2}$. Bước nhảy là $\sqrt{2/t}$, và $\frac{1}{12} (2/t)^{3/2} = \frac{\sqrt2}{6} t^{-3/2}$.
:::

::: solution exr:pcs-decay-proof
Cho $t > 0$, $x \notin N_t$ và $w = u(x, t)$. Cho $w > 0$. Theo @eq:pcs-one-sided, mọi $y < x$ nằm ngoài $N_t$ thỏa mãn $u(y, t) \ge w - \frac{x - y}{\theta t}$. Vế phải dương khi $x - \theta tw < y < x$, và tích phân của nó trên khoảng này là $\frac12 \theta tw^2$. Vậy
$$ \tfrac12 \theta tw^2 \le \int_{-\infty}^\infty |u(y, t)| \, dy . $$
Nếu $w < 0$, ta dùng $u(y, t) \le w + \frac{y - x}{\theta t}$ khi $x < y < x + \theta t|w|$ và được cùng kết quả. Với hầu hết $t$, @eq:pcs-l1 với $v = 0$ và $h = 0$ chặn tích phân bởi $\int |g| \, dy$. Điều này chứng minh @eq:pcs-decay với hầu hết $t$.

Với một $t$ bất kỳ khác, ta lấy các thời điểm $t_j \to t$ như vậy. Cho $x \notin N_t$. Ta cần các điểm $x_j \to x$ với $x_j \notin N_{t_j}$ và $u(x_j, t_j) \to u(x, t)$. Mọi dãy $x_j \notin N_{t_j}$ với $x_j \to x$ đều dùng được. Các điểm cực tiểu $y(x_j, t_j)$ bị chặn (@thm:phj-hopf-lax), và do tính liên tục của $A$, mỗi giới hạn của chúng là một điểm cực tiểu ứng với $(x, t)$. Chỉ có một điểm như vậy, nên $y(x_j, t_j) \to y(x, t)$, và @eq:pcs-lax-oleinik cho khẳng định.
:::

::: solution exr:pcs-cole-hopf-proof
Bước 1, phương trình nhiệt. Đặt $\phi_0 = e^{-G/(2\varepsilon)}$. Vì $|G(x)| \le B|x|$, với mỗi $a > 0$ có một số $A_1$ với $|\phi_0(x)| \le e^{B|x|/(2\varepsilon)} \le A_1e^{ax^2}$. Vậy @thm:pht-cauchy cho một nghiệm $v$ của $v_t = v_{xx}$ với dữ kiện $\phi_0$ trên $0 < t < T_a$, và $T_a \to \infty$ khi $a \to 0$. Đặt $\phi(x, t) = v(x, \varepsilon t)$. Khi đó $\phi_t = \varepsilon\phi_{xx}$, và
$$ \phi(x, t) = \frac{1}{\sqrt{4\pi\varepsilon t}} \int_{-\infty}^\infty e^{-(x - y)^2/(4\varepsilon t)} e^{-G(y)/(2\varepsilon)} \, dy = \frac{1}{\sqrt{4\pi\varepsilon t}} \int_{-\infty}^\infty e^{-A(y; x, t)/(2\varepsilon)} \, dy . $$
Hàm này dương và có đạo hàm mọi cấp. Đạo hàm theo $x$ có thể lấy dưới dấu tích phân. Nó mang theo thừa số $-\frac{x - y}{2\varepsilon t}$, nên $-2\varepsilon \frac{\phi_x}{\phi}$ chính là @eq:pcs-cole-hopf-solution.

Bước 2, phương trình. Đặt $U = -2\varepsilon \log \phi$. Phép tính trước @eq:pcs-cole-hopf cho thấy $U_t + \frac12 (U_x)^2 = \varepsilon U_{xx}$. Ta lấy đạo hàm theo $x$. Với $u^\varepsilon = U_x$, đây chính là @eq:pcs-viscous-burgers.

Bước 3, một trung bình. Hàm $e^{-A(y; x, t)/(2\varepsilon)}$ Lipschitz địa phương theo $y$ và dần tới $0$ khi $|y| \to \infty$. Với hầu hết $y$, đạo hàm của nó là $\frac{1}{2\varepsilon} \big( \frac{x - y}{t} - g(y) \big) e^{-A/(2\varepsilon)}$. Tích phân của đạo hàm bằng $0$. Vậy trong @eq:pcs-cole-hopf-solution, ta có thể thay $\frac{x - y}{t}$ bằng $g(y)$. Do đó $u^\varepsilon(x, t)$ là một trung bình của $g$, và $|u^\varepsilon| \le B$.

Bước 4, dữ kiện. Cho $g$ liên tục tại $x_0$. Ta đặt $y = x + \sqrt t \, z$. Khi đó $A(y; x, t) = \frac{z^2}{2} + G(x + \sqrt t \, z)$, và ta chia tử số và mẫu số cho $e^{-G(x)/(2\varepsilon)}$. Với $t \le 1$, trọng số của $z$ nằm giữa $e^{-(z^2/2 + B|z|)/(2\varepsilon)}$ và $e^{-(z^2/2 - B|z|)/(2\varepsilon)}$. Vậy
$$ |u^\varepsilon(x, t) - g(x_0)| \le C \int_{-\infty}^\infty |g(x + \sqrt t \, z) - g(x_0)| \, e^{-(z^2/2 - B|z|)/(2\varepsilon)} \, dz , $$
trong đó $\frac1C$ là tích phân của cận dưới. Khi $(x, t) \to (x_0, 0)$, hàm dưới dấu tích phân dần tới $0$ với mỗi $z$. Nó bị chặn bởi một hàm khả tích, nên theo định lý hội tụ bị trội, tích phân dần tới $0$.
:::

::: solution exr:pcs-cubic
Một sóng xung kích đơn lẻ từ $1$ tới $-1$ có tốc độ $1$, và dây cung là $y = k$. Với $-1 < k < 0$, ta có $k^3 > k$, nên @eq:pcs-chord không đúng.

Với một sóng xung kích từ $1$ tới $w$, tốc độ là $1 + w + w^2$. Tốc độ này bằng $f'(w) = 3w^2$ nếu $2w^2 - w - 1 = 0$, nên $w = -\frac12$, và tốc độ là $\frac34$. Điều kiện @eq:pcs-chord đúng: $k^3 - \frac34 k - \frac14 = (k - 1)(k + \frac12)^2 \le 0$ khi $k \le 1$. Từ $-\frac12$ xuống $-1$, thông lượng lõm, nên có một quạt với $3u^2 = \frac xt$ và $u < 0$. Nghiệm là
$$ u = 1 \ \Big( \frac xt < \frac34 \Big) , \qquad u = -\sqrt{\frac{x}{3t}} \ \Big( \frac34 < \frac xt < 3 \Big) , \qquad u = -1 \ \Big( \frac xt > 3 \Big) . $$
Trong quạt, $u$ thuộc lớp $C^1$ và thỏa mãn $u_t + 3u^2u_x = 0$. Tại $x = 3t$, nghiệm liên tục, tức là một bước nhảy có độ cao $0$. Vậy @prop:pcs-entropy-jump áp dụng được trên cả hai đường thẳng. Dữ kiện được nhận, vì $u = g$ khi $x < 0$ và $x > 3t$. Nghiệm là một sóng xung kích và một quạt tiếp xúc nhau.
:::

::: solution exr:pcs-l1-scheme
Chỉ cần xét một bước. Đặt $\mu = \frac\tau h$, và cho $U'$ và $V'$ là các giá trị sau một bước từ $U$ và $V$. Đặt $W_j = \max(U_j, V_j)$, với các giá trị $W'$ sau một bước. Theo phần 1 của @prop:pcs-godunov, $W_j' \ge U_j'$ và $W_j' \ge V_j'$. Vậy $\max(U_j' - V_j', 0) \le W_j' - V_j'$. Ta cộng theo $|j| \le J$. Các thông lượng bên trong triệt tiêu nhau:
$$ \sum_{|j| \le J} (W_j' - V_j') = \sum_{|j| \le J} (W_j - V_j) - \mu \big( F(W_J, W_{J+1}) - F(V_J, V_{J+1}) \big) + \mu \big( F(W_{-J-1}, W_{-J}) - F(V_{-J-1}, V_{-J}) \big) . $$
Vì $|W_j - V_j| \le |U_j - V_j| \to 0$ khi $|j| \to \infty$ và $F$ Lipschitz trên các tập bị chặn, hai số hạng cuối dần tới $0$ khi $J \to \infty$. Vì $W_j - V_j = \max(U_j - V_j, 0)$ nên
$$ \sum_j \max(U_j' - V_j', 0) \le \sum_j \max(U_j - V_j, 0) . $$
Ta đổi vai trò của $U$ và $V$ rồi cộng hai bất đẳng thức.
:::

::: solution exr:pcs-lax1957
Ta dùng hàm $G(y) = \int_{-\infty}^y g \, dx$. Nó khác hàm trong @eq:pcs-action một hằng số, nên các điểm cực tiểu là như nhau. Nó bằng $0$ khi $y \le -R$ và bằng $m = \int g \, dx$ khi $y \ge R$. Ngoài ra $\min G = -P$, và $Q = m + P$. Các giá trị $y = \mp R$ cho thấy $P, Q \ge 0$.

1. Cho $U$ là nghiệm Hopf-Lax với dữ kiện $G$. Với $t$ cố định, $U(x, t) = 0$ ở xa về bên trái và $U(x, t) = m$ ở xa về bên phải, vì ở đó $u = 0$ và điểm cực tiểu duy nhất là $y = x$. Hình nón trong @eq:pcs-contraction cũng cho điều này. Vậy $\int_{-\infty}^y u(x, t) \, dx = U(y, t)$. Ta có $\min_y U(y, t) = \min_y \min_z \big( \frac{(y - z)^2}{2t} + G(z) \big) = \min G = -P$. Tích phân $m$ của $u(\cdot, t)$ không đổi, nên $Q$ cũng không đổi.

2. Cho $x > R$ và $x \notin N_t$. Với $y \ge R$, giá trị nhỏ nhất của $A$ là $m$, tại $y = x$. Với $y < -R$, giá trị lớn hơn giá trị tại $y = -R$. Với $|y| \le R$, giá trị nhỏ nhất nằm giữa $\frac{(x - R)^2}{2t} - P$ và $\frac{(x + R)^2}{2t} - P$. Ta so sánh với $m = Q - P$. Nếu $x > \sqrt{2Qt} + R$ thì $y(x, t) = x$ và $u = 0 = N$. Nếu $x < \sqrt{2Qt} - R$ thì $|y(x, t)| \le R$, và $|u - N| = \frac{|y|}{t} \le \frac Rt$. Trong khoảng còn lại có độ dài không quá $2R$, $u$ bằng $0$ hoặc $\frac{x - y}{t}$ với $|y| \le R$. Do đó $|u|$ và $|N|$ không vượt quá $\sqrt{2Q/t} + \frac{2R}{t}$. Với $x < -R$, điều tương tự đúng với $P$. Với $|x| \le R$, ta có $|y(x, t)| \le R$, vì mỗi $y$ ở bên ngoài đều kém hơn đầu mút gần hơn của $[-R, R]$. Vậy $|u| \le \frac{2R}{t}$ và $|N| \le \frac Rt$. Ta cộng các phần lại:
$$ \int |u - N| \, dx \le \frac Rt \big( \sqrt{2Qt} + \sqrt{2Pt} \big) + 2 \cdot 2R \cdot 2\Big( \sqrt{\frac{2\max(P, Q)}{t}} + \frac{2R}{t} \Big) + 2R \cdot \frac{3R}{t} \le \frac{C}{\sqrt t} . $$
Diện tích của hai tam giác của $N$ là $P$ và $Q$. Vậy với $t$ lớn, chỉ có thể thấy được hai con số này, sai khác một sai số dần tới $0$.

3. Cho $f$ lồi đều, và giả sử $f(0) = f'(0) = 0$ sau một phép đổi biến như trong phần 3 của @chk:pcs-opening. Với $t$ lớn, các giá trị $u$ nhỏ theo @prop:pcs-decay, và $f(u)$ gần bằng $\frac12 f''(0)u^2$. Vậy ta có thể chờ đợi $N = \frac{x}{f''(0)t}$ giữa $-\sqrt{2Pf''(0)t}$ và $\sqrt{2Qf''(0)t}$. Hãy so sánh điều này với văn bản của bài báo.
:::

::: solution exr:pcs-oleinik1957
1. Trong Bước 5 của chứng minh @thm:pcs-lax-oleinik, chỉ có ba tính chất của $u$ được dùng. Nó bị chặn, nó thỏa mãn phương trình tích phân với các hàm thử trên $t > 0$, và nó có chặn @eq:pcs-one-sided tại hầu hết mọi điểm. Với $E$ thay cho $\frac1\theta$, các giá trị trung bình thỏa mãn $(u_\varepsilon)_x \le \frac{E}{t_0}$ trên giá của $\psi$, và phần còn lại không thay đổi. Vậy $u$ thỏa mãn @eq:pcs-entropy. Theo giả thiết, nó nhận dữ kiện, nên nó là một nghiệm entropy. Theo @cor:pcs-unique, nó là nghiệm duy nhất, và nó được cho bởi @eq:pcs-lax-oleinik.
2. Ý tưởng cần tìm là một chứng minh bằng đối ngẫu. Với hai nghiệm $u$ và $v$, ta viết $f(u) - f(v) = b(x, t)(u - v)$ với $b = \int_0^1 f'(v + s(u - v)) \, ds$. Nếu dữ kiện bằng nhau thì các phương trình tích phân cho $\iint (u - v)(\psi_t + b\psi_x) = 0$. Nếu ta giải được phương trình vận chuyển tuyến tính $\psi_t + b\psi_x = \chi$ với mỗi hàm thử $\chi$ thì $u = v$. Hàm $b$ không liên tục, nên trước hết nó được làm trơn. Chặn một phía nói rằng $b_x$ bị chặn trên. Vậy các đường đặc trưng của $b$ không rời xa nhau quá nhanh khi $t$ tăng, và điều này cho một chặn của $\psi_x$.
:::

::: solution exr:pcs-order
Chương trình `examples/N9/conservation/conservation.go` chứa lược đồ và các trung bình chính xác. Các sai số là

| $h$ | sai số tại $t = 1$ | bậc | sai số tại $t = 4$ | bậc |
| --- | --- | --- | --- | --- |
| $1/20$ | $0.06024$ | | $0.06240$ | |
| $1/40$ | $0.03494$ | $0.79$ | $0.03638$ | $0.78$ |
| $1/80$ | $0.02000$ | $0.80$ | $0.02083$ | $0.80$ |
| $1/160$ | $0.01130$ | $0.82$ | $0.01175$ | $0.83$ |
| $1/320$ | $0.00631$ | $0.84$ | $0.00655$ | $0.84$ |

Bậc là logarit cơ số $2$ của thương hai sai số. Nó nhỏ hơn $1$ và tăng chậm. Tại $t = 1$, thương của sai số và $h\log\frac1h$ giảm từ $0.40$ xuống $0.35$. Vậy sai số diễn biến gần như $h\log\frac1h$. Một nghiệm có sóng xung kích và không có quạt sẽ cho sai số tỉ lệ với $h$, vì lược đồ giữ sóng xung kích trong phạm vi vài ô. Thừa số logarit đến từ điểm bắt đầu của quạt tại bước nhảy của dữ kiện, nơi độ dốc $\frac1t$ của quạt lớn. Dữ kiện liên tục tăng từ $0$ lên $1$ trên một khoảng cho sai số tỉ lệ với $h$, mặc dù nghiệm có cùng hai góc.
:::

::: solution exr:pcs-lean
Tử số là $\frac12 (b - a)(b + a)$, và ta giản ước $b - a \ne 0$.

```lean
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

theorem shock_speed (a b : ℝ) (h : a ≠ b) :
    (b ^ 2 / 2 - a ^ 2 / 2) / (b - a) = (a + b) / 2 := by
  have h' : b - a ≠ 0 := sub_ne_zero.mpr h.symm
  field_simp
  ring
```
:::
