---
title: Các semimartingale liên tục
source: content/P6-stochastic-calculus/01-quadratic-variation/07-qvs-semimartingales.md
source_hash: "29d3e90d"
translator: agent
reviewed_by: ""
---

Một chuyển động Brown có độ trôi, $x + \sigma B_t + \mu t$, không phải là một martingale địa phương khi $\mu \ne 0$, nhưng nó là một martingale địa phương cộng với một quá trình có biến phân hữu hạn. Các tích phân của Chương 2 và nghiệm của các phương trình trong Chương 5 có cùng dạng này.

::: definition def:qvs-semimartingale (Semimartingale liên tục)
Một **semimartingale liên tục** là một quá trình có dạng
$$ X_t = X_0 + M_t + A_t , $$ {#eq:qvs-semimartingale}
trong đó $X_0$ là $\mathcal{F}_0$-đo được, $M$ là một martingale địa phương liên tục với $M_0 = 0$, và $A$ là một quá trình có biến phân hữu hạn với $A_0 = 0$.
:::

::: proposition prop:qvs-unique-decomposition (Phân tích này là duy nhất)
Nếu $X_0 + M + A = X_0 + M' + A'$ là hai phân tích như trong @eq:qvs-semimartingale, thì $M = M'$ và $A = A'$.
:::

::: proof
Quá trình $M - M' = A' - A$ là một martingale địa phương liên tục, và là một quá trình có biến phân hữu hạn, có giá trị $0$ tại thời điểm $0$. Theo @thm:qvs-fv-constant nó bằng $0$.
:::

Vậy $M$ và $A$ được xác định bởi $X$, và chúng được gọi là phần martingale địa phương và phần có biến phân hữu hạn của $X$. Với hai semimartingale liên tục $X = X_0 + M + A$ và $Y = Y_0 + N + C$, đặt
$$ \langle X \rangle = \langle M \rangle , \qquad \langle X, Y \rangle = \langle M, N \rangle . $$ {#eq:qvs-semimartingale-bracket}
Định lý tiếp theo cho thấy chúng vẫn là các giới hạn của các tổng dọc theo các phân hoạch, nên các phần có biến phân hữu hạn không để lại dấu vết nào trong đó.

::: theorem thm:qvs-semimartingale-bracket (Móc của một semimartingale)
Cho $X = X_0 + M + A$ và $Y = Y_0 + N + C$ là các semimartingale liên tục, cho $t > 0$, và cho $\pi_n$ là các phân hoạch của $[0, t]$ có đường kính dần tới $0$. Khi đó
$$ \sup_{s \le t} \Big\lvert \sum_k \big( X_{t_k \wedge s} - X_{t_{k-1} \wedge s} \big) \big( Y_{t_k \wedge s} - Y_{t_{k-1} \wedge s} \big) - \langle X, Y \rangle_s \Big\rvert \to 0 $$
theo xác suất, trong đó tổng lấy dọc theo $\pi_n$. Nói riêng, $Q_s(X, \pi_n) \to \langle X \rangle_s$ đều theo $s \le t$, theo xác suất.
:::

::: proof
Với một quá trình $Z$, viết $\Delta_k Z = Z_{t_k \wedge s} - Z_{t_{k-1} \wedge s}$. Khi đó $\Delta_k X \, \Delta_k Y$ là tổng của $\Delta_k M \, \Delta_k N$ và ba số hạng chéo $\Delta_k M \, \Delta_k C$, $\Delta_k A \, \Delta_k N$ và $\Delta_k A \, \Delta_k C$. Theo phần 2 của @prop:qvs-covariation-properties, các tổng của $\Delta_k M \, \Delta_k N$ dần tới $\langle M, N \rangle_s = \langle X, Y \rangle_s$, đều theo $s \le t$, theo xác suất. Với số hạng chéo chứa $M$ và $C$, cho $V$ là quá trình biến phân của $C$. Với mọi $s \le t$,
$$ \Big\lvert \sum_k \Delta_k M \, \Delta_k C \Big\rvert \le \max_k \lvert \Delta_k M \rvert \sum_k \lvert \Delta_k C \rvert \le w(\lvert \pi_n \rvert) \, V_t , $$
trong đó $w(\delta)$ là độ thay đổi lớn nhất của quỹ đạo của $M$ giữa hai thời điểm trong $[0, t]$ cách nhau không quá $\delta$. Quỹ đạo liên tục đều trên $[0, t]$, nên $w(\lvert \pi_n \rvert) \to 0$, và cận này dần tới $0$ với mọi $\omega$. Hai số hạng chéo còn lại có cùng cận như vậy, với $A$ hoặc với $N$ trong giá trị lớn nhất. Một tổng của các số hạng dần tới $0$ đều theo xác suất cũng dần tới $0$ như thế. Với $Y = X$, các tổng là $Q_s(X, \pi_n)$.
:::

Một quá trình có biến phân hữu hạn là một semimartingale liên tục với $M = 0$, nên móc của nó bằng $0$. Do đó các tổng bình phương của một quỹ đạo có biến phân hữu hạn dần tới $0$, như với các hàm trơn trong @sec:qvs-opening. Theo @cor:qvs-bracket-zero, một semimartingale liên tục với $\langle X \rangle = 0$ là một quá trình có biến phân hữu hạn cộng với $X_0$.

::: example ex:qvs-semimartingale-examples (Độ trôi, và bình phương của các martingale)
1. Cho $X_t = x + \sigma B_t + \mu t$. Các phần của nó là $M = \sigma B$ và $A_t = \mu t$, và theo @exr:qvs-scaling, $\langle X \rangle_t = \sigma^2 \langle B \rangle_t = \sigma^2 t$. Vậy các tổng bình phương trên một quỹ đạo trên $[0, t]$ cho $\sigma^2$ ở giới hạn, còn độ trôi $\mu$ không để lại dấu vết nào trong đó.
2. Cho $M$ là một martingale địa phương liên tục. Theo @thm:qvs-bracket,
$$ M^2 = M_0^2 + \big( M^2 - \langle M \rangle - M_0^2 \big) + \langle M \rangle $$
là một semimartingale liên tục, với phần martingale địa phương $M^2 - \langle M \rangle - M_0^2$ và phần có biến phân hữu hạn $\langle M \rangle$. Với $M = B$, đây là $B_t^2 = (B_t^2 - t) + t$. Tương tự, @prop:qvs-covariation-properties làm cho $MN$ thành một semimartingale liên tục với phần có biến phân hữu hạn $\langle M, N \rangle$.
:::

@fig:qvs-semimartingale cho thấy trường hợp thứ hai với $M = B$.

::: figure fig:qvs-semimartingale {fig=p6-qvs-semimartingale width=0.95}
Một quỹ đạo của semimartingale $X_t = B_t^2$ trên $[0, 2]$ (nét liền), phần martingale địa phương của nó $M_t = B_t^2 - t$ (nét đứt) và phần có biến phân hữu hạn của nó $A_t = t$ (nét chấm). Tại mỗi thời điểm $X = M + A$.
:::

::: check chk:qvs-semimartingales
1. Hãy tìm hai phần và móc của $X_t = 2 + 3B_t - t^2$.
2. Cho $X$ là một semimartingale liên tục với $X_0 = 0$ và $\langle X \rangle_t = 0$ với mọi $t$. Phần martingale địa phương của nó là gì?
:::
