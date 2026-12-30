---
title: Martingale
source: content/P3-probability-theory/10-martingales/02-mart-martingales.md
source_hash: "a3f682ab"
translator: agent
reviewed_by: ""
---

Một trò chơi công bằng cần một bản ghi những gì người chơi biết tại mỗi thời điểm, và một quy tắc nói rằng vốn tiếp theo có vốn hiện tại làm trung bình có điều kiện. Trong chương này, $(\Omega, \mathcal{F}, \mathbb{P})$ là một không gian xác suất và các thời điểm là $n = 0, 1, 2, \ldots$.

::: definition def:mart-filtration (Bộ lọc)
Một **bộ lọc** là một dãy $(\mathcal{F}_n)_{n \ge 0}$ các σ-đại số với $\mathcal{F}_0 \subseteq \mathcal{F}_1 \subseteq \cdots \subseteq \mathcal{F}$, và $\mathcal{F}_\infty = \sigma\big(\bigcup_n \mathcal{F}_n\big)$. Một quá trình $(X_n)_{n \ge 0}$ là **thích nghi** khi $X_n$ là $\mathcal{F}_n$-đo được với mỗi $n$. Bộ lọc tự nhiên của $(X_n)$ là $\mathcal{F}_n^X = \sigma(X_0, \ldots, X_n)$.
:::

::: lean def:mart-filtration
:::

$\mathcal{F}_n$ chứa các biến cố đã biết tại thời điểm $n$, và không có gì bị quên đi. @fig:mart-filtration cho thấy bộ lọc tự nhiên của ba lần tung một đồng xu.

::: figure fig:mart-filtration {fig=p3-mart-filtration width=1.0 panels=2}
Bộ lọc tự nhiên của ba lần tung một đồng xu. (a) Cây các lần tung: một đường đi từ gốc đến một lá là một kết quả. (b) Các phân hoạch của tám kết quả sinh ra $\mathcal{F}_0, \ldots, \mathcal{F}_3$. Một biến là $\mathcal{F}_k$-đo được khi nó không đổi trên mỗi ô của hàng $\mathcal{F}_k$, tức là khi nó chỉ phụ thuộc vào $k$ lần tung đầu tiên.
:::

::: definition def:mart-martingale (Martingale)
Cho $(X_n)$ thích nghi với $(\mathcal{F}_n)$, với $\mathbb{E}\lvert X_n \rvert < \infty$ với mỗi $n$. Khi đó $(X_n)$ là một **martingale** nếu
$$ \mathbb{E}[X_{n+1} \mid \mathcal{F}_n] = X_n \qquad \text{với mỗi } n \ge 0 , $$ {#eq:mart-property}
là một **martingale dưới** nếu $\mathbb{E}[X_{n+1} \mid \mathcal{F}_n] \ge X_n$ với mỗi $n$, và là một **martingale trên** nếu $\mathbb{E}[X_{n+1} \mid \mathcal{F}_n] \le X_n$ với mỗi $n$, hầu chắc chắn.
:::

::: lean def:mart-martingale
:::

$(X_n)$ là một martingale trên khi và chỉ khi $(-X_n)$ là một martingale dưới. Khi ta không nêu bộ lọc, ta hiểu đó là bộ lọc tự nhiên. Trên cây của @fig:mart-filtration, một martingale là một cách gán nhãn cho các nút sao cho mỗi nhãn là trung bình của các nhãn của hai nút con của nó.

Theo quy tắc tháp (@thm:cexp-properties), với một martingale và $m > n$,
$$ \mathbb{E}[X_m \mid \mathcal{F}_n] = \mathbb{E}\big[\mathbb{E}[X_m \mid \mathcal{F}_{m-1}] \bigm| \mathcal{F}_n\big] = \mathbb{E}[X_{m-1} \mid \mathcal{F}_n] = \cdots = X_n , $$
nên $\mathbb{E}[X_m] = \mathbb{E}[X_0]$. Với một martingale dưới, các bước tương tự cho $\mathbb{E}[X_m \mid \mathcal{F}_n] \ge X_n$ và $\mathbb{E}[X_m] \ge \mathbb{E}[X_n]$.

::: proposition prop:mart-examples (Các martingale cơ bản)
Cho $\xi_1, \xi_2, \ldots$ độc lập và khả tích, $\mathcal{F}_0 = \{\emptyset, \Omega\}$, $\mathcal{F}_n = \sigma(\xi_1, \ldots, \xi_n)$, và $S_n = \xi_1 + \cdots + \xi_n$ với $S_0 = 0$.

1. Tổng: nếu $\mathbb{E}[\xi_k] = 0$ với mỗi $k$, thì $(S_n)$ là một martingale. Nếu $\mathbb{E}[\xi_k] \ge 0$ với mỗi $k$, nó là một martingale dưới.
2. Bình phương: nếu $\mathbb{E}[\xi_k] = 0$ và $\operatorname{Var}(\xi_k) = \sigma_k^2 < \infty$, thì $S_n^2 - \sum_{k \le n} \sigma_k^2$ là một martingale.
3. Tích: nếu $\xi_k \ge 0$ và $\mathbb{E}[\xi_k] = 1$, thì $M_n = \xi_1 \cdots \xi_n$, với $M_0 = 1$, là một martingale.
4. Thông tin: với mỗi bộ lọc $(\mathcal{G}_n)$ và mỗi $Y$ khả tích, $M_n = \mathbb{E}[Y \mid \mathcal{G}_n]$ là một martingale đối với $(\mathcal{G}_n)$.
:::

::: proof
Các quá trình này đều thích nghi. Vì $\xi_{n+1}$ độc lập với $\mathcal{F}_n$, nên $\mathbb{E}[g(\xi_{n+1}) \mid \mathcal{F}_n] = \mathbb{E}[g(\xi_{n+1})]$ khi $g(\xi_{n+1})$ khả tích (@prop:cexp-independent).

1. $\mathbb{E}[S_{n+1} \mid \mathcal{F}_n] = S_n + \mathbb{E}[\xi_{n+1}]$ theo tính tuyến tính.

2. $S_n \xi_{n+1}$ khả tích theo @prop:indep-mean-product. Khai triển $S_{n+1}^2 = S_n^2 + 2 S_n \xi_{n+1} + \xi_{n+1}^2$. Quy tắc lấy ra phần đã biết cho $\mathbb{E}[S_n \xi_{n+1} \mid \mathcal{F}_n] = S_n \mathbb{E}[\xi_{n+1}] = 0$, nên $\mathbb{E}[S_{n+1}^2 \mid \mathcal{F}_n] = S_n^2 + \sigma_{n+1}^2$.

3. Theo tính độc lập, $\mathbb{E}[M_n] = 1$. Quy tắc lấy ra phần đã biết, áp dụng cho tích không âm $M_n \xi_{n+1}$, cho $\mathbb{E}[M_{n+1} \mid \mathcal{F}_n] = M_n \mathbb{E}[\xi_{n+1}] = M_n$.

4. $\mathbb{E}\lvert M_n \rvert \le \mathbb{E}\lvert Y \rvert$ theo @thm:cexp-properties, và quy tắc tháp cho $\mathbb{E}[M_{n+1} \mid \mathcal{G}_n] = \mathbb{E}[Y \mid \mathcal{G}_n] = M_n$.
:::

::: lean prop:mart-examples
:::

Với bước ngẫu nhiên công bằng, $S_n$ và $S_n^2 - n$ là các martingale. Nếu các $\xi_k$ độc lập cùng phân phối với $\varphi(\theta) = \mathbb{E}[e^{\theta \xi_1}] < \infty$, thì phần 3 với các nhân tử $e^{\theta \xi_k} / \varphi(\theta)$ cho thấy $e^{\theta S_n} / \varphi(\theta)^n$ là một martingale. Các giá trị trung bình trên các khoảng nhị phân trong ví dụ mở đầu của Chương 9 là một martingale thuộc phần 4.

::: example ex:mart-polya (Bình Pólya)
Một bình chứa một bi đỏ và một bi xanh. Ở mỗi bước, ta rút một bi một cách đều, và trả nó lại cùng với một bi nữa cùng màu. Sau $n$ bước, bình chứa $n + 2$ bi, trong đó $R_n$ bi đỏ, và $M_n = R_n / (n + 2)$. Biết $n$ lần rút đầu tiên, lần rút tiếp theo ra bi đỏ với xác suất $M_n$, nên
$$ \mathbb{E}[M_{n+1} \mid \mathcal{F}_n] = \frac{R_n + M_n}{n + 3} = \frac{R_n}{n + 2} = M_n . $$
Các số gia phụ thuộc nhau. Hàm Go `Polya` chạy $10^5$ bình trong $1000$ bước với hạt giống $7$. Các tỉ lệ $M_{1000}$ có trung bình $0.50021$ và phương sai $0.08296$, gần với phương sai $\frac{1}{12}$ của phân phối đều trên $[0, 1]$ (@exr:mart-polya).
:::

::: proposition prop:mart-convex (Hàm lồi của martingale)
Cho $\varphi \colon \mathbb{R} \to \mathbb{R}$ lồi, và cho $(X_n)$ thích nghi với $\varphi(X_n)$ khả tích với mỗi $n$. Nếu $(X_n)$ là một martingale, hoặc là một martingale dưới và $\varphi$ không giảm, thì $(\varphi(X_n))$ là một martingale dưới. Vậy với một martingale $(X_n)$, các quá trình $\lvert X_n \rvert$, $X_n^+$ và, khi mỗi $X_n \in L^2$, $X_n^2$ là các martingale dưới.
:::

::: proof
$\varphi$ liên tục, nên $\varphi(X_n)$ thích nghi. Theo @thm:cexp-conditional-jensen, $\mathbb{E}[\varphi(X_{n+1}) \mid \mathcal{F}_n] \ge \varphi\big(\mathbb{E}[X_{n+1} \mid \mathcal{F}_n]\big)$, và vế phải bằng $\varphi(X_n)$ với một martingale, và ít nhất bằng $\varphi(X_n)$ trong trường hợp thứ hai.
:::

::: lean prop:mart-convex
:::

::: check chk:mart-martingales
1. Với bước ngẫu nhiên công bằng, $S_n^3 - 3n S_n$ có là một martingale không? $S_n^2$ là một martingale, một martingale dưới, hay không phải cả hai?
2. Trong @fig:mart-filtration, cho $X_3$ là số lần ra mặt ngửa của một đồng xu cân đối và $X_k = \mathbb{E}[X_3 \mid \mathcal{F}_k]$. Tìm $X_2$, $X_1$ và $X_0$.
3. Chứng minh rằng một martingale với $X_n \ge 0$ và $X_0 = 0$ bằng $0$ hầu chắc chắn.
:::
