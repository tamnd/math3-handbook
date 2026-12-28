---
title: "Bài toán Merton"
source: content/P6-stochastic-calculus/10-stochastic-control/06-hjb-merton.md
source_hash: "f8e921d2"
translator: agent
reviewed_by: ""
---

Ta trở lại với nhà đầu tư của Mục 10.1 và cho phép người đó đổi tỉ lệ tùy ý.

::: definition def:hjb-merton-problem (Bài toán Merton)
Cho $\mu$, $r$ và $\sigma > 0$ là các hằng số, và cho $\gamma > 0$ với $\gamma \ne 1$. Đặt $\Psi(y) = y^{1 - \gamma}/(1 - \gamma)$ với $y > 0$. Một *danh mục đầu tư* trên $[t, T]$ là một quá trình bị chặn, đo được lũy tiến $\pi = (\pi_s)$ có giá trị thực. Tài sản của nó xuất phát từ $x > 0$ là nghiệm của
$$ dX_s = X_s \big( r + \pi_s (\mu - r) \big) \, ds + X_s \pi_s \sigma \, dB_s , \qquad X_t = x . $$ {#eq:hjb-merton-wealth}
**Bài toán Merton** là tìm giá trị lớn nhất của $\mathbb{E} \, \Psi(X_T)$ trên mọi danh mục đầu tư. Hàm giá trị của nó là $v(t, x) = \sup_{\pi} \mathbb{E} \, \Psi(X_T)$.
:::

Tỉ lệ $\pi_s$ có thể âm (bán khống cổ phiếu) hoặc lớn hơn $1$ (đi vay). Các hệ số $b(x, \pi) = x(r + \pi(\mu - r))$ và $\sigma(x, \pi) = x \pi \sigma$ thỏa mãn @eq:hjb-lipschitz, nên mọi danh mục đầu tư đều chấp nhận được theo @prop:hjb-state (1).

*Ứng viên.* Với bài toán tìm giá trị lớn nhất, cận dưới đúng trong @eq:hjb-hjb trở thành cận trên đúng, và phương trình có dạng
$$ \partial_t w + \sup_{\pi \in \mathbb{R}} \Big( x \big( r + \pi (\mu - r) \big) \partial_x w + \frac12 x^2 \pi^2 \sigma^2 \partial_{xx} w \Big) = 0 , \qquad w(T, x) = \Psi(x) . $$
Hàm thỏa dụng là thuần nhất: $\Psi(c y) = c^{1 - \gamma} \Psi(y)$. Phương trình tài sản tuyến tính theo $x$, nên ta thử $w(t, x) = h(t) \Psi(x)$. Khi đó $x \partial_x w = (1 - \gamma) w$ và $x^2 \partial_{xx} w = -\gamma (1 - \gamma) w$, và biểu thức trong ngoặc là $(1 - \gamma) w \, G(\pi)$ với
$$ G(\pi) = r + \pi (\mu - r) - \frac{\gamma \sigma^2}{2} \pi^2 = G(\pi^*) - \frac{\gamma \sigma^2}{2} (\pi - \pi^*)^2 , \qquad \pi^* = \frac{\mu - r}{\gamma \sigma^2} . $$ {#eq:hjb-merton-g}
Đây là biểu thức trong ngoặc của @eq:hjb-fixed-utility. Vì $(1 - \gamma) w = h(t) x^{1 - \gamma}$ có cùng dấu với $h$, khi $h > 0$ cận trên đúng đạt được tại $\pi^*$, và phương trình trở thành $h' + \lambda h = 0$ với
$$ \lambda = (1 - \gamma) \, G(\pi^*) = (1 - \gamma) \Big( r + \frac{(\mu - r)^2}{2 \gamma \sigma^2} \Big) . $$ {#eq:hjb-merton-lambda}
Cùng với $h(T) = 1$, điều này cho $h(t) = e^{\lambda (T - t)}$.

::: theorem thm:hjb-merton (Danh mục đầu tư của Merton)
Hàm giá trị của bài toán Merton là $v(t, x) = e^{\lambda (T - t)} \, \Psi(x)$, với $\lambda$ lấy từ @eq:hjb-merton-lambda, và tỉ lệ hằng số $\pi^* = (\mu - r)/(\gamma \sigma^2)$ là tối ưu.
:::

::: proof
Ta dùng công thức tường minh của tài sản thay cho @thm:hjb-verification. Cố định một danh mục đầu tư $\pi$, giả sử $\lvert \pi \rvert \le M$, và đặt $q = 1 - \gamma$ và $N_s = \int_t^s \pi_r \sigma \, dB_r$.

*Tài sản.* Theo @thm:itof-exponential, áp dụng cho các quá trình sau thời điểm $t$, nghiệm của @eq:hjb-merton-wealth là $X_s = x \exp\big( \int_t^s (r + \pi_r (\mu - r) - \frac12 \pi_r^2 \sigma^2) \, dr + N_s \big)$; nó dương. Một phép tính ngắn cho
$$ \Psi(X_T) = \Psi(x) \, Z_T \exp\Big( q \int_t^T G(\pi_s) \, ds \Big) , \qquad Z_s = \exp\Big( q N_s - \frac{q^2}{2} \int_t^s \pi_r^2 \sigma^2 \, dr \Big) , $$ {#eq:hjb-merton-explicit}
vì $q (-\frac12 \pi^2 \sigma^2) + \frac{q^2}{2} \pi^2 \sigma^2 = -\frac{\gamma q}{2} \pi^2 \sigma^2$.

*Trung bình của $Z$.* Lại theo @thm:itof-exponential, $Z_s = 1 + \int_t^s Z_r \, q \pi_r \sigma \, dB_r$. Với mọi số thực $c$, quá trình $Z^{(c)} = \exp(c N - \frac{c^2}{2} \int \pi^2 \sigma^2) = \mathcal{E}(c N)$ là hàm mũ ngẫu nhiên của một martingale địa phương liên tục, nên $\mathbb{E} \, Z^{(c)}_s \le 1$ theo @thm:itof-exponential (2). Mặt khác $Z_s^2 = Z^{(2q)}_s \exp(q^2 \int_t^s \pi_r^2 \sigma^2 \, dr) \le Z^{(2q)}_s e^{q^2 M^2 \sigma^2 T}$, nên $\mathbb{E} Z_s^2$ bị chặn trên $[t, T]$. Khi đó hàm dưới dấu tích phân $Z q \pi \sigma$ bình phương khả tích, tích phân ngẫu nhiên có trung bình $0$, và $\mathbb{E} Z_T = 1$.

*So sánh.* Theo @eq:hjb-merton-g, $G(\pi_s) \le G(\pi^*) = \lambda / q$. Nếu $\gamma < 1$ thì $q > 0$ và $\Psi(x) > 0$, nên @eq:hjb-merton-explicit cho $\Psi(X_T) \le \Psi(x) Z_T e^{\lambda (T - t)}$. Nếu $\gamma > 1$ thì $q < 0$ và $\Psi(x) < 0$, và thừa số $\exp(q \int G(\pi_s) \, ds)$ ít nhất bằng $e^{\lambda (T - t)}$, nên ta lại có $\Psi(X_T) \le \Psi(x) Z_T e^{\lambda (T - t)}$. Lấy trung bình, ta được $\mathbb{E} \, \Psi(X_T) \le e^{\lambda (T - t)} \Psi(x)$. Với danh mục đầu tư hằng số $\pi^*$, $G(\pi^*_s) = \lambda / q$ với mọi $s$, bất đẳng thức trở thành đẳng thức, và $\mathbb{E} \, \Psi(X^*_T) = e^{\lambda (T - t)} \Psi(x)$.
:::

Hiệu $G(\pi^*) - G(\pi_s) = \frac{\gamma \sigma^2}{2} (\pi_s - \pi^*)^2$, nhân với thừa số âm $-(1 - \gamma) w(s, X_s)$, là độ trôi mà @thm:hjb-verification sẽ tìm thấy trong $w(s, X_s)$. Quy tắc tối ưu không cần biết thời gian, tài sản hay quá khứ. Pham [@pham2009, Chapter 3] giải bài toán cho một lớp danh mục đầu tư rộng hơn.

::: example ex:hjb-merton-value (Giá trị với các số của mục mở đầu)
Với $r = 0.02$, $\mu = 0.08$, $\sigma = 0.2$ và $\gamma = 2$, @eq:hjb-merton-lambda cho $\lambda = -(0.02 + 0.0036/0.16) = -0.0425$. Vậy $v(t, x) = -e^{-0.0425 (T - t)}/x$, và đây là @eq:hjb-fixed-utility tại $\pi = 0.75$. Với hàm thỏa dụng $-1/y$, giá trị này bằng độ thỏa dụng của tài sản chắc chắn $x e^{0.0425 (T - t)}$. Vậy nhà đầu tư sẽ bỏ cổ phiếu để đổi lấy một mức tăng trưởng chắc chắn với tốc độ $4.25$ phần trăm, cao hơn lãi suất trái phiếu $2$ phần trăm. Hàm `MertonRate` của `examples/P6/control` trả về $-0.0425$.
:::

@fig:hjb-merton-wealth so sánh ba tỉ lệ trên cùng một thị trường.

::: figure fig:hjb-merton-wealth {fig=p6-hjb-merton-wealth width=0.75}
Tài sản xuất phát từ $X_0 = 1$ trong $10$ năm với các tỉ lệ hằng số $\pi = 0.25$ (nét liền), $0.75$ (nét đứt) và $1.5$ (nét chấm), trong đó $r = 0.02$, $\mu = 0.08$, $\sigma = 0.2$, được dẫn động bởi cùng một quỹ đạo Brown. Các đường cong mảnh là các trung vị $\exp((r + \pi(\mu - r) - \pi^2 \sigma^2/2) t)$. Đường ứng với tỉ lệ $1.5$ dao động mạnh nhất.
:::

::: check chk:hjb-merton
1. Với giá trị nào của $\mu$ thì tỉ lệ tối ưu bằng $0$? Giải thích câu trả lời bằng lời.
2. Trong chứng minh, vì sao trường hợp $\gamma > 1$ cần $\mathbb{E} Z_T = 1$, trong khi trường hợp $\gamma < 1$ chỉ cần $\mathbb{E} Z_T \le 1$?
:::
