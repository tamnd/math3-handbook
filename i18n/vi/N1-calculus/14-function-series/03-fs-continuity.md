---
title: Giới hạn đều của các hàm liên tục
source: content/N1-calculus/14-function-series/03-fs-continuity.md
source_hash: "838d178b"
translator: agent
reviewed_by: ""
---

Các lũy thừa $x^n$ liên tục trên $[0, 1]$, còn giới hạn điểm của chúng thì không. Theo @ex:fs-uniform, sự hội tụ ở đó không đều. Đây không phải chuyện ngẫu nhiên: một giới hạn đều không thể có bước nhảy, vì gần bước nhảy, một hàm $f_n$ nào đó sẽ phải nhảy theo, trong khi $f_n$ liên tục.

::: theorem thm:uniform-limit-continuous (Giới hạn đều của các hàm liên tục)
Cho $f_n \to f$ đều trên $D$, và cho mỗi $f_n$ liên tục tại $a \in D$. Khi đó $f$ liên tục tại $a$. Nói riêng, giới hạn đều của các hàm liên tục trên $D$ là hàm liên tục trên $D$.
:::

::: proof
Cho $\varepsilon > 0$. Chọn $n$ sao cho $|f_n(x) - f(x)| < \varepsilon/3$ với mọi $x \in D$. Vì $f_n$ liên tục tại $a$ (@def:continuous-at), có một $\delta > 0$ sao cho $|f_n(x) - f_n(a)| < \varepsilon/3$ với mọi $x \in D$ thỏa $|x - a| < \delta$. Với những $x$ như vậy,
$$ |f(x) - f(a)| \le |f(x) - f_n(x)| + |f_n(x) - f_n(a)| + |f_n(a) - f(a)| < \tfrac{\varepsilon}{3} + \tfrac{\varepsilon}{3} + \tfrac{\varepsilon}{3} = \varepsilon . $$
:::

::: lean thm:uniform-limit-continuous
:::

Chứng minh dùng một hàm $f_n$ gần $f$ tại $x$ và tại $a$ cùng lúc. Hội tụ điểm cho một $n$ ứng với $x$ và có thể một $n$ khác ứng với $a$, và bước này thất bại. Theo cách nói của @eq:fs-two-orders, hội tụ đều cho phép ta đổi thứ tự của $\lim_{x \to a}$ và $\lim_{n \to \infty}$: cả hai thứ tự đều cho $f(a)$.

::: corollary cor:fs-jump-not-uniform (Một cách nhận biết hội tụ không đều)
Nếu các hàm liên tục $f_n$ trên $D$ hội tụ điểm về một hàm không liên tục trên $D$, thì sự hội tụ không đều.
:::

::: proof
Nếu sự hội tụ là đều, giới hạn sẽ liên tục theo @thm:uniform-limit-continuous.
:::

::: lean cor:fs-jump-not-uniform
:::

Chẳng hạn, $f_n(x) = 1/(1 + nx^2)$ trên $[-1, 1]$ dần tới 1 tại 0 và dần tới 0 tại các điểm khác, nên sự hội tụ không đều. Mệnh đề đảo của hệ quả này sai. Các bướu $h_n$ của @ex:fs-uniform liên tục, có giới hạn liên tục là 0, nhưng sự hội tụ không đều.

Thêm một điều kiện thì mệnh đề đảo đúng trên một khoảng đóng bị chặn: dãy phải đơn điệu tại mỗi điểm. Ví dụ, ta định nghĩa các đa thức
$$ p_0(x) = 0 , \qquad p_{n+1}(x) = p_n(x) + \tfrac12\big(x - p_n(x)^2\big) . $$ {#eq:fs-sqrt-iteration}
Vậy $p_1(x) = x/2$ và $p_2(x) = x - x^2/8$. Ta khẳng định rằng $0 \le p_n(x) \le p_{n+1}(x) \le \sqrt x$ với $x \in [0, 1]$. Giả sử $0 \le p_n(x) \le \sqrt x$. Khi đó $x - p_n(x)^2 \ge 0$, nên $p_{n+1}(x) \ge p_n(x)$, và
$$ \sqrt x - p_{n+1}(x) = \big(\sqrt x - p_n(x)\big)\Big(1 - \tfrac12\big(\sqrt x + p_n(x)\big)\Big) \ge 0 , $$
vì $\sqrt x + p_n(x) \le 2$. Quy nạp từ $p_0 = 0$ cho khẳng định trên. Tại mỗi $x$, dãy tăng và bị chặn, nên theo @thm:monotone-convergence nó có giới hạn $L \ge 0$, và @eq:fs-sqrt-iteration cho $L = L + \tfrac12(x - L^2)$, nên $L = \sqrt x$. Sự hội tụ là đơn điệu, và giới hạn $\sqrt x$ liên tục. @fig:fs-dini minh họa điều này, cùng với các bướu $h_n$, là những hàm không đơn điệu theo $n$.

::: figure fig:fs-dini {fig=n1-dini width=1}
(a) Các đa thức $p_1$, $p_2$, $p_4$ và $p_8$ của @eq:fs-sqrt-iteration nằm dưới $\sqrt x$ (nét liền màu xám). Tại mỗi điểm, chúng tăng theo $n$. Các sai số lớn nhất trên $[0, 1]$ là $0.5$, $0.2590$, $0.1336$ và $0.0681$, nên sự hội tụ là đều. (b) Các bướu $h_n(x) = nx/(1 + n^2x^2)$ với $n = 2$, $5$ và $20$. Mỗi bướu có đỉnh cao $\tfrac12$ tại $1/n$. Chúng dần tới 0 tại mỗi điểm, nhưng không đơn điệu, và không đều.
:::

::: proposition prop:fs-dini (Định lý Dini)
Cho $f_n$ và $f$ liên tục trên $[a, b]$, với $f_n(x) \le f_{n+1}(x)$ với mọi $n$ và mọi $x \in [a, b]$, và $f_n \to f$ theo từng điểm trên $[a, b]$. Khi đó $f_n \to f$ đều trên $[a, b]$. Kết luận vẫn đúng khi $f_n(x) \ge f_{n+1}(x)$ với mọi $n$ và $x$.
:::

::: proof
Đặt $g_n = f - f_n$. Mỗi $g_n$ liên tục, $g_n \ge g_{n+1}$, và $g_n(x) \to 0$ tại mỗi $x$. Ngoài ra $g_n \ge 0$: với $m \ge n$ ta có $f_n(x) \le f_m(x)$, và @prop:limit-preserves-le với $m \to \infty$ cho $f_n(x) \le f(x)$. Theo @thm:extreme-value, mỗi $g_n$ có giá trị lớn nhất $M_n = \lVert g_n \rVert$ tại một điểm $x_n \in [a, b]$ nào đó. Dãy $(M_n)$ giảm, vì $g_{n+1} \le g_n$, và bị chặn dưới bởi 0. Giả sử $M_n \not\to 0$. Khi đó có một $\varepsilon > 0$ với $M_n \ge \varepsilon$ với mọi $n$. Theo @thm:bolzano-weierstrass, có một dãy con $(x_{n_k})$ hội tụ về một điểm $c$ nào đó, và $c \in [a, b]$ theo @prop:limit-preserves-le. Cố định $m$. Với mọi $k$ thỏa $n_k \ge m$,
$$ g_m(x_{n_k}) \ge g_{n_k}(x_{n_k}) = M_{n_k} \ge \varepsilon . $$
Cho $k \to \infty$. Vì $g_m$ liên tục, $g_m(x_{n_k}) \to g_m(c)$ theo @cor:cont-sequential, nên $g_m(c) \ge \varepsilon$. Điều này đúng với mọi $m$, mâu thuẫn với $g_m(c) \to 0$. Do đó $M_n \to 0$, và sự hội tụ là đều theo @prop:fs-uniform-norm. Với một dãy giảm, ta áp dụng điều trên cho $-f_n$.
:::

::: lean prop:fs-dini
:::

Vậy $p_n \to \sqrt x$ đều trên $[0, 1]$. Điều này có một hệ quả dùng về sau. Với $t \in [-1, 1]$ ta có $t^2 \in [0, 1]$, nên các đa thức $q_n(t) = p_n(t^2)$ thỏa $\lVert q_n - |t| \rVert_{[-1, 1]} = \lVert p_n - \sqrt x \rVert_{[0, 1]} \to 0$. Hàm $|t|$, có một điểm góc, là giới hạn đều của các đa thức. @sec:fs-approximation chứng minh điều này cho mọi hàm liên tục.

::: pitfall pit:fs-dini-hypotheses
Mỗi giả thiết của @prop:fs-dini đều cần thiết. Các lũy thừa $x^n$ trên $[0, 1]$ giảm tại mỗi điểm, nhưng giới hạn không liên tục. Trên $[0, 1)$, cũng các lũy thừa đó giảm về giới hạn liên tục 0, nhưng khoảng không đóng, và sự hội tụ không đều. Các bướu $h_n$ trên $[0, 1]$ có giới hạn liên tục trên một khoảng đóng, nhưng chúng không đơn điệu theo $n$: $h_5(0.1) > h_2(0.1)$ và $h_5(0.5) < h_2(0.5)$.
:::

::: check chk:fs-continuity
1. Một dãy hàm liên tục trên $[0, 1]$ có thể hội tụ đều về hàm bằng 0 trên $[0, \tfrac12)$ và bằng 1 trên $[\tfrac12, 1]$ không?
2. Dãy $\dfrac{x^n}{1 + x^n}$ có hội tụ đều trên $[0, 1]$ không?
3. Dùng @prop:fs-dini để chỉ ra rằng $f_n(x) = x/n$ dần tới 0 đều trên $[0, 1]$, và tính $\lVert f_n \rVert_{[0, 1]}$.
:::
