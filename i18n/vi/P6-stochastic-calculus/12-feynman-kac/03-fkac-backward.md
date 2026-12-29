---
title: Phương trình lùi
source: content/P6-stochastic-calculus/12-feynman-kac/03-fkac-backward.md
source_hash: "62e81a80"
translator: agent
reviewed_by: ""
---

Cho $X$ là một khuếch tán Itô với toán tử sinh $\mathcal{L}$. Với một hàm Borel bị chặn $f$, đặt
$$ P_t f(x) = \mathbb{E}_x f(X_t) = \mathbb{E} f(X^x_t) , \qquad t \ge 0 , $$
như trong @eq:ssde-semigroup. Chương 5 đã chứng tỏ rằng $P_t f$ bị chặn và liên tục khi $f$ cũng vậy (@prop:ssde-feller), và rằng $P_{t + s} = P_t P_s$ (@thm:ssde-markov).

::: proposition prop:fkac-backward-derivative (Đạo hàm của nửa nhóm)
Giả sử $f \in C^2_c(\mathbb{R}^d)$. Với mọi $x$, hàm $t \mapsto P_t f(x)$ thuộc $C^1[0, \infty)$, và
$$ \begin{gathered} P_t f(x) - f(x) = \int_0^t P_s \mathcal{L} f(x) \, ds , \\ \partial_t P_t f(x) = P_t \mathcal{L} f(x) . \end{gathered} $$ {#eq:fkac-backward-derivative}
:::

::: proof
Phần 1 của @thm:fkac-dynkin với $\tau = t$ cho $\mathbb{E}_x f(X_t) = f(x) + \mathbb{E}_x \int_0^t \mathcal{L} f(X_s) \, ds$. Vì $\mathcal{L} f$ bị chặn và liên tục, định lý Fubini (@thm:fub-fubini) cho đẳng thức thứ nhất, và định lý hội tụ bị trội cho thấy $s \mapsto P_s \mathcal{L} f(x)$ liên tục. Định lý cơ bản của giải tích cho đẳng thức thứ hai.
:::

Đạo hàm trong @eq:fkac-backward-derivative đặt $\mathcal{L}$ lên $f$. Phương trình lùi (backward equation) đặt nó lên $u(t, \cdot) = P_t f$:
$$ \partial_t u = \mathcal{L} u , \qquad u(0, \cdot) = f . $$ {#eq:fkac-backward}
Về hình thức, hai cách này trùng nhau, vì $P_h P_t f = P_t P_h f$, nhưng để chứng minh thì cần $P_t f \in C^2$. Định lý tiếp theo đi theo chiều ngược lại: một nghiệm của @eq:fkac-backward là trung bình $P_t f$.

::: theorem thm:fkac-backward (Phương trình lùi)
Giả sử $f$ bị chặn và liên tục trên $\mathbb{R}^d$. Giả sử $u$ bị chặn và liên tục trên $[0, \infty) \times \mathbb{R}^d$, thuộc $C^{1,2}((0, \infty) \times \mathbb{R}^d)$, với $\partial_t u = \mathcal{L} u$ trên $(0, \infty) \times \mathbb{R}^d$ và $u(0, \cdot) = f$. Khi đó $u(t, x) = \mathbb{E}_x f(X_t)$ với mọi $t \ge 0$ và $x \in \mathbb{R}^d$.
:::

::: proof
Cố định $t > 0$ và $x$, và lấy $0 < \varepsilon < t$. Hàm $v(s, y) = u(t - s, y)$ thuộc $C^{1,2}$ trên $(-\infty, t) \times \mathbb{R}^d$, và ở đó $(\partial_s + \mathcal{L}) v = 0$. Lấy $\chi \in C^\infty(\mathbb{R})$ với $\chi = 1$ trên $(-\infty, t - \varepsilon/2]$ và $\chi = 0$ trên $[t - \varepsilon/4, \infty)$, và với $R > \lvert x \rvert$, lấy $\psi_R \in C^\infty_c(\mathbb{R}^d)$ với $\psi_R = 1$ trên $\lvert y \rvert \le R + 1$. Khi đó hàm $g = \chi \psi_R v$, với $g = 0$ khi $s \ge t$, thuộc $C^{1,2}(\mathbb{R} \times \mathbb{R}^d)$, bằng không khi $\lvert y \rvert$ lớn, và bằng $v$ ở gần $(-\infty, t - \varepsilon] \times \{\lvert y \rvert \le R\}$.

Đặt $\tau_R = \inf\{s : \lvert X_s \rvert \ge R\}$, một thời điểm dừng theo @prop:ctm-hitting-times, và $\tau = (t - \varepsilon) \wedge \tau_R$. Cho đến $\tau$, hàm dưới dấu tích phân trong phần 2 của @thm:fkac-dynkin bằng $0$, nên
$$ \mathbb{E}_x v(\tau, X_\tau) = \mathbb{E}_x g(\tau, X_\tau) = g(0, x) = u(t, x) . $$
Khi $R \to \infty$, ta có $\tau = t - \varepsilon$ với $R$ lớn, và định lý hội tụ bị trội cho $u(t, x) = \mathbb{E}_x u(\varepsilon, X_{t - \varepsilon})$, vì $u$ bị chặn. Khi $\varepsilon \to 0$, ta có $u(\varepsilon, X_{t - \varepsilon}) \to f(X_t)$ do $u$ liên tục, và định lý hội tụ bị trội cho $u(t, x) = \mathbb{E}_x f(X_t)$.
:::

Vậy @eq:fkac-backward có nhiều nhất một nghiệm bị chặn trong lớp này. Sự tồn tại là một định lý của giải tích, ở đây chỉ phát biểu mà không chứng minh [@friedman1975b, Chapter 5]: giả sử $b$ và $\sigma$ có các đạo hàm cấp một và cấp hai liên tục và bị chặn, và $f \in C^2_b(\mathbb{R}^d)$. Khi đó $u(t, x) = P_t f(x)$ thuộc $C^{1,2}([0, \infty) \times \mathbb{R}^d)$, các đạo hàm của nó theo $x$ đến cấp $2$ bị chặn trên $[0, T] \times \mathbb{R}^d$ với mỗi $T$, và $\partial_t u = \mathcal{L} u$.

Chứng minh của định lý này lấy đạo hàm hai lần theo $x$ của luồng trong @thm:ssde-flow. Mục 12.4 chứng minh trường hợp $X = B$ có một thế.

::: example ex:fkac-ou-backward (Một hàm bậc thang được quá trình Ornstein-Uhlenbeck làm trơn)
Xét $dX = -X \, dt + dB$ trong một chiều, khi đó $\mathcal{L} = -x \partial_x + \frac12 \partial_{xx}$. Theo @prop:ssde-ou, ta có $X^x_t = x e^{-t} + s_t Z$ theo phân phối, với $Z$ chuẩn tắc và $s_t^2 = (1 - e^{-2t})/2$. Với hàm bậc thang $f = \mathbf{1}_{(0, \infty)}$, ta có
$$ \begin{aligned} u(t, x) &= \mathbb{P}(x e^{-t} + s_t Z > 0) = \Phi(g_t x) , \\ g_t &= \frac{e^{-t}}{s_t} , \qquad g_t^2 = \frac{2}{e^{2t} - 1} . \end{aligned} $$
Đặt $z = g_t x$. Khi đó $\partial_x u = g_t \varphi(z)$ và $\partial_{xx} u = -z g_t^2 \varphi(z)$, nên
$$ \begin{aligned} -x \partial_x u + \tfrac12 \partial_{xx} u &= -x g_t \varphi(z) \, (1 + \tfrac12 g_t^2) \\ &= -x g_t \varphi(z) \frac{e^{2t}}{e^{2t} - 1} . \end{aligned} $$
Lấy đạo hàm của $g_t^2$ ta được $g_t \, g_t' = -2 e^{2t}/(e^{2t} - 1)^2$, nên $\partial_t u = x g_t' \varphi(z)$ cũng bằng biểu thức này, và $u$ là nghiệm của @eq:fkac-backward với $t > 0$. Hàm bậc thang $f$ không liên tục nên @thm:fkac-backward không áp dụng được, nhưng $u(t, x) \to f(x)$ với $x \ne 0$ (@fig:fkac-backward).
:::

::: figure fig:fkac-backward {fig=p6-fkac-backward width=0.75}
Nghiệm $u(t, x) = \Phi(g_t x)$ của @ex:fkac-ou-backward trên $[-3, 3]$, xuất phát từ hàm bậc thang $\mathbf{1}_{(0, \infty)}$ (nét mảnh), tại $t = 0.05$, $0.25$, $1$ và $3$. Mỗi đường cong đi qua $\frac12$ tại $x = 0$. Tại $t = 3$, đường cong chỉ tăng từ $0.42$ lên $0.58$, vì quá trình đã gần như quên điểm xuất phát của nó.
:::

::: check chk:fkac-backward
1. Với $X = B$ trong một chiều và $f(x) = x^2$, tính $P_t f$ và kiểm tra trực tiếp @eq:fkac-backward và @eq:fkac-backward-derivative. Giả thiết nào của @prop:fkac-backward-derivative không được thỏa mãn, và vì sao công thức vẫn đúng?
2. Trong chứng minh của @thm:fkac-backward, vì sao thời gian được cắt tại $t - \varepsilon$ chứ không phải tại $t$?
:::
