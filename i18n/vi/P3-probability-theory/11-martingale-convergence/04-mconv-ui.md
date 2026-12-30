---
title: Tính khả tích đều và martingale đóng
source: content/P3-probability-theory/11-martingale-convergence/04-mconv-ui.md
source_hash: "8fe433d7"
translator: agent
reviewed_by: ""
---

Hãy bắt đầu lại với bình có một bi đỏ và một bi xanh. Sau lần rút đầu tiên được bi đỏ, $M_1 = \frac23$, và theo @prop:mconv-polya với $r = 2$ và $b = 1$, khi đó giới hạn có mật độ $\beta_{2,1}(\theta) = 2\theta$, với trung bình $\frac23$. Vậy $\mathbb{E}[M_\infty \mid M_1] = M_1$: giá trị hiện tại là dự đoán tốt nhất cho giới hạn. Điều tương tự đúng tại mọi thời điểm, vì khi biết $n$ lần rút đầu tiên, giới hạn có phân phối $\beta_{R_n, B_n}$, với trung bình $M_n$. Bước ngẫu nhiên bị dừng của @prop:mconv-not-l1 không qua được phép thử này, vì $X_0 = 0$ và giới hạn của nó là $1$.

::: definition def:mconv-closed (Martingale đóng)
Một martingale $(X_n)$ đối với bộ lọc $(\mathcal{F}_n)$ là một **martingale đóng** nếu có một $X$ khả tích với
$$ X_n = \mathbb{E}[X \mid \mathcal{F}_n] \qquad \text{với mỗi } n . $$
Ta nói rằng $X$ đóng $(X_n)$. Một martingale là một họ khả tích đều được gọi là một **martingale khả tích đều**.
:::

::: lean def:mconv-closed
:::

Theo quy tắc tháp (@prop:radn-tower), mỗi $X$ khả tích và mỗi bộ lọc cho một martingale đóng $\mathbb{E}[X \mid \mathcal{F}_n]$. Các trung bình nhị phân ở phần mở đầu của Chương 9 là một martingale như vậy. Kết quả tiếp theo nói rằng một martingale đóng là khả tích đều.

::: proposition prop:mconv-cexp-ui (Các kỳ vọng có điều kiện là khả tích đều)
Cho $X$ khả tích. Khi đó họ mọi $\mathbb{E}[X \mid \mathcal{G}]$, trong đó $\mathcal{G}$ chạy khắp các σ-đại số con của $\mathcal{F}$, là khả tích đều.
:::

::: proof
Đặt $Y = \mathbb{E}[X \mid \mathcal{G}]$. Theo @thm:cexp-properties, $\lvert Y \rvert \le \mathbb{E}[\lvert X \rvert \mid \mathcal{G}]$, nên $\mathbb{E}\lvert Y \rvert \le \mathbb{E}\lvert X \rvert$, và $\mathbb{P}(\lvert Y \rvert > K) \le \mathbb{E}\lvert X \rvert / K$ theo bất đẳng thức Markov. Biến cố $A = \{\lvert Y \rvert > K\}$ thuộc $\mathcal{G}$, nên
$$ \mathbb{E}\big[\lvert Y \rvert ; A\big] \le \mathbb{E}\big[\mathbb{E}[\lvert X \rvert \mid \mathcal{G}] ; A\big] = \mathbb{E}\big[\lvert X \rvert ; A\big] . $$
Cho $\varepsilon > 0$. Biến đơn lẻ $X$ là khả tích đều (@prop:pexp-bounded-lp-ui), nên theo @prop:pexp-ui-forms có $\delta > 0$ với $\mathbb{E}[\lvert X \rvert ; A] < \varepsilon$ mỗi khi $\mathbb{P}(A) < \delta$. Lấy $K > \mathbb{E}\lvert X \rvert / \delta$. Khi đó $\mathbb{E}[\lvert Y \rvert ; \lvert Y \rvert > K] < \varepsilon$ với mỗi $\mathcal{G}$.
:::

::: lean prop:mconv-cexp-ui
:::

::: theorem thm:mconv-ui (Các martingale khả tích đều)
Với một martingale $(X_n)$, các mệnh đề sau là tương đương:

1. $(X_n)$ khả tích đều;
2. $X_n$ hội tụ hầu chắc chắn và trong $L^1$;
3. $(X_n)$ là một martingale đóng.

Nếu chúng đúng, giới hạn $X_\infty$ đóng $(X_n)$.
:::

::: proof
1 kéo theo 2. Một họ khả tích đều thì bị chặn trong $L^1$ (@prop:pexp-ui-forms), nên $X_n \to X_\infty$ hầu chắc chắn theo @thm:mconv-doob. Hội tụ hầu chắc chắn kéo theo hội tụ theo xác suất (@thm:pexp-modes), và định lý Vitali (@thm:pexp-vitali) cho hội tụ trong $L^1$.

2 kéo theo 3. Cố định $n$ và $A \in \mathcal{F}_n$. Với $m > n$, tính chất martingale cho $\mathbb{E}[X_m ; A] = \mathbb{E}[X_n ; A]$. Ngoài ra $\lvert \mathbb{E}[X_m ; A] - \mathbb{E}[X_\infty ; A] \rvert \le \mathbb{E}\lvert X_m - X_\infty \rvert \to 0$. Vậy $\mathbb{E}[X_\infty ; A] = \mathbb{E}[X_n ; A]$ với mỗi $A \in \mathcal{F}_n$. Vì $X_n$ là $\mathcal{F}_n$-đo được, $X_n = \mathbb{E}[X_\infty \mid \mathcal{F}_n]$.

3 kéo theo 1. Đây là @prop:mconv-cexp-ui.
:::

::: lean thm:mconv-ui
:::

Vậy bình hội tụ trong $L^1$, còn bước ngẫu nhiên bị dừng không khả tích đều. @sec:mconv-levy-upward tìm giới hạn của một martingale đóng: nếu $X$ đóng $(X_n)$, thì $X_\infty = \mathbb{E}[X \mid \mathcal{F}_\infty]$.

## Các martingale bị chặn trong $L^p$

Với $p > 1$, điều kiện dễ kiểm tra hơn, và sự hội tụ mạnh hơn.

::: proposition prop:mconv-lp (Hội tụ trong $L^p$) {lean="none: chứng minh cần bất đẳng thức của Doob cho các lũy thừa, mà Mathlib không có và thư viện này chưa chứng minh"}
Cho $p > 1$, và cho $(X_n)$ là một martingale với $\sup_n \mathbb{E}\lvert X_n \rvert^p < \infty$. Khi đó $X_n \to X_\infty$ hầu chắc chắn và trong $L^p$, và
$$ \mathbb{E}\Big[\sup_n \lvert X_n \rvert^p\Big] \le \Big(\frac{p}{p - 1}\Big)^p \sup_n \mathbb{E}\lvert X_n \rvert^p . $$
:::

::: proof
Theo bất đẳng thức Hölder, martingale bị chặn trong $L^1$, nên $X_n \to X_\infty$ hầu chắc chắn theo @thm:mconv-doob. Đặt $X^* = \sup_n \lvert X_n \rvert$. Theo @thm:mart-doob-lp, $\mathbb{E}[\max_{k \le n} \lvert X_k \rvert^p] \le (p/(p-1))^p \, \mathbb{E}\lvert X_n \rvert^p$, và định lý hội tụ đơn điệu (N6, @thm:mct-monotone) cho bất đẳng thức. Giờ $\lvert X_n - X_\infty \rvert^p \le (2 X^*)^p$, là hàm khả tích, nên $\mathbb{E}\lvert X_n - X_\infty \rvert^p \to 0$ theo định lý hội tụ bị trội (N6, @thm:mct-dominated).
:::

Với $p = 2$, điều kiện là một chuỗi. Các số gia $D_k = X_k - X_{k-1}$ của một martingale bình phương khả tích là trực giao: với $j < k$, $\mathbb{E}[D_j D_k] = \mathbb{E}\big[D_j \, \mathbb{E}[D_k \mid \mathcal{F}_{k-1}]\big] = 0$. Vậy
$$ \mathbb{E}[X_n^2] = \mathbb{E}[X_0^2] + \sum_{k=1}^n \mathbb{E}[D_k^2] , $$ {#eq:mconv-orthogonal}
và $(X_n)$ bị chặn trong $L^2$ đúng khi $\sum_k \mathbb{E}[D_k^2] < \infty$. Với các $D_k$ độc lập có trung bình $0$, đây là @thm:slaw-variance-series của Chương 4, giờ không cần tính độc lập. Các trung bình nhị phân $X_k$ của một $X \in L^2$ thỏa mãn $\mathbb{E}[X_k^2] \le \mathbb{E}[X^2]$ theo bất đẳng thức Jensen có điều kiện (@thm:cexp-conditional-jensen), nên chúng hội tụ trong $L^2$.

## Lại về dừng tùy chọn

Chương 10 đã chứng minh $\mathbb{E}[X_\tau] = \mathbb{E}[X_0]$ dưới hai điều kiện, và cả hai đều làm cho martingale bị dừng khả tích đều. Riêng điều kiện đó là đủ.

::: proposition prop:mconv-ui-stopping (Dừng tùy chọn cho các martingale khả tích đều)
Cho $(X_n)$ là một martingale và $\tau$ là một thời điểm dừng.

1. Nếu $\tau < \infty$ hầu chắc chắn và $(X_{\tau \wedge n})$ khả tích đều, thì $X_\tau$ khả tích và $\mathbb{E}[X_\tau] = \mathbb{E}[X_0]$.
2. Nếu $(X_n)$ khả tích đều với giới hạn $X_\infty$, và $X_\tau = X_\infty$ trên $\{\tau = \infty\}$, thì $X_\tau = \mathbb{E}[X_\infty \mid \mathcal{F}_\tau]$.
:::

::: proof
1. Quá trình dừng là một martingale (@prop:mart-stopped). Theo @thm:mconv-ui, nó hội tụ trong $L^1$, và vì $\tau < \infty$ nên giới hạn của nó là $X_\tau$. Vậy $\mathbb{E}[X_\tau] = \lim_n \mathbb{E}[X_{\tau \wedge n}] = \mathbb{E}[X_0]$.
2. Cho $A \in \mathcal{F}_\tau$ và $n < \infty$. Khi đó $A \cap \{\tau = n\} \in \mathcal{F}_n$, và $X_n = \mathbb{E}[X_\infty \mid \mathcal{F}_n]$ theo @thm:mconv-ui, nên
$$ \mathbb{E}\big[X_\tau ; A \cap \{\tau = n\}\big] = \mathbb{E}\big[X_\infty ; A \cap \{\tau = n\}\big] . $$
Với $A = \{X_\tau > 0\}$ và sau đó $A = \{X_\tau \le 0\}$, lấy tổng theo $n$ ta được $\mathbb{E}\lvert X_\tau \rvert \le \mathbb{E}\lvert X_\infty \rvert$. Vậy $X_\tau$ khả tích, và lấy tổng theo $n \le \infty$ ta được $\mathbb{E}[X_\tau ; A] = \mathbb{E}[X_\infty ; A]$. Vì $X_\tau$ là $\mathcal{F}_\tau$-đo được, đây chính là khẳng định.
:::

::: lean prop:mconv-ui-stopping
:::

Với bình, cho $\tau$ là thời điểm đầu tiên có $M_n \ge \frac34$, và $\tau = \infty$ nếu không có thời điểm nào như vậy. Phần 2 cho $\mathbb{E}[M_{\tau}] = \mathbb{E}[M_\infty] = \frac12$, với $M_\tau = M_\infty$ trên $\{\tau = \infty\}$. Vì $M_\tau \ge \frac34$ trên $\{\tau < \infty\}$, điều này cho một cận của $\mathbb{P}(\tau < \infty)$ (@exr:mconv-urn-hit).

::: check chk:mconv-ui
1. Martingale $X_n = \prod_{k \le n} \xi_k$ với các $\xi_k = 0$ hoặc $2$ độc lập cùng phân phối, mỗi giá trị với xác suất $\frac12$, có khả tích đều không? Nó có đóng không?
2. Vì sao mỗi martingale bị chặn đều hội tụ trong $L^1$?
3. Với bước ngẫu nhiên bị dừng tại $1$, những mệnh đề nào trong ba mệnh đề của @thm:mconv-ui là đúng?
:::
