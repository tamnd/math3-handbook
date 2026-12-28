---
title: Lời giải
source: content/P6-stochastic-calculus/10-stochastic-control/solutions.md
source_hash: "ca428bed"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hjb-opening
1. $\pi^* = 0.06/(4 \cdot 0.04) = 0.375$. Một nhà đầu tư thận trọng hơn giữ một nửa lượng cổ phiếu đó.
2. Tài sản @eq:hjb-wealth là một chuyển động Brown hình học với mọi $\pi$, nên nó luôn dương, và $\pi > 1$ được phép. Điều này có nghĩa là nhà đầu tư giữ một lượng cổ phiếu có giá trị lớn hơn tài sản của mình và bù phần chênh lệch bằng một vị thế trái phiếu âm, tức là bằng cách vay với lãi suất $r$. Với $\gamma = 2$, một tỉ lệ như vậy kém hơn $0.75$, nhưng mọi $\pi \in (0, 1.5)$ vẫn tốt hơn một danh mục đầu tư chỉ có trái phiếu.
:::

::: answer chk:hjb-controlled
1. $X_s = s + B_s$, nên $\mathbb{E}(X_s^2 + 1) = s^2 + s + 1$, và $J(0, 0; u) = \frac13 + \frac12 + 1 = \frac{11}{6}$.
2. Không. Hệ số $(s, y) \mapsto \operatorname{sgn}(y)$ không liên tục tại $y = 0$, nên nó không Lipschitz, và @eq:ssde-lipschitz không đúng.
:::

::: answer chk:hjb-dpp
1. $\partial_t w + \frac12 \partial_{xx} w + \min_{\lvert u \rvert \le 1} u \, \partial_x w + x^2 = \partial_t w + \frac12 \partial_{xx} w - \lvert \partial_x w \rvert + x^2 = 0$ với $w(T, \cdot) = 0$. Điều khiển đạt cực tiểu là $u = -\operatorname{sgn}(\partial_x w)$, và mọi $u$ đều đạt cực tiểu ở nơi mà $\partial_x w = 0$.
2. Theo @eq:hjb-dpp, vế trái của @eq:hjb-derivation-step ít nhất bằng $0$ với mọi điều khiển, nên điều khiển nào cũng cho một cận dưới, và một điều khiển hằng số thử từng giá trị $u$ một. Cận trên cần một điều khiển làm cho vế trái nhỏ, và @eq:hjb-dpp chỉ cung cấp một điều khiển như vậy dưới dạng một điều khiển gần đạt cận dưới đúng, có thể thay đổi theo $h$.
:::

::: answer chk:hjb-verification
1. Với $u = -1$, $X_T = x - (T - t) + B_T - B_t$, nên $J = (T - t) + x - (T - t) = x$, lớn hơn $v(t, x) = x - (T - t)/4$ một lượng $(T - t)/4$.
2. Hàm $w$ chỉ được giả sử thuộc $C^{1, 2}$ trên $[0, T) \times \mathbb{R}^n$. Tại thời điểm $T$ nó chỉ liên tục, vì $g$ có thể có điểm gãy, và các đạo hàm của nó có thể tiến ra vô hạn khi $s \to T$. Công thức Itô được dùng ở nơi các đạo hàm bị chặn, và ta đến thời điểm $T$ nhờ tính liên tục và hội tụ bị trội.
:::

::: answer chk:hjb-lqr
1. Phương trình là $p' = p^2$ với $p(T) = 1$, nên $p(t) = 1/(1 + T - t)$ và $v(t, x) = x^2/(1 + T - t) + \sigma^2 \log(1 + T - t)$.
2. $p'(T) = -q < 0$, nên $p(t) > 0$ với $t$ nhỏ hơn $T$ một chút. Nếu $p(t_0) = 0$ với một $t_0 < T$ nào đó, thì $p'(t_0) = -q < 0$, và $p < 0$ ngay sau $t_0$, mâu thuẫn với $p \ge 0$.
:::

::: answer chk:hjb-merton
1. Với $\mu = r$. Khi đó cổ phiếu trung bình không sinh lời nhiều hơn trái phiếu, và mọi lượng cổ phiếu nắm giữ chỉ làm tăng thêm rủi ro, điều mà nhà đầu tư không thích.
2. Với $\gamma < 1$, bất đẳng thức $\Psi(X_T) \le \Psi(x) Z_T e^{\lambda (T - t)}$ có thừa số $\Psi(x)$ dương, nên $\mathbb{E} Z_T \le 1$ là đủ. Với $\gamma > 1$, thừa số $\Psi(x)$ âm, và muốn có một cận trên của $\Psi(x) \, \mathbb{E} Z_T$ thì cần một cận dưới của $\mathbb{E} Z_T$.
:::

::: answer chk:hjb-stopping
1. $\gamma = 0.16/0.16 = 1$, $x^* = K/2 = 0.5$ và $V(x^*) = K - x^* = 0.5$.
2. Khi qua giới hạn $m \to \infty$: trên $\{\tau = \infty\}$, số hạng $e^{-r (\tau \wedge \tau_m)} w(X_{\tau \wedge \tau_m})$ dần tới $0$ vì $w$ bị chặn và $r > 0$, và cận $\sup \lvert w \rvert$ cho phép dùng hội tụ bị trội.
:::

::: answer chk:hjb-viscosity
1. Không. Hàm thử $\varphi = 1 + x^2$ chạm $w$ từ phía trên tại $0$, và $1 - \lvert \varphi'(0) \rvert = 1 > 0$, nên $w$ không phải là một nghiệm dưới. Dấu của phương trình quan trọng.
2. Với $-\lvert x \rvert$, các bước của @ex:hjb-kink áp dụng được tại $0$, và ngoài điểm $0$ hàm này trơn với $\lvert w' \rvert = 1$. Với $\lvert x \rvert$, hàm thử $-x^2$ chạm từ phía dưới tại $0$ và $\lvert \varphi'(0) \rvert - 1 = -1 < 0$.
:::

## Bài tập

::: solution exr:hjb-merton-number
$\pi^* = 0.07/(3 \cdot 0.0625) = 0.3733$ và $\lambda = (1 - 3)(0.03 + 0.0049/0.375) = -0.0861$. Tỉ lệ này nhỏ hơn $0.75$: phần lợi suất vượt trội $0.07$ lớn hơn $0.06$, nhưng hệ số ngại rủi ro $3$ và phương sai $0.0625$ lớn hơn $2$ và $0.04$, và chúng có ảnh hưởng mạnh hơn. `TestConstants` trong `examples/P6/control` kiểm tra $0.3733$.
:::

::: solution exr:hjb-write-equation
Phương trình là $\partial_t w + \frac12 \partial_{xx} w + \min_u (u \, \partial_x w + u^2) + x^2 = 0$ với $w(T, \cdot) = 0$, và giá trị nhỏ nhất là $-\frac14 (\partial_x w)^2$, tại $u = -\frac12 \partial_x w$. Đây là @eq:hjb-lqr-problem với $a = 0$, $b = q = r = \sigma = 1$ và $g_T = 0$. Phương trình Riccati $p' = p^2 - 1$, $p(T) = 0$, có nghiệm $p(t) = \tanh(T - t)$, vì $\frac{d}{dt} \tanh(T - t) = \tanh^2(T - t) - 1$. Vậy $v(t, x) = \tanh(T - t) \, x^2 + \log \cosh(T - t)$, và phản hồi tối ưu là $u = -\tanh(T - s) X_s$.
:::

::: solution exr:hjb-put-level
$\gamma = 0.06/0.09 = \frac23$ và $x^* = \frac23 \cdot 100 / \frac53 = 40$. Khi đó $V(100) = 60 \cdot 2.5^{-2/3} = 32.57$.
:::

::: solution exr:hjb-smooth-fit
$w''(x^*-) = 0$, và $w''(x^*+) = \gamma (\gamma + 1)(K - x^*)/(x^*)^2 = (\gamma + 1)/x^* > 0$ vì $\gamma (K - x^*) = x^*$. Vậy $w''$ có bước nhảy tại $x^*$. Với mức $\ell$, đạo hàm bên trái là $-1$ và đạo hàm bên phải là $-\gamma (K - \ell)/\ell$. Chúng chỉ bằng nhau khi $\gamma (K - \ell) = \ell$, tức là $\ell = x^*$.
:::

::: solution exr:hjb-finite-regulator
Ở đây $p' = p^2$, và $c(s) = \log(1 + T - s)$ có $c' = -p$. Công thức Itô (@cor:itof-time) cho
$$ d\big( p X^2 + c \big) = \big( p^2 X^2 + 2 p X u + p - p \big) \, ds + 2 p X \, dB = \big( (u + p X)^2 - u^2 \big) \, ds + 2 p X \, dB . $$
Lấy tích phân từ $t$ đến $T$, với $p(T) = 1$ và $c(T) = 0$. Tích phân ngẫu nhiên có trung bình $0$, vì $\mathbb{E} \int_t^T X_s^2 \, ds < \infty$. Vậy $\mathbb{E}[X_T^2] - p(t) x^2 - c(t) = \mathbb{E} \int_t^T (u + p X)^2 \, ds - \mathbb{E} \int_t^T u^2 \, ds$, và đây là khẳng định cần chứng minh. Số hạng cuối của công thức cho $J$ ít nhất bằng $0$, và nó triệt tiêu với phản hồi $u = -p(s) X_s$, một điều khiển chấp nhận được theo @prop:hjb-state (2) và có chi phí hữu hạn. Vậy $v(t, x) = x^2/(1 + T - t) + \log(1 + T - t)$.
:::

::: solution exr:hjb-sigma
Phương trình Riccati và giá trị cuối của nó không chứa $\sigma$, nên $p$ và phản hồi $-(b/r) p x$ cũng vậy. Theo @thm:hjb-lqr, chi phí của phản hồi này là $v(t, x) = p(t) x^2 + \sigma^2 \int_t^T p(s) \, ds$, và khi $\sigma = 0$ nó là $p(t) x^2$. Hiệu của chúng là $\sigma^2 \int_t^T p$. Mọi điều khiển đều có chi phí ít nhất bằng $v(t, x)$, nên không điều khiển nào bỏ được số hạng thêm này. Nói bằng lời, nhiễu của tương lai chưa xảy ra, và không phản hồi nào có thể khử nó; mỗi số gia cộng thêm phương sai $\sigma^2 \, ds$ vào trạng thái, với chi phí $p(s)$ cho mỗi đơn vị.
:::

::: solution exr:hjb-log-utility
Theo chứng minh của @thm:hjb-merton, $\log X_T = \log x + \int_t^T G_1(\pi_s) \, ds + N_T$ với $N_T = \int_t^T \pi_s \sigma \, dB_s$, và $\mathbb{E} N_T = 0$ vì $\pi$ bị chặn (@thm:itoi-integral). Hàm $G_1$ là một parabol lõm có giá trị lớn nhất $r + (\mu - r)^2/(2 \sigma^2)$ tại $\pi = (\mu - r)/\sigma^2$. Vậy $\mathbb{E} \log X_T \le \log x + (r + (\mu - r)^2/(2\sigma^2))(T - t)$, với dấu bằng khi tỉ lệ là hằng số $(\mu - r)/\sigma^2$, và đây là hàm giá trị. Tỉ lệ này là giới hạn của $(\mu - r)/(\gamma \sigma^2)$ khi $\gamma \to 1$.
:::

::: solution exr:hjb-consumption
Với $w = A \log x + B$, $w' = A/x$ và $w'' = -A/x^2$. Cận trên đúng theo $c$ của $\log c - c A/x$ đạt tại $c = x/A$, với giá trị $\log(x/A) - 1$. Cận trên đúng theo $\pi$ của $A (r + \pi (\mu - r) - \frac12 \pi^2 \sigma^2)$ đạt tại $\pi = (\mu - r)/\sigma^2$, với giá trị $A (r + \theta^2/2)$, trong đó $\theta = (\mu - r)/\sigma$. Phương trình trở thành
$$ \rho A \log x + \rho B = \log x - \log A - 1 + A \Big( r + \frac{\theta^2}{2} \Big) . $$
Vậy $A = 1/\rho$ và $B = (\log \rho - 1)/\rho + (r + \theta^2/2)/\rho^2$. Quy tắc ứng viên là $c = \rho X$ và $\pi = (\mu - r)/\sigma^2$. Tốc độ tiêu dùng $\rho$ không phụ thuộc vào $\mu$, $r$ hay $\sigma$. Một chứng minh đầy đủ cần một phép kiểm chứng trên thời hạn vô hạn, như trong @ex:hjb-golden.
:::

::: solution exr:hjb-perpetual-call
Quá trình $e^{-r t} X_t = x \, \mathcal{E}(\sigma B)_t$ là một martingale dương có trung bình $x$ (@prop:ssde-gbm). Với một thời điểm dừng $\tau$, quá trình được dừng tại thời điểm bị chặn $\tau \wedge n$ có trung bình $x$ (@thm:itoi-integral, @prop:itoi-stopping (3), với $\mathbb{E} \, \mathcal{E}(\sigma B)_s^2 = e^{\sigma^2 s}$), và bổ đề Fatou (@thm:mct-fatou) cho $\mathbb{E}[e^{-r \tau} X_\tau \mathbf{1}_{\tau < \infty}] \le x$. Vì $(X - K)^+ < X$, phần thưởng của $\tau$ nhỏ hơn $x$ nếu $\mathbb{P}(\tau < \infty) > 0$, và bằng $0$ trong trường hợp còn lại. Vậy không thời điểm dừng nào đạt $x$, và $V \le x$. Với $\tau = n$, phần thưởng ít nhất bằng $\mathbb{E}[e^{-r n}(X_n - K)] = x - K e^{-r n} \to x$. Vậy $V(x) = x$. Định lý cần $g$ bị chặn và $w$ bị chặn; ở đây $w(x) = x$ không bị chặn, và $e^{-r t} w(X_t)$ không dần tới $0$ theo trung bình trên biến cố không bao giờ dừng.
:::

::: solution exr:hjb-zigzag
Với $\lvert x \rvert \le \frac12$, $z(x) = \lvert x \rvert$, nên $z$ có một điểm gãy hướng xuống tại $0$, và các điểm gãy hướng lên tại $\pm \frac12$; ở các chỗ khác nó tuyến tính với độ dốc $\pm 1$, và $z(\pm 1) = 0$. Hàm thử $-x^2$ chạm $z$ từ phía dưới tại $0$, và $\lvert 0 \rvert - 1 < 0$, nên $z$ không phải là một nghiệm trên.

Bây giờ cho $y$ là một hàm trong lớp này. Tại một điểm gãy $c$ mà độ dốc đổi từ $-1$ sang $+1$, hàm $y(c) - (x - c)^2$ chạm từ phía dưới, và $y$ không phải là một nghiệm nhớt, như trên. Vậy mọi điểm gãy đều đổi độ dốc từ $+1$ sang $-1$, và có nhiều nhất một điểm gãy. Một hàm có độ dốc không đổi không thể triệt tiêu ở cả hai đầu, nên có đúng một điểm gãy $c$, độ dốc là $+1$ trên $[-1, c]$ và $-1$ trên $[c, 1]$, và $0 = y(1) = (c + 1) - (1 - c)$ cho $c = 0$. Vậy $y = 1 - \lvert x \rvert$, một nghiệm nhớt theo @ex:hjb-kink.
:::

::: solution exr:hjb-classical
Lấy $\varphi = w$. Khi đó $w - \varphi = 0$ vừa có cực đại địa phương vừa có cực tiểu địa phương tại mọi điểm, nên $F(z, w, Dw, D^2 w) \le 0$ và $\ge 0$, tức là $= 0$. Với @eq:hjb-hjb-viscosity, chính hàm $w$ là một hàm thử được phép trong $C^{1, 2}$, và lập luận trên cũng áp dụng được.
:::

::: solution exr:hjb-cole-hopf
Với $\psi = e^{-v/\varepsilon}$, $\partial_s \psi = -\psi \, \partial_s v/\varepsilon$, $\nabla \psi = -\psi \nabla v/\varepsilon$ và $\Delta \psi = \psi (\lvert \nabla v \rvert^2/\varepsilon^2 - \Delta v/\varepsilon)$. Vậy
$$ \partial_s \psi + \frac{\varepsilon}{2} \Delta \psi = -\frac{\psi}{\varepsilon} \Big( \partial_s v + \frac{\varepsilon}{2} \Delta v - \frac12 \lvert \nabla v \rvert^2 \Big) , $$
và $\psi > 0$. Với $g = \frac{k}{2} y^2$, biến $Y = x + \sqrt{\varepsilon} B_t$ có phân phối chuẩn với trung bình $x$ và phương sai $\varepsilon t$, và một tích phân Gauss cho $\mathbb{E} e^{-k Y^2/(2\varepsilon)} = (1 + k t)^{-1/2} \exp(-k x^2/(2 \varepsilon (1 + k t)))$. Vậy
$$ v_\varepsilon = \frac{k x^2}{2 (1 + k t)} + \frac{\varepsilon}{2} \log(1 + k t) . $$
Trong @thm:hjb-lqr, phương trình Riccati là $p' = 2 p^2$ với $p(T) = k/2$, nên $1/p$ giảm với tốc độ $2$, và $p(s) = k/(2(1 + k t))$ với $t = T - s$. Khi đó $\sigma^2 \int_s^T p = \frac{\varepsilon}{2} \log(1 + k t)$. Hai câu trả lời trùng nhau.
:::

::: solution exr:hjb-dpp-inequality
Làm lại chứng minh của @thm:hjb-verification với thời điểm cuối $t + h < T$ thay cho $T$, và với $\tau_k \wedge (t + h)$ thay cho $\tau_k$. Hàm $w$ thuộc $C^{1, 2}$ trên $[0, t + h] \times \mathbb{R}^n$, nên không cần giới hạn nào tại thời điểm $T$. Phép địa phương hóa theo không gian và theo $\int \lvert \sigma \rvert^2$ cùng với hội tụ bị trội vẫn như trước, với cận $\mathbb{E} \sup_s \lvert w(s, X_s) \rvert < \infty$ có được từ sự tăng trưởng của $w$. Giả thiết của phần 1 cho $w(t, x) \le \mathbb{E}[\int_t^{t + h} f(X_s, u_s) \, ds + w(t + h, X_{t + h})]$, và giả thiết của phần 2 cho dấu bằng với $u^*$. Vì $w = v$, cận dưới đúng của vế phải trên các điều khiển chấp nhận được và có chi phí hữu hạn ít nhất bằng $v(t, x)$, và $u^*$ đạt $v(t, x)$. Đây là @eq:hjb-dpp cho các điều khiển này.

Không cần phép chọn nào vì một điều khiển Markov $\alpha^*$ tối ưu đồng thời từ mọi điểm xuất phát: sau thời điểm $t + h$, phản hồi tiếp tục từ bất kỳ trạng thái nào đã đạt tới. Khi không có một hàm $v$ trơn và một phản hồi tối ưu, chứng minh của "$\le$" trong @eq:hjb-dpp phải gắn với mỗi trạng thái $X_{t + h}(\omega)$ một điều khiển gần tối ưu từ trạng thái đó. Ánh xạ từ trạng thái đến điều khiển phải đo được, nếu không thì quá trình dán lại không phải là một điều khiển.
:::

::: solution exr:hjb-matrix-riccati
Đặt $w = x^{\top} P(t) x + c(t)$ với $c(t) = \int_t^T \operatorname{tr}(\Sigma \Sigma^{\top} P)$. Khi đó $\nabla w = 2 P x$ và $D^2 w = 2 P$, và với mọi $u$
$$ \partial_t w + \mathcal{L}^u w + x^{\top} Q x + u^{\top} R u = x^{\top} (P' + A^{\top} P + P A + Q) x + c' + \operatorname{tr}(\Sigma \Sigma^{\top} P) + 2 u^{\top} C^{\top} P x + u^{\top} R u . $$
Theo phương trình Riccati và $c' = -\operatorname{tr}(\Sigma \Sigma^{\top} P)$, vế phải là $x^{\top} P C R^{-1} C^{\top} P x + 2 u^{\top} C^{\top} P x + u^{\top} R u = (u + R^{-1} C^{\top} P x)^{\top} R \, (u + R^{-1} C^{\top} P x) \ge 0$, và dấu bằng xảy ra tại phản hồi đã nêu và chỉ tại đó. Hàm $w$ tăng trưởng như $\lvert x \rvert^2$, các hệ số thỏa mãn @eq:hjb-lipschitz, và phản hồi tuyến tính theo $x$ với một hệ số liên tục, nên nó chấp nhận được theo @prop:hjb-state (2) và có chi phí hữu hạn. @thm:hjb-verification cho khẳng định.
:::

::: solution exr:hjb-put-convex
1. Theo chứng minh của @prop:hjb-perpetual-put, $\mathcal{L} x^{-\gamma} - r x^{-\gamma} = 0$, nên công thức Itô cho $dM = -\gamma \sigma M \, dB$. Với $s < \tau_\ell$, $X_s > \ell$ và $M_s \le \ell^{-\gamma}$, nên tích phân được dừng có hàm dưới dấu tích phân bị chặn và $\mathbb{E} M_{t \wedge \tau_\ell} = x^{-\gamma}$. Khi $t \to \infty$, $M_{t \wedge \tau_\ell} \to e^{-r \tau_\ell} \ell^{-\gamma}$ trên $\{\tau_\ell < \infty\}$ và $\to 0$ trên $\{\tau_\ell = \infty\}$, với cận $\ell^{-\gamma}$. Hội tụ bị trội cho $\ell^{-\gamma} \, \mathbb{E}[e^{-r \tau_\ell} \mathbf{1}_{\tau_\ell < \infty}] = x^{-\gamma}$. (Quá trình $M$ cũng là một martingale trên toàn bộ $[0, \infty)$, vì $M = x^{-\gamma} \exp(-\gamma \sigma B_t - \gamma^2 \sigma^2 t/2)$, nhưng chứng minh chỉ cần quá trình được dừng.)
2. Lôgarit của $f(\ell) = (K - \ell)(x/\ell)^{-\gamma}$ có đạo hàm $-1/(K - \ell) + \gamma/\ell$, là một hàm giảm ngặt và triệt tiêu tại $\ell = x^*$. Vậy $x^*$ là điểm cực đại duy nhất trên $(0, K)$, và nó thuộc $(0, x]$ khi $x \ge x^*$.
3. $V' = -1$ trên $(0, x^*]$ và $V'(x) = -\gamma (K - x^*) (x^*)^{\gamma} x^{-\gamma - 1}$ trên $[x^*, \infty)$, tăng từ $-1$ đến $0$. Vậy $V'$ liên tục, âm và không giảm, nên $V$ lồi và giảm.
:::

::: solution exr:hjb-noisy-exit
1. Với $x > 0$, $v_\varepsilon' = -1 + e^{-2x/\varepsilon} \in (-1, 0]$ và $v_\varepsilon'' = -\frac{2}{\varepsilon} e^{-2x/\varepsilon}$. Vậy $\frac{\varepsilon}{2} v_\varepsilon'' - \lvert v_\varepsilon' \rvert + 1 = -e^{-2x/\varepsilon} - 1 + e^{-2x/\varepsilon} + 1 = 0$. Hàm này chẵn, $v_\varepsilon'(0\pm) = 0$ và $v_\varepsilon''(0\pm) = -2/\varepsilon$, nên công thức xác định một hàm thuộc $C^2$ trên $\mathbb{R}$. Tại $x = \pm 1$, $1 - \lvert x \rvert = 0$ và hai hàm mũ bằng nhau, nên $v_\varepsilon(\pm 1) = 0$, và $v_\varepsilon \ge 0$ trên $[-1, 1]$, vì nó giảm theo $\lvert x \rvert$.
2. Công thức Itô cho $v_\varepsilon(X_{\tau \wedge t}) = v_\varepsilon(x) + \int_0^{\tau \wedge t} (u_s v_\varepsilon' + \frac{\varepsilon}{2} v_\varepsilon'')(X_s) \, ds + \sqrt{\varepsilon} \int_0^{\tau \wedge t} v_\varepsilon'(X_s) \, dB_s$. Hàm dưới dấu tích phân của độ trôi ít nhất bằng $-\lvert v_\varepsilon' \rvert + \frac{\varepsilon}{2} v_\varepsilon'' = -1$, và tích phân ngẫu nhiên có hàm dưới dấu tích phân bị chặn và có trung bình $0$. Vậy $\mathbb{E} v_\varepsilon(X_{\tau \wedge t}) \ge v_\varepsilon(x) - \mathbb{E}(\tau \wedge t)$. Nếu $\mathbb{E} \tau = \infty$ thì không có gì phải chứng minh. Trong trường hợp còn lại, $\tau < \infty$ hầu chắc chắn, $v_\varepsilon(X_\tau) = 0$, và cho $t \to \infty$ với hội tụ bị chặn, ta được $0 \ge v_\varepsilon(x) - \mathbb{E} \tau$.
3. Hàm $\alpha_\delta$ là Lipschitz, nên phương trình phản hồi có một nghiệm mạnh (@thm:ssde-existence). Với $\lvert x \rvert \ge \delta$, $\alpha_\delta(x) v_\varepsilon'(x) = -\lvert v_\varepsilon'(x) \rvert$, và hàm dưới dấu tích phân của độ trôi bằng $-1$. Với $\lvert x \rvert < \delta$, $\alpha_\delta v_\varepsilon' = -(\lvert x \rvert/\delta) \lvert v_\varepsilon' \rvert \le 0$, và hàm dưới dấu tích phân là $\lvert v_\varepsilon' \rvert (1 - \lvert x \rvert/\delta) - 1 \le \lvert v_\varepsilon'(x) \rvert - 1 \le 2\delta/\varepsilon - 1$, vì $1 - e^{-y} \le y$. Vậy $\mathbb{E} v_\varepsilon(X_{\tau \wedge t}) \le v_\varepsilon(x) - (1 - 2\delta/\varepsilon) \mathbb{E}(\tau \wedge t)$, và $v_\varepsilon \ge 0$ cho $\mathbb{E}(\tau \wedge t) \le v_\varepsilon(x)/(1 - 2\delta/\varepsilon)$. Hội tụ đơn điệu (@thm:mct-monotone) cho cận của $\mathbb{E} \tau$. Cùng với phần 2, thời gian thoát trung bình nhỏ nhất nằm giữa $v_\varepsilon(x)$ và $v_\varepsilon(x)/(1 - 2\delta/\varepsilon)$ với mọi $\delta$, nên nó bằng $v_\varepsilon(x)$.
4. $(1 - \lvert x \rvert) - v_\varepsilon(x) = \frac{\varepsilon}{2} (e^{-2\lvert x \rvert/\varepsilon} - e^{-2/\varepsilon})$, thuộc $[0, \varepsilon/2]$ với $\lvert x \rvert \le 1$.
:::

::: solution exr:hjb-compute
`TestPutStop` trong `examples/P6/control` cho kết quả sau trên máy thử nghiệm của chúng tôi:

| mức $\ell$ | công thức | chính xác đến $50$ | mô phỏng | sai số chuẩn |
| --- | --- | --- | --- | --- |
| $60$ | $11.1542$ | $11.1138$ | $11.0954$ | $0.1007$ |
| $65$ | $11.9221$ | $11.8899$ | $11.9152$ | $0.0946$ |
| $70$ | $12.2989$ | $12.2745$ | $12.3167$ | $0.0855$ |
| $75$ | $12.1785$ | $12.1610$ | $12.1654$ | $0.0733$ |
| $80$ | $11.4487$ | $11.4372$ | $11.4308$ | $0.0587$ |
| $85$ | $9.9917$ | $9.9851$ | $9.9781$ | $0.0425$ |

Các giá trị chính xác cho đến thời hạn $50$ có được bằng cách lấy tích phân mật độ của thời điểm chạm đầu tiên. Chúng nhỏ hơn công thức nhiều nhất khoảng $0.04$, vì giá hiếm khi chạm một mức thấp lần đầu tiên sau $50$ năm. Mỗi giá trị mô phỏng cách giá trị chính xác cho đến $50$ không quá một sai số chuẩn. Cả công thức và mô phỏng đều xếp $70$ đứng đầu trong sáu mức, phù hợp với mức tốt nhất $x^* = 71.43$. Riêng mô phỏng tách $70$ khỏi $75$ một khoảng $0.15$, khoảng gấp đôi các sai số chuẩn riêng lẻ ($0.0855$ và $0.0733$). Mọi mức đều dùng cùng các quỹ đạo, nên hiệu của hai ước lượng chính xác hơn so với những gì các sai số riêng lẻ gợi ý, nhưng để xếp hạng chắc chắn $65$, $70$ và $75$ thì cần nhiều quỹ đạo hơn.
:::

::: solution exr:hjb-lean
Khử mẫu số, bất đẳng thức nói rằng $(a u^2 + b (x + u)^2)(a + b) - a b x^2 \ge 0$, và vế trái là bình phương $((a + b) u + b x)^2$. Đẳng thức là một đồng nhất thức của các hàm hữu tỉ.

```lean
import Mathlib

/-- One step of a regulator: the cost `a u^2 + b (x + u)^2` is at least
`a b x^2 / (a + b)`. -/
theorem step_cost_ge (a b x u : ℝ) (ha : 0 < a) (hb : 0 < b) :
    a * b * x ^ 2 / (a + b) ≤ a * u ^ 2 + b * (x + u) ^ 2 := by
  have hab : 0 < a + b := by linarith
  rw [div_le_iff₀ hab]
  have key : (a * u ^ 2 + b * (x + u) ^ 2) * (a + b) - a * b * x ^ 2
      = ((a + b) * u + b * x) ^ 2 := by ring
  nlinarith [sq_nonneg ((a + b) * u + b * x)]

/-- The bound is attained at `u = -b x / (a + b)`. -/
theorem step_cost_eq (a b x : ℝ) (ha : 0 < a) (hb : 0 < b) :
    a * (-b * x / (a + b)) ^ 2 + b * (x + -b * x / (a + b)) ^ 2
      = a * b * x ^ 2 / (a + b) := by
  have hab : a + b ≠ 0 := by positivity
  field_simp
  ring
```

Mã này đã được kiểm tra với Lean 4.36.0 và Mathlib.
:::
