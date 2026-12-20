---
title: Sự phụ thuộc vào dữ liệu
source: content/N3-real-analysis/08-contractions/05-cmap-parameters.md
source_hash: "671416f3"
translator: agent
reviewed_by: ""
---

Dữ liệu của một phương trình hiếm khi được biết chính xác. Một giá trị ban đầu đo được, một hệ số đã làm tròn hay một bước tính của máy tính đều làm phương trình thay đổi một chút. Một định lý tồn tại hữu ích cũng nên nói rằng khi đó nghiệm chỉ thay đổi một chút. Với một ánh xạ co, điều này gần như có sẵn nhờ cận hậu nghiệm.

::: proposition prop:cmap-parameter (Điểm bất động phụ thuộc vào một tham số)
Cho $X$ là một không gian mêtric đầy đủ không rỗng, cho $P$ là một không gian mêtric, và cho $f \colon X \times P \to X$. Cho $0 \le L < 1$, và giả sử:

1. $d(f(x, \mu), f(y, \mu)) \le L \, d(x, y)$ với mọi $x, y \in X$ và $\mu \in P$;
2. với mỗi $x \in X$, ánh xạ $\mu \mapsto f(x, \mu)$ liên tục.

Với mỗi $\mu \in P$, gọi $p(\mu)$ là điểm bất động của $f(\cdot, \mu)$. Khi đó
$$ d(p(\mu), p(\nu)) \le \frac{d \big( f(p(\nu), \mu), f(p(\nu), \nu) \big)}{1 - L} , $$ {#eq:cmap-parameter}
và ánh xạ $\mu \mapsto p(\mu)$ liên tục. Nếu $d(f(x, \mu), f(x, \nu)) \le M \, d(\mu, \nu)$ với mọi $x$, thì $p$ là một ánh xạ Lipschitz với hằng số $M/(1 - L)$.
:::

::: proof
Điểm bất động $p(\mu)$ tồn tại theo @thm:cmap-banach. Áp dụng @eq:cmap-distance-bound cho ánh xạ co $f(\cdot, \mu)$ tại điểm $x = p(\nu)$. Vì $p(\nu) = f(p(\nu), \nu)$, khoảng cách $d(x, f(x, \mu))$ là tử số của @eq:cmap-parameter. Khi $\mu \to \nu$, tử số này dần tới $0$ theo điều kiện 2, nên $p(\mu) \to p(\nu)$. Khẳng định cuối suy ra từ @eq:cmap-parameter.
:::

::: lean prop:cmap-parameter
:::

Mệnh đề cần một hằng số $L$ chung cho mọi tham số. Thiếu điều đó, điểm bất động có thể nhảy. Trên $[0, 1]$, ánh xạ $x \mapsto \mu x$ có điểm bất động $0$ khi $0 \le \mu < 1$, và mọi điểm đều bất động khi $\mu = 1$.

## Giá trị ban đầu và vế phải

Với bài toán giá trị ban đầu, dữ liệu là giá trị ban đầu và vế phải. Cho $f$ và $g$ liên tục trên $[a, b] \times \mathbb{R}^n$, và cho $f$ thỏa mãn điều kiện Lipschitz @eq:cmap-lipschitz với hằng số $L$. Cho $y$ là nghiệm của $y' = f(t, y)$, $y(a) = y_0$, và cho $z$ là nghiệm của $z' = g(t, z)$, $z(a) = z_0$.

Chuẩn có trọng và @prop:cmap-parameter so sánh $y$ và $z$ ngay lập tức. Toán tử Picard của $f$ với giá trị ban đầu $y_0$ là một ánh xạ co với $\lVert \cdot \rVert_{2L}$, với hằng số $\tfrac12$. Nó dịch $z$ đi nhiều nhất là $|y_0 - z_0| + (b - a) \varepsilon$ theo chuẩn max, với $\varepsilon = \max |f - g|$. Vậy @eq:cmap-distance-bound cho $\lVert y - z \rVert_{2L} \le 2 \big( |y_0 - z_0| + (b - a) \varepsilon \big)$. Bất đẳng thức Grönwall của N1 cho một cận sắc hơn, với $e^{L(t - a)}$ thay cho $2 e^{2L(t - a)}$.

::: theorem thm:cmap-dependence (Sự phụ thuộc liên tục vào dữ liệu)
Cho $f$, $g$, $y$ và $z$ như trên, với $|f(t, x) - g(t, x)| \le \varepsilon$ với mọi $(t, x)$. Khi đó
$$ |y(t) - z(t)| \le \big( |y_0 - z_0| + \varepsilon (t - a) \big) e^{L(t - a)} \qquad (a \le t \le b) . $$
:::

::: proof
Cố định $c \in (a, b]$, và đặt $u(t) = |y(t) - z(t)|$. Theo @eq:cmap-ivp-integral cho $y$ và cho $z$,
$$ y(t) - z(t) = y_0 - z_0 + \int_a^t \big( f(s, y(s)) - f(s, z(s)) \big) \, ds + \int_a^t \big( f(s, z(s)) - g(s, z(s)) \big) \, ds . $$
Hàm dưới dấu tích phân thứ nhất có độ lớn nhiều nhất là $L u(s)$, và hàm thứ hai có độ lớn nhiều nhất là $\varepsilon$. Vậy với $a \le t \le c$,
$$ u(t) \le |y_0 - z_0| + \varepsilon (c - a) + L \int_a^t u(s) \, ds . $$
Hàm $u$ liên tục và $u \ge 0$, nên @thm:gronwall cho $u(t) \le \big( |y_0 - z_0| + \varepsilon (c - a) \big) e^{L(t - a)}$ với $a \le t \le c$. Lấy $t = c$.
:::

Cận này là sắc. Với $y' = y$, các nghiệm với $y(0) = 1$ và $z(0) = 1 + \delta$ là $e^t$ và $(1 + \delta) e^t$, với hiệu $\delta e^t$. Đây chính là cận với $L = 1$ và $\varepsilon = 0$. Một sai số trong giá trị ban đầu có thể tăng theo thừa số $e^{L(t - a)}$, và không phương pháp tính toán nào tránh được sự tăng này.

Định lý cũng kiểm soát một tham số trong phương trình. Cho $f(t, y, \mu)$ liên tục trên $[a, b] \times \mathbb{R}^n \times P$ với một không gian mêtric compact $P$ các tham số, với một hằng số Lipschitz chung $L$ theo $y$. Trên một tập compact, $f$ liên tục đều, và định lý với $g = f(\cdot, \cdot, \nu)$ cho thấy nghiệm phụ thuộc liên tục vào $\mu$ (@exr:cmap-ode-dependence). Đạo hàm của nghiệm theo một tham số cần một đạo hàm của $f$. Grönwall đã chứng minh bất đẳng thức của ông cho câu hỏi này [@gronwall1919], và N4 trình bày vấn đề đó.

::: check chk:cmap-parameters
1. Gọi $p(\mu)$ là điểm bất động của $x \mapsto \tfrac12 \cos x + \mu$ trên $\mathbb{R}$. Chứng minh rằng $|p(\mu) - p(\nu)| \le 2 |\mu - \nu|$.
2. Các nghiệm của $y' = \sin y$ với $y(0) = 0$ và với $y(0) = 10^{-3}$ được so sánh trên $[0, 5]$. Hãy chặn hiệu của chúng.
3. Vì sao @prop:cmap-parameter không áp dụng được cho $f(x, \mu) = \mu x$ trên $[0, 1]$ với $P = [0, 1]$?
:::
