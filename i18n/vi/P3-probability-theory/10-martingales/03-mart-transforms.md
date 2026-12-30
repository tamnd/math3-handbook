---
title: Chiến lược đặt cược như các phép biến đổi
source: content/P3-probability-theory/10-martingales/03-mart-transforms.md
source_hash: "be3e9002"
translator: agent
reviewed_by: ""
---

Một chiến lược chọn tiền cược của ván thứ $n$ dựa trên những gì đã biết sau ván thứ $n - 1$. Nếu $X_n$ là vốn của một người chơi cược $1$ ở mỗi ván, thì một người chơi đặt cược $H_n$ ở ván thứ $n$ thắng $H_n (X_n - X_{n-1})$ trong ván đó.

::: definition def:mart-predictable (Quá trình khả đoán và phép biến đổi martingale)
Một quá trình $(H_n)_{n \ge 1}$ là **khả đoán** đối với $(\mathcal{F}_n)$ nếu $H_n$ là $\mathcal{F}_{n-1}$-đo được với mỗi $n \ge 1$. Với một quá trình thích nghi $(X_n)_{n \ge 0}$ và một quá trình khả đoán $(H_n)$, **phép biến đổi martingale** của $X$ bởi $H$ là
$$ (H \cdot X)_n = \sum_{k=1}^n H_k (X_k - X_{k-1}) , \qquad (H \cdot X)_0 = 0 . $$ {#eq:mart-transform}
:::

::: lean def:mart-predictable
:::

Phép biến đổi này là một tích phân ngẫu nhiên rời rạc $\int H \, dX$. Một chiến lược cược $2$ sau một lần thua và $1$ sau một lần thắng là khả đoán, vì $H_k$ chỉ phụ thuộc vào lần tung thứ $k - 1$.

::: theorem thm:mart-transform (Không thể thắng một trò chơi công bằng)
Cho $(X_n)$ thích nghi, và cho $(H_n)$ khả đoán với $\lvert H_n \rvert \le c_n$ với các hằng số $c_n$.

1. Nếu $(X_n)$ là một martingale, thì $(H \cdot X)_n$ là một martingale.
2. Nếu $(X_n)$ là một martingale dưới và $H_n \ge 0$ với mỗi $n$, thì $(H \cdot X)_n$ là một martingale dưới. Điều tương tự đúng với martingale trên.

Nói riêng, trong phần 1, $\mathbb{E}[(H \cdot X)_n] = 0$ với mỗi $n$.
:::

::: proof
$(H \cdot X)_n$ là $\mathcal{F}_n$-đo được, vì $H_k$ là $\mathcal{F}_{k-1}$-đo được và $X_k, X_{k-1}$ là $\mathcal{F}_k$-đo được với $k \le n$. Nó khả tích, vì $\lvert H_k (X_k - X_{k-1}) \rvert \le c_k (\lvert X_k \rvert + \lvert X_{k-1} \rvert)$. Biến bị chặn $H_{n+1}$ là $\mathcal{F}_n$-đo được, nên quy tắc lấy ra phần đã biết (@thm:cexp-properties, phần 4) cho
$$ \mathbb{E}\big[(H \cdot X)_{n+1} - (H \cdot X)_n \bigm| \mathcal{F}_n\big] = \mathbb{E}[H_{n+1} (X_{n+1} - X_n) \mid \mathcal{F}_n] = H_{n+1} \, \mathbb{E}[X_{n+1} - X_n \mid \mathcal{F}_n] . $$
Trong phần 1, nhân tử cuối bằng $0$. Trong phần 2, nó $\ge 0$, và $H_{n+1}$ cũng vậy. Với martingale trên, áp dụng phần 2 cho $-X$. Trung bình của một martingale có giá trị $0$ tại thời điểm $0$ là $0$.
:::

::: lean thm:mart-transform
:::

Tính khả đoán là quan trọng: một người chơi biết trước lần tung trước khi đặt cược sẽ lấy $H_k = X_k - X_{k-1}$, và thắng $n$ trong $n$ lần tung công bằng. Cận cho $H$ chỉ để làm cho mỗi số hạng khả tích. Chẳng hạn, điều kiện $H_n, X_n \in L^2$ với mỗi $n$ cũng đủ (@exr:mart-transform-l2).

Chiến lược gấp đôi là phép biến đổi với $H_k = 2^{k-1} \mathbf{1}\{\tau \ge k\}$, trong đó $\tau$ là lần tung của lần thắng đầu tiên. Biến cố $\{\tau \ge k\}$ nói rằng $k - 1$ lần tung đầu tiên đều thua, nên $H$ khả đoán, và $\lvert H_k \rvert \le 2^{k-1}$. Theo @thm:mart-transform, lãi có trung bình $0$ tại mỗi thời điểm cố định $n$. Lãi $1$ chỉ đến tại thời điểm ngẫu nhiên không bị chặn $\tau$, nên câu hỏi chuyển từ tiền cược sang thời điểm dừng.

::: check chk:mart-transforms
1. $H_n = \mathbf{1}\{X_{n-1} > 0\}$ có khả đoán đối với bộ lọc tự nhiên của $(X_n)$ không? Còn $H_n = \mathbf{1}\{X_{n+1} > X_n\}$ thì sao?
2. Với một martingale $X$ có mỗi $X_n \in L^2$ và $H_n = X_{n-1}$, chứng minh rằng $(H \cdot X)_n = \frac12\big(X_n^2 - X_0^2 - \sum_{k \le n} (X_k - X_{k-1})^2\big)$. Nó bằng gì với bước ngẫu nhiên công bằng?
:::
