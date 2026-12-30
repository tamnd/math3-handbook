---
title: Thời điểm dừng
source: content/P3-probability-theory/10-martingales/04-mart-stopping.md
source_hash: "4b190259"
translator: agent
reviewed_by: ""
---

Người chơi phải quyết định dừng tại thời điểm $n$ dựa trên những gì cô ấy biết tại thời điểm $n$. “Dừng lần đầu tiên vốn bằng $5$” là một quy tắc như vậy. “Dừng tại mức vốn cao nhất” thì không phải.

::: definition def:mart-stopping-time (Thời điểm dừng)
Một **thời điểm dừng** đối với $(\mathcal{F}_n)$ là một ánh xạ $\tau \colon \Omega \to \{0, 1, 2, \ldots\} \cup \{\infty\}$ sao cho $\{\tau = n\} \in \mathcal{F}_n$ với mỗi $n \ge 0$.
:::

::: lean def:mart-stopping-time
:::

Một điều kiện tương đương là $\{\tau \le n\} \in \mathcal{F}_n$ với mỗi $n$, vì $\{\tau \le n\} = \bigcup_{k \le n} \{\tau = k\}$. Khi đó $\{\tau \ge n\} = \{\tau \le n - 1\}^c \in \mathcal{F}_{n-1}$: việc người chơi còn trong cuộc chơi ở ván $n$ hay không đã được biết trước ván $n$.

Các ví dụ chính là các thời điểm chạm. Cho $(X_n)$ thích nghi, cho $B$ là một tập Borel, và đặt $\tau_B = \min\{n \ge 0 : X_n \in B\}$, với $\min \emptyset = \infty$. Khi đó
$$ \{\tau_B = n\} = \{X_0 \notin B\} \cap \cdots \cap \{X_{n-1} \notin B\} \cap \{X_n \in B\} \in \mathcal{F}_n , $$
nên $\tau_B$ là một thời điểm dừng. Một hằng số cũng vậy. Thời điểm $\nu \le 60$ mà tại đó một bước ngẫu nhiên đạt giá trị cao nhất thì không phải, vì $\{\nu = n\}$ phụ thuộc vào các bước sau thời điểm $n$.

## Quá khứ tại một thời điểm dừng

Một biến cố $A$ được biết tại thời điểm $\tau$ khi, trên $\{\tau = n\}$, nó được biết tại thời điểm $n$.

::: definition def:mart-past-at-stopping (σ-đại số của một thời điểm dừng)
Với một thời điểm dừng $\tau$, **σ-đại số của quá khứ** tại $\tau$ là
$$ \mathcal{F}_\tau = \big\{ A \in \mathcal{F} : A \cap \{\tau = n\} \in \mathcal{F}_n \text{ với mỗi } n \ge 0 \big\} . $$
Với một $(X_n)$ thích nghi, biến $X_\tau$ là $X_{\tau(\omega)}(\omega)$ trên $\{\tau < \infty\}$. **Quá trình dừng** là $X^\tau_n = X_{\tau \wedge n}$, trong đó $\tau \wedge n = \min(\tau, n)$.
:::

::: lean def:mart-past-at-stopping
:::

::: proposition prop:mart-stopping-rules (Các quy tắc cho thời điểm dừng)
Cho $\tau$ và $\sigma$ là các thời điểm dừng, và cho $(X_n)$ thích nghi.

1. $\tau \wedge \sigma$ và $\tau \vee \sigma = \max(\tau, \sigma)$ là các thời điểm dừng.
2. $\mathcal{F}_\tau$ là một σ-đại số, và $\tau$ là $\mathcal{F}_\tau$-đo được. Nếu $\tau = m$ là hằng số, thì $\mathcal{F}_\tau = \mathcal{F}_m$.
3. Nếu $\tau \le \sigma$, thì $\mathcal{F}_\tau \subseteq \mathcal{F}_\sigma$.
4. Nếu $\tau < \infty$, thì $X_\tau$ là $\mathcal{F}_\tau$-đo được.
:::

::: proof
1. $\{\tau \wedge \sigma \le n\} = \{\tau \le n\} \cup \{\sigma \le n\}$ và $\{\tau \vee \sigma \le n\} = \{\tau \le n\} \cap \{\sigma \le n\}$ thuộc $\mathcal{F}_n$.

2. $\Omega \in \mathcal{F}_\tau$ vì $\{\tau = n\} \in \mathcal{F}_n$. Nếu $A \in \mathcal{F}_\tau$, thì $A^c \cap \{\tau = n\} = \{\tau = n\} \setminus (A \cap \{\tau = n\}) \in \mathcal{F}_n$. Hợp đếm được đi qua phép giao với $\{\tau = n\}$. Với mỗi $m$, $\{\tau = m\} \cap \{\tau = n\}$ là $\emptyset$ hoặc $\{\tau = n\}$, nên $\{\tau = m\} \in \mathcal{F}_\tau$. Nếu $\tau = m$, thì $A \cap \{\tau = n\}$ là $A$ khi $n = m$ và là $\emptyset$ trong các trường hợp khác.

3. Cho $A \in \mathcal{F}_\tau$. Khi đó
$$ A \cap \{\sigma = n\} = \bigcup_{k \le n} \big(A \cap \{\tau = k\}\big) \cap \{\sigma = n\} , $$
vì $\tau \le \sigma$. Mỗi tập $A \cap \{\tau = k\}$ với $k \le n$ thuộc $\mathcal{F}_k \subseteq \mathcal{F}_n$, nên hợp thuộc $\mathcal{F}_n$.

4. Với một tập Borel $B$, $\{X_\tau \in B\} \cap \{\tau = n\} = \{X_n \in B\} \cap \{\tau = n\} \in \mathcal{F}_n$.
:::

::: lean prop:mart-stopping-rules
:::

## Các quá trình dừng

Dừng một quá trình là một chiến lược đặt cược: cược $1$ ở mỗi ván khi trò chơi còn tiếp diễn, và $0$ sau đó.

::: proposition prop:mart-stopped (Martingale dừng)
Cho $\tau$ là một thời điểm dừng và $(X_n)$ thích nghi, và đặt $H_k = \mathbf{1}\{\tau \ge k\}$. Khi đó $H$ khả đoán, và $X_{\tau \wedge n} = X_0 + (H \cdot X)_n$. Vậy nếu $(X_n)$ là một martingale, thì $(X_{\tau \wedge n})$ là một martingale đối với $(\mathcal{F}_n)$, và $\mathbb{E}[X_{\tau \wedge n}] = \mathbb{E}[X_0]$ với mỗi $n$. Điều tương tự đúng cho martingale dưới và martingale trên, với các bất đẳng thức $\mathbb{E}[X_{\tau \wedge n}] \ge \mathbb{E}[X_0]$ và $\le$.
:::

::: proof
$\{\tau \ge k\} \in \mathcal{F}_{k-1}$, nên $H$ khả đoán, và $0 \le H_k \le 1$. Tổng $\sum_{k=1}^n \mathbf{1}\{\tau \ge k\} (X_k - X_{k-1})$ là một tổng lồng nhau, bằng $X_{\tau \wedge n} - X_0$. Bây giờ áp dụng @thm:mart-transform. Cộng thêm hằng số $X_0$ vẫn cho một martingale.
:::

::: lean prop:mart-stopped
:::

Với bước ngẫu nhiên công bằng và $\tau = \min\{n : S_n = 1\}$, bước ngẫu nhiên dừng $S_{\tau \wedge n}$ là một martingale với trung bình $0$. Nó hội tụ về $S_\tau = 1$ hầu chắc chắn. Các giá trị âm lớn với xác suất nhỏ giữ trung bình ở $0$. Mục tiếp theo đưa ra các điều kiện ngăn điều này.

::: check chk:mart-stopping
1. Cho $\tau$ là một thời điểm dừng. $\tau + 1$ có phải là một thời điểm dừng không? Nếu $\tau \ge 1$, $\tau - 1$ có phải là một thời điểm dừng không?
2. Thời điểm cuối cùng $\max\{n \le 10 : X_n \in B\}$ có phải là một thời điểm dừng không?
3. Chứng minh rằng $\{\tau \le \sigma\} \in \mathcal{F}_\tau$ với các thời điểm dừng $\tau$ và $\sigma$.
:::
