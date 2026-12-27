---
title: Lời giải
source: content/P6-stochastic-calculus/09-local-time/solutions.md
source_hash: "0c23c106"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ltim-opening
1. Theo @thm:fub-fubini, $\mathbb{E} L^{\varepsilon}_1 = \frac{1}{2\varepsilon} \int_0^1 \mathbb{P}(\lvert B_s \rvert < \varepsilon) \, ds$. Mật độ $p_s$ của $B_s$ chỉ đạt giá trị lớn nhất tại $0$, nên $\mathbb{P}(\lvert B_s \rvert < \varepsilon) < 2 \varepsilon \, p_s(0)$. Do đó $\mathbb{E} L^{\varepsilon}_1 < \int_0^1 (2 \pi s)^{-1/2} \, ds = \sqrt{2/\pi}$.
2. Đổi biến $s = cu$: $L^{\varepsilon}_c = \frac{c}{2\varepsilon} \int_0^1 \mathbf{1}\{\lvert B_{cu} \rvert < \varepsilon\} \, du$, có cùng phân phối với $\frac{c}{2\varepsilon} \int_0^1 \mathbf{1}\{\lvert B_u \rvert < \varepsilon / \sqrt c\} \, du = \sqrt c \, L^{\varepsilon/\sqrt c}_1$. Vậy $\mathbb{E} L^{\varepsilon}_4 = 2 \, \mathbb{E} L^{\varepsilon/2}_1 \to 2 \sqrt{2/\pi} = 1.5958$.
:::

::: answer chk:ltim-tanaka
1. Với $X_t = t$, tích phân là một tích phân Stieltjes, và $\int_0^t \operatorname{sgn}(s - \frac12) \, ds = \lvert t - \frac12 \rvert - \frac12$. Vậy @eq:ltim-tanaka trở thành $\lvert t - \frac12 \rvert = \frac12 + \lvert t - \frac12 \rvert - \frac12 + L^{1/2}_t$, và $L^{1/2}_t = 0$. Điều này khớp với chứng minh: $\langle X \rangle = 0$, nên $L^n = 0$ trong @eq:ltim-smooth.
2. Trên biến cố này, $B_s \ne a$ với mọi $s \le t$, nên $L^a_t = \int_0^t \mathbf{1}\{B_s \ne a\} \, dL^a_s$, và tính chất về giá của @thm:ltim-tanaka cho biết đại lượng này bằng $0$.
:::

::: answer chk:ltim-ito-tanaka
1. $f'_-(x) = \mathbf{1}\{x > 0\}$, vì đạo hàm trái tại $0$ bằng $0$, và $\mu = \delta_0$. Công thức là $X_t^+ = X_0^+ + \int_0^t \mathbf{1}\{X_s > 0\} \, dX_s + \frac12 L^0_t$, tức là công thức thứ nhất của @eq:ltim-plus tại $a = 0$.
2. Trên biến cố $G_K$ của chứng minh, $L^a_t = 0$ khi $a$ ở ngoài khoảng compact $I$, và $\mu(I) < \infty$. Cận $\mathbb{E}[\mathbf{1}_{\Omega_K} L^{b,m}_{t \wedge T_K}] \le C_K$ trong chứng minh của @lem:ltim-measurable chuyển sang $L^b$ theo bổ đề Fatou. Vậy $\mathbb{E}[\mathbf{1}_{G_K} \int L^a_t \, \mu(da)] \le C_K \, \mu(I)$ theo @thm:fub-fubini, và tích phân hữu hạn hầu chắc chắn trên $G_K$. Các biến cố $G_K$ tăng tới $\Omega$.
:::

::: answer chk:ltim-occupation
1. Ở đây $\langle \sigma B \rangle_t = \sigma^2 t$. Công thức cho $\sigma B$ là $\sigma^2 \int_0^t g(\sigma B_s) \, ds = \int g(a) L^a_t(\sigma B) \, da$. Công thức cho $B$ và hàm $g(\sigma \cdot)$, cùng phép đổi biến $a = \sigma b$, cho $\sigma^2 \int_0^t g(\sigma B_s) \, ds = \sigma^2 \int g(\sigma b) L^b_t(B) \, db = \int g(a) \, \sigma L^{a/\sigma}_t(B) \, da$. Hai hàm khả tích địa phương có cùng tích phân khi nhân với mọi $g$ như vậy thì bằng nhau hầu khắp nơi. Theo công thức Tanaka, $\lvert \sigma B_t - a \rvert = \sigma \lvert B_t - a/\sigma \rvert$ và $\int \operatorname{sgn}(\sigma B - a) \, d(\sigma B) = \sigma \int \operatorname{sgn}(B - a/\sigma) \, dB$, nên đẳng thức đúng với mọi $a$.
2. Hầu chắc chắn là không một chút thời gian nào: $\int_0^t \mathbf{1}_C(B_s) \, ds = \int_C L^a_t \, da = 0$, vì $C$ có độ đo Lebesgue $0$.
:::

::: answer chk:ltim-continuity
1. @thm:bmc-kolmogorov-chentsov cần một cận $C \lvert b - a \rvert^{1 + \beta}$ với $\beta > 0$ trong trường hợp một chiều. Khi $m = 1$, số mũ là $1$.
2. Khi $a > \max_{s \le 1} B_s$, đây là @chk:ltim-tanaka, phần 2. Tại $a = \max_{s \le 1} B_s$, điều đó suy ra từ tính liên tục theo $a$.
:::

::: answer chk:ltim-levy
1. $\sup_{s \le t} (s - 1) = t - 1$, nên $l(t) = (t - 1)^+$ và $z(t) = 1 - t + (t - 1)^+ = (1 - t)^+$. Quỹ đạo bị đẩy từ thời điểm $1$ trở đi và ở lại $0$.
2. Không. Theo tính Markov tại thời điểm $\frac12$, biến cố $A$ trong đó $B_s > 0$ khi $s \in [\frac12, 1]$ và $B_1 > S_{1/2}$ có xác suất dương. Trên $A$, $L^0_1 = L^0_{1/2}$ theo tính chất về giá, nhưng $S_1 > S_{1/2}$. Vậy với xác suất dương, $L^0 = S$ sai tại thời điểm $\frac12$ hoặc tại thời điểm $1$. Theo tính co giãn, $\mathbb{P}(L^0_{1/2} = S_{1/2}) = \mathbb{P}(L^0_1 = S_1)$, nên xác suất này nhỏ hơn $1$.
:::

::: answer chk:ltim-tanaka-sde
1. Có, phần 1 có thể sai. Khi $\operatorname{sgn}(0) = 0$, ta có $\operatorname{sgn}(x)^2 = \mathbf{1}\{x \ne 0\}$, và $X \equiv 0$ trở thành một nghiệm (@chk:wsol-tanaka). Với nghiệm này, $\lvert X \rvert - L^0(X) = 0 \ne B$. Với một nghiệm mà thời gian ở tại $0$ có độ đo $0$, $\int \mathbf{1}\{X = 0\} \, dB = 0$, và phần 1 đúng. Theo quy ước của ta, mọi nghiệm là một chuyển động Brown và thời gian ở tại $0$ của nó có độ đo $0$, nên ở đó giá trị của $\operatorname{sgn}(0)$ trong công thức Tanaka không quan trọng.
2. Có. $B$ thích nghi với $(\mathcal{G}_t)$ theo phần 2, và $\mathcal{G}_s \subseteq \mathcal{F}_s$ nhờ các điều kiện thông thường. Với $s < t$, quy tắc tháp cho $\mathbb{E}[B_t - B_s \mid \mathcal{G}_s] = \mathbb{E}[\mathbb{E}[B_t - B_s \mid \mathcal{F}_s] \mid \mathcal{G}_s] = 0$, và tương tự, $B_t^2 - t$ là một martingale đối với $(\mathcal{G}_t)$. Theo @thm:bdg-levy, $B$ là một chuyển động Brown đối với $(\mathcal{G}_t)$.
:::

::: answer chk:ltim-ray-knight
1. Đó là phân phối mũ với trung bình $2(1 - \frac12) = 1$, nên $\mathbb{P}(L^{1/2}_{T_1} > 1) = e^{-1} = 0.3679$.
2. Khi $d = 0$, phương trình là $dZ = 2 \sqrt Z \, d\beta$, không có độ trôi. Nghiệm của nó là một martingale địa phương không âm, và ở đây là một martingale, nên trung bình của nó giữ nguyên giá trị $\mathbb{E} L^0_{T_1} = 2$ tại mức $0$.
:::

## Bài tập

::: solution exr:ltim-mean-zero
Tại $a = 0$, @eq:ltim-mean cho $\mathbb{E} L^0_t = 2 \sqrt t \, \varphi(0) = 2 \sqrt t / \sqrt{2\pi} = \sqrt{2t/\pi}$. Theo @cor:ctm-maximum, phần 2, $S_t$ có cùng phân phối với $\lvert B_t \rvert$, nên cũng có $\mathbb{E} S_t = \mathbb{E} \lvert B_t \rvert = \sqrt{2t/\pi}$.
:::

::: solution exr:ltim-plus-negative
Tại $a = -0.5$, @eq:ltim-plus trở thành $(B_1 + 0.5)^+ = 0.5 + \int_0^1 \mathbf{1}\{B_s > -0.5\} \, dB_s + \frac12 L^{-0.5}_1$. Tích phân có trung bình $0$. Theo phép đối xứng $B \mapsto -B$ và @eq:ltim-mean, $\mathbb{E} L^{-0.5}_1 = \mathbb{E} \lvert B_1 + 0.5 \rvert - 0.5 = \mathbb{E} \lvert B_1 - 0.5 \rvert - 0.5 = \mathbb{E} L^{0.5}_1 = 0.3956$. Vậy $\mathbb{E}(B_1 + 0.5)^+ = 0.5 + 0.1978 = 0.6978$. Tính trực tiếp, $\varphi(0.5) + 0.5 \, \Phi(0.5) = 0.3521 + 0.3457 = 0.6978$.
:::

::: solution exr:ltim-support
Cố định $\omega$ ở ngoài tập có độ đo không của tính chất về giá. Nếu $X_s \ne a$ với mọi $s \le t$ thì $g_t = 0$ và $L^a_t = \int_0^t \mathbf{1}\{X_s \ne a\} \, dL^a_s = 0 = L^a_0$. Trong trường hợp còn lại, $X_{g_t} = a$ nhờ tính liên tục, và $X_s \ne a$ khi $s \in (g_t, t]$. Khi đó $L^a_t - L^a_{g_t} = \int_{(g_t, t]} \mathbf{1}\{X_s \ne a\} \, dL^a_s = 0$. Thời điểm $g_t$ không phải là một thời điểm dừng, nhưng lập luận được làm trên từng quỹ đạo, nên điều đó không ảnh hưởng.
:::

::: solution exr:ltim-levy-prob
$L^0_1$ có cùng phân phối với $\lvert B_1 \rvert$. Trung vị $m$ của nó thỏa mãn $\mathbb{P}(\lvert B_1 \rvert \le m) = \frac12$, nên $\Phi(m) = \frac34$ và $m = 0.6745$. Tiếp theo, $\mathbb{P}(L^0_4 > 1) = \mathbb{P}(\lvert B_4 \rvert > 1) = \mathbb{P}(\lvert B_1 \rvert > \frac12) = 2(1 - \Phi(0.5)) = 0.6171$. Cuối cùng, $\mathbb{E} L^0_4 = \mathbb{E} \lvert B_4 \rvert = 2 \sqrt{2/\pi} = 1.5958$.
:::

::: solution exr:ltim-occupation-interval
Vì $\langle B \rangle_t = t$, trung bình của vế trái của @eq:ltim-occupation là $\int_0^t \mathbb{E} g(B_s) \, ds = \int_0^t \int g(a) p_s(a) \, da \, ds = \int g(a) \int_0^t p_s(a) \, ds \, da$ theo @thm:fub-fubini, do $g \ge 0$. Trung bình của vế phải là $\int g(a) \, \mathbb{E} L^a_t \, da$, cũng theo định lý Fubini; @lem:ltim-measurable cho tính đo được theo $(a, \omega)$. Vậy hai hàm $h_1(a) = \mathbb{E} L^a_t$ và $h_2(a) = \int_0^t p_s(a) \, ds$ có tích phân bằng nhau khi nhân với mọi $g$ như vậy. Cả hai liên tục: $h_1$ nhờ công thức tường minh @eq:ltim-mean, và $h_2$ nhờ hội tụ bị trội, vì $p_s(a) \le p_s(0)$ và $\int_0^t p_s(0) \, ds < \infty$. Nếu $h_1(a_0) > h_2(a_0)$ thì $h_1 > h_2$ ở gần $a_0$, và một hàm bướu $g$ tại $a_0$ dẫn đến mâu thuẫn. Vậy $h_1 = h_2$ tại mọi điểm. Tính liên tục của $h_1$ là tính chất cần dùng.
:::

::: solution exr:ltim-mean-closed
Đặt $u = a/\sqrt t$ và dùng $\varphi'(u) = -u \varphi(u)$. Khi đó $\partial_t \big( 2\sqrt t \, \varphi(u) \big) = t^{-1/2} \varphi(u) + t^{-1/2} u^2 \varphi(u)$, và $\partial_t \big( a (2\Phi(u) - 1) \big) = 2a \varphi(u) \cdot (-a/(2 t^{3/2})) = -t^{-1/2} u^2 \varphi(u)$. Tổng của chúng là $t^{-1/2} \varphi(a/\sqrt t) = p_t(a)$. Vì $\mathbb{E} L^a_0 = 0$, ta có $\mathbb{E} L^a_t = \int_0^t p_s(a) \, ds$. Mỗi $p_s(a)$ lớn nhất tại $a = 0$, nên tích phân cũng vậy. Theo định lý Tonelli, $\int_{\mathbb{R}} \mathbb{E} L^a_t \, da = \int_0^t \int p_s(a) \, da \, ds = t$, là trung bình của $\int L^a_t \, da = t$ từ @eq:ltim-occupation.
:::

::: solution exr:ltim-skorokhod-lipschitz
Với các số thực, $\lvert \max(0, u) - \max(0, u') \rvert \le \lvert u - u' \rvert$, và với các hàm bị chặn, $\lvert \sup_{s \le t} f(s) - \sup_{s \le t} f'(s) \rvert \le \sup_{s \le t} \lvert f(s) - f'(s) \rvert$. Cùng với @eq:ltim-skorokhod, điều này cho $\lvert l(s) - l'(s) \rvert \le \sup_{r \le s} \lvert y(r) - y'(r) \rvert$ với mọi $s \le t$, tức là cận thứ nhất. Khi đó $\lvert z - z' \rvert \le \lvert y - y' \rvert + \lvert l - l' \rvert$ cho cận thứ hai.

Để có dấu bằng, cho $0 < \delta < \frac12$, $y(s) = 1 - s$ trên $[0, 2]$ và $y(s) = s - 3$ trên $[2, 3]$. Đặt $y' = y + \delta$ trên $[0, 2]$ và $y'(s) = y(s) + \delta (5 - 2s)$ trên $[2, 3]$, nên $\sup \lvert y - y' \rvert = \delta$. Tại $s = 3$: $l(3) = 1$ và $z(3) = 1$, còn $l'(3) = 1 - \delta$, $y'(3) = -\delta$ và $z'(3) = 1 - 2\delta$. Vậy $z(3) - z'(3) = 2\delta$.
:::

::: solution exr:ltim-reflected-start
Công thức Tanaka tại $a = 0$ cho $\lvert B_t \rvert = \lvert x \rvert + W_t + L^0_t$. $W$ là một martingale địa phương liên tục có $W_0 = 0$ và $\langle W \rangle_t = \int_0^t \operatorname{sgn}(B_s)^2 \, ds = t$, nên nó là một chuyển động Brown theo @thm:bdg-levy. Đặt $y = \lvert x \rvert + W$, $z = \lvert B \rvert$ và $l = L^0$. Khi đó $z = y + l \ge 0$, $l$ liên tục và tăng, $l(0) = 0$, và $l$ chỉ tăng trên $\{B = 0\} = \{z = 0\}$. Theo tính duy nhất trong @lem:ltim-skorokhod, $(z, l)$ là cặp của $y$, nên $\lvert B \rvert$ là một chuyển động Brown phản xạ xuất phát từ $\lvert x \rvert$.
:::

::: solution exr:ltim-abs-local-time
Viết $L = L^0(B)$ và $W = \int \operatorname{sgn}(B) \, dB$, khi đó $Y = W + L$ theo @thm:ltim-tanaka. Công thức Tanaka cho $Y \ge 0$ tại $0$ là $Y_t = \int_0^t \operatorname{sgn}(Y_s) \, dY_s + L^0_t(Y)$. Ở đây $\operatorname{sgn}(Y_s) = 1$ nếu $B_s \ne 0$ và $-1$ nếu $B_s = 0$. Độ đo $dL$ tập trung trên $\{B = 0\}$, nên $\int_0^t \operatorname{sgn}(Y) \, dL = -L_t$. Tiếp theo, $\int_0^t \operatorname{sgn}(Y) \, dW = W_t - 2 \int_0^t \mathbf{1}\{B_s = 0\} \, dW_s = W_t$, vì tích phân cuối có móc $\int_0^t \mathbf{1}\{B_s = 0\} \, ds = 0$ (@cor:qvs-bracket-zero). Vậy $W_t + L_t = W_t - L_t + L^0_t(Y)$, và $L^0_t(Y) = 2 L_t$. Quy ước được dùng ở chỗ $\operatorname{sgn}(Y) = -1$ trên $\{Y = 0\}$. Nếu $\operatorname{sgn}(0) = +1$, cùng phép tính đó sẽ cho $0$.
:::

::: solution exr:ltim-square-plus
Hàm $f(x) = (x^+)^2$ lồi và thuộc $C^1$, có $f'_-(x) = 2x^+$ và $\mu(da) = 2 \cdot \mathbf{1}\{a > 0\} \, da$. Vì $B_0 = 0$, @eq:ltim-ito-tanaka cho $(B_t^+)^2 = 2 \int_0^t B_s^+ \, dB_s + \int_0^\infty L^a_t \, da$. Theo @eq:ltim-occupation với $g = \mathbf{1}_{(0, \infty)}$, số hạng cuối là $\int_0^t \mathbf{1}\{B_s > 0\} \, ds$. Thời gian địa phương tại một mức riêng lẻ chỉ đến từ một nguyên tử của $\mu$, và một nguyên tử của $\mu$ là một bước nhảy của $f'_-$. Ở đây $f'$ liên tục, nên $\mu$ không có nguyên tử.
:::

::: solution exr:ltim-one-sided
Dùng phiên bản liên tục của @thm:ltim-trotter, với phiên bản này @eq:ltim-occupation đúng với mọi $t$ (Bước 3 của chứng minh định lý đó). Với $g = \mathbf{1}_{[0, \varepsilon)}$,
$$ \frac{1}{\varepsilon} \int_0^t \mathbf{1}\{0 \le B_s < \varepsilon\} \, ds = \frac{1}{\varepsilon} \int_0^\varepsilon L^a_t \, da . $$
Vế phải là một trung bình của $L^a_t$ trên $a \in [0, \varepsilon]$, và nó dần tới $L^0_t$ nhờ tính liên tục theo $a$, với mọi $t$ cùng một lúc.
:::

::: solution exr:ltim-drift
Ở đây $\langle X \rangle_t = t$ và $X_s$ có mật độ $p_s(a - \mu s)$. Như trong @exr:ltim-occupation-interval, @eq:ltim-occupation và @thm:fub-fubini cho $\int g(a) \, \mathbb{E} L^a_t(X) \, da = \int g(a) \int_0^t p_s(a - \mu s) \, ds \, da$ với mọi hàm liên tục $g \ge 0$ có giá compact. Hàm dưới dấu tích phân ở vế phải liên tục theo $a$ nhờ hội tụ bị trội, trong đó cận là $p_s(0)$. Với vế trái, áp dụng @eq:ltim-tanaka cho $X$, ta được
$$ \mathbb{E} L^a_t(X) = \mathbb{E} \lvert X_t - a \rvert - \lvert a \rvert - \mu \int_0^t \big( 1 - 2 \, \mathbb{P}(X_s \le a) \big) \, ds , $$
vì $\int \operatorname{sgn}(X - a) \, dB$ có trung bình $0$. Mỗi số hạng liên tục theo $a$, số hạng cuối nhờ hội tụ bị trội vì $X_s$ có mật độ khi $s > 0$. Vậy hai vế bằng nhau với mọi $a$, và tại $a = 0$, $p_s(-\mu s) = (2\pi s)^{-1/2} e^{-\mu^2 s/2}$.
:::

::: solution exr:ltim-joint-law
Tại $t = 1$, @eq:ctm-joint-density là $h(m, x) = 2 (2m - x) \varphi(2m - x)$ với $m \ge 0$ và $x \le m$. Ánh xạ $(m, x) \mapsto (m, m - x)$ có định thức Jacobi với giá trị tuyệt đối $1$, nên $(S_1, S_1 - B_1)$ có mật độ $2(m + y) \varphi(m + y)$ với $m, y \ge 0$. Theo @thm:ltim-levy, $(L^0_1, \lvert B_1 \rvert)$ có cùng phân phối với $(S_1, S_1 - B_1)$, nên có cùng mật độ. Với $R = L^0_1 + \lvert B_1 \rvert$, mật độ tại $r$ là $\int_0^r 2r \varphi(r) \, dm = 2r^2 \varphi(r) = \sqrt{2/\pi} \, r^2 e^{-r^2/2}$, là mật độ của độ dài của một vectơ chuẩn tắc trong $\mathbb{R}^3$. Để kiểm tra lại, lấy tích phân theo $m$, ta được $\int_0^\infty 2(m + y) \varphi(m + y) \, dm = 2 \varphi(y)$, là mật độ của $\lvert B_1 \rvert$.
:::

::: solution exr:ltim-moment-bound
Đặt $g = \mathbf{1}_{(a, b]}$. Nhờ tính đối xứng theo $m$ biến,
$$ \Big( \int_0^T g(B_s) \, ds \Big)^m = m! \int_{0 < s_1 < \dots < s_m < T} g(B_{s_1}) \cdots g(B_{s_m}) \, ds . $$
Với $u > 0$ và mọi điểm xuất phát $x$, $\mathbb{P}_x(B_u \in (a, b]) \le (b - a) \, p_u(0) = (b - a) (2 \pi u)^{-1/2}$. Lấy trung bình có điều kiện khi biết $\mathcal{F}_{s_{m-1}}$ và dùng tính Markov, rồi khi biết $\mathcal{F}_{s_{m-2}}$, và cứ thế tiếp tục. Đặt $s_0 = 0$, ta được
$$ \mathbb{E}\big[ g(B_{s_1}) \cdots g(B_{s_m}) \big] \le (b - a)^m \prod_{i=1}^m \big( 2 \pi (s_i - s_{i-1}) \big)^{-1/2} . $$
Phép đổi biến $u_i = s_i - s_{i-1}$ là một đơn ánh từ đơn hình vào $[0, T]^m$ với định thức Jacobi $1$, và $\int_{[0, T]^m} \prod_i u_i^{-1/2} \, du = (2\sqrt T)^m$. Vậy trung bình không quá $m! \, (b - a)^m (2\pi)^{-m/2} 2^m T^{m/2} = m! \, (b - a)^m (2T/\pi)^{m/2}$. Với dải, $\mathbf{1}\{\lvert x \rvert < \varepsilon\} \le \mathbf{1}_{(-\varepsilon, \varepsilon]}(x)$, nên $\mathbb{E} (L^{\varepsilon}_T)^m \le (2\varepsilon)^{-m} m! \, (2\varepsilon)^m (2T/\pi)^{m/2} = m! \, (2T/\pi)^{m/2}$ với mọi $\varepsilon$. Khi $m = 1$, đây là cận của @chk:ltim-opening.
:::

::: solution exr:ltim-filtration
Theo phần 1 của @thm:ltim-no-strong, $\lvert X \rvert = B + L^0(X)$. Ở đây $\lvert X \rvert \ge 0$, $L^0(X)$ liên tục và tăng từ $0$, và nó chỉ tăng trên $\{X = 0\} = \{\lvert X \rvert = 0\}$. Theo tính duy nhất trong @lem:ltim-skorokhod với $y = B$ và $B_0 = 0$, $L^0_t(X) = \max_{s \le t} (-B_s)$, nên $\lvert X_t \rvert = B_t + \max_{s \le t}(-B_s)$. Vế phải là một hàm đo được của $(B_s)_{s \le t}$, nên $\mathcal{G}_t \subseteq \mathcal{F}^B_t$, và phần 2 cho đẳng thức. Với $A \in \mathcal{F}^B_t = \mathcal{G}_t$, tính đối xứng trong phần 3 của chứng minh cho $\mathbb{P}(\{X_t > 0\} \cap A) = \mathbb{P}(\{X_t < 0\} \cap A)$. Vì $\mathbb{P}(X_t = 0) = 0$, cả hai bằng $\frac12 \mathbb{P}(A)$, nên $\mathbb{P}(X_t > 0 \mid \mathcal{F}^B_t) = \frac12$.
:::

::: solution exr:ltim-exp-law
Đặt $U = 1 + 2\lambda (B - a)^+$ và $V = e^{-\lambda L^a}$. Vì $a \ge 0$, @eq:ltim-plus cho $dU = 2\lambda \mathbf{1}\{B > a\} \, dB + \lambda \, dL^a$, và $U_0 = 1$. $V$ liên tục và có biến phân hữu hạn, với $dV = -\lambda V \, dL^a$, nên $\langle U, V \rangle = 0$, và @thm:itof-product cho
$$ dY = V \, dU + U \, dV = 2\lambda V \mathbf{1}\{B > a\} \, dB + \lambda V \, dL^a - \lambda V \big( 1 + 2\lambda (B - a)^+ \big) \, dL^a . $$
Độ đo $dL^a$ tập trung trên $\{B = a\}$, nơi $(B - a)^+ = 0$, nên hai số hạng chứa $dL^a$ triệt tiêu nhau. Đó là phương trình cần chứng minh, và $Y_0 = 1$. Khi dừng tại $T_1$, hàm dưới dấu tích phân bị chặn bởi $2\lambda$, nên $Y_{t \wedge T_1}$ là một martingale (@cor:itoi-isometry) và $\mathbb{E} Y_{t \wedge T_1} = 1$. Ngoài ra, $0 \le Y_{t \wedge T_1} \le 1 + 2\lambda(1 - a)$, vì $B \le 1$ trước $T_1$. Khi $t \to \infty$, $Y_{t \wedge T_1} \to (1 + 2\lambda(1 - a)) e^{-\lambda L^a_{T_1}}$, vì $T_1 < \infty$ và $B_{T_1} = 1$. Hội tụ bị trội cho $\mathbb{E} e^{-\lambda L^a_{T_1}} = 1/(1 + 2\lambda(1 - a))$. Đó là biến đổi Laplace của phân phối mũ với trung bình $2(1 - a)$. Theo định lý duy nhất cho biến đổi Laplace, được dùng ở đây mà không chứng minh, biến đổi Laplace xác định phân phối của một biến không âm [@feller1971, Section XIII.1].
:::

::: solution exr:ltim-compute
`TestEstimates` trong `examples/P6/localtime` cho:

| ước lượng | trung bình | sai số chuẩn | trung bình chính xác |
|---|---|---|---|
| $\varepsilon = 0.1$ | $0.7455$ | $0.0160$ | $0.7492$ |
| $\varepsilon = 0.03$ | $0.7805$ | $0.0176$ | $0.7830$ |
| $\varepsilon = 0.01$ | $0.7921$ | $0.0180$ | $0.7929$ |
| tổng của công thức Tanaka | $0.7944$ | $0.0182$ | $0.7979$ |

Mỗi trung bình cách giá trị chính xác của nó không quá một sai số chuẩn. Độ chệch $\sqrt{2/\pi} - \mathbb{E} L^{\varepsilon}_1$ gần bằng $\varepsilon/2$: $0.0487$, $0.0149$ và $0.0050$. Với $1000$ quỹ đạo, sai số chuẩn vào khoảng $0.017$, nên chỉ thấy được độ chệch tại $\varepsilon = 0.1$, bằng khoảng ba sai số chuẩn. Để thấy độ chệch tại $\varepsilon = 0.03$ ở mức ba sai số chuẩn, cần số quỹ đạo gấp khoảng mười hai lần.
:::

::: solution exr:ltim-lean
Định nghĩa đi theo phép đệ quy. Tính đơn điệu chỉ cần $l_k \le \max(l_k, -y_{k+1})$. Cận $y_k + l_k \ge 0$ đúng vì $l_k \ge -y_k$ trong cả hai trường hợp của phép đệ quy. Nếu $l_{k+1} > l_k$ thì giá trị lớn nhất đạt tại $-y_{k+1}$, nên $y_{k+1} + l_{k+1} = 0$. Đây là dạng rời rạc của ba tính chất trong @lem:ltim-skorokhod.

```lean
import Mathlib

/-- The pushing term of the discrete map of Skorokhod, by recursion. -/
def skor (y : ℕ → ℝ) : ℕ → ℝ
  | 0 => max 0 (-y 0)
  | k + 1 => max (skor y k) (-y (k + 1))

theorem skor_zero (y : ℕ → ℝ) (h : 0 ≤ y 0) : skor y 0 = 0 := by
  simp only [skor]
  exact max_eq_left (by linarith)

theorem skor_mono (y : ℕ → ℝ) : Monotone (skor y) :=
  monotone_nat_of_le_succ fun _ => le_max_left _ _

theorem skor_nonneg_sum (y : ℕ → ℝ) (k : ℕ) : 0 ≤ y k + skor y k := by
  cases k with
  | zero =>
    simp only [skor]
    have := le_max_right 0 (-y 0)
    linarith
  | succ k =>
    simp only [skor]
    have := le_max_right (skor y k) (-y (k + 1))
    linarith

theorem skor_grows (y : ℕ → ℝ) (k : ℕ) (h : skor y k < skor y (k + 1)) :
    y (k + 1) + skor y (k + 1) = 0 := by
  simp only [skor] at h ⊢
  rcases le_total (skor y k) (-y (k + 1)) with h' | h'
  · rw [max_eq_right h']
    ring
  · rw [max_eq_left h'] at h
    exact absurd h (lt_irrefl _)
```

Mã này đã được kiểm tra với Lean 4.36.0 và Mathlib.
:::
