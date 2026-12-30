---
title: Martingale ngược và luật mạnh
source: content/P3-probability-theory/11-martingale-convergence/07-mconv-backward.md
source_hash: "d548f6bc"
translator: agent
reviewed_by: ""
---

Tung một đồng xu cân đối ba lần, với $X_k = 1$ khi ra mặt ngửa, và giả sử bạn chỉ biết $S_3 = 2$. Mỗi dãy trong ba dãy $110$, $101$ và $011$ có xác suất $\frac18$, và $X_1 = 1$ trong hai dãy. Vậy $\mathbb{E}[X_1 \mid S_3 = 2] = \frac23 = S_3 / 3$. Cùng tính đối xứng đó cho $\mathbb{E}[X_1 \mid S_n] = S_n / n$ với mỗi $n$. Khi $n$ tăng, điều kiện $S_n$ quên đi nhiều hơn về $X_1$, và dự đoán $S_n / n$ phải dần tới kỳ vọng. Ở đây các σ-đại số giảm, và martingale chạy ngược thời gian. @fig:mconv-backward vẽ điều này cho bốn đồng xu, và cho các lần chạy dài.

::: figure fig:mconv-backward {fig=p3-mconv-backward width=1.0 panels=2}
Bộ lọc ngược $\mathcal{G}_n = \sigma(S_n, X_{n+1}, X_{n+2}, \ldots)$ của các đồng xu cân đối. (a) $16$ kết quả của bốn đồng xu. Trong cột $n$, hai kết quả nằm chung một ô khi chúng có cùng $S_n$ và cùng các đồng xu về sau, và mỗi ô ghi $\mathbb{E}[X_1 \mid \mathcal{G}_n] = S_n / n$. Các ô lớn dần theo $n$. (b) $S_n / n$ cho năm lần chạy từ hạt giống numpy $12$, với $n \le 10^4$, cùng với kỳ vọng $\frac12$ vẽ nét đứt.
:::

::: definition def:mconv-backward (Martingale ngược)
Cho $\mathcal{G}_0 \supseteq \mathcal{G}_1 \supseteq \mathcal{G}_2 \supseteq \cdots$ là các σ-đại số, và cho $\mathcal{G}_\infty = \bigcap_n \mathcal{G}_n$. Một dãy $(X_n)_{n \ge 0}$ các biến khả tích là một **martingale ngược** nếu mỗi $X_n$ là $\mathcal{G}_n$-đo được và
$$ \mathbb{E}[X_n \mid \mathcal{G}_{n+1}] = X_{n+1} \qquad \text{với mỗi } n \ge 0 . $$
:::

::: lean def:mconv-backward
:::

Theo quy tắc tháp, $X_n = \mathbb{E}[X_0 \mid \mathcal{G}_n]$ với mỗi $n$. Vậy một martingale ngược đóng bởi $X_0$, và nó khả tích đều theo @prop:mconv-cexp-ui. Với mỗi $N$, dãy hữu hạn $X_N, X_{N-1}, \ldots, X_0$ là một martingale đối với $\mathcal{G}_N \subseteq \cdots \subseteq \mathcal{G}_0$.

::: theorem thm:mconv-backward (Sự hội tụ của martingale ngược) {lean="none: Mathlib không có định lý hội tụ cho martingale ngược, và thư viện này chưa chứng minh nó"}
Cho $(X_n)$ là một martingale ngược. Khi đó $X_n \to \mathbb{E}[X_0 \mid \mathcal{G}_\infty]$ hầu chắc chắn và trong $L^1$.
:::

::: proof
Cố định các số hữu tỉ $a < b$. Cho $V_N$ là số lần vượt lên $[a, b]$ của martingale $X_N, X_{N-1}, \ldots, X_0$. Theo @thm:mconv-upcrossing, $(b - a) \, \mathbb{E}[V_N] \le \mathbb{E}[(X_0 - a)^+]$. Khi $N$ tăng, $V_N$ tăng tới số $V_\infty$ các lần mà dãy $(X_n)$, đọc từ $n$ lớn xuống $0$, đi từ dưới $a$ lên trên $b$. Theo định lý hội tụ đơn điệu, $\mathbb{E}[V_\infty] < \infty$, nên $V_\infty < \infty$ hầu chắc chắn. Trên $\{\liminf_n X_n < a < b < \limsup_n X_n\}$, ta có $V_\infty = \infty$. Như trong chứng minh của @thm:mconv-doob, $X_n$ hội tụ hầu chắc chắn trong $[-\infty, \infty]$, chẳng hạn tới $X_\infty$.

Theo bổ đề Fatou, $\mathbb{E}\lvert X_\infty \rvert \le \liminf_n \mathbb{E}\lvert X_n \rvert \le \mathbb{E}\lvert X_0 \rvert$, nên $X_\infty$ hữu hạn hầu chắc chắn. Họ $(X_n)$ khả tích đều, nên $X_n \to X_\infty$ trong $L^1$ theo @thm:pexp-vitali. Với mỗi $m$, $X_\infty$ là giới hạn của các $X_n$ với $n \ge m$, các biến này $\mathcal{G}_m$-đo được, nên $X_\infty$ là $\mathcal{G}_\infty$-đo được. Với $A \in \mathcal{G}_\infty \subseteq \mathcal{G}_n$, ta có $\mathbb{E}[X_n ; A] = \mathbb{E}[X_0 ; A]$, và sự hội tụ trong $L^1$ cho $\mathbb{E}[X_\infty ; A] = \mathbb{E}[X_0 ; A]$. Vậy $X_\infty = \mathbb{E}[X_0 \mid \mathcal{G}_\infty]$.
:::

Khác với @thm:mconv-doob, định lý này không cần điều kiện nào: biến đóng $X_0$ đã được cho từ đầu.

## Chứng minh thứ ba của luật mạnh

Chương 4 chứng minh luật mạnh bằng phép cắt cụt (@thm:slaw-kolmogorov), và N6 chứng minh nó bằng định lý Fubini (N6, @thm:fub-strong-law). Martingale ngược cho một chứng minh thứ ba, chứng minh này cũng cho sự hội tụ trong $L^1$.

::: proposition prop:mconv-slln (Luật mạnh qua martingale ngược)
Cho $X_1, X_2, \ldots$ độc lập cùng phân phối và khả tích, với kỳ vọng $\mu$, và $S_n = X_1 + \cdots + X_n$. Khi đó $S_n / n \to \mu$ hầu chắc chắn và trong $L^1$.
:::

::: proof
Đặt $\mathcal{G}_n = \sigma(S_n, X_{n+1}, X_{n+2}, \ldots)$. Vì $S_{n+1} = S_n + X_{n+1}$, các σ-đại số này giảm. σ-đại số $\sigma(X_{n+1}, X_{n+2}, \ldots)$ độc lập với $\sigma(X_1, S_n)$ theo bổ đề nhóm (@thm:indep-grouping), nên phần 2 của @prop:cexp-independent cho $\mathbb{E}[X_1 \mid \mathcal{G}_n] = \mathbb{E}[X_1 \mid S_n]$.

Với $k \le n$, các cặp $(X_k, S_n)$ và $(X_1, S_n)$ có cùng phân phối, vì việc đổi chỗ $X_1$ và $X_k$ không làm thay đổi phân phối của dãy hay của tổng. Vậy $\mathbb{E}[X_k \mid S_n] = g(S_n)$ với cùng một hàm $g$ cho mỗi $k \le n$. Tổng của chúng theo $k \le n$ là $\mathbb{E}[S_n \mid S_n] = S_n$, nên $\mathbb{E}[X_1 \mid \mathcal{G}_n] = S_n / n$.

Theo @thm:mconv-backward, $S_n / n \to L$ hầu chắc chắn và trong $L^1$. Với mỗi $k$, $L = \lim_n (X_{k+1} + \cdots + X_n)/n$, nên $L$ là một biến đuôi của dãy. Theo @prop:indep-tail-constant, nó là một hằng số $c$, và $c = \mathbb{E}[L] = \lim_n \mathbb{E}[S_n / n] = \mu$ nhờ sự hội tụ trong $L^1$.
:::

::: lean prop:mconv-slln
:::

Mỗi biến cố của $\mathcal{G}_\infty$ đều hoán đổi được (@def:indep-exchangeable), vì một hoán vị của $X_1, \ldots, X_n$ không làm thay đổi $S_n$ hay các biến sau đó. Vậy luật Hewitt-Savage (@thm:indep-hewitt-savage) cũng chỉ ra rằng $\mathcal{G}_\infty$ là tầm thường, và cho $L = \mu$ theo một cách thứ hai.

Cùng phương pháp đó chứng minh một định lý của de Finetti [@definetti1937]. Bình Pólya không phải là một dãy độc lập cùng phân phối, nhưng các lần rút của nó hoán đổi được: theo @eq:mconv-mixture, khi $M_\infty = \theta$, chúng là các đồng xu độc lập với xác suất ra bi đỏ là $\theta$. Định lý de Finetti nói rằng mỗi dãy vô hạn hoán đổi được gồm các số $0$ và $1$ đều có dạng này.

::: proposition prop:mconv-de-finetti (Định lý de Finetti) {lean="none: chứng minh cần luật có điều kiện của một dãy hoán đổi được khi biết tần suất giới hạn của nó, mà Mathlib không có"}
Cho $X_1, X_2, \ldots$ là các biến ngẫu nhiên nhận giá trị trong $\{0, 1\}$ có phân phối đồng thời không thay đổi qua các hoán vị hữu hạn của các số hạng. Khi đó có một biến ngẫu nhiên $\Theta$ nhận giá trị trong $[0, 1]$ sao cho, khi $\Theta = \theta$, các $X_k$ độc lập với $\mathbb{P}(X_k = 1) = \theta$.
:::

Ta chỉ phác thảo chứng minh. Gọi $\mathcal{E}_n$ là σ-đại số gồm các biến cố không thay đổi qua các hoán vị của $X_1, \ldots, X_n$. Các $\mathcal{E}_n$ giảm, và tính đối xứng cho $\mathbb{E}[X_1 \mid \mathcal{E}_n] = S_n / n$. Chứng minh áp dụng @thm:mconv-backward cho chúng, và $\Theta = \lim_n S_n / n$. Đồng xu có độ lệch ngẫu nhiên của Chương 9 (@prop:cexp-random-bias) là trường hợp $\Theta$ có phân phối đều, và nó có cùng phân phối với bình Pólya bắt đầu từ một bi đỏ và một bi xanh.

::: check chk:mconv-backward
1. Kiểm tra $\mathbb{E}[X_1 \mid S_3 = 1] = \frac13$ cho ba đồng xu cân đối bằng cách liệt kê các kết quả.
2. Vì sao một martingale ngược luôn khả tích đều, trong khi một martingale xuôi thì không nhất thiết?
3. Trong chứng minh của @prop:mconv-slln, tính cùng phân phối của các $X_k$ được dùng ở đâu?
:::
