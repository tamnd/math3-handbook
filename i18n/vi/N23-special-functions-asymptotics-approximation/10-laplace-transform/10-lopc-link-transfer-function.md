---
title: "Liên kết: đáp ứng của một hệ tuyến tính"
source: content/N23-special-functions-asymptotics-approximation/10-laplace-transform/10-lopc-link-transfer-function.md
source_hash: "d07a8b21"
translator: agent
reviewed_by: ""
---

N4 viết nghiệm của một phương trình tuyến tính với hệ số hằng thành tích chập với một hàm, và chương này cho thấy cách tìm hàm ấy từ biến đổi của nó. Xử lý tín hiệu có cùng một bức tranh cho các dãy, với các tổng thay cho các tích phân. Mục này so sánh hai trường hợp.

## Đáp ứng với một xung {#sec:lopc-link-response link=C6}

Cho $p$ là một đa thức bậc $m \ge 1$ có hệ số đầu bằng 1 và có các không điểm đơn $\alpha_1, \dots, \alpha_m$. Ta xét phương trình $p(D) y = x$ với $D = \frac{d}{dt}$, đối với một hệ ở trạng thái nghỉ tại $t = 0$, nên $y$ và các đạo hàm của nó đến cấp $m - 1$ bằng 0 ở đó. Cho $x$ liên tục và có một biến đổi hội tụ tuyệt đối ở đâu đó. Theo quy tắc cho đạo hàm, $p(s) Y(s) = X(s)$. Với
$$ H(s) = \frac{1}{p(s)} , \qquad h(t) = \sum_{k=1}^m \frac{e^{\alpha_k t}}{p'(\alpha_k)} \quad (t \ge 0) $$ {#eq:lopc-response}
@prop:lopc-heaviside và @thm:lopc-convolution cho $y = h * x$. Nếu $x$ là một xung, nghĩa là một hàm $\ge 0$ bằng 0 bên ngoài một khoảng ngắn $[0, \varepsilon]$ và có tích phân bằng 1, thì $y$ gần với $h$ khi $\varepsilon$ nhỏ. Vậy $h$ là đáp ứng với một xung, và $H$ là biến đổi của $h$ (@eq:lsys-transfer).

Trong C6, thời gian là rời rạc. Một hệ tuyến tính và bất biến theo thời gian có một [[impulse-response|đáp ứng xung]] $h[n]$, và đầu ra là tổng $\sum_k x[k] \, h[n - k]$ (@thm:ltis-convolution). [[transfer-function|Hàm truyền]] của hệ là [[z-transform|biến đổi z]] $\sum_n h[n] z^{-n}$ (@def:ztrf-transfer-function). Vậy $z^{-n}$ thay cho $e^{-st}$. Nếu bước thời gian là $\tau$ thì $z = e^{s\tau}$.

| | thời gian liên tục | thời gian rời rạc |
| --- | --- | --- |
| đáp ứng | $y(t) = \int_0^t h(t - u) \, x(u) \, du$ | $y[n] = \sum_{k=0}^n h[n - k] \, x[k]$ |
| biến đổi của $h$ | $H(s) = \int_0^\infty h(t) \, e^{-st} \, dt$ | $\sum_{n \ge 0} h[n] \, z^{-n}$ |
| một cực điểm tại | $s = \alpha$ | $z = q$ |
| cho số hạng | $e^{\alpha t}$ | $q^n$ |
| tắt dần nếu | $\operatorname{Re} \alpha < 0$ | $\lvert q \rvert < 1$ |

*Từ hệ này sang hệ kia.* Lấy các mẫu của đáp ứng, $h[n] = h(n\tau)$ với $n \ge 0$. Theo @eq:lopc-response, giá trị này là $\sum_k \frac{1}{p'(\alpha_k)} q_k^n$ với $q_k = e^{\alpha_k \tau}$, và hàm truyền của hệ rời rạc là
$$ \sum_{k=1}^m \frac{1}{p'(\alpha_k)} \cdot \frac{z}{z - q_k} \qquad \big( |z| > \max_k |q_k| \big) . $$ {#eq:lopc-sampled}
Một cực điểm $\alpha$ trở thành cực điểm $e^{\alpha\tau}$, và $|e^{\alpha\tau}| = e^{\tau \operatorname{Re} \alpha}$. Hai cực điểm $\alpha$ và $\alpha'$ có thể cho cùng một $q$, nếu $\alpha - \alpha'$ là một bội của $\frac{2\pi i}{\tau}$. Đây là sự mất thông tin do lấy mẫu.

*Tính ổn định.* Một hệ rời rạc là ổn định nếu một đầu vào bị chặn luôn cho một đầu ra bị chặn (@def:ltis-stable), và theo @thm:ztrf-stability, điều này nghĩa là các cực điểm $q \ne 0$ nằm trong $|q| < 1$. Trong thời gian liên tục, giả sử mọi $\operatorname{Re} \alpha_k < 0$. Khi đó $\int_0^\infty |h| < \infty$, và $|y(t)| \le \sup|x| \int_0^\infty |h|$. Ngược lại, giả sử $\operatorname{Re} \alpha_1 \ge 0$, và lấy đầu vào bị chặn $x(t) = e^{i\omega t}$ với $\omega = \operatorname{Im} \alpha_1$. Với $\operatorname{Re} \alpha_1 = 0$, hàm $\frac{1}{p(s) (s - i\omega)}$ có một cực điểm kép tại $\alpha_1$, và $y$ có một số hạng tăng như $t$. Với $\operatorname{Re} \alpha_1 > 0$, đầu ra có một số hạng chứa $e^{\alpha_1 t}$. Vậy điều kiện là mọi cực điểm của $H$ nằm trong nửa mặt phẳng bên trái, và ánh xạ $z = e^{s\tau}$ đưa điều kiện này về đĩa đơn vị.

Với $y'' + 3y' + 2y = x$, ta được $H(s) = \frac{1}{(s + 1)(s + 2)}$ và $h(t) = e^{-t} - e^{-2t}$. Với $q = e^{-\tau}$, các mẫu có hàm truyền
$$ \frac{z}{z - q} - \frac{z}{z - q^2} = \frac{(q - q^2) \, z}{(z - q)(z - q^2)} . $$

Không phần nào về sau phụ thuộc vào mục này.

::: check chk:lopc-link-response
1. Đáp ứng của một mạch điện là $h(t) = e^{-t} \sin 3t$. Tìm các cực điểm của $H$, và các cực điểm của hệ rời rạc với $\tau = \frac\pi3$. Bạn nhận thấy điều gì?
2. Phương trình $y'' + y = x$ có đáp ứng bị chặn $h(t) = \sin t$. Tìm một đầu vào bị chặn có đầu ra không bị chặn.
:::
