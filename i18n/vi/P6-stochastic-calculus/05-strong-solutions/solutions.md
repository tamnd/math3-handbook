---
title: Lời giải
source: content/P6-stochastic-calculus/05-strong-solutions/solutions.md
source_hash: "e44f910d"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ssde-opening
1. $S_1 > 100 e^{0.05}$ có nghĩa là $0.03 + 0.2 B_1 > 0.05$, tức là $B_1 > 0.1$. Vậy xác suất là $1 - \Phi(0.1) = 0.4602$, nhỏ hơn một nửa.
2. Trung vị tăng với tốc độ $\mu - \frac12 \sigma^2$, và tốc độ này là $0$ khi $\sigma = \sqrt{0.1} = 0.3162$.
:::

::: answer chk:ssde-definitions
1. Công thức Itô cho $d e^{B_t} = e^{B_t} \, dB_t + \frac12 e^{B_t} \, dt$, nên $b(x) = x/2$ và $\sigma(x) = x$.
2. Ở ngoài một tập có độ đo không, đẳng thức đúng đồng thời với mọi $t$ hữu tỉ, vì hợp đếm được của các tập có độ đo không cũng có độ đo không. Cả hai quá trình đều liên tục, nên khi đó chúng trùng nhau tại mọi $t$.
:::

::: answer chk:ssde-lipschitz
1. Có, với $K = 2$. Cả $\sin$ và $\sqrt{1 + x^2}$ đều có đạo hàm bị chặn bởi $1$, và $\lvert \sin x \rvert + \sqrt{1 + x^2} \le 2 + \lvert x \rvert \le 2 (1 + \lvert x \rvert)$.
2. Một quỹ đạo liên tục bị chặn trên $[0, T]$, nên $\tau_N > T$ với $N$ đủ lớn, và $\tau_N \to \infty$. Tính liên tục cũng cho $\lvert X_{t \wedge \tau_N} \rvert \le N$ khi $\lvert \xi \rvert < N$, và điều đó làm cho $g$ bị chặn.
:::

::: answer chk:ssde-flows
1. Theo phép đẳng cự Itô, tích phân trên $[s, t]$ có mômen bậc hai $\mathbb{E} \int_s^t \lvert \sigma \rvert^2 \, dr$, có cỡ $t - s$, nên độ lớn của nó có cỡ $\sqrt{t - s}$, như với $B_t - B_s$.
2. Chứng minh cần $p > 2(d + 1) = 4$, nên mọi $p > 4$ đều dùng được.
:::

::: answer chk:ssde-markov
1. Ở đây $X^x_s = x + B_s$, nên $P_s f(x) = \int_{\mathbb{R}} f(x + \sqrt s \, z) \, (2\pi)^{-1/2} e^{-z^2/2} \, dz$.
2. Bước 2 cần quá trình đã dịch thời gian giải cùng một phương trình với quá trình ban đầu. Với các hệ số phụ thuộc vào $t$, nó giải phương trình với $b(t + u, \cdot)$ và $\sigma(t + u, \cdot)$. Khi đó chứng minh cho $\mathbb{E}[f(X_{t + s}) \mid \mathcal{F}_t] = P_{t, t + s} f(X_t)$, trong đó $P_{t, t + s} f(y)$ là trung bình của $f$ tại thời điểm $t + s$ đối với nghiệm xuất phát từ $y$ tại thời điểm $t$.
:::

::: answer chk:ssde-linear
1. $d(e^{-t} X_t) = e^{-t} \, dB_t$, nên $X_t = \int_0^t e^{t - s} \, dB_s$, với phương sai $\int_0^t e^{2(t - s)} \, ds = (e^{2t} - 1)/2$.
2. Độ trôi $-x/(1 - t)$ có hằng số Lipschitz $1/(1 - t)$ tại thời điểm $t$. Hằng số này bị chặn trên $[0, T]$ khi $T < 1$, và không bị chặn trên $[0, 1)$.
:::

::: answer chk:ssde-explosion
1. Không. Với $x_0 < 0$, mẫu số $1 - x_0 t = 1 + \lvert x_0 \rvert t$ không bao giờ bằng không, và $x(t) \to 0$.
2. $\mathcal{L} V(x) = \frac12 x^2 \cdot 2 + x \cdot 2x = 3 x^2 \le 3 (1 + x^2)$. Một hằng số $c < 3$ không đủ khi $\lvert x \rvert$ lớn, nên $c$ nhỏ nhất là $3$.
:::

::: answer chk:ssde-yamada
1. Có. Vì $u \log^2(1/u) \to 0$ khi $u \downarrow 0$, hàm dưới dấu tích phân $1/(u^2 \log^2(1/u))$ không nhỏ hơn $1/u$ gần $0$, và tích phân của $1/u$ phân kỳ.
2. Mọi trung bình trong chứng minh đều là của một quá trình dừng tại $\tau$, quá trình này ở lại trong $[-N, N]$, và $\tau = 0$ ở những chỗ $\lvert X_0 \rvert \ge N$. Vậy mọi trung bình đều hữu hạn, dù phân phối của $X_0$ là gì.
:::

::: answer chk:ssde-euler
1. Số hạng dẫn đầu cho $3.033 \sqrt h = 0.01$, nên $h = 1.1 \cdot 10^{-5}$, tức là khoảng $92000$ bước. Trong các lũy thừa của hai, $2^{-17}$ là số đầu tiên đủ nhỏ.
2. Lược đồ cộng thêm $b h + \sigma \Delta B$ ở mỗi bước, nên $X^h_{t_k} = \xi + b t_k + \sigma B_{t_k}$, và đó là nghiệm chính xác tại các điểm lưới. Theo @eq:ssde-em-continuous, nó chính xác tại mọi thời điểm.
:::

## Bài tập

::: solution exr:ssde-ou-solve
Theo quy tắc tích, $d(e^t X_t) = e^t X_t \, dt + e^t (-X_t \, dt + dB_t) = e^t \, dB_t$. Vậy $X_t = e^{-t} x + \int_0^t e^{-(t - s)} \, dB_s$. Hàm dưới dấu tích phân là tất định và thuộc $L^2$, nên tích phân có trung bình $0$, và $\mathbb{E} X_t = e^{-t} x$.
:::

::: solution exr:ssde-gbm-median
Giá trị $S_t = s \exp((\mu - \frac12 \sigma^2) t + \sigma B_t)$ là một hàm đơn điệu của $B_t$, và trung vị của $B_t$ là $0$. Vậy trung vị của $S_t$ là giá trị khi $B_t = 0$, tức là $s e^{(\mu - \sigma^2/2) t}$. Theo @prop:ssde-gbm, $\mathbb{E} S_t = s e^{\mu t}$, và $S_t > \mathbb{E} S_t$ có nghĩa là $\sigma B_t > \frac12 \sigma^2 t$. Với $B_t = \sqrt t \, Z$, biến cố này có xác suất $\mathbb{P}(Z > \frac12 \lvert \sigma \rvert \sqrt t)$, và xác suất đó dần tới $0$.
:::

::: solution exr:ssde-ou-variance
Theo @eq:ssde-ou, $X_s - \mathbb{E} X_s = \sigma \int_0^s e^{-\theta (s - r)} \, dB_r$, và tương tự với $t$. Theo @eq:itoi-wiener-covariance,
$$ \operatorname{Cov}(X_s, X_t) = \sigma^2 \int_0^s e^{-\theta (s - r)} e^{-\theta (t - r)} \, dr = \frac{\sigma^2}{2\theta} \big( e^{-\theta (t - s)} - e^{-\theta (t + s)} \big) . $$
Khi $s = t$, đây là phương sai trong @prop:ssde-ou. Khi $s \to \infty$ và $t - s$ cố định, số hạng thứ hai dần tới $0$.
:::

::: solution exr:ssde-bridge-half
Theo phép đẳng cự, $\operatorname{Var} X_t = (1 - t)^2 \int_0^t (1 - s)^{-2} \, ds = (1 - t)^2 \big( \frac{1}{1 - t} - 1 \big) = t (1 - t)$. Tại $t = \frac12$, giá trị này là $\frac14$, và hiệp phương sai $\min(s, t) - st$ của @def:gpr-bridge tại $s = t = \frac12$ cũng là $\frac12 - \frac14$.
:::

::: solution exr:ssde-linear-gronwall
Hiệu $\Delta$ giải $d\Delta = \alpha \Delta \, dt + \gamma \Delta \, dB$ với $\Delta_0 = 0$. Theo công thức Itô,
$$ d(\Delta^2) = 2 \Delta \, d\Delta + \gamma^2 \Delta^2 \, dt = (2\alpha + \gamma^2) \Delta^2 \, dt + 2 \gamma \Delta^2 \, dB . $$
Đặt $\tau_N = \inf \{ t : \lvert \Delta_t \rvert \ge N \}$ và $g(t) = \mathbb{E} \Delta^2_{t \wedge \tau_N} \le N^2$. Khi dừng tại $\tau_N$, hàm dưới dấu tích phân $2\gamma \Delta^2$ bị chặn bởi $2 \lvert \gamma \rvert N^2$, nên tích phân ngẫu nhiên có trung bình $0$. Do đó
$$ g(t) = (2\alpha + \gamma^2) \, \mathbb{E} \int_0^{t \wedge \tau_N} \Delta_s^2 \, ds \le \lvert 2\alpha + \gamma^2 \rvert \int_0^t g(s) \, ds , $$
vì $\Delta_s^2 \le \Delta^2_{s \wedge \tau_N}$ với $s \le \tau_N$. @lem:ssde-gronwall với $a = 0$ cho $g = 0$. Vậy $\Delta = 0$ trên $[0, \tau_N]$, và $\tau_N \to \infty$ vì các quỹ đạo liên tục.
:::

::: solution exr:ssde-picard-hermite
Phép lặp là $X^0 = 1$ và $X^{n + 1}_t = 1 + \int_0^t X^n_s \, dB_s$, nên $X^1_t = 1 + B_t$ và $X^2_t = 1 + B_t + \frac12 (B_t^2 - t)$, vì $\int_0^t B_s \, dB_s = \frac12 (B_t^2 - t)$ theo công thức Itô.

Lấy đạo hàm @eq:itof-space-time theo $x$, ta được $\sum_n \theta^{n + 1} H_n/n! = \sum_n \theta^n \partial_x H_n/n!$, và so sánh các hệ số của $\theta^{k + 1}$ cho ta $\partial_x H_{k + 1} = (k + 1) H_k$. Mỗi $H_{k + 1}$ giải phương trình truyền nhiệt ngược, và $H_{k + 1}(0, 0) = 0$, vì vế trái của @eq:itof-space-time là $1$ tại $t = x = 0$. Vậy @cor:itof-time cho
$$ H_{k + 1}(t, B_t) = \int_0^t \partial_x H_{k + 1}(s, B_s) \, dB_s = (k + 1) \int_0^t H_k(s, B_s) \, dB_s . $$
Nếu $X^n = \sum_{k \le n} H_k/k!$, thì $X^{n + 1} = 1 + \sum_{k \le n} H_{k + 1}/(k + 1)! = \sum_{k \le n + 1} H_k/k!$, và đó là bước quy nạp. Theo @eq:itof-space-time với $\theta = 1$, giới hạn là $e^{B_t - t/2}$, hàm mũ ngẫu nhiên của $B$ (@thm:itof-exponential), và nó giải $dX = X \, dB$.
:::

::: solution exr:ssde-linear-noise
Đặt $V_t = \xi + (\beta - \gamma\delta) \int_0^t U_s^{-1} \, ds + \delta \int_0^t U_s^{-1} \, dB_s$ và $X = U V$. Vì $dU = U (\alpha \, dt + \gamma \, dB)$, móc là $d\langle U, V \rangle = \gamma U \cdot \delta U^{-1} \, dt = \gamma \delta \, dt$. Quy tắc tích cho ta
$$ dX = V \, dU + U \, dV + d\langle U, V \rangle = X (\alpha \, dt + \gamma \, dB) + (\beta - \gamma\delta) \, dt + \delta \, dB + \gamma\delta \, dt , $$
và đó là @eq:ssde-linear. Nghiệm là duy nhất theo @thm:ssde-existence. Số hạng $-\gamma\delta$ khử móc của $U$ với tích phân ngẫu nhiên mới trong $V$.
:::

::: solution exr:ssde-cir-moments
Đặt $m(t) = \mathbb{E} X_t$. Theo giả thiết, hàm dưới dấu tích phân $\sigma \sqrt{X}$ thuộc $L^2$ trên $[0, t]$, nên tích phân ngẫu nhiên có trung bình $0$, và $m(t) = x + \kappa \int_0^t (\theta - m(s)) \, ds$. Do đó $m' = \kappa (\theta - m)$ và
$$ \mathbb{E} X_t = \theta + (x - \theta) e^{-\kappa t} \to \theta . $$
Theo công thức Itô, $d(X^2) = \big( (2\kappa\theta + \sigma^2) X - 2\kappa X^2 \big) \, dt + 2\sigma X^{3/2} \, dB$. Dừng tại $\tau_N = \inf \{ t : X_t \ge N \}$, khi đó tích phân ngẫu nhiên có trung bình $0$, rồi cho $N \to \infty$: cả hai vế hội tụ theo định lý hội tụ bị trội với hàm trội $\sup_{s \le t} (X_s + X_s^2)$. Vậy $v(t) = \mathbb{E} X_t^2$ thỏa mãn $v' = (2\kappa\theta + \sigma^2) m - 2\kappa v$ với $v(0) = x^2$, và
$$ v(t) = x^2 e^{-2\kappa t} + (2\kappa\theta + \sigma^2) \Big( \frac{\theta}{2\kappa} (1 - e^{-2\kappa t}) + \frac{x - \theta}{\kappa} (e^{-\kappa t} - e^{-2\kappa t}) \Big) . $$
Khi $t \to \infty$, $v(t) \to \theta^2 + \sigma^2 \theta/(2\kappa)$, nên phương sai dần tới $\sigma^2 \theta/(2\kappa)$.
:::

::: solution exr:ssde-cubic
Các hệ số là Lipschitz địa phương. Với $V(x) = 1 + x^2$, $\mathcal{L} V(x) = 1 - 2x^4 \le 1 \le V(x)$, nên @thm:ssde-khasminskii áp dụng được với $c = 1$, và không có sự bùng nổ. Với độ trôi $+x^3$, $\mathcal{L} V = 1 + 2x^4$ không bị chặn bởi $c V$ nào, và tiêu chuẩn không áp dụng được. Thật ra nghiệm đó bùng nổ với xác suất dương. Khi xuất phát từ $x = 3$, đặt $Y = X - B$, nên $Y' = (Y + B)^3$. Trên biến cố $\lvert B_t \rvert \le 1$ với $t \le 1$, $z = Y - 1$ thỏa mãn $z' \ge z^3$ với $z(0) = 2$, nên nó không nhỏ hơn nghiệm của $z' = z^3$, và nghiệm này bùng nổ tại thời điểm $\frac18$.
:::

::: solution exr:ssde-flow-constant
Với $dX = b \, dt + dB$, ta có $X^x_t = x + b t + B_t$, đây là một phép tịnh tiến của $\mathbb{R}$. Với $dX = -X \, dt + dB$, @eq:ssde-ou cho $X^x_t = e^{-t} x + I_t$ với $I_t = \int_0^t e^{-(t - s)} \, dB_s$. Quy tắc tích cho ta $I_t = B_t - \int_0^t e^{-(t - s)} B_s \, ds$, biểu thức này xác định và liên tục theo $t$ với mọi $\omega$. Vậy $x \mapsto e^{-t} x + I_t(\omega)$ là một song ánh affine của $\mathbb{R}$ với ánh xạ ngược affine, tức là một phép đồng phôi.
:::

::: solution exr:ssde-em-gbm-formula
Mỗi bước nhân với $1 + \mu h + \sigma \Delta B_k$, nên ta được công thức dạng tích. Các số gia $\Delta B_k$ độc lập, và $S_T = S_0 \prod_k e^{(\mu - \sigma^2/2) h + \sigma \Delta B_k}$, nên cả ba trung bình trong $\mathbb{E} (S_T - S^h_T)^2$ tách thành tích theo $k$. Trước hết, $\mathbb{E} S_T^2 = S_0^2 e^{(2\mu + \sigma^2) T}$. Tiếp theo, với $Z$ có phân phối chuẩn với trung bình $0$ và phương sai $h$, $\mathbb{E} [Z e^{\sigma Z - \sigma^2 h/2}] = \sigma h$, nên
$$ \mathbb{E} \big[ e^{(\mu - \sigma^2/2) h + \sigma Z} (1 + \mu h + \sigma Z) \big] = e^{\mu h} (1 + \mu h + \sigma^2 h) . $$
Cuối cùng, $\mathbb{E} (1 + \mu h + \sigma Z)^2 = (1 + \mu h)^2 + \sigma^2 h$. Nhân trên $n$ bước, ta được công thức.

Về khai triển, $n \log (1 + (\mu + \sigma^2) h) = (\mu + \sigma^2) T - \frac12 (\mu + \sigma^2)^2 T h + O(h^2)$ và $n \log ((1 + \mu h)^2 + \sigma^2 h) = (2\mu + \sigma^2) T + (\mu^2 - \frac12 (2\mu + \sigma^2)^2) T h + O(h^2)$. Với $E = e^{(2\mu + \sigma^2) T}$, biểu thức trong ngoặc là
$$ E \Big( 1 - 2 + (\mu + \sigma^2)^2 T h + 1 + \big( \mu^2 - \tfrac12 (2\mu + \sigma^2)^2 \big) T h \Big) + O(h^2) = E \, \frac{\sigma^4}{2} \, T h + O(h^2) . $$
Căn bậc hai là $S_0 \sigma^2 e^{(\mu + \sigma^2/2) T} \sqrt{T h/2} \, (1 + O(h))$.
:::

::: solution exr:ssde-lamperti
Ở đây $F' = 1/\sigma$ và $F'' = -\sigma'/\sigma^2$. Công thức Itô cho
$$ dY = \frac{b(X)}{\sigma(X)} \, dt + dB - \frac12 \frac{\sigma'(X)}{\sigma(X)^2} \sigma(X)^2 \, dt = \Big( \frac{b}{\sigma} - \frac{\sigma'}{2} \Big) (F^{-1}(Y)) \, dt + dB . $$
Với chuyển động Brown hình học, $b(x) = \mu x$ và $\sigma(x) = \sigma x$ trên $(0, \infty)$, nơi $S$ nhận giá trị. Khi đó $b/\sigma - \sigma'/2 = \mu/\sigma - \sigma/2$ là hằng số, nên $Y = (\log S)/\sigma$ là một chuyển động Brown với độ trôi $\mu/\sigma - \sigma/2$. Đây lại là @eq:ssde-gbm-solution.
:::

::: solution exr:ssde-cube
$X = 0$ giải phương trình, vì cả hai vế đều bằng không. Với $X = B^3$, căn bậc ba thực cho $X^{1/3} = B$ và $X^{2/3} = B^2$, và công thức Itô cho $d(B^3) = 3B^2 \, dB + 3B \, dt = 3 X^{1/3} \, dt + 3 X^{2/3} \, dB$. Hệ số khuếch tán thỏa mãn giả thiết của @thm:ssde-yamada: $\lvert x^{2/3} - y^{2/3} \rvert \le \lvert x - y \rvert^{2/3}$, và $h(u) = 3 u^{2/3}$ thỏa mãn @eq:ssde-osgood, vì $\frac23 \ge \frac12$. Độ trôi $3 x^{1/3}$ không Lipschitz tại $0$, và đây chính là giả thiết không được thỏa mãn.
:::

::: solution exr:ssde-cir-feller
Đặt $T = T_a \wedge T_b$. Trên $[a, b]$, toán tử sinh là $\mathcal{L} f = \frac12 \sigma^2 y f'' + \kappa (\theta - y) f'$. Với $g(y) = e^{\lambda y}$ và $\lambda > 0$, $\mathcal{L} g \ge e^{\lambda a} (\frac12 \sigma^2 a \lambda^2 - \kappa b \lambda) \ge 1$ trên $[a, b]$ khi $\lambda$ lớn. Khi đó $g(X_{t \wedge T}) - \int_0^{t \wedge T} \mathcal{L} g(X_s) \, ds$ là một martingale, vì hàm dưới dấu tích phân ngẫu nhiên của nó bị chặn, và $\mathbb{E}(t \wedge T) \le \mathbb{E} g(X_{t \wedge T}) \le e^{\lambda b}$. Theo định lý hội tụ đơn điệu, $\mathbb{E} T \le e^{\lambda b}$, nên $T < \infty$ hầu chắc chắn.

Thay $s$ ở ngoài $[a/2, 2b]$ bằng một hàm làm cho nó thuộc $C^2$ trên $\mathbb{R}$. Khi đó $\mathcal{L} s = 0$ trên $[a, b]$, nên $s(X_{t \wedge T})$ là một martingale bị chặn, và khi $t \to \infty$, $s(x) = \mathbb{E} s(X_T) = s(a) p + s(b) (1 - p)$ với $p = \mathbb{P}(T_a < T_b)$. Điều này cho công thức.

Với $\nu \ge 1$, $s'(y) \ge y^{-\nu}$ trên $(0, 1]$, nên $s(a) \to -\infty$ khi $a \downarrow 0$. Cho $T_0$ là thời điểm chạm $0$. Một quỹ đạo liên tục xuất phát từ $x$ đi qua $a$ trước khi tới $0$, nên $\mathbb{P}(T_0 < T_b) \le \mathbb{P}(T_a < T_b) \to 0$ khi $a \downarrow 0$. Vì các quỹ đạo liên tục, $T_b \to \infty$ khi $b \to \infty$, và $\mathbb{P}(T_0 < \infty) = 0$.
:::

::: solution exr:ssde-ou-markov
Theo @eq:ssde-ou tại các thời điểm $t + s$ và $t$,
$$ X_{t + s} = e^{-\theta s} X_t + \sigma \int_t^{t + s} e^{-\theta (t + s - r)} \, dB_r . $$
Tích phân $I$ là giới hạn của các tổng gồm những số hạng $e^{-\theta(t + s - r_k)} (B_{r_{k + 1}} - B_{r_k})$ với $r_k \ge t$, nên nó độc lập với $\mathcal{F}_t$, và nó có phân phối Gauss với trung bình $0$ và phương sai $v_s = \sigma^2 (1 - e^{-2\theta s})/(2\theta)$. Với $A \in \mathcal{F}_t$ và $f$ là một hàm Borel bị chặn, tính độc lập và định lý Fubini cho $\mathbb{E}[f(e^{-\theta s} X_t + I) ; A] = \mathbb{E}[P_s f(X_t) ; A]$ với
$$ P_s f(x) = \int_{\mathbb{R}} f \big( e^{-\theta s} x + \sqrt{v_s} \, z \big) \, (2\pi)^{-1/2} e^{-z^2/2} \, dz . $$
Vậy $\mathbb{E}[f(X_{t + s}) \mid \mathcal{F}_t] = P_s f(X_t)$.
:::

::: solution exr:ssde-holder-alpha
1. Với $0 < \alpha \le 1$, $\lvert \lvert x \rvert^\alpha - \lvert y \rvert^\alpha \rvert \le \lvert x - y \rvert^\alpha$, và $h(u) = u^\alpha$ thỏa mãn @eq:ssde-osgood khi và chỉ khi $2\alpha \ge 1$. Vậy với $\alpha \ge \frac12$, @thm:ssde-yamada với $b = 0$ cho tính duy nhất theo quỹ đạo. Vì $0$ là một nghiệm, mọi nghiệm xuất phát từ $0$ đều bằng $0$.
2. Vì $\mathbb{E} \lvert Z \rvert^{-2\alpha} < \infty$ với một biến chuẩn tắc $Z$ và $2\alpha < 1$, ta có $\mathbb{E} A_t = \mathbb{E} \lvert Z \rvert^{-2\alpha} \int_0^t s^{-\alpha} \, ds < \infty$, nên $A$ hữu hạn. Hàm dưới dấu tích phân của nó dương, nên $A$ liên tục và tăng ngặt. Theo phép co giãn, $A_t$ có cùng phân phối với $t^{1 - \alpha} A_1$, nên $\mathbb{P}(A_t \le M) \to 0$ khi $t \to \infty$ với mọi $M$, và $A_\infty = \infty$. Vậy hàm ngược $\gamma = A^{-1}$ xác định trên $[0, \infty)$, liên tục và tăng ngặt. Mỗi $\gamma_t$ là một thời điểm dừng, vì $\{ \gamma_t \le u \} = \{ A_u \ge t \}$. Đặt $\mathcal{G}_t = \mathcal{F}_{\gamma_t}$. Với mỗi $n$, các martingale $W_{u \wedge n}$ và $W_{u \wedge n}^2 - u \wedge n$ được đóng bởi các giá trị của chúng tại $u = n$, nên phép dừng tùy chọn tại các thời điểm $\gamma_t$ cho thấy $W_{\gamma_t \wedge n}$ và $W_{\gamma_t \wedge n}^2 - \gamma_t \wedge n$ là các martingale đối với $(\mathcal{G}_t)$. Chúng là $X = W_\gamma$ và $X^2 - \gamma$ được dừng tại $A_n$, vốn là một thời điểm dừng đối với $(\mathcal{G}_t)$, vì $\gamma_t \ge n$ khi và chỉ khi $t \ge A_n$. Vì $A_n \to \infty$, $X$ là một martingale địa phương liên tục với $\langle X \rangle = \gamma$. Phép đổi biến $u = A_r$ cho
$$ \int_0^t \lvert X_u \rvert^{2\alpha} \, du = \int_0^{\gamma_t} \lvert W_r \rvert^{2\alpha} \lvert W_r \rvert^{-2\alpha} \, dr = \gamma_t , $$
vì tổng thời gian $W$ ở tại $0$ bằng $0$. Theo cùng cách đó, $\int_0^t \mathbf{1}_{X_u = 0} \, du = \int_0^{\gamma_t} \mathbf{1}_{W_r = 0} \, dA_r = 0$. Vậy $\beta$ có $\langle \beta \rangle_t = \int_0^t \mathbf{1}_{X_u \ne 0} \, du = t$, và nó là một chuyển động Brown theo @thm:bdg-levy. Cuối cùng, $\int_0^t \lvert X \rvert^\alpha \, d\beta = X_t - \int_0^t \mathbf{1}_{X = 0} \, dX$, và tích phân cuối có móc $\int_0^t \mathbf{1}_{X_u = 0} \lvert X_u \rvert^{2\alpha} \, du = 0$. Vậy $X$ giải phương trình với nhiễu $\beta$, và $0$ cũng vậy. Vì $\langle X \rangle_t = \gamma_t > 0$ với $t > 0$, hai nghiệm này khác nhau, và tính duy nhất theo quỹ đạo không đúng.
:::

::: solution exr:ssde-em-gbm-mc
Phép kiểm tra trong `examples/P6/sde` gọi `GBMErrors(NewSource(6), 1, 1, 1, 1, ks, 4000)` với $k = 4, \dots, 10$ và so sánh với `EulerGBMError(1, 1, 1, 1, 1<<k)`.

| $h$ | Euler, mẫu | Euler, chính xác | Milstein, mẫu |
| --- | --- | --- | --- |
| $2^{-4}$ | $0.8252$ | $0.8805$ | $0.4335$ |
| $2^{-5}$ | $0.5392$ | $0.5988$ | $0.2265$ |
| $2^{-6}$ | $0.3675$ | $0.4114$ | $0.1132$ |
| $2^{-7}$ | $0.2668$ | $0.2858$ | $0.0595$ |
| $2^{-8}$ | $0.2097$ | $0.2002$ | $0.0284$ |
| $2^{-9}$ | $0.1363$ | $0.1408$ | $0.0146$ |
| $2^{-10}$ | $0.0940$ | $0.0993$ | $0.0072$ |

Các độ dốc tìm được là $0.506$ cho Euler-Maruyama và $0.988$ cho Milstein. Số hạng dẫn đầu của @exr:ssde-em-gbm-formula là $e^{1.5} \sqrt{h/2} = 3.169 \sqrt h$, và nó cho $0.0990$ tại $h = 2^{-10}$. Các sai số mẫu lệch không quá $11$ phần trăm so với các sai số chính xác, và dải này rộng hơn dải trong @ex:ssde-em-gbm. Với $\sigma = 1$, bình phương sai số có đuôi nặng, vì $S_1$ có phân phối lôga chuẩn với phương sai $\sigma^2 = 1$ của lôgarit của nó, và $4000$ quỹ đạo chỉ gặp được ít giá trị lớn.
:::

::: solution exr:ssde-gronwall-lean
Bổ đề `norm_le_gronwallBound_of_norm_deriv_right_le` chặn $\lvert f(t) \rvert$ bởi `gronwallBound δ K ε (t - a)` khi $\lvert f(a) \rvert \le \delta$ và $\lvert f'(t) \rvert \le K \lvert f(t) \rvert + \varepsilon$. Với $\delta = \lvert f(0) \rvert$, $\varepsilon = 0$ và $a = 0$, `gronwallBound_ε0` rút gọn cận này thành $\delta e^{K t}$.

```lean
import Mathlib

example (f f' : ℝ → ℝ) (K T : ℝ) (hf : ∀ t, HasDerivAt f (f' t) t)
    (hK : ∀ t, |f' t| ≤ K * |f t|) :
    ∀ t ∈ Set.Icc (0 : ℝ) T, |f t| ≤ |f 0| * Real.exp (K * t) := by
  intro t ht
  have h := norm_le_gronwallBound_of_norm_deriv_right_le (f := f) (f' := f')
    (δ := |f 0|) (K := K) (ε := 0) (a := 0) (b := T)
    (fun x _ => (hf x).continuousAt.continuousWithinAt)
    (fun x _ => (hf x).hasDerivWithinAt)
    (by simp [Real.norm_eq_abs])
    (fun x _ => by simpa [Real.norm_eq_abs] using hK x) t ht
  rw [gronwallBound_ε0, sub_zero] at h
  simpa [Real.norm_eq_abs] using h
```

Mã đã được kiểm tra với Lean 4.36.0 và Mathlib.
:::
