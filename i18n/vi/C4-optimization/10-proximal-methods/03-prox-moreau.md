---
title: "Ánh xạ không giãn và bao Moreau"
source: content/C4-optimization/10-proximal-methods/03-prox-moreau.md
source_hash: "252e46ac"
translator: agent
reviewed_by: ""
---

Phép chiếu lên một tập lồi đóng không làm tăng khoảng cách (@prop:cvxs-nonexpansive). Mọi toán tử gần kề đều có tính chất này, ở một dạng mạnh hơn. Mục này chứng minh điều đó và xây dựng từ $f$ một hàm trơn có cùng các điểm cực tiểu.

## Ánh xạ không giãn chặt

::: definition def:prox-firmly-nonexpansive (Ánh xạ không giãn và ánh xạ không giãn chặt)
Một ánh xạ $T \colon \mathbb{R}^n \to \mathbb{R}^n$ là **không giãn** khi $\lVert Tx - Ty \rVert \le \lVert x - y \rVert$ với mọi $x, y$. Nó là **không giãn chặt** khi
$$ \lVert Tx - Ty \rVert^2 \le \langle Tx - Ty, x - y \rangle \qquad \text{for all } x, y \in \mathbb{R}^n . $$ {#eq:prox-firmly}
:::

::: lean def:prox-firmly-nonexpansive
:::

Một ánh xạ không giãn là một [[lipschitz-map|ánh xạ Lipschitz]] với hằng số $1$. Một [[contraction|ánh xạ co]] (@def:cmap-contraction) có hằng số nhỏ hơn $1$ nên có đúng một điểm bất động (@thm:cmap-banach). Một ánh xạ không giãn có thể không có điểm bất động nào ($x \mapsto x + 1$) hoặc có nhiều điểm bất động (ánh xạ đồng nhất), nên định lý Banach không áp dụng được ở đây.

Một ánh xạ không giãn chặt thì không giãn: theo bất đẳng thức Cauchy-Schwarz, @eq:prox-firmly cho $\lVert Tx - Ty \rVert^2 \le \lVert Tx - Ty \rVert \lVert x - y \rVert$. Viết $u = Tx - Ty$ và $w = x - y$. Vì $\lVert w - u \rVert^2 = \lVert w \rVert^2 - 2 \langle u, w \rangle + \lVert u \rVert^2$, điều kiện @eq:prox-firmly tương đương với
$$ \lVert Tx - Ty \rVert^2 + \lVert (x - Tx) - (y - Ty) \rVert^2 \le \lVert x - y \rVert^2 . $$ {#eq:prox-firmly-sum}
Vậy ánh xạ $I - T$ không giãn chặt khi $T$ không giãn chặt. Với một biến, một ánh xạ $T$ không giãn chặt đúng khi $0 \le (Tx - Ty)/(x - y) \le 1$ với mọi $x \ne y$: nó không giảm, và độ dốc của nó không quá $1$. Phép chiếu $x \mapsto \max(a, \min(b, x))$ lên $[a, b]$ là một trường hợp như vậy.

::: theorem thm:prox-firmly-nonexpansive (Toán tử gần kề là không giãn chặt)
Cho $f$ chính thường, lồi và đóng, và cho $\lambda > 0$. Khi đó $\operatorname{prox}_{\lambda f}$ không giãn chặt, và do đó không giãn.
:::

::: lean thm:prox-firmly-nonexpansive
:::

Kế hoạch chứng minh ngắn, và @exr:prox-firmly-nonexpansive-proof yêu cầu các chi tiết. Cho $p = \operatorname{prox}_{\lambda f}(x)$ và $q = \operatorname{prox}_{\lambda f}(y)$.

1. Theo @prop:prox-characterization, $(x - p)/\lambda \in \partial f(p)$ và $(y - q)/\lambda \in \partial f(q)$.
2. Viết bất đẳng thức dưới gradient tại $p$ so với $q$ và tại $q$ so với $p$, rồi cộng chúng lại. Các giá trị của $f$ triệt tiêu, và phần còn lại là $\langle (x - p) - (y - q), p - q \rangle \ge 0$, chính là @eq:prox-firmly.

Bất đẳng thức của bước 2, $\langle g_p - g_q, p - q \rangle \ge 0$ với các dưới gradient $g_p \in \partial f(p)$ và $g_q \in \partial f(q)$, nói rằng dưới vi phân là một ánh xạ đơn điệu. Với $C$ đóng và lồi, @prop:prox-indicator-projection biến định lý thành một dạng mạnh hơn của @prop:cvxs-nonexpansive: $P_C$ không giãn chặt. @fig:prox-firmly kiểm tra điều này trên một đa giác.

::: figure fig:prox-firmly {fig=c4-prox-firmly width=0.8}
Đa giác $C$ của @fig:cvxs-projection, với các đỉnh $(0, 0)$, $(3, 0)$, $(4, 2)$, $(2, 3)$ và $(0, 2)$. Điểm $y = (\frac{18}{5}, \frac{37}{10})$ chiếu tới $P(y) = (3, \frac52)$ trên một cạnh, và $y' = (-\frac45, -\frac{9}{10})$ chiếu tới đỉnh $P(y') = (0, 0)$. Ở đây $\lVert P(y) - P(y') \rVert^2 = \frac{61}{4}$ và $\langle P(y) - P(y'), y - y' \rangle = \frac{247}{10}$, đúng như @eq:prox-firmly đòi hỏi. Theo dạng @eq:prox-firmly-sum, hai dịch chuyển $y - P(y)$ và $y' - P(y')$ sai khác nhau một vectơ có độ dài bình phương $\frac{637}{100}$, và $\frac{61}{4} + \frac{637}{100} = \frac{1081}{50} \le \lVert y - y' \rVert^2 = \frac{1013}{25}$.
:::

## Bao Moreau

Giá trị cực tiểu trong @eq:prox-operator tự nó là một hàm hữu ích của $v$.

::: definition def:prox-moreau-envelope (Bao Moreau)
Cho $f$ chính thường, lồi và đóng, và cho $\lambda > 0$. **Bao Moreau** của $f$ với tham số $\lambda$ là
$$ M_{\lambda f}(v) = \min_{x \in \mathbb{R}^n} \Big( f(x) + \frac{1}{2\lambda} \lVert x - v \rVert^2 \Big) = f(p) + \frac{1}{2\lambda} \lVert p - v \rVert^2 , \qquad p = \operatorname{prox}_{\lambda f}(v) . $$ {#eq:prox-envelope}
:::

::: lean def:prox-moreau-envelope
:::

Cách chọn $x = v$ cho $M_{\lambda f}(v) \le f(v)$. Bao này hữu hạn khắp nơi, kể cả nơi $f = +\infty$. Với hàm chỉ thị của một tập lồi đóng $C$ nó bằng $\frac{1}{2\lambda} d(v, C)^2$, trong đó $d(v, C)$ là khoảng cách từ $v$ tới $C$.

::: theorem thm:prox-moreau-smooth (Bao Moreau là trơn) {lean="none: chứng minh tính khả vi cần một ước lượng hai phía dài mà Mathlib không có"}
Cho $f$ chính thường, lồi và đóng, và cho $\lambda > 0$. Khi đó $M_{\lambda f}$ lồi và khả vi trên $\mathbb{R}^n$, với
$$ \nabla M_{\lambda f}(v) = \frac{1}{\lambda} \big( v - \operatorname{prox}_{\lambda f}(v) \big) , $$ {#eq:prox-envelope-gradient}
và gradient này là $\frac{1}{\lambda}$-Lipschitz, nên $M_{\lambda f}$ là $\frac{1}{\lambda}$-trơn. Các hàm $M_{\lambda f}$ và $f$ có cùng giá trị cực tiểu và cùng các điểm cực tiểu.
:::

Kế hoạch chứng minh gồm ba bước, và @exr:prox-moreau-smooth-proof yêu cầu các chi tiết. Viết $p = \operatorname{prox}_{\lambda f}(v)$ và $g = (v - p)/\lambda$.

1. *Tính lồi.* Hàm $(x, v) \mapsto f(x) + \frac{1}{2\lambda} \lVert x - v \rVert^2$ lồi đồng thời theo cả hai biến, và $M_{\lambda f}$ là cực tiểu của nó theo $x$. Áp dụng @prop:cvxf-partial-min.
2. *Gradient.* Cách chọn $x = p$ trong định nghĩa của $M_{\lambda f}(w)$ cho cận trên $M_{\lambda f}(w) \le M_{\lambda f}(v) + \langle g, w - v \rangle + \frac{1}{2\lambda} \lVert w - v \rVert^2$. Cùng cận đó với $v$ và $w$ đổi chỗ cho nhau, cùng với tính không giãn chặt của $I - \operatorname{prox}_{\lambda f}$ từ @eq:prox-firmly-sum, cho một cận dưới tương tự với dấu ngược lại. Vậy $M_{\lambda f}(w) - M_{\lambda f}(v) - \langle g, w - v \rangle = O(\lVert w - v \rVert^2)$, và $g$ là gradient.
3. *Hằng số và các điểm cực tiểu.* Ánh xạ $I - \operatorname{prox}_{\lambda f}$ không giãn, nên @eq:prox-envelope-gradient là $\frac{1}{\lambda}$-Lipschitz. Gradient triệt tiêu đúng tại các điểm bất động của toán tử, và theo @prop:prox-fixed-points đó là các điểm cực tiểu của $f$. Tại một điểm như vậy $M_{\lambda f}(v) = f(v)$.

Vậy ta có thể thay một hàm không trơn $f$ bằng một hàm trơn có cùng các điểm cực tiểu. Một bước gradient trên bao với bước $\lambda$ là $v - \lambda \nabla M_{\lambda f}(v) = \operatorname{prox}_{\lambda f}(v)$, tức là phương pháp điểm gần kề. Thống kê dùng bao của hàm giá trị tuyệt đối để khớp dữ liệu có các điểm ngoại lai.

::: proposition prop:prox-huber (Bao của hàm giá trị tuyệt đối)
Với $\lambda > 0$ bao Moreau của $f(x) = \lvert x \rvert$ là hàm Huber
$$ M_{\lambda f}(v) = \begin{cases} \dfrac{v^2}{2\lambda} , & \lvert v \rvert \le \lambda , \\[1ex] \lvert v \rvert - \dfrac{\lambda}{2} , & \lvert v \rvert > \lambda , \end{cases} $$ {#eq:prox-huber}
có đạo hàm là $\max(-1, \min(1, v/\lambda))$.
:::

::: proof
Thay $p = S_\lambda(v)$ từ @prop:prox-soft-thresholding vào @eq:prox-envelope. Nếu $\lvert v \rvert \le \lambda$ thì $p = 0$ và $M_{\lambda f}(v) = v^2/(2\lambda)$. Nếu $v > \lambda$ thì $p = v - \lambda$ và $M_{\lambda f}(v) = v - \lambda + \lambda^2/(2\lambda) = v - \lambda/2$, và trường hợp $v < -\lambda$ giống như vậy do tính đối xứng. Theo @eq:prox-envelope-gradient đạo hàm là $(v - S_\lambda(v))/\lambda$, bằng $v/\lambda$ trên $[-\lambda, \lambda]$ và bằng $\pm 1$ ở bên ngoài.
:::

::: lean prop:prox-huber
:::

Hàm Huber là bậc hai gần $0$ và tăng như $\lvert v \rvert$ ở xa. Nó thấp hơn $\lvert v \rvert$ nhiều nhất $\lambda/2$, đúng bằng độ chênh khi $\lvert v \rvert \ge \lambda$. @fig:prox-huber vẽ nó với ba giá trị của $\lambda$.

::: figure fig:prox-huber {fig=c4-prox-huber width=0.8}
Giá trị tuyệt đối $\lvert v \rvert$ (nét liền) và các bao Moreau của nó với $\lambda = \frac12$, $1$ và $2$. Mỗi bao là parabol $v^2/(2\lambda)$ trên $[-\lambda, \lambda]$ và đường thẳng $\lvert v \rvert - \lambda/2$ ở bên ngoài, nối với nhau tại các chấm $(\lambda, \lambda/2)$ với cùng độ dốc $1$. Một $\lambda$ lớn hơn cho một hàm trơn hơn, với hằng số gradient $1/\lambda$, và nằm xa hơn bên dưới $\lvert v \rvert$.
:::

## Phân tích Moreau

Các toán tử gần kề của $f$ và của hàm liên hợp $f^*$ của nó (@def:cvxf-conjugate) tách mỗi vectơ thành hai phần.

::: proposition prop:prox-moreau-decomposition (Phân tích Moreau) {lean="none: chứng minh cần dưới vi phân của hàm liên hợp, mà Mathlib không có"}
Cho $f$ chính thường, lồi và đóng. Khi đó với mọi $v \in \mathbb{R}^n$
$$ v = \operatorname{prox}_f(v) + \operatorname{prox}_{f^*}(v) . $$ {#eq:prox-moreau-decomposition}
:::

::: proof
Hàm liên hợp $f^*$ lồi và đóng (@sec:cvxf-conjugate), và nó chính thường theo bước đầu tiên của chứng minh @prop:prox-well-defined. Vậy $\operatorname{prox}_{f^*}$ được xác định. Cho $p = \operatorname{prox}_f(v)$ và $q = v - p$. Theo @prop:prox-characterization, $q \in \partial f(p)$. Theo @eq:cvxf-inverse-subgradient điều này tương đương với $p \in \partial f^*(q)$, tức là $v - q \in \partial f^*(q)$. Theo @prop:prox-characterization áp dụng cho $f^*$, điều này nói rằng $q = \operatorname{prox}_{f^*}(v)$.
:::

Với $f = \lvert x \rvert$ hàm liên hợp là hàm chỉ thị của $[-1, 1]$, nên phân tích có dạng $v = S_1(v) + \max(-1, \min(1, v))$: ngưỡng mềm cộng với phép chiếu lên $[-1, 1]$. Với một không gian con $V$, hàm liên hợp của $\iota_V$ là $\iota_{V^\perp}$, và phân tích là $v = P_V v + P_{V^\perp} v$, phân tích trực giao của đại số tuyến tính. Hàm liên hợp của một chuẩn là hàm chỉ thị của quả cầu đơn vị của chuẩn đối ngẫu, nên toán tử gần kề của một chuẩn là $v$ trừ đi một phép chiếu lên một quả cầu.

::: check chk:prox-moreau
Với $f(x) = \lvert x \rvert$ và $\lambda = 1$, tính $M_{\lambda f}(3)$, $M_{\lambda f}(0.5)$ và các đạo hàm tại đó bằng @eq:prox-envelope-gradient. Kiểm tra @eq:prox-moreau-decomposition tại $v = 3$ và $v = 0.5$. Rồi xác định ánh xạ nào trong các ánh xạ $x \mapsto 2x$, $x \mapsto -x$ và $x \mapsto \frac12 x$ trên $\mathbb{R}$ là không giãn và ánh xạ nào là không giãn chặt.
:::
