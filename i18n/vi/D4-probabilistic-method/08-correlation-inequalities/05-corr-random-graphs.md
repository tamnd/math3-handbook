---
title: Ứng dụng cho đồ thị ngẫu nhiên và họ tập hợp
source: content/D4-probabilistic-method/08-correlation-inequalities/05-corr-random-graphs.md
source_hash: "eee3b53b"
translator: agent
reviewed_by: ""
---

Câu hỏi ở đầu chương giờ đã có câu trả lời. Cho $Q$ và $R$ là các tính chất tăng của đồ thị trên $[n]$, và cho $\mathbb{P}_p(R) > 0$. Cả hai đều là tập trên gồm các tập cạnh, và $G(n, p)$ là một độ đo tích, nên @thm:corr-harris cho
$$ \mathbb{P}_p(Q \mid R) = \frac{\mathbb{P}_p(Q \cap R)}{\mathbb{P}_p(R)} \ge \mathbb{P}_p(Q) . $$
Khi biết đồ thị liên thông, tam giác có khả năng xuất hiện ít nhất như trước, với mọi $n$ và mọi $p > 0$, như @ex:corr-g6 đã thấy với $n = 6$.

## Các tính chất giảm

Không có tam giác và là [[planar-graph|đồ thị phẳng]] (@def:plane-graph) là các tính chất giảm: bỏ một cạnh thì một hình vẽ phẳng vẫn phẳng và không tạo ra tam giác nào. Theo @thm:corr-harris cho hai tập dưới, xác suất để đồ thị không có tam giác và phẳng ít nhất là $\mathbb{P}_p(\text{không có tam giác}) \, \mathbb{P}_p(\text{phẳng})$. Dùng @cor:corr-harris-product cho $\binom{n}{3}$ biến cố tam giác, như trong @ex:corr-no-triangle, vế phải ít nhất là $(1 - p^3)^{\binom{n}{3}} \, \mathbb{P}_p(\text{phẳng})$.

## Các họ giao nhau

Một họ $\mathcal{A}$ gồm các tập con của $[n]$ là *giao nhau* khi $S \cap T \ne \emptyset$ với mọi $S, T \in \mathcal{A}$, kể cả khi $S = T$, nên $\emptyset \notin \mathcal{A}$. Họ các tập chứa điểm $1$ là giao nhau, với $2^{n-1}$ tập. Một họ giao nhau không thể chứa đồng thời một tập và phần bù của nó, nên nó có nhiều nhất $2^{n-1}$ tập. Hợp của $k$ họ giao nhau có thể lớn đến đâu?

::: proposition prop:corr-kleitman-union (Cận Kleitman cho các họ giao nhau)
Cho $n \ge 1$ và $k \ge 1$, và cho $\mathcal{A}_1, \dots, \mathcal{A}_k$ là các họ giao nhau gồm các tập con của $[n]$. Khi đó
$$ \Big| \bigcup_{i=1}^{k} \mathcal{A}_i \Big| \le 2^n - 2^{n-k} . $$ {#eq:corr-kleitman-union}
:::

::: proof
Kế hoạch: mở rộng mỗi họ thành một họ giao nhau tối đại, chỉ ra rằng một họ như vậy là một tập trên gồm $2^{n-1}$ tập, rồi áp dụng @cor:corr-harris-product cho các phần bù.

Cho $\mathcal{M}$ là một họ giao nhau tối đại: không thể thêm tập nào vào nó. Nó khác rỗng, vì $[n]$ giao với mọi tập khác rỗng. Nó là một tập trên. Thật vậy, nếu $S \in \mathcal{M}$ và $S \subseteq T$ thì $T$ giao với mọi tập mà $S$ giao, và $T \ne \emptyset$, nên $\mathcal{M} \cup \{T\}$ giao nhau và $T \in \mathcal{M}$. Nó chứa đúng một tập của mỗi cặp $\{S, [n] \setminus S\}$. Nó không thể chứa cả hai, vì chúng rời nhau. Nếu $S \notin \mathcal{M}$ thì $S = \emptyset$ hoặc $S$ không giao với một $A \in \mathcal{M}$ nào đó. Trong trường hợp thứ nhất, $[n] \setminus S = [n] \in \mathcal{M}$. Trong trường hợp thứ hai, $A \subseteq [n] \setminus S$, nên $[n] \setminus S \in \mathcal{M}$ vì $\mathcal{M}$ là một tập trên. Vì $n \ge 1$, $2^n$ tập tạo thành $2^{n-1}$ cặp như vậy, nên $|\mathcal{M}| = 2^{n-1}$.

Mỗi $\mathcal{A}_i$ nằm trong một họ giao nhau tối đại $\mathcal{M}_i$, và việc mở rộng các họ chỉ có thể làm hợp lớn thêm. Các phần bù $\mathcal{M}_i^c = \mathcal{P}([n]) \setminus \mathcal{M}_i$ là các tập dưới, mỗi tập dưới gồm $2^{n-1}$ tập. Theo @cor:corr-harris-product cho độ đo đều,
$$ \frac{1}{2^n} \Big| \bigcap_{i=1}^{k} \mathcal{M}_i^c \Big| \ge \Big( \frac{1}{2} \Big)^k . $$
Hợp của các $\mathcal{M}_i$ là phần bù của giao này, nên nó có nhiều nhất $2^n - 2^{n-k}$ tập.
:::

::: lean prop:corr-kleitman-union
:::

Với $k \le n$, cận này là chặt: hợp của các họ $\{S : i \in S\}$ với $i = 1, \dots, k$ là họ các tập giao với $[k]$, gồm $2^n - 2^{n-k}$ tập. Với $k > n$, cận này không phải là số nguyên, và @exr:corr-kleitman-sharp tìm giá trị lớn nhất thực sự.

## Khi các giả thiết không thỏa mãn

Tương quan dương cần một giả thiết về độ đo. Đồ thị ngẫu nhiên đều nhỏ nhất với hai cạnh cho thấy điều gì xảy ra khi giả thiết không thỏa mãn.

::: example ex:corr-counterexample (Một độ đo không log-siêu môđula)
Cho tập nền là ba cạnh $1, 2, 3$ của một tam giác, và cho $\mu$ là độ đo đều trên ba đồ thị có hai cạnh: $\mu(\{1, 2\}) = \mu(\{1, 3\}) = \mu(\{2, 3\}) = 1/3$, và $\mu(S) = 0$ với các tập còn lại. Đây là $G(3, 2)$ (@fig:corr-counterexample). Các biến cố $\mathcal{A} = \{S : 1 \in S\}$ và $\mathcal{B} = \{S : 2 \in S\}$ là biến cố tăng, với $\mu(\mathcal{A}) = \mu(\mathcal{B}) = 2/3$. Nhưng $\mu(\mathcal{A} \cap \mathcal{B}) = \mu(\{1, 2\}) = 1/3 < 4/9$. Độ đo này không log-siêu môđula: với $S = \{1, 2\}$ và $T = \{1, 3\}$, ta có $\mu(S) \, \mu(T) = 1/9$ nhưng $\mu(S \cup T) \, \mu(S \cap T) = 0$.
:::

::: figure fig:corr-counterexample {fig=d4-corr-counterexample width=1}
(a) Các trọng số của độ đo trong @ex:corr-counterexample trên hình lập phương các tập con của ba cạnh: $1/3$ trên $12$, $13$ và $23$, và $0$ ở những chỗ khác. (b) Ba đồ thị có hai cạnh, mỗi đồ thị có cạnh thiếu được vẽ nét đứt. Hai trong ba đồ thị chứa cạnh $1$ và hai chứa cạnh $2$, nhưng chỉ một đồ thị chứa cả hai: $1/3 < (2/3)^2$.
:::

Bài kiểm thử của gói tính khoảng chênh của @ex:corr-counterexample, $1/3 - 4/9 = -1/9$, và kiểm tra rằng độ đo vi phạm @eq:corr-lsm. Mỗi cạnh có xác suất $2/3$, nhưng số cạnh là cố định, và chính điều này tạo ra tương quan âm.

::: check chk:corr-random-graphs
1. Các biến cố “$G(n, p)$ liên thông” và “$G(n, p)$ phẳng” tương quan dương hay tương quan âm?
2. Chứng minh rằng họ các tập con của $[4]$ có ít nhất $3$ phần tử là giao nhau. Nó có tối đại không?
3. Thay độ đo của @ex:corr-counterexample bằng độ đo gán trọng số $1/4$ cho mỗi tập $\{1, 2\}$, $\{1, 3\}$, $\{2, 3\}$ và $[3]$. Cặp $S = \{1, 2\}$, $T = \{1, 3\}$ còn vi phạm @eq:corr-lsm không?
:::
