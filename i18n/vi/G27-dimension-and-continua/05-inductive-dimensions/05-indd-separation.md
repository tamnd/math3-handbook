---
title: "Các định lý tách"
source: content/G27-dimension-and-continua/05-inductive-dimensions/05-indd-separation.md
source_hash: "87878764"
translator: agent
reviewed_by: ""
---

Trong một không gian có chiều $n$, hai tập đóng rời nhau có một vách ngăn với chiều không quá $n - 1$, và $n + 1$ cặp tập có các vách ngăn với giao rỗng. Mục này chứng minh cả hai điều ấy.

## Định lý tách thứ nhất

Mọi không gian đều là không gian mêtric khả li. Định nghĩa của $\operatorname{ind}$ đòi hỏi những biên nhỏ quanh các điểm. Định lý phân tích cho những vách ngăn nhỏ giữa hai tập đóng rời nhau bất kỳ.

::: theorem thm:indd-first-separation (Định lý tách thứ nhất) {lean="none: Mathlib has HasSmallInductiveDimensionLE; partitions are not yet tied"}
Cho $X$ là một không gian mêtric khả li với $\operatorname{ind} X \le n$, trong đó $n \ge 0$. Khi đó với hai tập đóng rời nhau bất kỳ $A$ và $B$, có một vách ngăn $L$ giữa $A$ và $B$ với $\operatorname{ind} L \le n - 1$.
:::

::: proof
Theo @thm:indd-decomposition, phần 1, $X = Y \cup Z$ với $\operatorname{ind} Y \le n - 1$ và $\operatorname{ind} Z \le 0$. Theo @lem:indd-separation, có một vách ngăn $L$ giữa $A$ và $B$ với $L \cap Z = \varnothing$. Khi đó $L \subseteq Y$, và $\operatorname{ind} L \le n - 1$ theo @lem:indd-subspace.
:::

Ngược lại, nếu mỗi điểm $x$ và mỗi tập đóng $B \not\ni x$ có một vách ngăn $L$ với $\operatorname{ind} L \le n - 1$, thì $\operatorname{ind} X \le n$. Thật vậy, với $x \in V$, lấy một vách ngăn $L$ giữa $\{ x \}$ và $X \setminus V$ với $X \setminus L = U \cup W$. Khi đó $x \in U \subseteq V$, và $\partial U \subseteq L$ theo @lem:indd-boundary, nên $\operatorname{ind} \partial U \le n - 1$ theo @lem:indd-subspace.

## Nhiều cặp tập

::: proposition prop:indd-partitions (Vách ngăn cho nhiều cặp tập) {lean="none: Mathlib has HasSmallInductiveDimensionLE; partitions are not yet tied"}
Cho $X$ là một không gian mêtric khả li với $\operatorname{ind} X \le n$, trong đó $n \ge 0$. Cho $1 \le k \le n + 1$, và cho $(A_1, B_1), \dots, (A_k, B_k)$ là các cặp tập đóng rời nhau. Khi đó có các vách ngăn $L_i$ giữa $A_i$ và $B_i$ với $\operatorname{ind} (L_1 \cap \dots \cap L_k) \le n - k$. Với $k = n + 1$, điều này nói rằng $L_1 \cap \dots \cap L_{n+1} = \varnothing$.
:::

::: proof
Theo @thm:indd-decomposition, phần 2, $X = Z_1 \cup \dots \cup Z_{n+1}$ với $\operatorname{ind} Z_i \le 0$. Với $i \le k$, @lem:indd-separation cho một vách ngăn $L_i$ giữa $A_i$ và $B_i$ với $L_i \cap Z_i = \varnothing$. Khi đó
$$ L_1 \cap \dots \cap L_k \subseteq X \setminus (Z_1 \cup \dots \cup Z_k) \subseteq Z_{k+1} \cup \dots \cup Z_{n+1} . $$
Vế phải là hợp của $n + 1 - k$ tập với $\operatorname{ind} \le 0$. Nếu $k \le n$, nó có $\operatorname{ind} \le n - k$ theo @thm:indd-decomposition, phần 2. Nếu $k = n + 1$, nó rỗng. Trong cả hai trường hợp, @lem:indd-subspace cho cận cần có.
:::

Trường hợp $k = n + 1$ là điều kiện của @thm:covd-partitions cho $\dim X \le n$. Phần đảo của @prop:indd-partitions với $k = n + 1$ cũng đúng, nhưng chứng minh của nó đi qua chiều phủ; đó là @cor:indd-partitions-converse trong mục sau.

::: example ex:indd-square-partitions (Các vách ngăn trong hình vuông)
Cho $X = I^2$, với $\operatorname{ind} I^2 \le 2$ theo @ex:indd-cubes. Cho $A_1$ và $B_1$ là cạnh trái và cạnh phải, còn $A_2$ và $B_2$ là cạnh dưới và cạnh trên. Đoạn thẳng đứng $L_1 = \{ \frac12 \} \times I$ là một vách ngăn giữa $A_1$ và $B_1$, và $L_2 = I \times \{ \frac12 \}$ là một vách ngăn giữa $A_2$ và $B_2$. Giao của chúng là điểm $(\frac12, \frac12)$, có $\operatorname{ind} = 0$, đúng như @prop:indd-partitions với $n = 2$ và $k = 2$ cho phép. Một cặp thứ ba, chẳng hạn $\{ (0, 0) \}$ và $\{ (1, 1) \}$, có một vách ngăn không chứa điểm này. Một chương sau chứng minh rằng hai vách ngăn giữa các cạnh đối diện của $I^2$ luôn giao nhau.
:::

::: check chk:indd-separation
1. Cho $X = \mathbb{Q}$, $A = \{ 0 \}$ và $B = \{ 1 \}$. Tìm một vách ngăn giữa $A$ và $B$ với $\operatorname{ind} = -1$.
2. Trong chứng minh của @prop:indd-partitions, vì sao $L_1 \cap \dots \cap L_k$ nằm trong $Z_{k+1} \cup \dots \cup Z_{n+1}$?
3. Tìm hai vách ngăn trong $\mathbb{R}$, một giữa $\{ 0 \}$ và $\{ 2 \}$ và một giữa $\{ 1 \}$ và $\{ 3 \}$, có giao rỗng.
:::
