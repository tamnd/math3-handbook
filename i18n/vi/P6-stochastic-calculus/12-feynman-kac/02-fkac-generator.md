---
title: Khuếch tán Itô và toán tử sinh
source: content/P6-stochastic-calculus/12-feynman-kac/02-fkac-generator.md
source_hash: "eca9a44d"
translator: agent
reviewed_by: ""
---

Chương này dùng các phương trình của Chương 5 có hệ số không phụ thuộc vào thời gian.

::: definition def:fkac-ito-diffusion (Khuếch tán Itô)
Cho $b : \mathbb{R}^d \to \mathbb{R}^d$ và $\sigma : \mathbb{R}^d \to \mathbb{R}^{d \times m}$ thỏa mãn @eq:ssde-lipschitz, với các hệ số không phụ thuộc vào $t$. Với $x \in \mathbb{R}^d$, gọi $X^x$ là nghiệm mạnh (@def:ssde-strong-solution, @thm:ssde-existence) của
$$ dX_t = b(X_t) \, dt + \sigma(X_t) \, dB_t , \qquad X_0 = x . $$ {#eq:fkac-sde}
Họ $(X^x)_{x \in \mathbb{R}^d}$ là **khuếch tán Itô** (Itô diffusion) với độ trôi $b$ và ma trận khuếch tán $a = \sigma \sigma^T$. Ta viết $\mathbb{E}_x F(X)$ thay cho $\mathbb{E} F(X^x)$, và $\mathbb{P}_x$ là phân phối của $X^x$.
:::

::: definition def:fkac-generator (Toán tử sinh)
**Toán tử sinh của một quá trình khuếch tán** (generator) với độ trôi $b$ và ma trận khuếch tán $a$ là toán tử
$$ \begin{aligned} \mathcal{L} f &= \sum_i b_i \partial_i f + \frac12 \sum_{i, j} a_{ij} \partial_{ij} f \\ &= b \cdot \nabla f + \tfrac12 \operatorname{tr}(a \nabla^2 f) \end{aligned} $$ {#eq:fkac-generator}
trên các hàm $f \in C^2(\mathbb{R}^d)$.
:::

Đây là toán tử của @eq:ssde-generator. Công thức Itô viết $f(X_t)$ thành $f(x) + \int_0^t \mathcal{L} f(X_s) \, ds$ cộng với một tích phân ngẫu nhiên, nên $\mathbb{E}_x f(X_h) = f(x) + h \, \mathcal{L} f(x) + o(h)$ khi tích phân ngẫu nhiên là một martingale. Trong một bước có độ dài $h$, độ trôi đẩy quỹ đạo đi một đoạn khoảng $b(x) h$, và nhiễu làm nó tản ra với hiệp phương sai $a(x) h$ (@fig:fkac-generator).

::: figure fig:fkac-generator {fig=p6-fkac-generator width=0.75}
Một quỹ đạo của phương trình Ornstein-Uhlenbeck $dX = -X \, dt + dB$ xuất phát từ $1.5$ trên $[0, 2]$. Tại thời điểm $0.5$, mũi tên là độ trôi $-X_{0.5} h$ của một bước có độ dài $h = 0.25$. Đường cong ở bên phải mũi tên là mật độ chuẩn của bước $X_{0.5} - X_{0.5} h + \sqrt h \, Z$, có trung bình ở đầu mũi tên và độ lệch chuẩn $\sqrt h = 0.5$.
:::

Phần 2 của công thức Dynkin, trong đó hàm phụ thuộc cả vào thời gian, là dạng mà các Mục 12.3 và 12.4 cần.

::: theorem thm:fkac-dynkin (Công thức Dynkin)
Cho $X$ là một khuếch tán Itô xuất phát từ $x$.

1. Giả sử $f \in C^2_c(\mathbb{R}^d)$, và $\tau$ là một thời điểm dừng với $\mathbb{E}_x \tau < \infty$. Khi đó
$$ \mathbb{E}_x f(X_\tau) = f(x) + \mathbb{E}_x \int_0^\tau \mathcal{L} f(X_s) \, ds . $$ {#eq:fkac-dynkin}
2. Giả sử $f \in C^{1,2}(\mathbb{R} \times \mathbb{R}^d)$ và có một $R$ sao cho $f(s, y) = 0$ với mọi $s$ và mọi $\lvert y \rvert \ge R$. Giả sử $\tau \le T$ là một thời điểm dừng bị chặn. Khi đó
$$ \begin{aligned} \mathbb{E}_x f(\tau, X_\tau) &= f(0, x) \\ &\quad + \mathbb{E}_x \int_0^\tau (\partial_s + \mathcal{L}) f(s, X_s) \, ds . \end{aligned} $$ {#eq:fkac-dynkin-time}
:::

::: proof
*Phần 2.* Các móc của $X$ là $d\langle X^i, X^j \rangle_s = a_{ij}(X_s) \, ds$. Công thức Itô có thời gian (@cor:itof-time) cho, hầu chắc chắn với mọi $t$,
$$ \begin{aligned} f(t, X_t) &= f(0, x) + \int_0^t (\partial_s + \mathcal{L}) f(s, X_s) \, ds + M_t , \\ M_t &= \int_0^t \nabla_y f(s, X_s) \, \sigma(X_s) \, dB_s . \end{aligned} $$
Các đạo hàm của $f$ bằng không khi $\lvert y \rvert \ge R$, nên chúng bị chặn trên $[0, T] \times \mathbb{R}^d$, còn $b$, $\sigma$, $a$ bị chặn trên $\lvert y \rvert \le R$. Vậy hàm dưới dấu tích phân của $M$ và $(\partial_s + \mathcal{L}) f$ bị chặn, và $M$ là một martingale bình phương khả tích trên $[0, T]$ (@thm:itoi-integral, @cor:itoi-isometry). Định lý dừng tùy chọn (@thm:ctm-optional-stopping) cho $\mathbb{E} M_\tau = 0$. Thay $t = \tau$ và lấy trung bình.

*Phần 1.* Áp dụng phần 2 cho hàm $f$, vốn không phụ thuộc vào $s$, và cho thời điểm bị chặn $\tau \wedge n$:
$$ \begin{aligned} \mathbb{E}_x f(X_{\tau \wedge n}) &= f(x) \\ &\quad + \mathbb{E}_x \int_0^{\tau \wedge n} \mathcal{L} f(X_s) \, ds . \end{aligned} $$
Giá trị tuyệt đối của tích phân theo $ds$ không vượt quá $\tau \sup \lvert \mathcal{L} f \rvert$, một biến có trung bình hữu hạn. Vì $\tau < \infty$ hầu chắc chắn nên $X_{\tau \wedge n} \to X_\tau$, và định lý hội tụ bị trội (@thm:mct-dominated) khi $n \to \infty$ cho @eq:fkac-dynkin.
:::

Với $b = 0$ và $\sigma = I$, toán tử sinh là $\frac12 \Delta$, và phần 1 là công thức Dynkin cho chuyển động Brown (@thm:ctm-dynkin), mà P4 đã chứng minh bằng nửa nhóm nhiệt.

::: example ex:fkac-generators (Hai toán tử sinh)
Chuyển động Brown hình học $dX = \mu X \, dt + \sigma X \, dB$ (@eq:ssde-gbm-equation) có $b(x) = \mu x$ và $a(x) = \sigma^2 x^2$, nên
$$ \mathcal{L} f(x) = \mu x f'(x) + \tfrac12 \sigma^2 x^2 f''(x) . $$
Quá trình Ornstein-Uhlenbeck $dX = -\theta X \, dt + \sigma \, dB$ (@prop:ssde-ou) có
$$ \mathcal{L} f(x) = -\theta x f'(x) + \tfrac12 \sigma^2 f''(x) . $$
Với $f(x) = x^2$, toán tử sinh thứ hai cho $\mathcal{L} f = -2 \theta x^2 + \sigma^2$. Nó âm khi $x^2 > \sigma^2/(2\theta)$, phương sai dừng của @prop:ssde-ou: ở xa gốc, độ trôi kéo $X^2$ xuống nhanh hơn nhiễu đẩy nó lên.
:::

::: check chk:fkac-generator
1. Viết toán tử sinh của quá trình khuếch tán phẳng $dX = dB^1$, $dY = X \, dB^2$ với hai chuyển động Brown độc lập, và áp dụng nó cho $f(x, y) = x^2 y^2$.
2. Vì sao phần 1 của @thm:fkac-dynkin không đúng với $f(x) = x$, $X = B$ và $\tau = \inf\{t : B_t = 1\}$? Những giả thiết nào không được thỏa mãn?
:::
