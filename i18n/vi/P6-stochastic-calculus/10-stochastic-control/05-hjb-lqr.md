---
title: "Bộ điều chỉnh tuyến tính bậc hai"
source: content/P6-stochastic-calculus/10-stochastic-control/05-hjb-lqr.md
source_hash: "fdd13a20"
translator: agent
reviewed_by: ""
---

Một người điều khiển giữ một trạng thái có nhiễu ở gần $0$. Việc đẩy trạng thái tốn năng lượng, và một trạng thái lớn cũng gây tốn kém. **Bộ điều chỉnh tuyến tính bậc hai** là bài toán có phương trình trạng thái tuyến tính và các chi phí bậc hai. Trong một chiều, cho $n = m = 1$, $U = \mathbb{R}$, và
$$ dX_s = (a X_s + b u_s) \, ds + \sigma \, dB_s , \qquad f(x, u) = q x^2 + r u^2 , \qquad g(x) = g_T x^2 , $$ {#eq:hjb-lqr-problem}
trong đó $a$, $\sigma$, $b \ne 0$, $q \ge 0$, $r > 0$ và $g_T \ge 0$ là các hằng số. Trong mục này $b$ là một hằng số và $r$ là trọng số của điều khiển, không phải là lãi suất. Các hệ số thỏa mãn @eq:hjb-lipschitz với $K_M = \lvert a \rvert + \lvert b \rvert M + \lvert \sigma \rvert$, và mọi điều khiển chấp nhận được đều có chi phí thuộc $[0, \infty]$.

Với một hàm $w$, cận dưới đúng trong @eq:hjb-hjb là
$$ \inf_{u \in \mathbb{R}} \Big( (a x + b u) \partial_x w + r u^2 \Big) = a x \, \partial_x w - \frac{b^2}{4 r} (\partial_x w)^2 , \quad \text{đạt được tại } u = -\frac{b}{2 r} \partial_x w . $$
Các chi phí là bậc hai, nên ta thử $w(t, x) = p(t) x^2 + c(t)$. Khi đó @eq:hjb-hjb có dạng $(p' + 2 a p - b^2 p^2 / r + q) x^2 + c' + \sigma^2 p = 0$ với mọi $x$, và điều này đúng khi
$$ p'(t) = -2 a p(t) + \frac{b^2}{r} p(t)^2 - q , \quad p(T) = g_T , \qquad c(t) = \sigma^2 \int_t^T p(s) \, ds . $$ {#eq:hjb-riccati}
Phương trình thứ nhất là một phương trình Riccati. Khi đó cận dưới đúng đạt được tại điều khiển $u = -(b/r) p(t) x$.

::: theorem thm:hjb-lqr (Bộ điều chỉnh)
Phương trình @eq:hjb-riccati có một nghiệm $p \ge 0$ trên $[0, T]$, và đó là nghiệm duy nhất. Hàm giá trị của bài toán @eq:hjb-lqr-problem là
$$ v(t, x) = p(t) x^2 + \sigma^2 \int_t^T p(s) \, ds , $$ {#eq:hjb-lqr-value}
và phản hồi tuyến tính $\alpha^*(s, x) = -(b/r) p(s) x$ là tối ưu từ mọi điểm xuất phát.
:::

::: proof
*Một nghiệm của phương trình Riccati.* Đặt $k = b^2 g_T / r \ge 0$ và $D = \sqrt{a^2 + b^2 q / r} \ge \lvert a \rvert$. Gọi $y$ là nghiệm của phương trình tuyến tính $y'' + 2 a y' - (b^2 q / r) y = 0$ thỏa mãn $y(T) = 1$ và $y'(T) = -k$. Các nghiệm đặc trưng của nó là $\lambda_{\pm} = -a \pm D$, với $\lambda_- \le 0 \le \lambda_+$.

Nếu $D > 0$ thì $y(t) = \alpha e^{\lambda_+ (t - T)} + \beta e^{\lambda_- (t - T)}$ với $\alpha + \beta = 1$ và $\alpha \lambda_+ + \beta \lambda_- = -k$, nên $\beta = (D - a + k)/(2 D) \ge 0$. Với $t \le T$, nếu $\alpha \ge 0$ thì không số hạng nào âm và tổng của chúng dương, vì $\alpha + \beta = 1$. Nếu $\alpha < 0$ thì $\beta > 1$ và $e^{\lambda_- (t - T)} \ge e^{\lambda_+ (t - T)}$, nên $y(t) \ge (\alpha + \beta) e^{\lambda_+ (t - T)} > 0$. Nếu $D = 0$ thì $a = q = 0$ và $y(t) = 1 + k (T - t) > 0$. Trong mỗi trường hợp, $y > 0$ trên $(-\infty, T]$, và ta đặt $p = -(r / b^2) \, y' / y$. Khi đó $p(T) = (r / b^2) k = g_T$, và
$$ p' = -\frac{r}{b^2} \Big( \frac{y''}{y} - \frac{y'^2}{y^2} \Big) = -\frac{r}{b^2} \Big( -2 a \frac{y'}{y} + \frac{b^2 q}{r} \Big) + \frac{b^2}{r} p^2 = -2 a p - q + \frac{b^2}{r} p^2 . $$
Vậy $p$ là một nghiệm trơn của @eq:hjb-riccati trên $[0, T]$.

*Kiểm chứng.* Cho $c$ như trong @eq:hjb-riccati và $w = p x^2 + c$. Khi đó $w$ trơn, $w(T, \cdot) = g$, và $\lvert w \rvert \le C (1 + x^2)$. Với mọi $u$, việc đưa về bình phương đủ cho
$$ \partial_t w + \mathcal{L}^u w + f(x, u) = (p' + 2 a p + q) x^2 + c' + \sigma^2 p + 2 b p x u + r u^2 = r \Big( u + \frac{b}{r} p x \Big)^2 \ge 0 , $$
và dấu bằng xảy ra khi và chỉ khi $u = \alpha^*(t, x)$. Các hệ số phản hồi $y \mapsto a y + b \alpha^*(s, y) = (a - b^2 p(s)/r) y$ và $\sigma$ thỏa mãn @eq:ssde-lipschitz, vì $p$ bị chặn trên $[0, T]$. Theo @prop:hjb-state (2), phản hồi chấp nhận được, và chi phí của nó hữu hạn, vì trạng thái của nó có các mômen hữu hạn và $\lvert u^*_s \rvert \le C \lvert X^*_s \rvert$. Hai phần của @thm:hjb-verification cho @eq:hjb-lqr-value và tính tối ưu của $\alpha^*$.

*Dấu và tính duy nhất.* Các chi phí ít nhất bằng $0$, nên $p(t) x^2 + c(t) = v(t, x) \ge 0$ với mọi $x$, và $p(t) \ge 0$. Nếu $\tilde p$ là một nghiệm khác trên $[0, T]$, bước kiểm chứng cũng áp dụng được cho nó, nên $\tilde p(t) x^2 + \tilde c(t) = v(t, x) = p(t) x^2 + c(t)$ với mọi $x$, và $\tilde p = p$.
:::

Phản hồi tối ưu không phụ thuộc vào $\sigma$. Nhiễu chỉ cộng thêm hằng số $\sigma^2 \int_t^T p$ vào giá trị (@exr:hjb-sigma). Phép thế $p = -(r / b^2) y'/y$ biến phương trình Riccati thành một phương trình tuyến tính cấp hai. N4 Chương 1 xét phép thế này trong trường hợp tổng quát (@thm:foe-riccati-linear).

@fig:hjb-riccati vẽ $p$ với $a = -\frac12$, $b = q = r = 1$ và $g_T = 0$. Khi đó phương trình là $p' = p + p^2 - 1$. Các nghiệm hằng của nó là các nghiệm của $p^2 + p - 1 = 0$, và khi thời hạn tăng, $p(0)$ dần tới nghiệm dương $(\sqrt5 - 1)/2 = 0.618034$, tức là tỉ số vàng trừ $1$. Hàm `RiccatiLimit` của `examples/P6/control` trả về nghiệm này với $a$, $b$, $q$ và $r$ bất kỳ.

::: figure fig:hjb-riccati {fig=p6-hjb-riccati width=0.75}
Nghiệm $p$ của $p' = p + p^2 - 1$ với $p(T) = 0$, tức là phương trình Riccati @eq:hjb-riccati khi $a = -\frac12$, $b = q = r = 1$, $g_T = 0$, trên $[0, T]$ với $T = 1$ (nét liền), $2$ (nét đứt), $4$ (nét gạch chấm) và $8$ (nét chấm). Mỗi đường cong bằng $0$ tại thời hạn của nó và tăng khi $t$ lùi lại. Các giá trị $p(0)$ tiến gần đến mức $0.618$ (đường nằm ngang mảnh).
:::

Hàm `Riccati` của `examples/P6/control` giải @eq:hjb-riccati lùi theo thời gian bằng phương pháp Runge-Kutta cổ điển, và tính $c$ bằng quy tắc hình thang. Trên máy thử nghiệm của chúng tôi, với $1000$ bước cho mỗi đơn vị thời gian, hàm này cho $p(0) = 0.530330$, $0.608320$, $0.617923$ và $0.618034$ khi $T = 1$, $2$, $4$ và $8$.

Hàm `RegulatorFD` của `examples/P6/control` giải @eq:hjb-hjb cho bộ điều chỉnh bằng lược đồ hiện với sai phân trung tâm, không dùng dạng đoán trước $w = p x^2 + c$. Với $a = 0$, $b = q = r = 1$, $\sigma = 0.5$, $g_T = 0$ và $T = 1$, giá trị chính xác là $v(0, x) = \tanh(1) \, x^2 + 0.25 \log \cosh 1$. Trên $[-4, 4]$ với $161$ điểm và $4000$ bước, lược đồ cho $v(0, 1) = 0.87007$, so với giá trị chính xác $0.87004$.

Ví dụ tiếp theo giải thích mức $0.618$.

::: example ex:hjb-golden (Một bộ điều chỉnh có chiết khấu)
Cho $dX = u \, dt + \sigma \, dB$ trên $[0, \infty)$ xuất phát từ $x$, và tìm giá trị nhỏ nhất của $J(x; u) = \mathbb{E} \int_0^\infty e^{-s} (X_s^2 + u_s^2) \, ds$ trong số các điều khiển chấp nhận được trên mỗi $[0, T]$. Đặt $p = (\sqrt5 - 1)/2$, khi đó $p^2 + p - 1 = 0$, và đặt $w(x) = p x^2 + p \sigma^2$. Ta khẳng định rằng hàm giá trị là
$$ v(x) = 0.618 \, x^2 + 0.618 \, \sigma^2 \quad \text{(lấy ba chữ số)}, $$
và phản hồi $u = -p X$ đạt giá trị đó.

Áp dụng công thức Itô (@cor:itof-time) cho $e^{-s} w(X_s)$, ta được
$$ e^{-T} w(X_T) = w(x) + \int_0^T e^{-s} \big( -w + u_s w' + \tfrac12 \sigma^2 w'' \big)(X_s) \, ds + \int_0^T e^{-s} w'(X_s) \sigma \, dB_s . $$
Tích phân cuối có trung bình $0$ (@thm:itoi-integral), vì $\mathbb{E} \int_0^T X_s^2 \, ds < \infty$. Tính trực tiếp với $p^2 + p - 1 = 0$, ta được $-w + u w' + \frac12 \sigma^2 w'' + x^2 + u^2 = (u + p x)^2$. Vậy
$$ \mathbb{E} \int_0^T e^{-s} (X_s^2 + u_s^2) \, ds = w(x) - e^{-T} \mathbb{E} \, w(X_T) + \mathbb{E} \int_0^T e^{-s} (u_s + p X_s)^2 \, ds . $$
Nếu $J(x; u) < \infty$ thì $\int_0^\infty e^{-s} \mathbb{E} X_s^2 \, ds < \infty$, nên $e^{-T} \mathbb{E} X_T^2 \to 0$ dọc theo một dãy $T_j \to \infty$. Dọc theo dãy đó $e^{-T_j} \mathbb{E} \, w(X_{T_j}) \to 0$, và hội tụ đơn điệu (@thm:mct-monotone) cho $J(x; u) = w(x) + \mathbb{E} \int_0^\infty e^{-s} (u_s + p X_s)^2 \, ds \ge w(x)$. Phản hồi $u = -p X$ chấp nhận được trên mỗi $[0, T]$ theo @prop:hjb-state (2). Với phản hồi này, áp dụng công thức Itô cho $X^2$, ta thấy $m(s) = \mathbb{E} X_s^2$ thỏa mãn $m(s) = x^2 + \int_0^s (\sigma^2 - 2 p \, m(r)) \, dr$, nên $m(s) = \sigma^2/(2p) + (x^2 - \sigma^2/(2p)) e^{-2 p s}$ bị chặn. Khi đó chi phí hữu hạn và số hạng cuối triệt tiêu, nên $J(x; -pX) = w(x)$.

Quá trình $Y_s = e^{-s/2} X_s$ với điều khiển $e^{-s/2} u_s$ biến bài toán này thành một bộ điều chỉnh không có chiết khấu, với $a = -\frac12$, $b = q = r = 1$ và nhiễu $\sigma e^{-s/2} \, dB_s$. Đó là lý do $p(0)$ trong @fig:hjb-riccati dần tới cùng một nghiệm. Khi không có chiết khấu thì $p(0) = \tanh T$ lại dần tới $1$.
:::

@fig:hjb-lqr-paths cho thấy phản hồi có tác dụng gì.

::: figure fig:hjb-lqr-paths {fig=p6-hjb-lqr-paths width=0.75}
Ba quỹ đạo của $dX = u \, dt + 0.5 \, dB$ xuất phát từ $X_0 = 2$ trên $[0, 5]$, mỗi quỹ đạo được vẽ dưới điều khiển $u = 0$ (nét mảnh) và dưới phản hồi tối ưu $u = -0.618 X$ của @ex:hjb-golden (nét đậm), với cùng một nhiễu. Khi không có điều khiển, các quỹ đạo đi lang thang. Dưới phản hồi, chúng giảm về $0$ và ở lại gần đó.
:::

::: check chk:hjb-lqr
1. Tìm $p$ và $v$ của @eq:hjb-lqr-problem với $a = q = 0$, $b = r = 1$ và $g_T = 1$.
2. Với $g_T = 0$ và $q > 0$, tìm $p'(T)$ từ @eq:hjb-riccati. Vì sao $p(t)$ trở nên dương ngay khi $t < T$?
:::
