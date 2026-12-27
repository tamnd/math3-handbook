---
title: "Định lý Basu"
source: content/P7-mathematical-statistics/01-models-sufficiency/07-smod-basu.md
source_hash: "7e64b864"
translator: agent
reviewed_by: ""
---

Một thống kê có phân phối không phụ thuộc vào $\theta$ có độc lập với một thống kê đủ không? Khi thống kê đủ này là đầy đủ bị chặn thì có.

::: definition def:smod-ancillary (Thống kê phụ trợ)
Một **thống kê phụ trợ** (ancillary) là một thống kê $V$, nhận giá trị trong một không gian đo được bất kỳ, có phân phối dưới $P_\theta$ như nhau với mọi $\theta \in \Theta$.
:::

::: theorem thm:smod-basu (Basu) {lean="none: Mathlib không có thống kê đủ"}
Cho $T$ là đủ và đầy đủ bị chặn cho một mô hình, và cho $V$ là phụ trợ. Khi đó $T$ và $V$ độc lập dưới mọi $P_\theta$.
:::

::: proof
Cho $\kappa$ là hạch của $T$, cho $D$ là một tập đo được các giá trị của $V$, và đặt $q = P_\theta(V \in D)$, là cùng một số với mọi $\theta$. Hàm $g(t) = \kappa(t, \{x : V(x) \in D\}) - q$ bị chặn và đo được, và @eq:smod-sufficient với $C = \mathcal{T}$ cho
$$ E_\theta \, g(T) = P_\theta(V \in D) - q = 0 \qquad \text{với mọi } \theta . $$
Vậy $g(T) = 0$ hầu chắc chắn. Với mọi tập đo được $C \subseteq \mathcal{T}$ ta được
$$ \begin{aligned} P_\theta(V \in D, \, T \in C) &= \int_C \kappa(t, \{V \in D\}) \, P_\theta^T(dt) \\ &= q \, P_\theta(T \in C) = P_\theta(V \in D) \, P_\theta(T \in C) . \end{aligned} $$
:::

Đây là **định lý Basu**.

::: example ex:smod-basu-normal (Trung bình và phương sai của một mẫu chuẩn)
Cố định $\sigma$. Với một mẫu từ $N(m, \sigma^2)$ có $m$ chưa biết, trung bình $\bar X$ là đủ và đầy đủ theo @thm:smod-full-rank-complete. Tổng $\sum_i (X_i - \bar X)^2$ không thay đổi nếu ta cộng $m$ vào mọi giá trị, nên nó là phụ trợ. Theo định lý Basu, nó độc lập với $\bar X$. Điều này đúng với mỗi $\sigma$, nên nó đúng với mọi phân phối chuẩn. P2 chứng minh điều đó bằng một ma trận trực giao (@thm:sdist-normal-sample).
:::

::: example ex:smod-basu-share (Tỉ phần của một giá trị)
Cho $X_1, \ldots, X_n$ là một mẫu từ phân phối mũ với cường độ $b$ chưa biết. Tổng $S$ là đủ và đầy đủ. Tỉ phần $V = X_1/S$ không thay đổi nếu mọi giá trị được nhân với một hằng số, nên nó là phụ trợ, và nó độc lập với $S$. Từ $X_1 = V S$ ta được $E X_1^2 = E V^2 \cdot E S^2$. Ở đây $E X_1^2 = 2/b^2$ và $E S^2 = \operatorname{Var} S + (E S)^2 = n(n + 1)/b^2$. Vậy
$$ E \Big( \frac{X_1}{X_1 + \cdots + X_n} \Big)^2 = \frac{2}{n(n + 1)} . $$ {#eq:smod-share}
Với $n = 5$, số này là $\frac{1}{15}$.
:::

@fig:smod-basu so sánh mô hình này với một mô hình mà trong đó tổng không đủ.

::: figure fig:smod-basu {fig=p7-smod-basu width=0.9 panels=2}
Tổng $s = x_1 + x_2$ và tỉ phần $x_1/s$ của $400$ mẫu cỡ $2$. (a) Phân phối mũ với trung bình $1$: tỉ phần rải ra như nhau ở mọi tổng. Hình con này cho thấy $396$ mẫu có $s < 6$. (b) Phân phối đều trên $(0, 1)$, thuộc họ các phân phối đều trên $(0, \theta)$: một tổng gần $2$ buộc tỉ phần gần $\frac12$. Ở đây tổng không đủ.
:::

## Khi không có thống kê đầy đủ nào

Với các phân phối đều trên $(\theta - \frac12, \theta + \frac12)$ và $n \ge 2$, cặp $(X_{(1)}, X_{(n)})$ là cực tiểu và không đầy đủ bị chặn, vì khoảng biến thiên $R$ của nó là phụ trợ.

::: example ex:smod-range (Khoảng biến thiên cho biết ước lượng chính xác đến đâu)
Ước lượng $\theta$ bằng điểm giữa $M = \frac12 (X_{(1)} + X_{(n)})$ của khoảng biến thiên. Cặp $(X_{(1)}, X_{(n)})$ có mật độ $n(n - 1)(x_{(n)} - x_{(1)})^{n-2}$ trên tam giác $\theta - \frac12 < x_{(1)} < x_{(n)} < \theta + \frac12$. Mật độ chỉ phụ thuộc vào khoảng biến thiên. Vậy khi biết $R = r$, điểm giữa có phân phối đều trên khoảng $\theta \pm \frac{1 - r}{2}$. Do đó
$$ \begin{aligned} P_\theta\big( \lvert M - \theta \rvert \le 0.475 (1 - r) \mid R = r \big) &= 0.95 , \\ P_\theta( \lvert M - \theta \rvert > w ) &= (1 - 2w)^n . \end{aligned} $$ {#eq:smod-range}
Công thức thứ hai, với $0 \le w \le \frac12$, bỏ qua khoảng biến thiên. Với $n = 5$, nó cho nửa độ rộng $w = 0.225$ của một khoảng ứng với $95$ phần trăm. Khi biết khoảng biến thiên, nửa độ rộng là $0.095$ với $r = 0.8$ và $0.333$ với $r = 0.3$. Kỳ vọng của $R$ là $\frac{n-1}{n+1} = \frac23$, nên nửa độ rộng trung bình là $\frac{0.475}{3} = 0.158$.

Cả hai phương pháp đều đúng với $95$ phần trăm số mẫu. Nhưng $M \pm 0.225$ đúng trong mọi mẫu có $r = 0.8$, và chỉ đúng trong $64$ phần trăm các mẫu có $r = 0.3$. @fig:smod-range cho thấy hai mẫu như vậy.
:::

::: figure fig:smod-range {fig=p7-smod-range width=0.85 panels=2}
Hàm hợp lý của họ phân phối đều với hai mẫu cỡ $5$ có điểm giữa $0$. Các vạch trên trục là mẫu. (a) Với khoảng biến thiên $0.3$, mọi $\theta$ có $\lvert \theta \rvert < 0.35$ đều có thể. (b) Với khoảng biến thiên $0.8$, chỉ những $\theta$ có $\lvert \theta \rvert < 0.1$ là có thể.
:::

::: check chk:smod-basu
1. Với một mẫu từ phân phối đều trên $(0, \theta)$, $\theta > 0$, hãy dùng định lý Basu để chứng minh rằng $X_{(n)}$ và $X_{(1)}/X_{(n)}$ độc lập. Hãy dùng việc giá trị lớn nhất là đầy đủ.
2. Một hằng số là phụ trợ. Có thống kê thực nào khác độc lập với mọi thống kê không?
3. Với $n = 5$ và $r = 0.5$, $M \pm 0.225$ chứa $\theta$ với tần suất bao nhiêu?
:::
