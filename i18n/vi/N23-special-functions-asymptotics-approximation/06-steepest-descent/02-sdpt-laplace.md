---
title: "Phương pháp Laplace"
source: content/N23-special-functions-asymptotics-approximation/06-steepest-descent/02-sdpt-laplace.md
source_hash: "aaa6d5f3"
translator: agent
reviewed_by: ""
---

## Cực tiểu tại một đầu mút

Cho $\varphi$ là một hàm thực. Tích phân $\int_a^b g \, e^{-x\varphi} \, dt$ tập trung ở gần điểm mà tại đó $\varphi$ nhỏ nhất. Nếu điểm này là $a$, ta lấy $u = \varphi(t) - \varphi(a)$ làm biến mới. Khi đó tích phân trở thành $e^{-x\varphi(a)} \int e^{-xu} f(u) \, du$, và bổ đề Watson làm phần còn lại. @fig:sdpt-laplace cho thấy điều gì xảy ra. Đây là **phương pháp Laplace**.

::: figure fig:sdpt-laplace {fig=n23-sdpt-laplace width=1}
Bên trái: hàm $\varphi(t) = t - \ln t$ với giá trị cực tiểu $\varphi(1) = 1$. Bên phải: hàm $e^{-x(\varphi(t) - 1)}$ với $x = 5$, $20$ và $100$, từ đường cong rộng nhất đến đường cong hẹp nhất. Dải tô màu là $|t - 1| \le \frac{2}{\sqrt{20}}$, tức là hai đơn vị của thang độ dài $\frac{1}{\sqrt x}$ ứng với $x = 20$.
:::

::: theorem thm:sdpt-laplace (Phương pháp Laplace) {lean="none: Mathlib không có khai triển nào của một tích phân với tham số lớn"}
Cho $-\infty < a < b \le \infty$. Cho $\varphi \colon (a, b) \to \mathbb{R}$ là một hàm đo được, cho $g \colon (a, b) \to \mathbb{C}$, và giả sử $\int_a^b |g| \, e^{-x\varphi} \, dt < \infty$ với $x \ge x_0$. Giả sử có các điều kiện sau.

1. Giới hạn $\varphi(a) = \lim_{t \to a+} \varphi(t)$ hữu hạn, và $\inf_{[c, b)} \varphi > \varphi(a)$ với mỗi $c \in (a, b)$.
2. Ở gần $a$, hàm $\varphi$ có đạo hàm liên tục và $g$ liên tục.
3. Có $\mu > 0$, $\alpha > 0$, các số thực $p_n$ với $p_0 > 0$, và các số phức $q_n$ sao cho khi $t \to a+$
$$ \varphi(t) - \varphi(a) \sim \sum_{n=0}^\infty p_n (t - a)^{n+\mu} , \qquad \varphi'(t) \sim \sum_{n=0}^\infty (n + \mu) \, p_n (t - a)^{n+\mu-1} , $$
$$ g(t) \sim \sum_{n=0}^\infty q_n (t - a)^{n+\alpha-1} . $$ {#eq:sdpt-hypothesis}

Khi đó, khi $x \to \infty$,
$$ \int_a^b g(t) \, e^{-x\varphi(t)} \, dt \sim e^{-x\varphi(a)} \sum_{n=0}^{\infty} \Gamma \Big( \frac{n + \alpha}{\mu} \Big) \, c_n \, x^{-(n+\alpha)/\mu} , \qquad c_0 = \frac{q_0}{\mu \, p_0^{\alpha/\mu}} . $$ {#eq:sdpt-laplace}
Số $c_n$ bằng $\frac1\mu$ nhân với hệ số của $\tau^n$ trong chuỗi lũy thừa
$$ \big( q_0 + q_1 \tau + q_2 \tau^2 + \cdots \big) \big( p_0 + p_1 \tau + p_2 \tau^2 + \cdots \big)^{-(n+\alpha)/\mu} . $$ {#eq:sdpt-cn}
:::

Khai triển của $\varphi'$ là một giả thiết riêng, vì không phải lúc nào cũng được phép lấy đạo hàm một khai triển. Trong @eq:sdpt-cn, thừa số thứ hai bằng $p_0^{-(n+\alpha)/\mu}$ nhân với một chuỗi nhị thức theo $\frac{p_1}{p_0} \tau + \frac{p_2}{p_0} \tau^2 + \cdots$, nên hệ số của $\tau^n$ chỉ dùng $p_0, \dots, p_n$ và $q_0, \dots, q_n$. Với $n = 1$ và $n = 2$, ta được
$$ c_1 = \frac{1}{\mu \, p_0^{(\alpha+1)/\mu}} \Big( q_1 - \frac{\alpha + 1}{\mu} \cdot \frac{p_1 q_0}{p_0} \Big) , $$ {#eq:sdpt-c1}
$$ c_2 = \frac{1}{\mu \, p_0^{(\alpha+2)/\mu}} \Big( q_2 - \frac{\alpha + 2}{\mu} \cdot \frac{p_1 q_1 + p_2 q_0}{p_0} + \frac{(\alpha + 2)(\alpha + 2 + \mu)}{2\mu^2} \cdot \frac{p_1^2 q_0}{p_0^2} \Big) . $$ {#eq:sdpt-c2}

Chứng minh có bốn bước: một cận cho phần tích phân ở xa $a$, biến mới, khai triển theo biến mới, và công thức cho $c_n$.

::: proof
Đặt $\tau = t - a$.

*Ở xa $a$.* Cho $c \in (a, b)$ và đặt $m = \inf_{[c, b)} \varphi - \varphi(a) > 0$. Với $x \ge x_0$ và $t \in [c, b)$, ta có $(x - x_0) \varphi(t) \ge (x - x_0)(\varphi(a) + m)$. Vậy
$$ \Big| \int_c^b g \, e^{-x\varphi} \, dt \Big| \le e^{-(x - x_0)(\varphi(a) + m)} \int_c^b |g| \, e^{-x_0 \varphi} \, dt = O \big( e^{-x\varphi(a)} e^{-xm} \big) . $$ {#eq:sdpt-rest}
Đại lượng này nhỏ hơn mỗi số hạng của @eq:sdpt-laplace, nên ta chỉ phải nghiên cứu $\int_a^c$. Ta có thể chọn $c$ gần $a$ bao nhiêu tùy ý.

*Biến mới.* Theo giả thiết, $\tau^{1-\mu} \varphi'(t) \to \mu p_0 > 0$. Vậy có $c$ sao cho trên $(a, c]$, hàm $\varphi$ có đạo hàm liên tục với $\varphi' > 0$, và $g$ liên tục. Đặt $U = \varphi(c) - \varphi(a)$. Ánh xạ $t \mapsto u = \varphi(t) - \varphi(a)$ đưa $(a, c]$ lên $(0, U]$, và ánh xạ ngược có đạo hàm liên tục. Ta đổi biến (@thm:substitution) trên $[a', c]$ rồi cho $a' \to a$. Với $f(u) = g(t)/\varphi'(t)$ khi $u \le U$ và $f(u) = 0$ khi $u > U$, ta được
$$ \int_a^c g \, e^{-x\varphi} \, dt = e^{-x\varphi(a)} \int_0^\infty e^{-xu} f(u) \, du . $$
Hàm $f$ khả tích, vì $\int |f| \, du = \int_a^c |g| \, dt$ và $g(t) = O(\tau^{\alpha - 1})$.

*Khai triển của $f$.* Ta dùng các phép toán của @prop:asxp-algebra cho các khai triển theo các lũy thừa của $\tau \to 0+$, tức là với $\tau$ thay cho $\frac1z$. Đặt $v = u^{1/\mu}$. Khi đó
$$ v = \tau \, \Big( \frac{u}{\tau^\mu} \Big)^{1/\mu} = p_0^{1/\mu} \, \tau \, (1 + \eta)^{1/\mu} , \qquad \eta \sim \sum_{n \ge 1} \frac{p_n}{p_0} \, \tau^n . $$
Vì $\eta \to 0$, ta có thể thế $\eta$ vào các đa thức Taylor của $(1 + \eta)^{1/\mu}$. Vậy $v \sim s_0 \tau + s_1 \tau^2 + \cdots$ với $s_0 = p_0^{1/\mu} > 0$.

Ta nghịch đảo khai triển này. Cố định $N$, và đặt $P(\tau) = s_0 \tau + \cdots + s_{N-1} \tau^N$. Có một đa thức $B(v) = b_1 v + \cdots + b_N v^N$ sao cho $B(P(\tau)) = \tau + O(\tau^{N+1})$: hệ số của $\tau$ cho $b_1 = \frac{1}{s_0}$, và sau đó hệ số của $\tau^k$ cho $b_k$ từ $b_1, \dots, b_{k-1}$. Ta có $v = P(\tau) + O(\tau^{N+1})$. Vậy $B(v) = \tau + O(\tau^{N+1})$. Vì $\tau = O(v)$, ta có $\tau = B(v) + O(v^{N+1})$, và $\tau \sim \sum_{n \ge 1} b_n v^n$.

Theo @eq:sdpt-hypothesis và phần 3 của @prop:asxp-algebra, $f(u) = \tau^{\alpha - \mu} R(\tau)$ với $R(\tau) \sim \frac{q_0}{\mu p_0} + \cdots$ theo các lũy thừa của $\tau$. Ta thế khai triển của $\tau$ vào đó. Thương $\frac\tau v \to b_1 > 0$ có một khai triển theo các lũy thừa của $v$, và lũy thừa của thương này với số mũ $\alpha - \mu$ cũng vậy. Vậy có các số $c_n$ sao cho
$$ f(u) \sim v^{\alpha - \mu} \sum_{n=0}^\infty c_n v^n = \sum_{n=0}^{\infty} c_n u^{(n+\alpha)/\mu - 1} \qquad (u \to 0+) . $$
Bổ đề Watson (@thm:asxp-watson) với $\lambda_n = \frac{n + \alpha}{\mu}$ cho @eq:sdpt-laplace.

*Công thức cho $c_n$.* Theo cách dựng, $c_n$ chỉ phụ thuộc vào $p_0, \dots, p_n$ và $q_0, \dots, q_n$. Vậy ta có thể giả sử rằng $p(\tau) = \sum p_k \tau^k$ và $q(\tau) = \sum q_k \tau^k$ là các đa thức với $\varphi(t) - \varphi(a) = \tau^\mu p(\tau)$ và $g(t) = \tau^{\alpha - 1} q(\tau)$. Khi đó $v = \tau p(\tau)^{1/\mu}$ chỉnh hình ở gần $\tau = 0$ với $v'(0) \ne 0$. Vậy $f(u) \, v^{\mu - \alpha}$ là một hàm chỉnh hình của $v$ ở gần 0, với chuỗi hội tụ $\sum c_k v^k$. Từ $g \, dt = f \, du$ và $du = \mu v^{\mu - 1} \, dv$, ta được
$$ \tau^{\alpha - 1} q(\tau) = \mu \sum_{k \ge 0} c_k \, v^{k + \alpha - 1} \, \frac{dv}{d\tau} . $$
Ta chia cho $v^{n + \alpha} = \tau^{n + \alpha} p(\tau)^{(n + \alpha)/\mu}$:
$$ \tau^{-n-1} q(\tau) \, p(\tau)^{-(n + \alpha)/\mu} = \mu \sum_{k \ge 0} c_k \, v^{k - n - 1} \, \frac{dv}{d\tau} . $$
Ta so sánh các thặng dư tại $\tau = 0$. Với $k \ne n$, số hạng ở vế phải là đạo hàm của $\frac{v^{k-n}}{k-n}$, nên thặng dư của nó bằng 0. Với $k = n$, số hạng này là $\frac1v \frac{dv}{d\tau}$, với thặng dư bằng 1 (@prop:argp-log-derivative-residues). Vậy $\mu c_n$ là thặng dư ở vế trái, và thặng dư đó là hệ số của $\tau^n$ trong $q \, p^{-(n+\alpha)/\mu}$. Với $n = 0$, ta được $c_0$.
:::

Nếu ta chỉ biết $N$ số hạng đầu tiên của các khai triển trong @eq:sdpt-hypothesis, với các sai số $O(\tau^{N + \mu})$, $O(\tau^{N+\mu-1})$ và $O(\tau^{N+\alpha-1})$, thì từ chứng minh này, ta được $N$ số hạng đầu tiên của @eq:sdpt-laplace.

::: example ex:sdpt-one-side (Một phía của một đỉnh)
Cho $\varphi(t) = t - \ln(1 + t)$ trên $(0, \infty)$ và $g = 1$. Ở đây $\varphi(t) = \frac{t^2}2 - \frac{t^3}3 + \frac{t^4}4 - \cdots$ ở gần 0. Vậy $\mu = 2$, $\alpha = 1$, $p_0 = \frac12$, $p_1 = -\frac13$, $p_2 = \frac14$ và $q_0 = 1$, $q_1 = q_2 = 0$. Các công thức cho $c_0 = \frac{1}{\sqrt2}$, $c_1 = \frac23$ và $c_2 = \frac{\sqrt2}{12}$. Với $\Gamma(\frac12) = \sqrt\pi$, $\Gamma(1) = 1$ và $\Gamma(\frac32) = \frac{\sqrt\pi}2$, ta được
$$ \int_0^\infty e^{-x(t - \ln(1 + t))} \, dt = \sqrt{\frac{\pi}{2x}} + \frac{2}{3x} + \frac{\sqrt{2\pi}}{24 \, x^{3/2}} + O(x^{-2}) . $$ {#eq:sdpt-one-side}
Với $x = 10$, ba số hạng là $0.396333$, $0.066667$ và $0.003303$, có tổng là $0.466302$, còn tích phân là $0.466022$.
:::

## Cực tiểu bên trong khoảng

Tại một điểm cực tiểu bên trong khoảng, cả hai phía đều đóng góp. Các số hạng cỡ $\frac1x$ của hai phía triệt tiêu nhau, và số hạng hiệu chỉnh tiếp theo có thừa số $\frac1x$ so với số hạng chính.

::: corollary cor:sdpt-interior (Cực tiểu bên trong khoảng) {lean="none: dựa trên thm:sdpt-laplace"}
Cho $-\infty \le a < c < b \le \infty$. Cho $\varphi \colon (a, b) \to \mathbb{R}$ là một hàm đo được, cho $g \colon (a, b) \to \mathbb{C}$, và giả sử $\int_a^b |g| \, e^{-x\varphi} \, dt < \infty$ với $x \ge x_0$. Giả sử $\varphi$ và $g$ trơn ở gần $c$, với $\varphi''(c) > 0$. Giả sử với mỗi $\delta > 0$, cận dưới đúng của $\varphi$ trên tập các điểm có $|t - c| \ge \delta$ lớn hơn $\varphi(c)$. Khi đó, khi $x \to \infty$,
$$ \int_a^b g \, e^{-x\varphi} \, dt = e^{-x\varphi(c)} \sqrt{\frac{2\pi}{x \varphi''(c)}} \Big( g(c) + \frac Ax + O \Big( \frac{1}{x^2} \Big) \Big) , $$ {#eq:sdpt-interior}
trong đó, với $\varphi_k = \varphi^{(k)}(c)$,
$$ A = \frac{g''(c)}{2\varphi_2} - \frac{g'(c) \, \varphi_3}{2\varphi_2^2} - \frac{g(c) \, \varphi_4}{8\varphi_2^2} + \frac{5 \, g(c) \, \varphi_3^2}{24 \varphi_2^3} . $$ {#eq:sdpt-correction}
Biểu thức trong ngoặc có một khai triển đầy đủ theo các lũy thừa của $\frac1x$.
:::

::: proof
Vì $\varphi$ nhỏ nhất tại $c$, ta có $\varphi'(c) = 0$. Ta dùng @thm:sdpt-laplace ở cả hai phía của $c$. Trên $(c, b)$, ta có $\mu = 2$, $\alpha = 1$, $p_n = \frac{\varphi_{n+2}}{(n+2)!}$ và $q_n = \frac{g^{(n)}(c)}{n!}$ theo công thức Taylor cho $\varphi$, $\varphi'$ và $g$. Gọi $c_n$ là các hệ số tương ứng. Ở phía bên kia, ta đặt $t = c - \tau$, và khi đó $p_n$ và $q_n$ đổi thành $(-1)^n p_n$ và $(-1)^n q_n$. Trong @eq:sdpt-cn, điều này thay một chuỗi lũy thừa của $\tau$ bằng giá trị của nó tại $-\tau$, nên $c_n$ đổi thành $(-1)^n c_n$. Trong tổng, các số hạng với $n$ lẻ triệt tiêu nhau, và tích phân có khai triển tiệm cận
$$ 2 \, e^{-x\varphi(c)} \sum_{k=0}^\infty \Gamma \big( k + \tfrac12 \big) \, c_{2k} \, x^{-k - 1/2} . $$ {#eq:sdpt-even}
Ở đây $c_0 = \frac{g(c)}{2\sqrt{p_0}}$ với $p_0 = \frac{\varphi_2}2$, và $2 \, \Gamma(\frac12) \, c_0 = \sqrt{2\pi/\varphi_2} \; g(c)$. Số hạng thứ hai là $2 \, \Gamma(\frac32) \, c_2 = \sqrt\pi \, c_2$, và ta chia nó cho $\sqrt{2\pi/\varphi_2} = \sqrt{\pi/p_0}$. Theo @eq:sdpt-c2,
$$ A = \sqrt{p_0} \, c_2 = \frac{1}{2p_0} \Big( q_2 - \frac32 \cdot \frac{p_1 q_1 + p_2 q_0}{p_0} + \frac{15}{8} \cdot \frac{p_1^2 q_0}{p_0^2} \Big) . $$
Với $q_2 = \frac{g''(c)}2$, $q_1 = g'(c)$, $p_1 = \frac{\varphi_3}{6}$ và $p_2 = \frac{\varphi_4}{24}$, đây là @eq:sdpt-correction.
:::

Có một cách kiểm tra đơn giản cho số $A$. Nếu ta nhân $\varphi$ với một hằng số $\lambda > 0$ thì $A$ phải được chia cho $\lambda$, vì chỉ có $x\varphi$ xuất hiện trong tích phân. Mỗi số hạng trong bốn số hạng đều có tính chất này. Tổng quát hơn, @eq:sdpt-correction thỏa mãn $A(-\varphi) = -A(\varphi)$, và @sec:sdpt-stationary dùng tính chất này.

Số hạng chính cần ít giả thiết hơn. Nếu $\varphi$ có đạo hàm cấp hai liên tục ở gần $c$ và $g$ liên tục tại $c$ thì tích phân chia cho số hạng chính vẫn tiến tới 1 khi $g(c) \ne 0$. Đây là trường hợp $d = 1$ của @thm:sdpt-laplace-many.

::: check chk:sdpt-laplace
1. Đối với $\int_0^1 \sqrt t \; e^{-xt^3} \, dt$, các số $\mu$, $\alpha$ và số hạng đầu tiên là gì?
2. Tính $A$ với $\varphi(t) = \cosh t$ và $g(t) = 1$ tại $c = 0$.
3. Vì sao @thm:sdpt-laplace cần một điều kiện về $\inf_{[c, b)} \varphi$? Nêu một hàm $\varphi$ trên $(0, \infty)$ có $\varphi(t) > \varphi(0)$ với mọi $t > 0$ nhưng không thỏa mãn điều kiện này.
:::
