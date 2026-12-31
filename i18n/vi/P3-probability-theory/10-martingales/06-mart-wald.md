---
title: Các đẳng thức Wald và thời điểm thoát
source: content/P3-probability-theory/10-martingales/06-mart-wald.md
source_hash: "0fc7f5a6"
translator: agent
reviewed_by: ""
---

P1, @thm:wald-identity đã tìm kỳ vọng của một tổng có số số hạng ngẫu nhiên, độc lập với các số hạng. Trong một trò chơi, số ván phụ thuộc vào kết quả. Định lý dừng tùy chọn cho các đẳng thức Wald với những thời điểm như vậy.

Trong mục này, $\xi_1, \xi_2, \ldots$ độc lập cùng phân phối và khả tích, $S_n = \xi_1 + \cdots + \xi_n$, và mỗi $\xi_n$ là $\mathcal{F}_n$-đo được và độc lập với $\mathcal{F}_{n-1}$.

::: theorem thm:mart-wald (Các đẳng thức Wald) {lean="none: thư viện này chưa chứng minh phép dừng tùy chọn với tổng các giá trị tuyệt đối của các bước làm cận"}
Cho $\tau$ là một thời điểm dừng với $\mathbb{E}[\tau] < \infty$.

1. $S_\tau$ khả tích và $\mathbb{E}[S_\tau] = \mathbb{E}[\xi_1] \, \mathbb{E}[\tau]$.
2. Nếu thêm $\mathbb{E}[\xi_1] = 0$ và $\operatorname{Var}(\xi_1) = \sigma^2 < \infty$ thì $\mathbb{E}[S_\tau^2] = \sigma^2 \, \mathbb{E}[\tau]$.
:::

::: proof
1. Đặt $\mu = \mathbb{E}[\xi_1]$. Biến cố $\{\tau \ge i\}$ thuộc $\mathcal{F}_{i-1}$, nên $\xi_i$ độc lập với nó. @prop:pexp-random-sum cho các số hạng $\lvert \xi_i \rvert$ cho
$$ \mathbb{E}[W] = \mathbb{E}\lvert \xi_1 \rvert \, \mathbb{E}[\tau] < \infty , \qquad W = \sum_{i=1}^{\tau} \lvert \xi_i \rvert . $$
$S_n - n\mu$ là một martingale (@prop:mart-examples, phần 1, chứng minh của nó chỉ dùng việc $\xi_{n+1}$ độc lập với $\mathcal{F}_n$), và phần 1 của @thm:mart-optional-stopping tại thời điểm bị chặn $\tau \wedge n$ cho $\mathbb{E}[S_{\tau \wedge n}] = \mu \, \mathbb{E}[\tau \wedge n]$. Khi $n \to \infty$, $S_{\tau \wedge n} \to S_\tau$ với $\lvert S_{\tau \wedge n} \rvert \le W$, và $\tau \wedge n \uparrow \tau$. Định lý hội tụ bị trội ở vế trái và định lý hội tụ đơn điệu ở vế phải cho đẳng thức.

2. Bây giờ $S_n^2 - n\sigma^2$ là một martingale (phần 2 của @prop:mart-examples, với cùng nhận xét), nên $\mathbb{E}[S_{\tau \wedge n}^2] = \sigma^2 \, \mathbb{E}[\tau \wedge n]$. Đặt $D_k = \xi_k \mathbf{1}\{\tau \ge k\}$, khi đó $S_{\tau \wedge n} = \sum_{k \le n} D_k$. Với $j < k$, biến $D_j \mathbf{1}\{\tau \ge k\}$ thuộc $L^2$ và $\mathcal{F}_{k-1}$-đo được, còn $\xi_k$ độc lập với $\mathcal{F}_{k-1}$ và có kỳ vọng $0$. Vậy $\mathbb{E}[D_j D_k] = 0$, và với $m < n$,
$$ \mathbb{E}\big[(S_{\tau \wedge n} - S_{\tau \wedge m})^2\big] = \sum_{k=m+1}^n \mathbb{E}[D_k^2] = \sigma^2 \sum_{k=m+1}^n \mathbb{P}(\tau \ge k) . $$
Chuỗi $\sum_k \mathbb{P}(\tau \ge k) = \mathbb{E}[\tau]$ hội tụ, nên $(S_{\tau \wedge n})$ là một dãy Cauchy trong $L^2$. Giới hạn của nó trong $L^2$ trùng với giới hạn $S_\tau$ hầu chắc chắn của nó, nên $\mathbb{E}[S_{\tau \wedge n}^2] \to \mathbb{E}[S_\tau^2]$. Định lý hội tụ đơn điệu ở vế phải kết thúc chứng minh.
:::

Cho $\tau$ là thời điểm đầu tiên bước ngẫu nhiên công bằng đạt tới $1$. Nếu $\mathbb{E}[\tau]$ hữu hạn thì đẳng thức thứ nhất sẽ cho $1 = \mathbb{E}[S_\tau] = 0$. Vậy $\mathbb{E}[\tau] = \infty$, dù $\tau < \infty$ hầu chắc chắn.

## Thời điểm thoát

Với các bước $\pm 1$, @prop:mart-gambler-ruin cho thời gian trung bình $i(N - i)$ để rời khỏi $(0, N)$. Với các bước khác, bước ngẫu nhiên nhảy qua đầu mút với một phần vượt quá chưa biết. Đẳng thức Wald thứ hai vẫn cho các cận.

::: proposition prop:mart-exit-time (Thời điểm thoát trung bình) {lean="none: chứng minh cần đẳng thức thứ hai của Wald, mà thư viện này chưa chứng minh"}
Cho $\mathbb{E}[\xi_1] = 0$, $\operatorname{Var}(\xi_1) = \sigma^2 > 0$ và $\lvert \xi_1 \rvert \le c$. Với $a, b > 0$, đặt $\tau = \min\{n : S_n \notin (-a, b)\}$. Khi đó $\mathbb{E}[\tau] < \infty$ và
$$ \frac{ab}{\sigma^2} \le \mathbb{E}[\tau] \le \frac{(a + c)(b + c)}{\sigma^2} . $$
:::

::: proof
Bước ngẫu nhiên rời khỏi $(-a, b)$ bằng một bước có độ dài tối đa $c$, nên $S_{\tau \wedge n} \in [-a - c, b + c]$ với mọi $n$. Như trong phần 2 của @thm:mart-wald, $\sigma^2 \, \mathbb{E}[\tau \wedge n] = \mathbb{E}[S_{\tau \wedge n}^2] \le \big(\max(a, b) + c\big)^2$. Định lý hội tụ đơn điệu cho $\mathbb{E}[\tau] < \infty$. Theo @thm:mart-wald, $\mathbb{E}[S_\tau] = 0$ và $\mathbb{E}[S_\tau^2] = \sigma^2 \, \mathbb{E}[\tau]$.

Bây giờ $S_\tau \le -a$ hoặc $S_\tau \ge b$, nên $(S_\tau + a)(S_\tau - b) \ge 0$. Lấy kỳ vọng và dùng $\mathbb{E}[S_\tau] = 0$: $\mathbb{E}[S_\tau^2] \ge ab$. Ngoài ra $-a - c \le S_\tau \le b + c$, nên $(S_\tau + a + c)(S_\tau - b - c) \le 0$, và theo cùng cách đó $\mathbb{E}[S_\tau^2] \le (a + c)(b + c)$.
:::

Với các bước $\pm 1$ và các số nguyên $a$, $b$, tích thứ nhất bằng $0$, và $\mathbb{E}[\tau] = ab$. Với các bước phân phối đều trên $[-1, 1]$, $\sigma^2 = \frac13$ và $c = 1$. Hàm Go `ExitTime` chạy $100\,000$ bước ngẫu nhiên từ $0$ với hạt giống $4$, cho $a = 3$ và $b = 7$.

| đại lượng | mô phỏng | lý thuyết |
| --- | --- | --- |
| $\mathbb{E}[\tau]$ | $72.693$ | giữa $63$ và $96$ |
| $\mathbb{E}[S_\tau]$ | $0.0075$ | $0$ |
| $\mathbb{E}[S_\tau^2] / \sigma^2$ | $72.433$ | $\mathbb{E}[\tau]$ |

Giá trị trung bình bằng cận dưới $63$ cộng với một số hạng do phần vượt quá. @fig:mart-exit-time cho thấy cả hai trường hợp.

::: figure fig:mart-exit-time {fig=p3-mart-exit-time width=1.0 panels=2}
Các thời điểm thoát trung bình, hạt giống numpy $9$. (a) Một bước ngẫu nhiên công bằng với các bước $\pm 1$ xuất phát từ $i$ cho tới khi chạm $0$ hoặc $20$: parabol $i(20 - i)$ và giá trị trung bình của $2000$ bước ngẫu nhiên từ mỗi điểm xuất phát chẵn (các chấm). (b) Một bước ngẫu nhiên với các bước phân phối đều trên $[-1, 1]$ xuất phát từ $0$ cho tới khi rời khỏi $(-a, 10 - a)$: dải nằm giữa các cận của @prop:mart-exit-time và giá trị trung bình của $2000$ bước ngẫu nhiên với $a = 1, \ldots, 9$ (các chấm).
:::

::: check chk:mart-wald
1. Gieo một con xúc xắc cân đối cho tới khi lần đầu ra mặt $6$. Dùng @thm:mart-wald để tìm kỳ vọng của tổng các lần gieo.
2. Trong @prop:mart-exit-time với $a = b$, các cận cho biết gì khi $a \to \infty$ với $c$ và $\sigma$ cố định?
3. Vì sao @thm:mart-wald cần $\mathbb{E}[\tau] < \infty$ chứ không chỉ $\tau < \infty$?
:::
