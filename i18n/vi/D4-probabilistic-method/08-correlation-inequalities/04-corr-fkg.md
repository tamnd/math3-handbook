---
title: Các bất đẳng thức FKG và Holley
source: content/D4-probabilistic-method/08-correlation-inequalities/04-corr-fkg.md
source_hash: "eb55768a"
translator: agent
reviewed_by: ""
---

Trong vật lý, các điểm của $[n]$ là các vị trí, và các vị trí lân cận có xu hướng ở cùng một trạng thái. Khi đó các điểm không độc lập, và bất đẳng thức Harris không áp dụng được. Mục này chứng minh tương quan dương cho những độ đo như vậy.

Lấy đường đi có các đỉnh $1, 2, 3$ và các cạnh $12$, $23$. Gán cho mỗi tập $S \subseteq [3]$ trọng số $w(S) = 2^{e(S)}$, trong đó $e(S)$ là số cạnh có cả hai đầu mút thuộc $S$, và đặt $\mu(S) = w(S)/13$.

Độ đo của @fig:corr-fkg không phải là độ đo tích, vì $w(\{1\}) \, w(\{2\}) = 1 < 2 = w(\{1, 2\}) \, w(\emptyset)$, trong khi một độ đo tích cho dấu bằng trong @eq:corr-lsm. Nhưng nó log-siêu môđula. Một cạnh có cả hai đầu mút thuộc $S$ hoặc thuộc $T$ thì có cả hai đầu mút thuộc $S \cup T$, và một cạnh có cả hai đầu mút thuộc cả $S$ lẫn $T$ thì có cả hai đầu mút thuộc $S \cap T$. Vậy $e(S \cup T) + e(S \cap T) \ge e(S) + e(T)$, và @eq:corr-lsm đúng với $w$. Các biến cố $1 \in S$ và $3 \in S$ là biến cố tăng, mỗi biến cố có $\mu = 8/13$, và chúng tương quan dương: $5/13 = 65/169 \ge 64/169$.

::: figure fig:corr-fkg {fig=d4-corr-fkg width=1}
(a) Đường đi $1, 2, 3$. (b) Các trọng số $w(S) = 2^{e(S)}$ trên hình lập phương $\mathcal{P}([3])$: $4$ cho $123$, $2$ cho $12$ và $23$, và $1$ cho năm tập còn lại, với tổng bằng $13$. Các tập $13$ và $123$, chứa cả $1$ và $3$, được tô màu nhấn, và $\mu(\text{cả hai}) = 5/13 \ge (8/13)^2$.
:::

## Bất đẳng thức FKG

Định lý sau đây là **bất đẳng thức FKG**, mang tên Fortuin, Kasteleyn và Ginibre.

::: theorem thm:corr-fkg (Bất đẳng thức FKG)
Cho $n \ge 0$, cho $\mu$ là một độ đo xác suất log-siêu môđula trên $\mathcal{P}([n])$, và gọi $\mathbb{E}$ là trung bình theo $\mu$. Cho $f, g \colon \mathcal{P}([n]) \to \mathbb{R}$ cùng tăng hoặc cùng giảm. Khi đó $\mathbb{E}[fg] \ge \mathbb{E}[f] \, \mathbb{E}[g]$.
:::

::: proof
Với $f$ và $g$ giảm, ta áp dụng trường hợp tăng cho $-f$ và $-g$. Vậy cho $f$ và $g$ tăng.

Trước hết cho $f \ge 0$ và $g \ge 0$. Đặt $\alpha = \mu f$, $\beta = \mu g$, $\gamma = \mu f g$ và $\delta = \mu$. Với mọi $S, T$, ta có $\mu(S) \, \mu(T) \le \mu(S \cup T) \, \mu(S \cap T)$ theo @eq:corr-lsm, và $0 \le f(S) \le f(S \cup T)$, $0 \le g(T) \le g(S \cup T)$ vì $f$ và $g$ tăng. Nhân các bất đẳng thức này giữa các số lớn hơn hoặc bằng $0$, ta được
$$ \alpha(S) \, \beta(T) = \mu(S) \mu(T) f(S) g(T) \le \mu(S \cup T) \mu(S \cap T) f(S \cup T) g(S \cup T) = \gamma(S \cup T) \, \delta(S \cap T) . $$
Vậy @eq:corr-four-hyp đúng. Lấy $\mathcal{A} = \mathcal{B} = \mathcal{P}([n])$ trong @thm:corr-four-functions. Khi đó $\mathcal{A} \vee \mathcal{B} = \mathcal{A} \wedge \mathcal{B} = \mathcal{P}([n])$, và @eq:corr-four trở thành $\mathbb{E}[f] \, \mathbb{E}[g] \le \mathbb{E}[fg] \cdot 1$.

Trong trường hợp tổng quát, lấy các hằng số $a, b$ sao cho $f + a \ge 0$ và $g + b \ge 0$; chúng tồn tại vì $\mathcal{P}([n])$ hữu hạn. Các hàm $f + a$ và $g + b$ tăng, và
$$ \mathbb{E}[(f + a)(g + b)] - \mathbb{E}[f + a] \, \mathbb{E}[g + b] = \mathbb{E}[fg] - \mathbb{E}[f] \, \mathbb{E}[g] , $$
vì $\mu$ có tổng khối lượng $1$. Trường hợp trên cho kết quả.
:::

::: lean thm:corr-fkg
:::

Một độ đo tích là log-siêu môđula (@sec:corr-four-functions), nên @thm:corr-fkg bao hàm @thm:corr-harris. Như trong @prop:corr-decreasing, một hàm tăng và một hàm giảm tương quan âm theo một độ đo log-siêu môđula.

Độ đo của @fig:corr-fkg là một *mô hình Ising* nhỏ với tương tác dương. Tổng quát, cho $h_1, \dots, h_n$ là các số thực và $J_{ij} \ge 0$ với $i < j$, và cho $\mu(S)$ tỉ lệ với $\exp\big(\sum_{i \in S} h_i + \sum_{i < j, \ i, j \in S} J_{ij}\big)$. Lập luận ở trên cho $e(S)$ chỉ ra rằng $\mu$ log-siêu môđula, vì mỗi $J_{ij}$ đều lớn hơn hoặc bằng $0$. Bài kiểm thử của gói rút $1000$ độ đo như vậy với $n \le 6$, kiểm tra @eq:corr-lsm, và kiểm tra khoảng chênh với các tập trên ngẫu nhiên.

## Bất đẳng thức Holley

Bất đẳng thức FKG so sánh hai hàm theo một độ đo. Bất đẳng thức Holley so sánh một hàm theo hai độ đo.

::: theorem thm:corr-holley (Bất đẳng thức Holley)
Cho $n \ge 0$, và cho $\mu_1, \mu_2$ là các độ đo xác suất trên $\mathcal{P}([n])$ thỏa mãn
$$ \mu_1(S) \, \mu_2(T) \le \mu_1(S \cap T) \, \mu_2(S \cup T) \qquad \text{với mọi } S, T \subseteq [n] . $$ {#eq:corr-holley}
Khi đó $\mu_1(\mathcal{U}) \le \mu_2(\mathcal{U})$ với mỗi tập trên $\mathcal{U}$, và $\sum_S \mu_1(S) f(S) \le \sum_S \mu_2(S) f(S)$ với mỗi hàm tăng $f$.
:::

::: proof
Cho $\mathcal{U}$ là một tập trên. Nếu $\mathcal{U}$ rỗng thì cả hai vế bằng $0$, nên cho $\mathcal{U}$ khác rỗng; khi đó $[n] \in \mathcal{U}$. Áp dụng @thm:corr-four-functions với $\alpha = \delta = \mu_1$, $\beta = \gamma = \mu_2$, $\mathcal{A} = \mathcal{U}$ và $\mathcal{B} = \mathcal{P}([n])$. Giả thiết @eq:corr-four-hyp chính là @eq:corr-holley. Các hợp $S \cup T$ với $S \in \mathcal{U}$ nằm trong $\mathcal{U}$, và $S = S \cup \emptyset$, nên $\mathcal{A} \vee \mathcal{B} = \mathcal{U}$. Mỗi tập $T$ bằng $[n] \cap T$, nên $\mathcal{A} \wedge \mathcal{B} = \mathcal{P}([n])$. Khi đó @eq:corr-four trở thành $\mu_1(\mathcal{U}) \cdot 1 \le \mu_2(\mathcal{U}) \cdot 1$.

Cho $f$ tăng, với các giá trị $t_0 < t_1 < \dots < t_r$. Khi đó
$$ f = t_0 + \sum_{k=1}^{r} (t_k - t_{k-1}) \, \mathbf{1}_{\mathcal{U}_k} , \qquad \mathcal{U}_k = \{ S : f(S) \ge t_k \} , $$
và mỗi $\mathcal{U}_k$ là một tập trên vì $f$ tăng. Các hệ số $t_k - t_{k-1}$ dương, nên phần thứ nhất cho phần thứ hai.
:::

::: lean thm:corr-holley
:::

Bất đẳng thức Holley cho một chứng minh thứ hai của @prop:gnp-monotone-coupling: với $p \le q$, các độ đo $\mu_p$ và $\mu_q$ thỏa mãn @eq:corr-holley (@exr:corr-holley-monotone). Nó cũng cho lại bất đẳng thức FKG (@exr:corr-holley-to-fkg).

::: pitfall pit:corr-holley-order (Thứ tự của hai độ đo)
Điều kiện @eq:corr-holley không đối xứng: $\mu_2$, độ đo thắng trên các tập trên, đứng ở vị trí của hợp. Trên $\mathcal{P}([1])$, cho $\mu = (1, 0)$ và $\nu = (1/2, 1/2)$ trên $(\emptyset, \{1\})$. Cặp $\mu_1 = \mu$, $\mu_2 = \nu$ thỏa mãn điều kiện, còn cặp $\mu_1 = \nu$, $\mu_2 = \mu$ vi phạm điều kiện tại $S = \{1\}$, $T = \emptyset$.
:::

## Dàn phân phối {#sec:corr-link-d2 link=D2}

D2 định nghĩa một [[lattice-order|dàn]]: một thứ tự bộ phận trong đó mỗi cặp phần tử có một cận trên nhỏ nhất, gọi là hợp, và một cận dưới lớn nhất, gọi là giao. Dàn là *phân phối* khi phép giao phân phối đối với phép hợp, như $\cap$ đối với $\cup$ trong $\mathcal{P}([n])$. Theo một định lý của Birkhoff, mỗi dàn phân phối hữu hạn đẳng cấu với một họ tập hợp đóng đối với phép hợp và phép giao. Vậy theo @exr:corr-four-sublattice, định lý bốn hàm và bất đẳng thức FKG đúng trên mọi dàn phân phối hữu hạn, với hợp thay cho $\cup$ và giao thay cho $\cap$ [@alon2016].

::: check chk:corr-fkg
1. Độ đo đều trên bốn tập $\emptyset$, $\{1\}$, $\{2\}$, $[2]$ có log-siêu môđula không? Độ đo đều trên $\{1\}$ và $\{2\}$ có log-siêu môđula không?
2. Trong chứng minh của @thm:corr-fkg, vì sao $f$ và $g$ phải lớn hơn hoặc bằng $0$ trước khi nhân các bất đẳng thức?
3. Cho $\mu$ là độ đo của @fig:corr-fkg. Các biến cố $2 \in S$ và $1 \notin S$ tương quan dương hay tương quan âm?
:::
