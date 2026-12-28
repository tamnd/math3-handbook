---
title: Lời giải
source: content/P6-stochastic-calculus/03-ito-formula/solutions.md
source_hash: "48172ee7"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:itof-opening
1. Quy tắc dây chuyền dự đoán $B_t^3 = B_0^3 + 3 \int_0^t B_s^2 \, dB_s$. Với $f(x) = x^3$ và $f''(x) = 6x$, @eq:itof-one thêm $\frac12 \int_0^t 6 B_s \, ds = 3 \int_0^t B_s \, ds$.
2. Với $x \in C^1$, tổng $\sum_k f''(\xi_k) (\Delta x_k)^2$, trong đó $\xi_k$ nằm giữa $x_{t_k}$ và $x_{t_{k+1}}$, không vượt quá $\max \lvert f'' \rvert \cdot \max_k \lvert \Delta x_k \rvert \cdot \sum_k \lvert \Delta x_k \rvert$, với giá trị lớn nhất của $\lvert f'' \rvert$ lấy trên miền giá trị của $x$. Tổng cuối không vượt quá $t \max \lvert x' \rvert$, và $\max_k \lvert \Delta x_k \rvert \to 0$ khi đường kính dần tới không.
:::

::: answer chk:itof-product
1. Quá trình $e^t$ có biến phân hữu hạn, nên móc của nó với $B^2$ bằng $0$, và $d(B_t^2 e^t) = e^t (2 B_t \, dB_t + dt) + B_t^2 e^t \, dt = 2 e^t B_t \, dB_t + e^t (1 + B_t^2) \, dt$.
2. $\langle M, A \rangle = 0$, nên $M_t A_t = M_0 A_0 + \int_0^t M_s \, dA_s + \int_0^t A_s \, dM_s$, tích phân từng phần như trong phép tính vi tích phân thông thường: số hạng móc bằng $0$ vì $A$ có biến phân hữu hạn.
:::

::: answer chk:itof-formula
1. Với $f = \cos$, $d \cos(B_t) = -\sin(B_t) \, dB_t - \frac12 \cos(B_t) \, dt$. Vậy $\cos(B_t) + \frac12 \int_0^t \cos(B_s) \, ds = \cos(B_0) - \int_0^t \sin(B_s) \, dB_s$ là một martingale địa phương, và quá trình có biến phân hữu hạn là $\frac12 \int_0^t \cos(B_s) \, ds$.
2. Ở đây $\partial_1 f = x_2$, $\partial_2 f = x_1$, $\partial_{12} f = \partial_{21} f = 1$ và $\partial_{11} f = \partial_{22} f = 0$. Vậy $d(B^1 B^2) = B^2 \, dB^1 + B^1 \, dB^2 + d\langle B^1, B^2 \rangle$, tức là @eq:itof-product; số hạng cuối bằng $0$ theo bảng.
:::

::: answer chk:itof-time
1. Theo @cor:itof-time, $d e^{B_t + ct} = e^{B_t + ct} (dB_t + (c + \frac12) \, dt)$, nên $c = -\frac12$.
2. Có: $\Delta h = 2 - 2 = 0$. Trung bình là $\mathbb{E} (B^1_t)^2 - \mathbb{E} (B^2_t)^2 = t - t = 0$, phù hợp với martingale $h(B_t) = 2 \int_0^t B^1 \, dB^1 - 2 \int_0^t B^2 \, dB^2$.
:::

::: answer chk:itof-exponential
1. $\langle X \rangle_t = 4t$, nên $\mathcal{E}(X)_t = \exp(2 (B_t - B_0) + t - 2t) = \exp(2 (B_t - B_0) - t)$, và $d\mathcal{E}(X) = \mathcal{E}(X) (2 \, dB + dt)$.
2. Móc $\langle X + Y + \langle X, Y \rangle \rangle$ là $\langle X + Y \rangle = \langle X \rangle + 2 \langle X, Y \rangle + \langle Y \rangle$, vì $\langle X, Y \rangle$ có biến phân hữu hạn. Vậy số mũ của $\mathcal{E}(X + Y + \langle X, Y \rangle)$ là $(X - X_0 - \frac12 \langle X \rangle) + (Y - Y_0 - \frac12 \langle Y \rangle)$, tổng của hai số mũ.
:::

::: answer chk:itof-bessel
1. $\partial_i \lvert x \rvert = x_i / \lvert x \rvert$ và $\partial_{ii} \lvert x \rvert = 1/\lvert x \rvert - x_i^2 / \lvert x \rvert^3$. Tổng theo $i$ là $d / \lvert x \rvert - 1/\lvert x \rvert = (d - 1)/\lvert x \rvert$, và một nửa tổng này tại $x = B$ là độ trôi $(d - 1)/(2R)$.
2. Với $d = 3$, $h(\rho) = 1/\rho$, nên $\mathbb{P}_x(S_1 < S_4) = (1/4 - 1/2)/(1/4 - 1) = 1/3$.
:::

::: answer chk:itof-moments
1. $\mathbb{E} \int_0^t B_s^{2n - 2} \, ds = \int_0^t m_{2n - 2}(s) \, ds < \infty$, nên hàm dưới dấu tích phân thuộc $L^2$ và tích phân là giá trị tại $t$ của một martingale trong $\mathbb{H}^2$ bắt đầu từ $0$ (@cor:itoi-isometry).
2. $m_8(t) = \frac{8 \cdot 7}{2} \int_0^t 15 s^3 \, ds = 28 \cdot \frac{15}{4} t^4 = 105 t^4$, và $105 = 7!!$.
:::

## Bài tập

::: solution exr:itof-cube
Với $f(x) = x^3$, @eq:itof-one cho $B_t^3 = 3 \int_0^t B_s^2 \, dB_s + 3 \int_0^t B_s \, ds$. Vậy $B_t^3 - 3 \int_0^t B_s \, ds = 3 \int_0^t B_s^2 \, dB_s$ là một martingale địa phương liên tục; nó là một martingale, vì $\mathbb{E} \int_0^t B_s^4 \, ds = t^3 < \infty$. Chia cho $3$, đẳng thức này nói rằng $\int_0^t B^2 \, dB - B_t^3/3 = -\int_0^t B_s \, ds$, tức là hiệu của @exr:itoi-cube.
:::

::: solution exr:itof-tb
Lấy $X_t = t$ và $Y = B$ trong @eq:itof-product. Quá trình $t$ liên tục và có biến phân hữu hạn, nên $\langle t, B \rangle = 0$, và $t B_t = 0 \cdot B_0 + \int_0^t s \, dB_s + \int_0^t B_s \, ds$. Tích phân theo $ds$ là tích phân Stieltjes của @thm:bv-parts. Chuyển nó sang vế kia, ta được đẳng thức cần chứng minh.
:::

::: solution exr:itof-exp-b
Với $f = \exp$, $e^{B_t} = e^{B_0} + \int_0^t e^{B_s} \, dB_s + \frac12 \int_0^t e^{B_s} \, ds$.

Với $f(t, x) = e^{x - t/2}$, $\partial_t f + \frac12 \partial_{xx} f = -\frac12 f + \frac12 f = 0$, nên @cor:itof-time cho $e^{B_t - t/2} = e^{B_0} + \int_0^t e^{B_s - s/2} \, dB_s$. Với quy tắc tích, $e^{-t/2}$ có biến phân hữu hạn và số hạng móc bằng $0$: $d(e^{B_t} e^{-t/2}) = e^{-t/2} (e^{B_t} \, dB_t + \frac12 e^{B_t} \, dt) - \frac12 e^{B_t} e^{-t/2} \, dt = e^{B_t - t/2} \, dB_t$.
:::

::: solution exr:itof-independent
Các tọa độ có $\langle B^1, B^2 \rangle = 0$ (@ex:qvs-correlated), nên @eq:itof-product không có số hạng móc. Các tọa độ $B^1_t$ và $B^2_t$ độc lập và có phương sai $t$, nên $\mathbb{E} (B^1_t B^2_t)^2 = \mathbb{E} (B^1_t)^2 \, \mathbb{E} (B^2_t)^2 = t^2$. Theo cách dùng phép đẳng cự, hai tích phân là các martingale trong $\mathbb{H}^2$ trên $[0, t]$; theo @eq:itoi-polarized, trung bình của tích của chúng là $\mathbb{E} \int_0^t B^1_s B^2_s \, d\langle B^2, B^1 \rangle_s = 0$, và do đó
$$ \mathbb{E} (B^1_t B^2_t)^2 = \mathbb{E} \int_0^t (B^1_s)^2 \, ds + \mathbb{E} \int_0^t (B^2_s)^2 \, ds = \frac{t^2}{2} + \frac{t^2}{2} = t^2 . $$
:::

::: solution exr:itof-heat-exp
1. $\partial_t g = -\frac{\theta^2}{2} g$ và $\partial_{xx} g = \theta^2 g$, nên $\partial_t g + \frac12 \partial_{xx} g = 0$. Theo @prop:itof-heat, $g(t, B_t)$ là một martingale địa phương liên tục, và $\mathcal{E}(\theta B)_t = g(t, B_t) / g(0, B_0)$ cũng vậy.
2. $\partial_t f = \frac{\theta^2}{2} f$ và $\partial_{xx} f = -\theta^2 f$, nên $f$ là nghiệm của @eq:itof-backward-heat. Theo @cor:itof-time, $f(t, B_t) = f(0, B_0) - \theta \int_0^t \sin(\theta B_s) \, e^{\theta^2 s/2} \, dB_s$. Trên $[0, T]$, hàm dưới dấu tích phân có giá trị tuyệt đối không quá $\lvert \theta \rvert e^{\theta^2 T/2}$, nên theo @cor:itoi-isometry, tích phân là một martingale trên $[0, T]$, với mọi $T$. Với $B_0 = 0$, trung bình của $f(t, B_t)$ là $f(0, 0) = 1$, nên $\mathbb{E} \cos(\theta B_t) = e^{-\theta^2 t/2}$. Phân phối của $B_t$ đối xứng, nên $\mathbb{E} \sin(\theta B_t) = 0$ và $\mathbb{E} e^{i \theta B_t} = e^{-\theta^2 t/2}$.
:::

::: solution exr:itof-hermite-four
1. $\partial_t H_4 = -6x^2 + 6t$ và $\frac12 \partial_{xx} H_4 = 6x^2 - 6t$, nên tổng bằng $0$. Theo @cor:itof-time với $H_4(0, 0) = 0$ và $\partial_x H_4 = 4x^3 - 12tx$, $H_4(t, B_t) = \int_0^t (4 B_s^3 - 12 s B_s) \, dB_s$.
2. Với mỗi $n$, $H_n(t, B_t) = \int_0^t \partial_x H_n(s, B_s) \, dB_s$ theo cách tương tự, và $\partial_x H_n$ là một đa thức theo $s$ và $x$. Theo @prop:itof-moments, $\mathbb{E} \int_0^t (\partial_x H_n(s, B_s))^2 \, ds$ là một tổng hữu hạn các số hạng $c \int_0^t s^j m_{2i}(s) \, ds$, tất cả đều hữu hạn. Vậy mỗi tích phân là một martingale trong $\mathbb{H}^2$ trên $[0, t]$. Theo phép đẳng cự,
$$ \mathbb{E} H_4(t, B_t)^2 = \int_0^t \mathbb{E} (4 B_s^3 - 12 s B_s)^2 \, ds = \int_0^t (16 \cdot 15 s^3 - 96 s \cdot 3 s^2 + 144 s^2 \cdot s) \, ds = \int_0^t 96 s^3 \, ds = 24 t^4 . $$
:::

::: solution exr:itof-even-moments
Các tổng riêng của $e^{\theta B_t} = \sum_n \theta^n B_t^n / n!$ có giá trị tuyệt đối không quá $e^{\lvert \theta \rvert \lvert B_t \rvert} \le e^{\theta B_t} + e^{-\theta B_t}$, và cận này có trung bình $2 e^{\theta^2 t/2} < \infty$. Theo định lý hội tụ bị trội (@thm:mct-dominated), $\mathbb{E} e^{\theta B_t} = \sum_n \theta^n m_n(t) / n!$. Ở vế kia, $e^{\theta^2 t/2} = \sum_k \theta^{2k} t^k / (2^k k!)$. Hai chuỗi lũy thừa bằng nhau trên $\mathbb{R}$ có cùng các hệ số, nên $m_{2k + 1}(t) = 0$ và
$$ m_{2k}(t) = \frac{(2k)!}{2^k \, k!} \, t^k = (2k - 1)!! \, t^k , $$
vì $(2k)! = (2 \cdot 4 \cdots 2k) \cdot (1 \cdot 3 \cdots (2k - 1)) = 2^k k! \, (2k - 1)!!$.
:::

::: solution exr:itof-exp-bounded
1. $Z_t = \exp(\int_0^t H \, dB - \frac12 \int_0^t H^2 \, ds)$, nên
$$ Z_t^2 = \exp \Bigl( \int_0^t 2H \, dB - \frac12 \int_0^t 4H^2 \, ds \Bigr) \exp \Bigl( \int_0^t H^2 \, ds \Bigr) = \mathcal{E}(2 H \cdot B)_t \, e^{\int_0^t H_s^2 \, ds} \le e^{c^2 t} \, \mathcal{E}(2 H \cdot B)_t . $$
Quá trình $\mathcal{E}(2 H \cdot B)$ là một martingale địa phương liên tục dương theo @thm:itof-exponential, do đó là một martingale trên (@prop:qvs-supermartingale) có trung bình không quá $1$. Vậy $\mathbb{E} Z_t^2 \le e^{c^2 t}$.
2. Theo @thm:itof-exponential, $Z = 1 + \int Z H \, dB$. Theo phần 1 và định lý Fubini, $\mathbb{E} \int_0^t Z_s^2 H_s^2 \, ds \le c^2 \int_0^t e^{c^2 s} \, ds < \infty$, nên $ZH$ thuộc $L^2$ trên $[0, t]$, và tích phân là một martingale trên $[0, t]$ theo @cor:itoi-isometry. Vì $t$ tùy ý, $Z$ là một martingale.
:::

::: solution exr:itof-squared-bessel
$R$ là một semimartingale liên tục với phần martingale $W$, nên $\langle R \rangle = \langle W \rangle$ và $\langle R \rangle_t = t$. Công thức Itô với $f(x) = x^2$, hay @eq:itoi-square, cho
$$ dZ = 2R \, dR + d\langle R \rangle = 2R \, dW + (d - 1) \, dt + dt = 2 \sqrt{Z} \, dW + d \, dt , $$
vì $R = \sqrt Z$ với $R > 0$. Đây là @eq:itof-squared-bessel.
:::

::: solution exr:itof-bessel-mean
Theo phần 2 của @ex:itof-powers, $R_t^2 = \lvert x \rvert^2 + 2 \sum_i \int_0^t B^i_s \, dB^i_s + dt$, nên $R_t^2 - dt$ là $\lvert x \rvert^2$ cộng với một martingale địa phương liên tục. Mỗi hàm dưới dấu tích phân thỏa mãn $\mathbb{E} \int_0^t (B^i_s)^2 \, ds = \int_0^t (x_i^2 + s) \, ds < \infty$, nên mỗi tích phân là một martingale trên $[0, t]$ theo @cor:itoi-isometry, với trung bình $0$. Do đó $\mathbb{E} R_t^2 = \lvert x \rvert^2 + dt$. Với $d = 3$, $\lvert x \rvert = 1$ và $t = 1$, giá trị này là $4$, và kết quả mô phỏng $4.0277$ cao hơn nó $0.55$ sai số chuẩn.
:::

::: solution exr:itof-annulus-rd
Với $d = 2$, $h(\rho) = \ln \rho$ và
$$ \mathbb{P}_x(S_a < S_b) = \frac{\ln b - \ln \lvert x \rvert}{\ln b - \ln a} ; $$
với $d \ge 3$, $h(\rho) = \rho^{2 - d}$ và
$$ \mathbb{P}_x(S_a < S_b) = \frac{\lvert x \rvert^{2 - d} - b^{2 - d}}{a^{2 - d} - b^{2 - d}} . $$
Khi $b$ tăng, $S_b$ tăng tới $\infty$, vì một quỹ đạo liên tục bị chặn trên mỗi $[0, T]$. Vậy các biến cố $\{S_a < S_b\}$ tăng tới $\{S_a < \infty\}$, và $\mathbb{P}_x(S_a < \infty)$ là giới hạn của các công thức trên. Với $d = 2$, giới hạn là $1$: chuyển động đạt tới mọi mặt cầu quanh $0$, và tương tự đạt tới mọi hình tròn, tức là tính hồi quy của @prop:ctm-recurrence. Với $d \ge 3$, giới hạn là $(a / \lvert x \rvert)^{d - 2} < 1$, tức là tính tạm thời. Với $d = 3$, $a = 1/2$ và $\lvert x \rvert = 1$, nó là $1/2$; mặt cầu ngoài bán kính $4$ trong @ex:itof-annulus hạ nó xuống $3/7$.
:::

::: solution exr:itof-log
Hàm $\ln \lvert x \rvert$ thuộc $C^2$ và điều hòa trên $U = \mathbb{R}^2 \setminus \{0\}$, và $B$ ở trong $U$ theo @prop:itof-polar. @thm:itof-ito trên $U$ cho $\ln \lvert B_t \rvert = \ln \lvert x \rvert + \sum_i \int_0^t B^i_s \lvert B_s \rvert^{-2} \, dB^i_s$, một martingale địa phương liên tục.

Với trung bình, $B_t = x + \sqrt t \, Z$ theo phân phối, nên $\ln \lvert B_t \rvert - \frac12 \ln t$ có phân phối của $\ln \lvert Z + y \rvert$ với $y = x / \sqrt t \to 0$. Với $\lvert y \rvert \le 1$, $\mathbb{E} (\ln \lvert Z + y \rvert)^2$ bị chặn: ở nơi $\lvert Z + y \rvert \ge 1$, $0 \le \ln \lvert Z + y \rvert \le \lvert Z \rvert + 1$; ở nơi $\lvert Z + y \rvert < 1$, mật độ của $Z + y$ không vượt quá $1/(2\pi)$, nên phần đóng góp không vượt quá $\frac{1}{2\pi} \int_{\lvert u \rvert < 1} (\ln \lvert u \rvert)^2 \, du = \int_0^1 \rho (\ln \rho)^2 \, d\rho = \frac14$. Một họ bị chặn trong $L^2$ là khả tích đều, và $\ln \lvert Z + y \rvert \to \ln \lvert Z \rvert$ hầu chắc chắn, vì $Z \ne 0$ hầu chắc chắn. Theo @thm:mct-vitali, các trung bình hội tụ. Vậy $\mathbb{E} \ln \lvert B_t \rvert = \frac12 \ln t + \mathbb{E} \ln \lvert Z \rvert + o(1)$ dần tới $\infty$, trong khi trung bình của một martingale phải không đổi.
:::

::: solution exr:itof-inverse-l2
Cho $p_t(y) = (2 \pi t)^{-3/2} e^{-\lvert y - x \rvert^2 / (2t)}$ là mật độ của $B_t$. Tách $\mathbb{E} N_t^2 = \int \lvert y \rvert^{-2} p_t(y) \, dy$ tại $\lvert y \rvert = 1/2$. Ở nơi $\lvert y \rvert \ge 1/2$, hàm dưới dấu tích phân không vượt quá $4 p_t(y)$, nên đóng góp không quá $4$. Ở nơi $\lvert y \rvert < 1/2$, $\lvert y - x \rvert \ge 1/2$, nên $p_t(y) \le (2\pi t)^{-3/2} e^{-1/(8t)}$. Với $u = 1/t$, hàm $(u / 2\pi)^{3/2} e^{-u/8}$ lớn nhất tại $u = 12$, nơi nó bằng $0.589$. Và $\int_{\lvert y \rvert < 1/2} \lvert y \rvert^{-2} \, dy = 4\pi \cdot \frac12 = 2\pi$. Vậy
$$ \mathbb{E} N_t^2 \le 4 + 0.589 \cdot 2\pi \le 7.71 \qquad (t > 0), $$
và $N_0 = 1$. Một họ bị chặn trong $L^2$ là khả tích đều. $N$ là một martingale địa phương liên tục và không phải là martingale theo @prop:itof-inverse-strict; trung bình $2\Phi(1/\sqrt t) - 1$ của nó (@eq:qvs-inverse-norm-mean) giảm tới $0$.
:::

::: solution exr:itof-exp-sup
Trước hết, $Z_t \to 0$. Quá trình $Y = \mathcal{E}(B/2)$, $Y_t = e^{B_t/2 - t/8}$, là một martingale theo @prop:itof-exp-bm, và $\sqrt{Z_t} = e^{-t/8} Y_t$. Theo bất đẳng thức Doob (@prop:ctm-doob) trên $[n, n + 1]$,
$$ \mathbb{P} \Bigl( \sup_{n \le t \le n + 1} \sqrt{Z_t} > \varepsilon \Bigr) \le \mathbb{P} \Bigl( \sup_{n \le t \le n + 1} Y_t > \varepsilon e^{n/8} \Bigr) \le \frac{\mathbb{E} Y_{n + 1}}{\varepsilon e^{n/8}} = \frac{e^{-n/8}}{\varepsilon} . $$
Tổng các cận này theo $n$ hữu hạn, nên theo bổ đề Borel-Cantelli, hầu chắc chắn $\sup_{[n, n + 1]} Z \le \varepsilon^2$ với mọi $n$ đủ lớn. Vì $\varepsilon > 0$ tùy ý, $Z_t \to 0$ hầu chắc chắn.

Cho $a \ge 1$ và $T_a = \inf \{ t : Z_t = a \}$; với $a = 1$, $T_a = 0$. Quá trình được dừng $Z^{T_a}$ là một martingale (@thm:ctm-optional-stopping) nhận giá trị trong $(0, a]$, nên $\mathbb{E} Z_{t \wedge T_a} = 1$. Khi $t \to \infty$, $Z_{t \wedge T_a} \to a$ trên $\{T_a < \infty\}$ và $\to 0$ trên $\{T_a = \infty\}$. Theo định lý hội tụ bị chặn, $1 = a \, \mathbb{P}(T_a < \infty)$. Vì $Z$ liên tục và dần tới $0$, nó đạt được cận trên đúng của mình, nên $\{\sup_t Z_t \ge a\} = \{T_a < \infty\}$ và $\mathbb{P}(\sup_t Z_t \ge a) = 1/a$. Cho $a$ giảm tới một giá trị cho trước, ta thấy $\mathbb{P}(\sup_t Z_t > a) = 1/a$ cũng đúng.
:::

::: solution exr:itof-taylor
Cho $0 = t_0 < \dots < t_n = t$ có đường kính $\delta \to 0$, và viết $\Delta_k = B_{t_{k+1}} - B_{t_k}$, $h_k = t_{k+1} - t_k$ và $M = \sup \lvert f'' \rvert$. Công thức Taylor với một giá trị trung gian $\xi_k$ nằm giữa $B_{t_k}$ và $B_{t_{k+1}}$ cho $f(B_t) - f(B_0) = S_1 + \frac12 (S_2 + S_3 + S_4)$ với
$$ \begin{aligned} S_1 &= \sum_k f'(B_{t_k}) \Delta_k , & S_2 &= \sum_k f''(B_{t_k}) h_k , \\ S_3 &= \sum_k f''(B_{t_k}) (\Delta_k^2 - h_k) , & S_4 &= \sum_k (f''(\xi_k) - f''(B_{t_k})) \Delta_k^2 . \end{aligned} $$
$S_1 \to \int_0^t f'(B) \, dB$ theo xác suất, nhờ @prop:itoi-riemann, và $S_2 \to \int_0^t f''(B_s) \, ds$ với mọi quỹ đạo, vì là tổng Riemann của một hàm liên tục. Các số hạng $Y_k$ của $S_3$ trực giao: với $j < k$, $\mathbb{E}[Y_j Y_k] = \mathbb{E}[Y_j f''(B_{t_k}) \mathbb{E}[\Delta_k^2 - h_k \mid \mathcal{F}_{t_k}]] = 0$. Và $\mathbb{E} Y_k^2 \le M^2 \mathbb{E} (\Delta_k^2 - h_k)^2 = 2 M^2 h_k^2$. Vậy $\mathbb{E} S_3^2 \le 2 M^2 \sum_k h_k^2 \le 2 M^2 t \delta \to 0$. Với $S_4$, đặt $K = \max_{s \le t} \lvert B_s \rvert$ và $w(r) = \sup \{ \lvert f''(u) - f''(v) \rvert : \lvert u \rvert, \lvert v \rvert \le K, \lvert u - v \rvert \le r \}$. Khi đó $\lvert S_4 \rvert \le w(\max_k \lvert \Delta_k \rvert) \sum_k \Delta_k^2$. Quỹ đạo liên tục đều trên $[0, t]$ và $f''$ liên tục đều trên $[-K, K]$, nên nhân tử thứ nhất dần tới $0$ với mọi quỹ đạo, và $\sum_k \Delta_k^2 \to t$ theo xác suất (@thm:brown-quadratic-variation). Vậy $S_4 \to 0$ theo xác suất, và giới hạn của vế phải là @eq:itof-one. Tính bị chặn của $f''$ chỉ được dùng cho $S_3$; phép địa phương hóa giúp bỏ được điều kiện này, như trong Bước 2 của @thm:itof-ito.
:::

::: solution exr:itof-c1
Cho $\rho_n \ge 0$ là các hàm trơn có giá trong $[-1/n, 1/n]$ và tích phân bằng $1$, và $f_n = f * \rho_n$. Khi đó $f_n \in C^\infty$, $f_n \to f$ và $f_n' = f' * \rho_n \to f'$ đều trên các tập compact, vì $f$ và $f'$ liên tục. Vì $f'$ liên tục tuyệt đối, $f_n'' = f'' * \rho_n$, nên $\lvert f_n'' \rvert \le M = \sup \lvert f'' \rvert$. Trên mỗi $[-K, K]$, $f_n'' \to f''$ trong $L^1$: xấp xỉ $f''$ trong $L^1([-K-1, K+1])$ bằng một hàm liên tục $g$ (@thm:lsp-dense), rồi dùng $\lVert (f'' - g) * \rho_n \rVert_{L^1([-K, K])} \le \lVert f'' - g \rVert_{L^1([-K-1, K+1])}$ và $g * \rho_n \to g$ đều. Theo @prop:lsp-riesz-subsequence và một phép chọn đường chéo theo $K = 1, 2, \dots$, có một dãy con, vẫn viết là $f_n''$, hội tụ tới $f''$ ở ngoài một tập $\mathcal{N}$ có độ đo Lebesgue bằng không.

Công thức Itô cho $f_n$ là $f_n(B_t) = f_n(B_0) + \int_0^t f_n'(B) \, dB + \frac12 \int_0^t f_n''(B_s) \, ds$. Vế trái dần tới $f(B_t)$. Các hàm dưới dấu tích phân $f_n'(B_s)$ dần tới $f'(B_s)$ và có giá trị tuyệt đối không quá $\sup \{ \lvert f'(y) \rvert : \lvert y \rvert \le \max_{r \le s} \lvert B_r \rvert + 1 \}$, một quá trình thích nghi liên tục; theo @thm:itoi-dominated, các tích phân ngẫu nhiên hội tụ theo xác suất. Với số hạng cuối, $B_s$ có mật độ với $s > 0$, nên theo định lý Fubini (@thm:fub-fubini) $\mathbb{E} \int_0^t \mathbf{1}_{\mathcal{N}}(B_s) \, ds = \int_0^t \mathbb{P}(B_s \in \mathcal{N}) \, ds = 0$. Vậy hầu chắc chắn $f_n''(B_s) \to f''(B_s)$ với hầu hết mọi $s$, và các hàm này bị chặn bởi $M$, nên định lý hội tụ bị trội (@thm:mct-dominated) cho $\int_0^t f_n''(B_s) \, ds \to \int_0^t f''(B_s) \, ds$. Cũng phép tính đó cho thấy hai phiên bản của $f''$, chỉ khác nhau trên một tập có độ đo không, cho cùng một tích phân theo thời gian.

Với $f(x) = x \lvert x \rvert / 2$, $f'(x) = \lvert x \rvert$ và $f'' = \operatorname{sgn}$ ở ngoài $0$, nên
$$ \frac{B_t \lvert B_t \rvert}{2} = \frac{B_0 \lvert B_0 \rvert}{2} + \int_0^t \lvert B_s \rvert \, dB_s + \frac12 \int_0^t \operatorname{sgn}(B_s) \, ds . $$
Với một semimartingale liên tục tổng quát $X$, bước dùng định lý Fubini không còn đúng, vì $X$ có thể ở trong một tập có độ đo không suốt một lượng thời gian dương; Chương 9 xử lý việc này bằng thời gian địa phương.
:::

::: solution exr:itof-moments-mc
Phép thử `TestMomentsSizes` của `examples/P6/itoformula` làm việc này, với `Moments` và hạt giống $11$; $n$ lần rút đầu của cùng một dòng số ngẫu nhiên được dùng cho mỗi $n$.

| $n$ | trung bình của $B_1^4$ | sai số chuẩn | $\sqrt{96/n}$ | trung bình của $B_1^6$ | sai số chuẩn | $\sqrt{10170/n}$ |
| --- | --- | --- | --- | --- | --- | --- |
| $10^3$ | $2.9203$ | $0.2465$ | $0.3098$ | $12.7329$ | $1.6471$ | $3.1890$ |
| $10^4$ | $3.0357$ | $0.0908$ | $0.0980$ | $14.4258$ | $0.7991$ | $1.0085$ |
| $10^5$ | $2.9584$ | $0.0301$ | $0.0310$ | $14.5058$ | $0.3069$ | $0.3189$ |
| $10^6$ | $3.0044$ | $0.0098$ | $0.0098$ | $15.0263$ | $0.1021$ | $0.1008$ |

Các sai số chuẩn giảm khoảng $\sqrt{10}$ lần ở mỗi bước, và mọi trung bình cách $3$ hoặc $15$ không quá $1.6$ sai số chuẩn dự đoán. Với $n$ nhỏ, sai số chuẩn mẫu của $B_1^6$ thấp hơn nhiều so với dự đoán, chỉ bằng một nửa tại $n = 10^3$. Phương sai của $Z^6$ chứa $\mathbb{E} Z^{12} = 10395$, và $77$ phần trăm của số này đến từ các lần rút với $\lvert Z \rvert > 3$, có xác suất $0.0027$. Một mẫu gồm $1000$ lần rút có khoảng ba lần như vậy, và nó dễ dàng bỏ lỡ những lần lớn nhất. Vậy với các đại lượng có đuôi nặng, một mẫu nhỏ đánh giá thấp sai số của chính nó, và phương sai chính xác từ @prop:itof-moments là chỉ dẫn an toàn hơn.
:::

::: solution exr:itof-discrete-product
Chứng minh bằng quy nạp theo $n$. Với $n = 0$, cả hai vế bằng $0$. Ở bước quy nạp, tổng có thêm số hạng với $k = n$, và $x_{n+1} y_{n+1} - x_n y_n = x_n \Delta y_n + y_n \Delta x_n + \Delta x_n \Delta y_n$ chỉ là một phép biến đổi đại số. Đây là đẳng thức đứng sau @thm:itof-product: tổng cuối là số hạng trở thành $\langle X, Y \rangle$.

```lean
import Mathlib

open Finset

example (x y : ℕ → ℝ) (n : ℕ) :
    x n * y n - x 0 * y 0 =
      ∑ k ∈ range n, (x k * (y (k + 1) - y k) + y k * (x (k + 1) - x k)
        + (x (k + 1) - x k) * (y (k + 1) - y k)) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [sum_range_succ, ← ih]
    ring
```

Đoạn mã đã được kiểm tra với Lean 4.36.0 và Mathlib.
:::
