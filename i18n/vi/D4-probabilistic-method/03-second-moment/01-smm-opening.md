---
title: Một trung bình lớn là chưa đủ
source: content/D4-probabilistic-method/03-second-moment/01-smm-opening.md
source_hash: "090affb1"
translator: agent
reviewed_by: ""
---

Với một số đếm $X$, phương pháp mômen bậc nhất cho $\mathbb{P}(X > 0) \le \mathbb{E} X$ (@eq:fmm-first-moment), nhưng một trung bình lớn không cho cận dưới nào (@sec:fmm-limits). Phương sai cho ta một cận dưới.

## Cận mômen bậc hai

[[variance|Phương sai]] $\operatorname{Var} X = \mathbb{E}[(X - \mathbb{E} X)^2] = \mathbb{E}[X^2] - (\mathbb{E} X)^2$ đo độ phân tán của $X$ quanh trung bình của nó. Bất đẳng thức Chebyshev (@thm:chebyshev-inequality) nói rằng $\mathbb{P}(\lvert X - \mathbb{E} X \rvert \ge t) \le \operatorname{Var} X / t^2$ với mọi $t > 0$.

::: theorem thm:smm-second-moment (Cận mômen bậc hai)
Cho $X$ là một biến ngẫu nhiên với $\mathbb{E}[X^2] < \infty$ và $\mathbb{E} X > 0$. Khi đó
$$ \mathbb{P}(X = 0) \le \mathbb{P}\bigl(\lvert X - \mathbb{E} X \rvert \ge \mathbb{E} X\bigr) \le \frac{\operatorname{Var} X}{(\mathbb{E} X)^2} . $$ {#eq:smm-second-moment}
Tổng quát hơn, với mọi $\varepsilon > 0$,
$$ \mathbb{P}\bigl(\lvert X - \mathbb{E} X \rvert \ge \varepsilon \, \mathbb{E} X\bigr) \le \frac{\operatorname{Var} X}{\varepsilon^2 (\mathbb{E} X)^2} . $$ {#eq:smm-concentration}
:::

::: proof
Nếu $X = 0$ thì $\lvert X - \mathbb{E} X \rvert = \mathbb{E} X$, nên biến cố $\{X = 0\}$ là một phần của biến cố $\{\lvert X - \mathbb{E} X \rvert \ge \mathbb{E} X\}$. Điều này cho bất đẳng thức thứ nhất. Bất đẳng thức Chebyshev với $t = \varepsilon \, \mathbb{E} X > 0$ cho @eq:smm-concentration, và $\varepsilon = 1$ cho bất đẳng thức thứ hai của @eq:smm-second-moment.
:::

::: lean thm:smm-second-moment
:::

Bây giờ cho $X = X_n$ phụ thuộc vào một tham số $n$, như số bản sao của $K_4$ trong $G(n, p)$. Một biến cố $E_n$ xảy ra **với xác suất cao**, viết tắt là whp, khi $\mathbb{P}(E_n) \to 1$ khi $n \to \infty$. Nếu $\operatorname{Var} X_n = o((\mathbb{E} X_n)^2)$ thì @eq:smm-second-moment cho $X_n > 0$ whp. Và @eq:smm-concentration cho thấy $X_n / \mathbb{E} X_n$ [[convergence-in-probability|hội tụ theo xác suất]] tới 1 (@def:convergence-in-probability).

**Phương pháp mômen bậc hai** chứng minh rằng một số đếm dương whp qua ba bước. Thứ nhất, viết $X$ thành một tổng các biến chỉ thị và tính $\mathbb{E} X$. Thứ hai, chặn $\operatorname{Var} X$. Thứ ba, chỉ ra rằng $\operatorname{Var} X = o((\mathbb{E} X)^2)$ và áp dụng @thm:smm-second-moment. Cùng với phương pháp mômen bậc nhất, nó thường tìm ra một ngưỡng, nơi xác suất có một cấu trúc nhảy từ 0 lên 1.

## Phương sai của một số đếm

Bước thứ hai là phần việc chính. Cho $X = \sum_{i \in I} \mathbf{1}_{A_i}$ đếm các biến cố $A_i$ xảy ra, với một tập chỉ số hữu hạn $I$. Theo công thức cho phương sai của một tổng (@thm:variance-of-sum),
$$ \operatorname{Var} X = \sum_{i \in I} \operatorname{Var} \mathbf{1}_{A_i} + \sum_{i \ne j} \operatorname{Cov}(\mathbf{1}_{A_i}, \mathbf{1}_{A_j}) , $$
trong đó tổng thứ hai lấy trên các cặp có thứ tự gồm hai chỉ số phân biệt. Mọi hiệp phương sai đều bằng không với các biến cố [[pairwise-independent|độc lập từng đôi]] (@prop:indep-variance-pairwise).

::: definition def:smm-delta (Tổng trên các cặp phụ thuộc)
Cho $(A_i)_{i \in I}$ là các biến cố, với một tập hữu hạn $I$. Cho $\sim$ là một quan hệ đối xứng trên $I$, với $i \not\sim i$, sao cho $A_i$ và $A_j$ độc lập mỗi khi $i \ne j$ và $i \not\sim j$. Khi đó
$$ \mu = \sum_{i \in I} \mathbb{P}(A_i) , \qquad \Delta = \sum_{(i, j) : \, i \sim j} \mathbb{P}(A_i \cap A_j) , $$
trong đó $\Delta$ là một tổng trên các cặp có thứ tự. Ở đây $i \sim j$ được đọc là “$i$ và $j$ có thể phụ thuộc”.
:::

::: lean def:smm-delta
:::

Một quan hệ lớn hơn cũng được phép, và nó cho một $\Delta$ lớn hơn. Trong đồ thị ngẫu nhiên $G(n, p)$, biến cố $A_S$ để một tập đỉnh $S$ sinh ra một bản sao của $K_4$ chỉ phụ thuộc vào các cạnh bên trong $S$. Quan hệ tự nhiên là $S \sim T$ khi $S \ne T$ và hai tập có chung một cạnh, tức là khi $\lvert S \cap T \rvert \ge 2$.

::: proposition prop:smm-variance-indicators (Phương sai của một số đếm)
Cho $X = \sum_{i \in I} \mathbf{1}_{A_i}$, với $\mu$ và $\Delta$ như trong @def:smm-delta. Khi đó $\mathbb{E} X = \mu$ và
$$ \operatorname{Var} X \le \mu + \Delta . $$ {#eq:smm-var-delta}
Do đó, nếu $\mu > 0$ thì $\mathbb{P}(X = 0) \le 1/\mu + \Delta / \mu^2$.
:::

::: proof
Tính tuyến tính của kỳ vọng cho $\mathbb{E} X = \mu$. Trong công thức cho $\operatorname{Var} X$ ở trên, mỗi phương sai bằng $\mathbb{P}(A_i)(1 - \mathbb{P}(A_i)) \le \mathbb{P}(A_i)$, và tổng của chúng không vượt quá $\mu$. Với một cặp $i \ne j$ mà $i \not\sim j$, các biến cố độc lập, nên hiệp phương sai bằng 0. Với một cặp mà $i \sim j$, hiệp phương sai bằng $\mathbb{P}(A_i \cap A_j) - \mathbb{P}(A_i) \mathbb{P}(A_j) \le \mathbb{P}(A_i \cap A_j)$. Tổng của các số hạng này không vượt quá $\Delta$. Điều này chứng minh @eq:smm-var-delta. Khẳng định cuối cùng là @eq:smm-second-moment với $\mathbb{E} X = \mu$.
:::

::: lean prop:smm-variance-indicators
:::

Vậy số đếm dương whp khi
$$ \mu \to \infty \quad \text{và} \quad \Delta = o(\mu^2) . $$ {#eq:smm-mu-delta}
Điều kiện thứ hai nói rằng các cặp phụ thuộc là hiếm. @fig:smm-delta cho thấy các cặp phụ thuộc với các bản sao của $K_4$.

::: figure fig:smm-delta {fig=d4-smm-delta width=1}
Hai tập 4 đỉnh $S$ (cạnh nét liền) và $T$ (cạnh nét đứt) trong $G(n, p)$. (a) Chúng có chung một tam giác, và cả hai bản sao của $K_4$ cùng có mặt với xác suất $p^9$. (b) Chúng có chung một cạnh, với xác suất $p^{11}$. (c) Chúng có chung một đỉnh và không có cạnh chung, với xác suất $p^{12} = \mathbb{P}(A_S) \mathbb{P}(A_T)$. Chỉ (a) và (b) góp vào $\Delta$.
:::

## Các cận cho số bản sao của $K_4$

Với số $X$ các bản sao của $K_4$ trong $G(100, p)$, trung bình và mômen bậc hai có công thức chính xác. Hai tập 4 đỉnh có $s$ đỉnh chung sinh ra $12 - \binom{s}{2}$ cạnh, và có $\binom{100}{4} \binom{4}{s} \binom{96}{4 - s}$ cặp có thứ tự gồm các tập như vậy. Vậy
$$ \mathbb{E}[X^2] = \sum_{s = 0}^{4} \binom{100}{4} \binom{4}{s} \binom{96}{4 - s} \, p^{12 - \binom{s}{2}} . $$
@fig:smm-chebyshev so sánh ba cận cho $\mathbb{P}(X = 0)$ với $p = c \cdot 100^{-2/3}$. Với $c = 2$, trung bình là $2.51$ và @eq:smm-second-moment cho $\mathbb{P}(X = 0) \le 0.589$. Với $c = 3$, trung bình là $28.59$ và cận là $0.114$.

::: figure fig:smm-chebyshev {fig=d4-smm-chebyshev width=1}
Các cận cho xác suất để $G(100, p)$ không có $K_4$, với $p = c \cdot 100^{-2/3}$. Mômen bậc nhất cho cận dưới $1 - \mathbb{E} X$. @thm:smm-second-moment cho cận trên $\operatorname{Var} X / (\mathbb{E} X)^2$, cận này giảm xuống $0.052$ tại $c = 4$. Cận trên thấp hơn trong hai cận trên, $\operatorname{Var} X / \mathbb{E}[X^2]$, là cận của @sec:smm-paley. Các chấm là tỉ lệ các đồ thị không có $K_4$ trong 400 đồ thị được lấy mẫu (hạt giống 4).
:::

Gần $c = 1.5$, không mômen nào quyết định được.

::: check chk:smm-opening
1. Một biến ngẫu nhiên $X \ge 0$ có $\mathbb{E} X = 10$ và $\operatorname{Var} X = 20$. @thm:smm-second-moment nói gì về $\mathbb{P}(X = 0)$ và về $\mathbb{P}(5 < X < 15)$?
2. Cho $A_1, \dots, A_m$ là các biến cố độc lập, mỗi biến cố có xác suất $q$. Với quan hệ rỗng, $\mu$ và $\Delta$ bằng bao nhiêu, và cận của @prop:smm-variance-indicators là gì?
3. Hai tập 4 đỉnh có chung ba đỉnh. Vì sao các biến cố để chúng sinh ra các bản sao của $K_4$ không độc lập?
:::
