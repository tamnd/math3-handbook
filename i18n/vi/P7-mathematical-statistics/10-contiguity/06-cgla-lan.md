---
title: "Tính chuẩn tiệm cận địa phương"
source: content/P7-mathematical-statistics/10-contiguity/06-cgla-lan.md
source_hash: "cc868641"
translator: agent
reviewed_by: ""
---

Bây giờ ta lấy một mẫu lớn từ một mô hình trơn và dịch chuyển tham số một lượng có cấp $1/\sqrt n$.

Cho $X_1, X_2, \ldots$ độc lập và có cùng phân phối $P_\theta$, và cho $P_\theta^n$ là phân phối của $(X_1, \ldots, X_n)$. Ta viết $s = s_{\theta_0}$ và $I = I(\theta_0)$.

::: theorem thm:cgla-lan (Tính chuẩn tiệm cận địa phương) {lean="none: không có trong Mathlib"}
Cho mô hình khả vi theo trung bình bình phương tại $\theta_0$, một điểm trong của $\Theta \subseteq \mathbb{R}^k$. Khi đó dưới $P_{\theta_0}^n$
$$ \Delta_n = \frac{1}{\sqrt n} \sum_{i=1}^n s(X_i) \Rightarrow N(0, I) , $$ {#eq:cgla-delta}
và với mọi dãy vectơ $h_n \to h$ trong $\mathbb{R}^k$
$$ \ln \frac{dP^n_{\theta_0 + h_n/\sqrt n}}{dP^n_{\theta_0}} = h^{\mathsf T} \Delta_n - \tfrac12 h^{\mathsf T} I h + o_P(1) . $$ {#eq:cgla-lan}
:::

Mô hình có **tính chuẩn tiệm cận địa phương** tại một điểm trong $\theta_0$ nếu @eq:cgla-delta và @eq:cgla-lan đúng với một hàm $s$ thỏa mãn $E_{\theta_0} s = 0$ và $E_{\theta_0} s s^{\mathsf T} = I$. Ma trận $I$ có thể suy biến. Với một $h$ cho trước, các phân phối tại $\theta_0 + h/\sqrt n$ tồn tại với mọi $n$ đủ lớn. Các dãy thí nghiệm khác có tính chất này nếu chúng có một khai triển dạng đó (@exr:cgla-regression).

*Ý tưởng của chứng minh.* Có thể $\ln p_\theta(x)$ không có đạo hàm tại một $x$ cho trước. Vì vậy ta khai triển theo $\sqrt{p_\theta}$. Cấp một cho ta $h^{\mathsf T} \Delta_n$ và một số hạng $-\frac14 h^{\mathsf T} I h$ thứ nhất, còn các bình phương cho ta một số hạng như vậy thứ hai.

::: proof
Mọi xác suất và kỳ vọng đều lấy dưới $P_{\theta_0}$. Đặt $p = p_{\theta_0}$ và $q_n = p_{\theta_0 + h_n/\sqrt n}$, và đặt $g(x) = h^{\mathsf T} s(x)$. Theo @prop:cgla-dqm-score, $E g(X_1) = 0$ và $E g(X_1)^2 = h^{\mathsf T} I h$. Định lý giới hạn trung tâm (@thm:lind-multivariate) cho ta @eq:cgla-delta.

*Bước 1.* Đặt $W_{ni} = 2 \big( \sqrt{q_n/p} \, (X_i) - 1 \big)$. Ta chỉ ra rằng
$$ e_n = E \big( \sqrt n \, W_{n1} - g(X_1) \big)^2 \to 0 . $$ {#eq:cgla-w-close}
Biến $W_{ni} \ge -2$ được xác định tại nơi $p(X_i) > 0$, tức là với xác suất $1$. Lấy tích phân trong @eq:cgla-dqm trên $\{p > 0\}$, thay $h$ bằng $h_n/\sqrt n$, rồi nhân với $4n$, ta được $E \big( \sqrt n \, W_{n1} - h_n^{\mathsf T} s(X_1) \big)^2 = 4n \cdot o(\lvert h_n \rvert^2/n) \to 0$. Ngoài ra, $E \big( (h_n - h)^{\mathsf T} s(X_1) \big)^2 \to 0$.

*Bước 2.* Kỳ vọng của $W_{n1}$ là $2 \int \sqrt{q_n p} \, d\mu - 2 = - H^2(P_{\theta_0 + h_n/\sqrt n}, P_{\theta_0})$. Theo @eq:cgla-hellinger, $E \sum_i W_{ni} \to - \frac14 h^{\mathsf T} I h$. Phương sai của một tổng các biến độc lập cho ta
$$ \operatorname{Var} \Big( \sum_{i=1}^n W_{ni} - h^{\mathsf T} \Delta_n \Big) \le n \, E \Big( W_{n1} - \frac{g(X_1)}{\sqrt n} \Big)^2 = e_n \to 0 . $$
Theo bất đẳng thức Chebyshev,
$$ \sum_{i=1}^n W_{ni} = h^{\mathsf T} \Delta_n - \tfrac14 h^{\mathsf T} I h + o_P(1) . $$ {#eq:cgla-w-sum}

*Bước 3.* Theo bất đẳng thức Cauchy-Schwarz và @eq:cgla-w-close,
$$ E \big\lvert n W_{n1}^2 - g(X_1)^2 \big\rvert \le \sqrt{e_n} \, \Big( E \big( \sqrt n \, W_{n1} + g(X_1) \big)^2 \Big)^{1/2} \to 0 . $$
Vậy $\sum_i W_{ni}^2$ và $\frac1n \sum_i g(X_i)^2$ khác nhau một lượng $o_P(1)$. Biểu thức thứ hai tiến tới $h^{\mathsf T} I h$ theo luật số lớn (@prop:slaw-iid-truncation). Bây giờ cho $\varepsilon > 0$ và đặt $c_n = \frac12 \varepsilon \sqrt n$. Nếu $\sqrt n \, \lvert W_{n1} \rvert > 2 c_n$ thì $\lvert g(X_1) \rvert > c_n$ hoặc $\lvert \sqrt n \, W_{n1} - g(X_1) \rvert > c_n$. Do đó
$$ \begin{aligned} P \Big( \max_{i \le n} \lvert W_{ni} \rvert > \varepsilon \Big) &\le n P \big( \sqrt n \, \lvert W_{n1} \rvert > 2 c_n \big) \\ &\le \frac{n}{c_n^2} \Big( E \big[ g(X_1)^2 \, \mathbf{1} \{ \lvert g(X_1) \rvert > c_n \} \big] + e_n \Big) . \end{aligned} $$
Ở đây $n/c_n^2 = 4/\varepsilon^2$, và biểu thức trong ngoặc tiến tới $0$ theo định lý hội tụ trội.

*Bước 4.* Với $\lvert x \rvert \le \frac12$, viết $\ln(1 + x) = x - \frac12 x^2 + x^2 \varrho(x)$. Khi đó $\varrho$ liên tục và $\varrho(0) = 0$. Theo bước 3, biến cố $\max_i \lvert W_{ni} \rvert \le 1$ có xác suất tiến tới $1$. Trên biến cố này, mọi tỉ số $q_n/p$ tại các dữ liệu đều dương, và
$$ \ln \prod_{i=1}^n \frac{q_n}{p}(X_i) = 2 \sum_{i=1}^n \ln \big( 1 + \tfrac12 W_{ni} \big) = \sum_{i=1}^n W_{ni} - \tfrac14 \sum_{i=1}^n W_{ni}^2 + r_n , $$
với $\lvert r_n \rvert \le \frac12 \max_i \lvert \varrho(\frac12 W_{ni}) \rvert \, \sum_i W_{ni}^2$. Theo bước 3, giá trị lớn nhất này là $o_P(1)$, và tổng hội tụ theo xác suất. Vậy $r_n = o_P(1)$. Cùng với @eq:cgla-w-sum và giới hạn của tổng các bình phương, ta được @eq:cgla-lan.
:::

::: example ex:cgla-laplace-lan (Phân phối Laplace)
Với $\theta_0 = 0$ trong @ex:cgla-laplace, định lý nói rằng
$$ \sum_{i=1}^n \Big( \lvert X_i \rvert - \Big\lvert X_i - \frac{h}{\sqrt n} \Big\rvert \Big) = \frac{h}{\sqrt n} \sum_{i=1}^n \operatorname{sgn} X_i - \frac{h^2}{2} + o_P(1) . $$
Vế trái là một hàm của $h$ có một điểm gãy tại mỗi điểm $\sqrt n \, X_i$. Trong giới hạn, tất cả các điểm gãy hợp lại tạo thành một parabol (@fig:cgla-parabola).
:::

::: figure fig:cgla-parabola {fig=p7-cgla-parabola width=0.98 panels=2}
Lôgarit của tỉ số hợp lý $\ln (dP^n_{h/\sqrt n}/dP^n_0)$ (đường liền) và parabol $h \Delta_n - \frac12 h^2$ của nó (đường nét đứt) theo $h$, với một mẫu từ phân phối Laplace. (a) Cỡ mẫu $n = 20$. (b) Cỡ mẫu $n = 200$. Các vạch ngắn trên trục là các điểm $\sqrt n \, X_i$, nơi đường liền có điểm gãy.
:::

## Các hệ quả

::: corollary cor:cgla-linear (Các thống kê dưới một giả thuyết đối địa phương) {lean="none: dựa trên thm:cgla-lan"}
Cho mô hình có tính chuẩn tiệm cận địa phương tại $\theta_0$, với $\Delta_n$ từ @eq:cgla-delta, và cho $h_n \to h$.

1. Các phân phối $P^n_{\theta_0 + h_n/\sqrt n}$ và $P^n_{\theta_0}$ liền kề lẫn nhau.
2. Cho $\psi \colon \mathcal{X} \to \mathbb{R}^m$ với $E_{\theta_0} \psi = 0$ và $E_{\theta_0} \lvert \psi \rvert^2 < \infty$. Cho $Y_n = n^{-1/2} \sum_i \psi(X_i) + o_P(1)$ dưới $\theta_0$. Khi đó dưới $\theta_0 + h_n/\sqrt n$
$$ Y_n \Rightarrow N \big( E_{\theta_0} [ \psi \, s^{\mathsf T} ] \, h , \; E_{\theta_0} [ \psi \, \psi^{\mathsf T} ] \big) . $$ {#eq:cgla-linear}
:::

::: proof
*Phần 1.* Theo @eq:cgla-lan, lôgarit của tỉ số hội tụ tới $N(-\frac12 \sigma^2, \sigma^2)$ với $\sigma^2 = h^{\mathsf T} I h$. Vậy ta áp dụng được @cor:cgla-log-normal.

*Phần 2.* Theo @thm:lind-multivariate áp dụng cho các vectơ $(\psi, s)(X_i)$, cặp $(n^{-1/2} \sum_i \psi(X_i), \Delta_n)$ có phân phối giới hạn chuẩn dưới $\theta_0$. Theo @eq:cgla-lan, $Y_n$ và lôgarit của tỉ số cũng có phân phối giới hạn chuẩn đồng thời, với hiệp phương sai $\tau = E_{\theta_0} [\psi \, s^{\mathsf T}] h$. Bây giờ ta dùng @cor:cgla-shift.
:::

- Với $\psi = s$, ta được $\Delta_n \Rightarrow N(Ih, I)$ dưới $\theta_0 + h_n/\sqrt n$. Nếu $I$ khả nghịch thì $I^{-1} \Delta_n \Rightarrow N(h, I^{-1})$.
- Với hữu hạn vectơ $h_1, \ldots, h_J$, các tỉ số có một phân phối giới hạn đồng thời, vì tất cả đều là hàm của cùng một $\Delta_n$, sai khác $o_P(1)$.

::: check chk:cgla-lan
1. Viết @eq:cgla-lan cho mô hình $N(\theta, 1)$. Sai số lớn bao nhiêu?
2. Cho $h^{\mathsf T} I h = 0$. Khi đó @eq:cgla-lan nói gì về hai phân phối?
3. Điều kiện @eq:cgla-new-mass có tác dụng ở bước nào của chứng minh?
:::
