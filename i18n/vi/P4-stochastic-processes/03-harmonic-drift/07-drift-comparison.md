---
title: Mômen qua độ trôi
source: content/P4-stochastic-processes/03-harmonic-drift/07-drift-comparison.md
source_hash: "d381bd39"
translator: agent
reviewed_by: ""
---

Tính hồi quy dương nói rằng hàng đợi có một phân phối dừng $\pi$ khi $\rho < 1$. Dưới $\pi$, trung bình hàng chờ dài bao nhiêu? Một điều kiện độ trôi với một hàm $g$ thay cho hằng số $\varepsilon$ trả lời những câu hỏi như vậy.

::: theorem thm:drift-comparison (Định lý so sánh) {lean="none: chứng minh cần các giới hạn Cesàro từ định lý ergodic cho xích Markov, mà Lean chưa có"}
Cho $P$ tối giản và hồi quy dương với phân phối dừng $\pi$. Cho $V, g, s : S \to [0, \infty)$ với $s$ bị chặn, và giả sử
$$ PV \le V - g + s \quad \text{trên } S . $$ {#eq:drift-comparison}
Khi đó $\pi(g) \le \pi(s)$. Nói riêng, nếu $PV \le V - g + b \mathbf{1}_F$ với một tập $F \subseteq S$ và một số $b \ge 0$ thì $\pi(g) \le b \, \pi(F)$.
:::

::: proof
Kế hoạch: lấy tổng bất đẳng thức dọc theo quỹ đạo, chia cho thời gian, rồi cho thời gian tăng lên.

Ta áp dụng $P^k$ vào @eq:drift-comparison và được $P^{k+1} V + P^k g \le P^k V + P^k s$. Theo quy nạp, tất cả các hàm này đều hữu hạn. Ta lấy tổng theo $k < n$, và bỏ đi $P^n V \ge 0$:
$$ \sum_{k=0}^{n-1} P^k g(x) \le V(x) + \sum_{k=0}^{n-1} P^k s(x) . $$ {#eq:drift-summed}
Cố định $x$ và một số $M$, rồi chia cho $n$. Theo @thm:cmc-ergodic, các trung bình theo thời gian của các hàm bị chặn $g \wedge M$ và $s$ tiến đến $\pi(g \wedge M)$ và $\pi(s)$ hầu chắc chắn. Theo định lý hội tụ bị trội, điều tương tự đúng cho các trung bình của chúng dưới $\mathbb{P}_x$. Vậy $\pi(g \wedge M) \le \pi(s)$, vì $V(x)/n \to 0$. Cho $M \to \infty$.
:::

Có vẻ ngắn hơn nếu ta lấy tổng @eq:drift-comparison theo $\pi$ rồi giản ước $\pi(PV) = \pi(V)$. Điều này chỉ được phép nếu $\pi(V) < \infty$. Khi đã biết điều đó và @eq:drift-comparison là một đẳng thức, cách ngắn cho $\pi(g) = \pi(s)$.

::: example ex:drift-mean-queue (Độ dài trung bình của hàng chờ)
Cho $\rho < 1$ trong @eq:drift-queue, và đặt $V(x) = x^2$. Một biến Poisson $A$ với trung bình $\rho$ có $\mathbb{E}[A^2] = \rho + \rho^2$ và $\mathbb{E}[(A - 1)^2] = 1 - \rho + \rho^2$. Vậy
$$ PV(x) - V(x) = -2 (1 - \rho) x + 1 - \rho + \rho^2 \ (x \ge 1) , \qquad PV(0) - V(0) = \rho + \rho^2 . $$ {#eq:drift-queue-square}
Đây là @eq:drift-comparison với $g(x) = 2(1 - \rho) x$ và hàm bị chặn $s$ có $s(0) = \rho + \rho^2$ và $s(x) = 1 - \rho + \rho^2$ với $x \ge 1$. Theo @eq:drift-queue-empty, $\pi(0) = 1 - \rho$. Vậy
$$ \pi(s) = (1 - \rho)(\rho + \rho^2) + \rho (1 - \rho + \rho^2) = \rho (2 - \rho) , \qquad \sum_x x \, \pi(x) \le \frac{\rho (2 - \rho)}{2 (1 - \rho)} . $$ {#eq:drift-mean-queue}
Với $\rho = 0.8$, cận là $2.4$, với $\rho = 0.9$ nó là $4.95$, và với $\rho = 0.99$ nó xấp xỉ $50$. @exr:drift-general-arrivals cho thấy cận này chính là trung bình chính xác, kể cả với các phân phối khác của số khách đến. Phương sai của số khách đến có mặt trong cận, dù nó không đóng vai trò gì trong thời gian trung bình để hàng chờ trống.
:::

## Độ trôi hình học

Với hàng đợi, độ trôi của $V(x) = x$ là một hằng số. Với $V(x) = z^x$, $z > 1$, nó là một bội của chính $V$: với $x \ge 1$,
$$ PV(x) = \lambda V(x) , \qquad \lambda = \mathbb{E}\big[z^{A - 1}\big] = \frac{e^{\rho (z - 1)}}{z} . $$ {#eq:drift-queue-geometric}
Đại lượng này nhỏ nhất tại $z = 1/\rho$, ở đó $\lambda = \rho \, e^{1 - \rho}$. Vì $e^u > 1 + u$ với $u \ne 0$, ta có $e^{\rho - 1} > \rho$, và do đó $\lambda < 1$ khi $\rho < 1$. Với $\rho = 0.8$, nó xấp xỉ $0.977$.

Cho $V \ge 1$ thỏa mãn $PV \le \lambda V$ ngoài một tập $F$, với $0 < \lambda < 1$. Khi đó $\lambda^{-(n \wedge \tau_F)} V(X_{n \wedge \tau_F})$ là một martingale trên không âm, theo chứng minh của @lem:drift-supermartingale. Trung bình của nó không vượt quá $V(x)$, và $V \ge 1$. Cho $n \to \infty$, dùng bổ đề Fatou:
$$ \mathbb{E}_x\big[\lambda^{-\tau_F}\big] \le V(x) , \qquad \text{nên} \quad \mathbb{P}_x(\tau_F \ge n) \le V(x) \lambda^n . $$ {#eq:drift-exponential-moment}
Vậy thời gian để đến $F$ có đuôi mũ. Nếu độ trôi thuộc loại này thì xích cũng hội tụ về phân phối dừng của nó với tốc độ hình học.

::: proposition prop:drift-geometric (Độ trôi hình học, phát biểu không chứng minh) {lean="none: định lý ergodic hình học không có trong Mathlib"}
Cho $P$ tối giản và không tuần hoàn. Cho $F$ hữu hạn, $V : S \to [1, \infty)$, $0 < \lambda < 1$ và $b < \infty$ với
$$ PV \le \lambda V + b \mathbf{1}_F \quad \text{trên } S . $$ {#eq:drift-geometric}
Khi đó $P$ hồi quy dương, và có các hằng số $C < \infty$ và $r < 1$ với
$$ \sum_{y \in S} |P^n(x, y) - \pi(y)| \, V(y) \le C \, V(x) \, r^n \quad \text{với mọi } x \in S , \ n \ge 0 . $$ {#eq:drift-geometric-rate}
:::

Khẳng định thứ nhất suy ra từ @thm:drift-foster với $\varepsilon = 1 - \lambda$: ngoài $F$ ta có $PV \le V - (1 - \lambda) V \le V - \varepsilon$, vì $V \ge 1$. Một chứng minh cho tốc độ @eq:drift-geometric-rate ghép cặp hai bản sao của xích, chúng có thể gặp nhau khi cả hai đều ở trong $F$. Ta không chứng minh điều đó ở đây. Meyn và Tweedie chứng minh một định lý như vậy cho các không gian trạng thái tổng quát [@meyn2009, Theorem 15.0.1]. Hàng đợi với $\rho < 1$ không tuần hoàn, vì $P(0, 0) = e^{-\rho} > 0$, nên phân phối của nó hội tụ về $\pi$ với tốc độ hình học.

::: check chk:drift-comparison
1. Hãy áp dụng @thm:drift-comparison cho hàng đợi với $V(x) = x$ và $g = (1 - \rho) \mathbf{1}_{\{x \ge 1\}}$. Định lý cho biết gì về $\pi(0)$?
2. Với $\rho = 0.5$, hãy tìm cận của @eq:drift-mean-queue.
3. Với $\rho = 0.8$ và một hàng chờ gồm $10$ khách hàng, hãy dùng @eq:drift-exponential-moment để chặn xác suất hàng chờ chưa trống lần nào trong $300$ bước đầu tiên.
:::
