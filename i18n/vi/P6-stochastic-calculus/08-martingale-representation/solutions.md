---
title: Lời giải
source: content/P6-stochastic-calculus/08-martingale-representation/solutions.md
source_hash: "300245f1"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mrep-opening
1. Với $F = B_1$, hằng số là $0$ và hàm dưới dấu tích phân là $1$. Với $F = 5 + 2 B_{1/2}$, hằng số là $5$ và hàm dưới dấu tích phân là $2 \cdot \mathbf{1}_{[0, 1/2]}(s)$.
2. Với $H \in L^2(B^1)$, tích phân $H \cdot B$ là một martingale xuất phát từ $0$ (@thm:itoi-integral), nên $\int_0^1 H \, dB$ có trung bình $0$ và $\mathbb{E} F = c$.
:::

::: answer chk:mrep-ito-representation
1. Ở Bước 3 và ở Bước 5. @lem:mrep-dense chỉ với tới các biến cố của $\sigma(\mathcal{F}^0_S \cup \mathcal{N})$, nên Bước 3 chỉ áp dụng được cho $F$ khi $F$ đo được đối với σ-đại số đầy đủ hóa của quỹ đạo. Bước 5 cũng dùng điều này để chứng tỏ rằng $\mathcal{F}_0$ tầm thường. Bước 2 vẫn đúng với mọi bộ lọc mà đối với nó $B$ là một chuyển động Brown.
2. $M_t = \mathbb{E}[F \mid \mathcal{F}_t] = F$ với $t \ge \frac12$, nên $\int_{1/2}^1 H \, dB = M_1 - M_{1/2} = 0$, và phép đẳng cự cho $\mathbb{E} \int_{1/2}^1 H_s^2 \, ds = 0$.
:::

::: answer chk:mrep-martingales
1. Bất đẳng thức Doob (@prop:ctm-doob) chỉ chặn được cận trên đúng trên mọi $t \le T$ khi martingale dưới liên tục phải; với các quá trình khác, cận trên đúng đó thậm chí không nhất thiết đo được. Một martingale đối với $(\mathcal{F}_t)$ có một bản sửa đổi càdlàg theo @thm:ctm-cadlag, vì bộ lọc thỏa mãn các điều kiện thông thường, và định lý áp dụng cho bản sửa đổi đó.
2. $B_t^2 - t = \int_0^t 2 B_s \, dB_s$, nên $H = 2 B$. Theo @eq:mrep-exponential với $f = \theta$, $H_s = \theta \exp(\theta B_s - \theta^2 s/2)$.
:::

::: answer chk:mrep-chaos
1. $B_1^2 = \sum_k \Delta B_k^2 + \sum_{k \ne l} \Delta B_k \Delta B_l$. Tổng ngoài đường chéo là $I_2$ của phần ngoài đường chéo của $\mathbf{1}_{[0, 1]^2}$, còn $\sum_k \Delta B_k^2$ dần tới $1$ trong $L^2$, chính là biến phân bậc hai. Nếu giữ lại các ô đường chéo, ta sẽ được $B_1^2$, có trung bình $1$ và không trực giao với các hằng số; phép đẳng cự @eq:mrep-chaos-isometry sẽ không còn đúng. Lấy giới hạn, ta được $I_2(\mathbf{1}_{[0, 1]^2}) = B_1^2 - 1$.
2. $B_1^2 = 1 + I_2(\mathbf{1}_{[0, 1]^2})$. Với $g = \mathbf{1}_{[0, 1/2]}$ và $h = \mathbf{1}_{[0, 1]}$, áp dụng @prop:mrep-hermite cho $g + h$, $g$ và $h$ với $n = 2$, ta được $I_2(g \otimes h + h \otimes g) = 2 B_{1/2} B_1 - 2 \langle g, h \rangle$. Vậy $B_{1/2} B_1 = \frac12 + I_2(f_2)$ với $f_2 = \frac12 (g \otimes h + h \otimes g)$.
:::

::: answer chk:mrep-clark-ocone
1. $D_t F = \cos(B_{1/2}) \mathbf{1}_{[0, 1/2]}(t) + 2 B_1$. Với $t \le \frac12$, $\mathbb{E}[\cos(B_{1/2}) \mid \mathcal{F}_t] = \cos(B_t) e^{-(1/2 - t)/2}$, phần thực của $\mathbb{E}[e^{i B_{1/2}} \mid \mathcal{F}_t]$. Vậy $F = 1 + \int_0^{1/2} \cos(B_t) e^{-(1/2 - t)/2} \, dB_t + \int_0^1 2 B_t \, dB_t$.
2. Hàm dưới dấu tích phân không thích nghi, nên đây không phải là một tích phân Itô. Ta vẫn lập được các tổng trái, và chúng cho $\sum_k 3 B_1^2 \Delta B_k = 3 B_1^3$, gấp ba lần $F$. Trung bình có điều kiện bỏ đi phần của $D_t F$ nhìn vào tương lai.
:::

::: answer chk:mrep-filtration
1. Với $t < 1$, đồng xu độc lập với $\mathcal{F}_t$ và với $B$, nên trung bình có điều kiện là $\mathbb{E} \xi \cdot B_t = 0$. Với $t \ge 1$, nó là $\xi B_t$. Nó nhảy tại $t = 1$ từ $0$ tới $\xi B_1 \ne 0$, nên nó là một martingale đối với $(\mathcal{G}_t)$ mà không liên tục.
2. $\tau_n = \inf \{ t : \lvert B_t \rvert = 1 - 1/n \}$ với $n \ge 2$. Với bước nhảy đầu tiên $\tau$ của một quá trình Poisson có cường độ $1$, tính không nhớ của phân phối cho $Z_t = e^{-t}/2$ với $t < \tau$ và $Z_t = 0$ với $t \ge \tau$. Vậy $Z$ đạt tới $0$ bằng một bước nhảy, $M$ không liên tục, và $\inf \{ t : Z_t \le 1/n \} = \tau \wedge \log(n/2)$ bằng $\tau$ trên $\{ \tau < \log(n/2) \}$, chứ không đứng trước nó.
:::

## Bài tập

::: solution exr:mrep-square
$\mathbb{E}[B_1^2 \mid \mathcal{F}_s] = B_s^2 + 1 - s$, và $f(s, x) = x^2 + 1 - s$ thỏa mãn @eq:itof-backward-heat với $\partial_x f = 2x$ và $f(0, 0) = 1$. @cor:itof-time cho công thức cần tìm. Phép đẳng cự: $\mathbb{E} \int_0^1 4 B_s^2 \, ds = 2$, và $\operatorname{Var} B_1^2 = 3 - 1 = 2$.
:::

::: solution exr:mrep-exp-integrand
$\mathbb{E}[e^{\theta B_T} \mid \mathcal{F}_s] = u(s, B_s)$ với $u(s, x) = e^{\theta x + \theta^2 (T - s)/2}$. Ở đây $\partial_s u = -\frac{\theta^2}{2} u$ và $\frac12 \partial_{xx} u = \frac{\theta^2}{2} u$, nên @cor:itof-time cho
$$ e^{\theta B_T} = e^{\theta^2 T/2} + \int_0^T \theta \, e^{\theta B_s + \theta^2 (T - s)/2} \, dB_s . $$
Với $\theta = T = 1$, đây là @ex:mrep-exp.
:::

::: solution exr:mrep-second-chaos
Vì $a$ đối xứng, $I_2(f) = 2 \sum_{k < l} a_{kl} \Delta B_k \Delta B_l$. Các tích với $k < l$ trực giao với nhau và có trung bình bình phương $\lvert A_k \rvert \lvert A_l \rvert$, nên $\mathbb{E} I_2(f)^2 = 4 \sum_{k < l} a_{kl}^2 \lvert A_k \rvert \lvert A_l \rvert = 2 \sum_{k \ne l} a_{kl}^2 \lvert A_k \rvert \lvert A_l \rvert = 2 \lVert f \rVert^2$. Trên một phân hoạch có các đầu mút của $A$ và $C$ nằm trong số các điểm chia, $\mathbf{1}_{A \times C} + \mathbf{1}_{C \times A}$ là sơ cấp, và $I_2 = 2 B(A) B(C)$, trong đó $B(A)$ là số gia của $B$ trên $A$.

Trên một phân hoạch có đường kính $h$, phần ngoài đường chéo của $\mathbf{1}_{[0, 1]^2}$ dần tới $\mathbf{1}_{[0, 1]^2}$ trong $L^2$ khi $h \to 0$, và tích phân của nó là $\sum_{k \ne l} \Delta B_k \Delta B_l = B_1^2 - \sum_k \Delta B_k^2$. Vì $\mathbb{E} (\sum_k \Delta B_k^2 - 1)^2 = 2 \sum_k \lvert A_k \rvert^2 \le 2h$, giới hạn là $B_1^2 - 1$.
:::

::: solution exr:mrep-hermite-four
$\mathrm{He}_4 = x \mathrm{He}_3 - 3 \mathrm{He}_2 = x^4 - 6x^2 + 3$. Với các mômen $1, 3, 15, 105$, $\mathbb{E} \mathrm{He}_4(B_1)^2 = \mathbb{E}[B_1^8 - 12 B_1^6 + 42 B_1^4 - 36 B_1^2 + 9] = 105 - 180 + 126 - 36 + 9 = 24 = 4!$. Với $y = x^2$, $y^2 - 6y + 3 = 0$ cho $y = 3 \pm \sqrt 6$, cả hai đều dương, nên các không điểm là $\pm \sqrt{3 \pm \sqrt 6}$, tức là $\pm 0.742$ và $\pm 2.334$.
:::

::: solution exr:mrep-fourth
Với $W = B_1 - B_s$, $\mathbb{E}[B_1^4 \mid \mathcal{F}_s] = B_s^4 + 6 (1 - s) B_s^2 + 3 (1 - s)^2$, một nghiệm của phương trình truyền nhiệt ngược có giá trị $3$ tại $(0, 0)$. Đạo hàm theo $x$ của nó cho
$$ B_1^4 = 3 + \int_0^1 \big( 4 B_s^3 + 12 (1 - s) B_s \big) \, dB_s . $$
Phép đẳng cự: $\mathbb{E} (4 B_s^3 + 12 (1 - s) B_s)^2 = 240 s^3 + 288 (1 - s) s^2 + 144 (1 - s)^2 s$, có tích phân bằng $60 + 24 + 12 = 96 = 105 - 9 = \operatorname{Var} B_1^4$. Gói có hàm dưới dấu tích phân này dưới tên `Fourth`.
:::

::: solution exr:mrep-digital-level
Như trong @ex:mrep-digital, $\mathbb{E}[F \mid \mathcal{F}_t] = \Phi((B_t - a)/\sqrt{1 - t})$ và $H_t = \varphi((B_t - a)/\sqrt{1 - t})/\sqrt{1 - t}$. Cách lấy giới hạn khi $t \uparrow 1$ cũng như trước, vì $B_1 \ne a$ hầu chắc chắn, và phép đẳng cự cho $\mathbb{E} \int_0^1 H_t^2 \, dt = \operatorname{Var} F = \mathbb{P}(B_1 > a) \mathbb{P}(B_1 \le a) = \Phi(a)(1 - \Phi(a))$.
:::

::: solution exr:mrep-time-integral
$F_m$ là một biến trụ với $f$ tuyến tính, và với $t \in ((j - 1)/m, j/m]$, $D_t F_m = (m - j + 1)/m$, khác $1 - t$ không quá $1/m$. Nó không ngẫu nhiên, nên nó là trung bình có điều kiện của chính nó, và $\mathbb{E} F_m = 0$. Vậy $F_m = \int_0^1 D_t F_m \, dB_t$. Khi $m \to \infty$, $F_m \to \int_0^1 B_s \, ds$ với mọi quỹ đạo liên tục, và trong $L^2$ theo hội tụ bị trội với biến trội $\sup_{s \le 1} \lvert B_s \rvert$, còn các tích phân hội tụ trong $L^2$ tới $\int_0^1 (1 - t) \, dB_t$ theo phép đẳng cự. Phương sai là $\int_0^1 (1 - t)^2 \, dt = \frac13$.
:::

::: solution exr:mrep-exp-chaos-theta
Lấy $f = \theta \mathbf{1}_{[0, T]}$ trong chứng minh của @thm:mrep-chaos: $X_T = \theta B_T$ và $V_T = \theta^2 T$. Vậy $f_n = \theta^n \mathbf{1}_{[0, T]^n}/n!$, và $I_n(f_n) = H_n(\theta^2 T, \theta B_T)/n! = \theta^n T^{n/2} \mathrm{He}_n(B_T/\sqrt T)/n!$. Hỗn loạn Wiener bậc $n$ có mômen bậc hai $n! \lVert f_n \rVert^2 = (\theta^2 T)^n/n!$, và tổng là $e^{\theta^2 T} = \mathbb{E} e^{2 \theta B_T - \theta^2 T}$.
:::

::: solution exr:mrep-orthogonal
Với $n, m \ge 1$, @eq:mrep-hermite viết cả hai thừa số thành các tích phân, và phép đẳng cự dưới dạng $\mathbb{E} (\int a \, dB)(\int b \, dB) = \mathbb{E} \int a b \, ds$ cho
$$ \mathbb{E} H_n(V_t, X_t) H_m(W_t, Y_t) = n m \int_0^t \mathbb{E} \big[ H_{n-1}(V_s, X_s) H_{m-1}(W_s, Y_s) \big] f(s) g(s) \, ds . $$
Nếu một chỉ số bằng $0$ còn chỉ số kia thì không, trung bình bằng $0$, vì một tích phân có trung bình $0$. Vậy với $n \ne m$, phép quy nạp kết thúc ở $0$. Với $n = m$, giả thiết quy nạp cho $n^2 \int_0^t (n - 1)! \, C_s^{n-1} \, dC_s = n! \, C_t^n$. Ta có $H_n(V_T, X_T) = I_n(f^{\otimes n})$, và các tích đối xứng hóa của các hàm chỉ thị của các ô là tổ hợp tuyến tính của những $f^{\otimes n}$ như vậy theo công thức phân cực, $\widetilde{g_1 \otimes \cdots \otimes g_n} = \frac{1}{n!\,2^n} \sum_{\varepsilon \in \{\pm 1\}^n} \varepsilon_1 \cdots \varepsilon_n (\varepsilon_1 g_1 + \dots + \varepsilon_n g_n)^{\otimes n}$. Vậy các hỗn loạn Wiener có bậc khác nhau trực giao với nhau.
:::

::: solution exr:mrep-cadlag-local
Nếu $(T_n)$ là một dãy địa phương hóa của $M$, mỗi $M^{T_n}$ là một martingale càdlàg, nên liên tục theo @thm:mrep-martingale, và $T_n \uparrow \infty$. Một quá trình Poisson có quỹ đạo càdlàg, và $N_t - t$ sẽ là một martingale càdlàg đối với $(\mathcal{F}_t)$, nên $N$ sẽ liên tục. Một quá trình liên tục nhận giá trị nguyên với $N_0 = 0$ thì bằng $0$, trái với $\mathbb{E} N_1 = 1$.
:::

::: solution exr:mrep-two-times
Trong chứng minh của @thm:mrep-clark-ocone, $v(r, x_1, x_2) = \int f(x_1, x_2 + \sqrt{t - r} \, y) \varphi(y) \, dy$ với $s \le r < t$, và $g(x) = v(s, x, x)$. Hàm dưới dấu tích phân là $\partial_2 v(r, B_s, B_r)$ với $s < r \le t$, và là $\int g'(B_r + \sqrt{s - r} \, y) \varphi(y) \, dy$ với $r \le s$. Với $F = B_s B_t$, $v = x_1 x_2$, nên $\partial_2 v = x_1$ và $g(x) = x^2$. Hàm dưới dấu tích phân là $B_s$ trên $(s, t]$ và là $2 B_r$ trên $[0, s]$, và $\mathbb{E} F = s$.
:::

::: solution exr:mrep-coin
Các tập $(G \cap \{ \xi = 1 \}) \cup (G' \cap \{ \xi = -1 \})$ với $G, G' \in \mathcal{F}_2$ lập thành một σ-đại số chứa $\mathcal{F}_2$ và $\sigma(\xi)$, nên mọi $F \in L^2(\mathcal{G}_2)$ là $\mathbf{1}_{\{\xi = 1\}} A + \mathbf{1}_{\{\xi = -1\}} C$ với $A, C$ đo được đối với $\mathcal{F}_2$, và $\mathbb{E} F^2 = (\mathbb{E} A^2 + \mathbb{E} C^2)/2$. Với $\mathbf{1}_{\{\xi = 1\}} = (1 + \xi)/2$, $F_1 = (A + C)/2$ và $F_2 = (A - C)/2$. Biểu diễn cả hai biến này theo @thm:mrep-ito, $F_i = c_i + \int_0^2 H^i \, dB$. Trên $(1, 2]$ đồng xu đã được biết, nên $\xi \int_1^2 H^2 \, dB = \int_1^2 \xi H^2 \, dB$, và
$$ F = c_1 + \int_0^2 \big( H^1 + \xi H^2 \mathbf{1}_{(1, 2]} \big) \, dB + \xi \Big( c_2 + \int_0^1 H^2 \, dB \Big) , $$
tức là một tích phân theo $B$ cộng với $\xi$ nhân với một biến của $L^2(\mathcal{F}_1)$.

$\{ \tau \le t \}$ rỗng với $t < 1$ và là $\{ \xi = 1 \} \in \mathcal{G}_t$ với $t \ge 1$. Giả sử $\tau_n$ báo trước $\tau$. Vì $\mathcal{G}_t = \mathcal{F}_t$ với $t < 1$, biến cố $\{ \tau_n < 1 \}$ thuộc $\mathcal{F}_1$. Trên $\{ \xi = 1 \}$, $\tau_n < 1$ với mọi $n$; trên $\{ \xi = -1 \}$, $\tau_n \to \infty$. Vậy $\{ \xi = 1 \} = \bigcap_n \{ \tau_n < 1 \}$ nếu không kể một tập có độ đo không, là một biến cố của $\mathcal{F}_1$ độc lập với $\xi$, và $\mathbb{P}(\xi = 1)$ sẽ bằng $0$ hoặc $1$.
:::

::: solution exr:mrep-maximum
Với $W_u = B_{t + u} - B_t$, độc lập với $\mathcal{F}_t$, và $S' = \max_{u \le 1 - t} W_u$, ta có $S_1 = S_t + (S' - x)^+$ với $x = S_t - B_t \ge 0$. Trung bình của $(S' - x)^+$ là $\int_x^\infty \mathbb{P}(S' > y) \, dy$, và đó là công thức cần tìm. Viết $M_t = S_t + \psi(t, S_t - B_t)$ trong đó $\psi(t, x)$ là tích phân ấy. Khi đó $\partial_x \psi(t, x) = -2 (1 - \Phi(x/\sqrt{1 - t}))$, và $\psi$ trơn với $t < 1$. Công thức Itô cho semimartingale liên tục $(S, B)$ cho $dM = (1 + \partial_x \psi) \, dS - \partial_x \psi \, dB + (\cdots) \, dt$. Độ đo $dS$ tập trung trên $\{ S = B \}$, nơi $x = 0$ và $1 + \partial_x \psi(t, 0) = 1 - 1 = 0$. Phần còn lại ngoài số hạng $dB$ là một martingale địa phương liên tục có biến phân hữu hạn, nên bằng $0$. Do đó $H_t = -\partial_x \psi = 2 (1 - \Phi((S_t - B_t)/\sqrt{1 - t}))$, một quá trình có giá trị trong $[0, 1]$, và giới hạn khi $t \uparrow 1$ như trong @ex:mrep-digital. Phép đẳng cự cho $\mathbb{E} \int_0^1 H_t^2 \, dt = \operatorname{Var} S_1 = 1 - 2/\pi = 0.3634$.

Gói kiểm tra điều này trên $400$ quỹ đạo gồm $4000$ bước từ hạt giống $84$. Hiệu giữa cực đại trên lưới và tổng trái của $H$ có trung bình $0.7888$ và độ lệch chuẩn $0.0138$ trên các quỹ đạo, so với hằng số $\mathbb{E} S_1 = \sqrt{2/\pi} = 0.7979$. Độ phân tán nhỏ cho thấy hiệu này là một hằng số, nếu không kể sai số của các tổng. Cực đại trên lưới bỏ sót đỉnh nằm giữa các điểm lưới, và điều đó giải thích vì sao trung bình thấp hơn $0.009$, cỡ $\sqrt h$.
:::

::: solution exr:mrep-cube-chaos
$x^3 = \mathrm{He}_3 + 3 \mathrm{He}_1$ và $x^4 = \mathrm{He}_4 + 6 \mathrm{He}_2 + 3$, nên $B_1^3 = I_3(\mathbf{1}) + 3 I_1(\mathbf{1})$ và $B_1^4 = 3 + 6 I_2(\mathbf{1}) + I_4(\mathbf{1})$, trong đó $\mathbf{1}$ là hằng số $1$ trên khối lập phương ở mỗi bậc. Theo @eq:mrep-chaos, $\mathbb{E} B_1^6 = 3! + 9 \cdot 1! = 15$ và $\operatorname{Var} B_1^4 = 36 \cdot 2! + 4! = 96$. Theo @eq:mrep-hermite, hàm dưới dấu tích phân của $\mathrm{He}_3(B_1)$ là $3 H_2(s, B_s) = 3 (B_s^2 - s)$, còn của $3 B_1$ là $3$. Tổng là $3 (B_s^2 + 1 - s)$, như trong @eq:mrep-cube.
:::

::: solution exr:mrep-product-rule
Viết $F$ và $G$ thành các hàm $f$ và $g$ của các giá trị tại hợp của các thời điểm của chúng, như sau @def:mrep-malliavin. Khi đó $F G = (f g)(B_{u_1}, \dots, B_{u_q})$, và $f g$ thuộc lớp $C^1$ với $\lvert f g \rvert + \lvert \nabla (f g) \rvert \le 2 C^2 e^{2 C \lvert x \rvert}$. Từ $\nabla(f g) = f \nabla g + g \nabla f$, @eq:mrep-malliavin cho $D_t(F G) = F D_t G + G D_t F$. Nếu $\lvert \nabla f \rvert \le L$ thì $\lvert f(x) \rvert \le \lvert f(0) \rvert + L \lvert x \rvert$, nên $\psi \circ f$ và $\nabla(\psi \circ f) = \psi'(f) \nabla f$ tăng không nhanh hơn $e^{C L \lvert x \rvert}$ nhân với một hằng số. Quy tắc dây chuyền cho $D_t \psi(F) = \psi'(F) D_t F$. Nếu không giả thiết $\nabla f$ bị chặn, $\psi \circ f$ có thể tăng như $e^{e^{\lvert x \rvert}}$.
:::

::: solution exr:mrep-ou
Với $\sigma = \sqrt{1 - e^{-2u}}$, $\int e^{\theta (e^{-u} x + \sigma y) - \theta^2/2} \varphi(y) \, dy = e^{\theta e^{-u} x - \theta^2 e^{-2u}/2} = \sum_n (\theta e^{-u})^n \mathrm{He}_n(x)/n!$. So sánh các hệ số của $\theta^n$, ta được $P_u \mathrm{He}_n = e^{-n u} \mathrm{He}_n$; ta được phép lấy tích phân chuỗi theo từng số hạng, vì $\sum_n \lvert \theta \rvert^n \lvert \mathrm{He}_n(x) \rvert / n!$ bị chặn bởi một hằng số nhân với $e^{c \lvert x \rvert}$ với mỗi $\theta$.

Với quỹ đạo, $X_T$ trở thành $e^{-u} X_T + \sigma X'_T$ với $X'_T = \int f \, dB'$ độc lập với $X_T$ và có phân phối $N(0, V_T)$. Trung bình theo $B'$ là $\exp(e^{-u} X_T - e^{-2u} V_T/2)$. Hàm sinh @eq:itof-space-time với $\theta$ thay bằng $\lambda \theta$ cho $H_n(\lambda^2 V, \lambda X) = \lambda^n H_n(V, X)$, nên
$$ \sum_n e^{-n u} \frac{I_n(f^{\otimes n})}{n!} = \sum_n \frac{H_n(e^{-2u} V_T, e^{-u} X_T)}{n!} = \exp \big( e^{-u} X_T - e^{-2u} V_T/2 \big) , $$
trong đó chuỗi hội tụ trong $L^2$ như trong chứng minh của @thm:mrep-chaos. Cả hai vế xác định các toán tử bị chặn trên $L^2(\mathcal{F}_T)$: toán tử ở vế trái nhân hỗn loạn Wiener bậc $n$ với $e^{-n u}$. Toán tử ở vế phải có chuẩn không quá $1$ theo bất đẳng thức Jensen, vì $e^{-u} B + \sigma B'$ lại là một chuyển động Brown. Chúng bằng nhau trên bao tuyến tính của các hàm mũ này. Bao tuyến tính đó trù mật theo @lem:mrep-dense và Bước 3 trong chứng minh của @thm:mrep-ito, nên chúng bằng nhau trên $L^2(\mathcal{F}_T)$.
:::

::: solution exr:mrep-compute
Dùng `CutError` với $m = 10^6$ và hạt giống $83$, gói cho

| $n$ | mô phỏng | sai số chuẩn | giá trị đúng | phần đến từ $\lvert B_1 \rvert > 3$ |
| --- | --- | --- | --- | --- |
| $2$ | $0.464027$ | $0.005952$ | $0.467206$ | $0.549$ |
| $4$ | $0.094474$ | $0.003470$ | $0.099742$ | $0.664$ |
| $8$ | $0.001359$ | $0.000090$ | $0.001749$ | $0.709$ |

Cột cuối là phần của trung bình bình phương $\sum_{k > n} 1/k!$ đến từ $\lvert B_1 \rvert > 3$, tính bằng công thức trung điểm trên $[-16, 16]$, và công thức này cũng cho lại trung bình bình phương đúng với sai số không quá $10^{-9}$. Sai số $e^{x - 1/2} - \sum_{k \le n} \mathrm{He}_k(x)/k!$ nhỏ ở nơi $\lvert x \rvert$ nhỏ và tăng nhanh bên ngoài, nên phần lớn của nó nằm trên một biến cố có xác suất $0.0027$. Với $n = 2$ và $4$, mô phỏng lệch $0.5$ và $1.5$ lần sai số chuẩn. Với $n = 8$, nó thấp hơn $22\%$, tức là hơn $4$ lần sai số chuẩn: mẫu gặp quá ít giá trị lớn, và sai số chuẩn, được ước lượng từ cùng mẫu đó, cũng bỏ sót chúng. Vì vậy gói kiểm tra bậc $8$ bằng công thức cầu phương và cho mô phỏng một dung sai $35\%$. Mô phỏng một đuôi hiếm cần phép lấy mẫu theo tầm quan trọng, hoặc một công thức cầu phương như ở đây.
:::

::: solution exr:mrep-hermite-lean
Mathlib định nghĩa `hermite (n + 1) = X * hermite n - derivative (hermite n)`. Vì $\mathrm{He}_n' = n \mathrm{He}_{n-1}$, tức là $\partial_x H_n = n H_{n-1}$ tại $t = 1$, đây là @eq:mrep-hermite-recurrence. Tactic `simp` khai triển ba bước của phép đệ quy và tính các đạo hàm, còn `ring` gom các số hạng.

```lean
import Mathlib

open Polynomial

theorem mrep_hermite_three : hermite 3 = X ^ 3 - 3 * X := by
  simp [hermite_succ]
  ring
```

Mã này đã được kiểm tra với Lean 4.36.0 và Mathlib.
:::
