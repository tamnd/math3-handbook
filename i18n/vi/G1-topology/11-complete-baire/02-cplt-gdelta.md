---
title: Tập $G_\delta$
source: content/G1-topology/11-complete-baire/02-cplt-gdelta.md
source_hash: "cd49830d"
translator: agent
reviewed_by: ""
---

Một không gian con của một không gian mêtric đầy đủ là đầy đủ đúng khi nó đóng. Với một mêtric mới, nhiều không gian con hơn trở thành đầy đủ. Câu trả lời là lớp các [[g-delta-set|tập $G_\delta$]], các giao đếm được của các tập mở (@def:baire-g-delta). Mỗi tập đóng $F$ của một không gian mêtric là một tập $G_\delta$, giao của các tập mở $\{ x : d(x, F) < 1/n \}$.

::: theorem thm:cplt-open-subset (Các tập con mở)
Cho $(X, d)$ là một không gian mêtric đầy đủ, và cho $U \ne X$ là một tập mở có phần bù $F$. Khi đó
$$ \rho(x, y) = d(x, y) + \left| \frac{1}{d(x, F)} - \frac{1}{d(y, F)} \right| $$
là một mêtric đầy đủ trên $U$ cho tôpô của $U$ với tư cách không gian con của $X$.
:::

::: proof
Với $x \in U$ ta có $d(x, F) > 0$, vì $F$ đóng. Vậy $g(x) = 1/d(x, F)$ là một hàm liên tục trên $U$, và $\rho(x, y) = d(x, y) + |g(x) - g(y)|$ là một mêtric. Vì $d \le \rho$, mỗi $d$-quả cầu chứa $\rho$-quả cầu cùng bán kính. Vì $g$ liên tục, với $x \in U$ và $\varepsilon > 0$ có một $\delta \le \varepsilon/2$ với $|g(x) - g(y)| < \varepsilon/2$ khi $d(x, y) < \delta$, và khi đó $\rho(x, y) < \varepsilon$. Vậy hai mêtric có cùng các tập mở.

Cho $(x_n)$ là một dãy Cauchy theo $\rho$. Nó là một dãy Cauchy theo $d$, nên $x_n \to x$ với một $x \in X$ nào đó. Các số $g(x_n)$ tạo thành một dãy Cauchy trong $\mathbb{R}$, nên chúng bị chặn bởi một số $M$ nào đó. Khi đó $d(x_n, F) \ge 1/M$ với mỗi $n$, và $d(x, F) \ge 1/M$, vì $d(\cdot, F)$ liên tục. Vậy $x \in U$, và $x_n \to x$ trong $U$. Hai mêtric có cùng các dãy hội tụ, nên $\rho(x_n, x) \to 0$.
:::

::: lean thm:cplt-open-subset
:::

Số hạng $|g(x) - g(y)|$ lớn với hai điểm gần $F$ nằm ở các khoảng cách khác nhau tới nó. Một dãy chạy ra biên của $U$ không còn là một dãy Cauchy (@fig:cplt-open-subset).

::: figure fig:cplt-open-subset {fig=g1-cplt-open-subset width=0.9}
Mêtric của @thm:cplt-open-subset với một đĩa mở $U$ trong mặt phẳng. (a) Các điểm $x_n$ chạy ra đường tròn biên $F$; chúng gần nhau theo $d$. (b) Đồ thị của $g(x) = 1/d(x, F)$ dọc theo một bán kính: các giá trị $g(x_n)$ tăng không bị chặn, nên các điểm $x_n$ cách xa nhau theo $\rho$.
:::

::: theorem thm:cplt-alexandrov (Alexandroff và Hausdorff)
Một tập con $G_\delta$ của một không gian khả mêtric đầy đủ là khả mêtric đầy đủ.
:::

::: proof
Cho $d$ là một mêtric tương thích đầy đủ trên $X$, và cho $G = \bigcap_n U_n$ với mỗi $U_n$ mở. Ta có thể giả sử $U_n \ne X$; cho $F_n = X \setminus U_n$ và $g_n(x) = 1/d(x, F_n)$ trên $G$. Đặt
$$ \rho(x, y) = d(x, y) + \sum_{n \ge 1} 2^{-n} \min \bigl( |g_n(x) - g_n(y)|, 1 \bigr) . $$
Như trong @thm:metz-countable-product và @thm:cplt-open-subset, $\rho$ là một mêtric trên $G$ cho tôpô của $G$, vì mỗi $g_n$ liên tục trên $G$. Cho $(x_k)$ là một dãy Cauchy theo $\rho$. Nó là Cauchy theo $d$, nên $x_k \to x$ trong $X$. Với mỗi $n$ các số $g_n(x_k)$ tạo thành một dãy Cauchy, nên chúng bị chặn, và như trên $x \in U_n$. Vậy $x \in G$, và $\rho(x_k, x) \to 0$.
:::

::: lean thm:cplt-alexandrov
:::

Điều ngược lại đúng trong mọi không gian mêtric.

::: theorem thm:cplt-gdelta-converse (Không gian con khả mêtric đầy đủ là tập $G_\delta$)
Cho $Y$ là một không gian con của một không gian mêtric $(X, d)$. Nếu $Y$ khả mêtric đầy đủ thì $Y$ là một tập $G_\delta$ của $X$.
:::

::: proof
Cho $\rho$ là một mêtric tương thích đầy đủ trên $Y$, và cho $\overline{Y}$ là bao đóng của $Y$ trong $X$. Với $n \ge 1$, cho $W_n$ là hợp của các tập mở $V$ của $X$ có $d$-đường kính nhỏ hơn $1/n$ và giao $Y$ theo một tập có $\rho$-đường kính nhỏ hơn $1/n$. Mỗi $W_n$ là mở. Mỗi $y \in Y$ nằm trong $W_n$. Thật vậy, $\rho$-quả cầu bán kính $1/(3n)$ quanh $y$ mở trong $Y$, nên nó bằng $V \cap Y$ với một tập mở $V$ nào đó của $X$, và ta có thể thu nhỏ $V$ để có $d$-đường kính nhỏ hơn $1/n$.

Vậy $Y \subseteq \overline{Y} \cap \bigcap_n W_n$. Cho $x$ nằm trong vế phải. Chọn các tập mở $V_n \ni x$ như trong định nghĩa của $W_n$, và lấy $y_n \in V_1 \cap \dots \cap V_n \cap Y$, điều này làm được vì $x \in \overline{Y}$. Với $m \ge n$ cả $y_m$ và $y_n$ đều nằm trong $V_n \cap Y$, nên $\rho(y_m, y_n) < 1/n$. Vậy $(y_n)$ là Cauchy theo $\rho$ và hội tụ tới một $y \in Y$ nào đó, cũng theo $d$. Nhưng $d(y_n, x) < 1/n$, nên $x = y \in Y$. Vậy $Y = \overline{Y} \cap \bigcap_n W_n$. Tập đóng $\overline{Y}$ là một tập $G_\delta$, nên $Y$ cũng vậy.
:::

::: theorem thm:cplt-irrationals (Các số vô tỉ)
Tập $\mathbb{P} = \mathbb{R} \setminus \mathbb{Q}$ các số vô tỉ là khả mêtric đầy đủ.
:::

::: proof
Tập $\mathbb{P}$ là giao của đếm được tập mở $\mathbb{R} \setminus \{ q \}$ với $q \in \mathbb{Q}$. Áp dụng @thm:cplt-alexandrov.
:::

::: lean thm:cplt-irrationals
:::

::: proposition prop:cplt-rationals (Các số hữu tỉ)
Không gian $\mathbb{Q}$ không khả mêtric đầy đủ.
:::

::: proof
Nếu nó khả mêtric đầy đủ thì nó sẽ là một tập $G_\delta$ của $\mathbb{R}$ theo @thm:cplt-gdelta-converse. Theo @prop:baire-rationals thì không phải. Một chứng minh trực tiếp dùng @cor:cplt-baire: các tập $\mathbb{Q} \setminus \{ q \}$ là đếm được tập mở trù mật của $\mathbb{Q}$ có giao rỗng.
:::

::: check chk:cplt-gdelta
1. Hãy viết $[0, 1)$ thành một giao đếm được các tập mở của $\mathbb{R}$.
2. Với $U = (0, \infty)$ trong $\mathbb{R}$, mêtric $\rho$ của @thm:cplt-open-subset là gì?
3. Tập các số vô tỉ trong $[0, 1]$ có khả mêtric đầy đủ không? Tập các số hữu tỉ trong $[0, 1]$ thì sao?
:::
