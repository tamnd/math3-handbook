---
title: "Iđêan nguyên tố tối tiểu"
source: content/A18-noncommutative-rings/03-prime-semiprime-rings/04-prsr-minimal-primes.md
source_hash: "df29228b"
translator: agent
reviewed_by: ""
---

Trong một vành Noether trái, iđêan $0$ là một tích của các iđêan nguyên tố. Vì vậy chỉ có hữu hạn iđêan nguyên tố tối tiểu, và căn nguyên tố lũy linh.

Một iđêan nguyên tố $P$ của $R$ là một iđêan nguyên tố tối tiểu khi không có iđêan nguyên tố nào của $R$ nhỏ hơn thực sự $P$. Trong $\mathbb{Z}$, iđêan nguyên tố tối tiểu duy nhất là $0$. Trong vành tam giác $T$ của @ex:prsr-triangular, các iđêan nguyên tố tối tiểu là $\ker \alpha$ và $\ker \gamma$, vì mọi iđêan nguyên tố khác đều chứa một trong hai iđêan đó.

::: lemma lem:prsr-minimal-exist (Iđêan nguyên tố tối tiểu tồn tại) {lean="none: Mathlib has no prime two-sided ideals of noncommutative rings"}
Cho $R$ là một vành. Mọi iđêan nguyên tố $P$ của $R$ đều chứa một iđêan nguyên tố tối tiểu của $R$.
:::

::: proof
Cho $\mathcal{F}$ là tập các iđêan nguyên tố $Q \subseteq P$, sắp thứ tự theo bao hàm ngược. Tập này chứa $P$. Cho $\mathcal{C}$ là một xích khác rỗng trong $\mathcal{F}$, và cho $Q_0$ là giao của các iđêan thuộc $\mathcal{C}$. Khi đó $Q_0$ là một iđêan, và $Q_0 \neq R$, vì $1 \notin Q_0$.

Ta chỉ ra rằng $Q_0$ là nguyên tố bằng @prop:prsr-elements. Cho $aRb \subseteq Q_0$ với $a \notin Q_0$. Khi đó $a \notin Q_1$ với một $Q_1 \in \mathcal{C}$ nào đó. Cho $Q \in \mathcal{C}$. Nếu $Q \subseteq Q_1$, thì $a \notin Q$ và $aRb \subseteq Q$, nên $b \in Q$. Nếu $Q \supseteq Q_1$, thì $b \in Q_1 \subseteq Q$ theo trường hợp thứ nhất. Vậy $b \in Q_0$.

Do đó $Q_0 \in \mathcal{F}$ là một cận trên của $\mathcal{C}$ theo thứ tự ngược. Theo [[zorns-lemma|bổ đề Zorn]] (A2, @thm:fld-zorn), $\mathcal{F}$ có một phần tử tối đại theo thứ tự ngược. Đó là một iđêan nguyên tố $Q \subseteq P$ không chứa thực sự iđêan nguyên tố nào, tức là một iđêan nguyên tố tối tiểu.
:::

Theo bổ đề Zorn, một vành $R \neq 0$ có một iđêan tối đại, và một iđêan tối đại là nguyên tố: nếu $IJ \subseteq M$ và $I \not\subseteq M$, thì $I + M = R$, nên $J = (I + M) J \subseteq M$. Vậy theo bổ đề trên, mọi vành $R \neq 0$ đều có ít nhất một iđêan nguyên tố tối tiểu.

::: theorem thm:prsr-minimal-primes (Iđêan nguyên tố tối tiểu của một vành Noether trái) {lean="none: Mathlib has no prime two-sided ideals of noncommutative rings"}
Cho $R$ là một vành Noether trái.

1. $R$ chỉ có hữu hạn iđêan nguyên tố tối tiểu $P_1, \dots, P_n$.
2. Có một tích $P_{i_1} P_{i_2} \cdots P_{i_m}$ của các iđêan nguyên tố tối tiểu, với các thừa số có thể lặp lại, bằng $0$.
3. $\operatorname{Nil}_*(R) = P_1 \cap \dots \cap P_n$, và iđêan này lũy linh.
:::

Trước hết, chứng minh chỉ ra rằng mọi iđêan $I$ đều chứa một tích của các iđêan nguyên tố, và mỗi iđêan nguyên tố đó đều chứa $I$. Một phản ví dụ tối đại tách thành hai iđêan lớn hơn, và các tích iđêan nguyên tố của hai iđêan này ghép lại với nhau. Sau đó ta lấy $I = 0$.

::: proof
Với một danh sách hữu hạn các iđêan, ta lấy tích theo thứ tự của danh sách, và tích rỗng là $R$.

Khẳng định: với mọi iđêan $I$, có các iđêan nguyên tố $Q_1, \dots, Q_m$, với $m \geq 0$, sao cho $Q_j \supseteq I$ với mỗi $j$ và $Q_1 \cdots Q_m \subseteq I$.

Giả sử khẳng định sai. Mọi iđêan đều là một iđêan trái, và $R$ là Noether trái. Vậy theo A4, @thm:noeth-equivalent, trong số các iđêan mà khẳng định sai, có một iđêan tối đại $I$. Khi đó $I \neq R$, vì với $R$ ta có danh sách rỗng. Ngoài ra $I$ không nguyên tố, vì nếu không thì danh sách $Q_1 = I$ thỏa mãn. Vậy có các iđêan $A \not\subseteq I$ và $B \not\subseteq I$ với $AB \subseteq I$. Đặt $A' = A + I$ và $B' = B + I$. Khi đó
$$ A' B' = AB + AI + IB + I^2 \subseteq I . $$
Cả $A'$ và $B'$ đều lớn hơn thực sự $I$. Vậy khẳng định đúng với chúng: có các iđêan nguyên tố $Q_1, \dots, Q_k \supseteq A'$ với $Q_1 \cdots Q_k \subseteq A'$, và các iđêan nguyên tố $Q_{k+1}, \dots, Q_m \supseteq B'$ với $Q_{k+1} \cdots Q_m \subseteq B'$. Mỗi $Q_j$ đều chứa $I$, và $Q_1 \cdots Q_m \subseteq A' B' \subseteq I$. Vậy khẳng định đúng với $I$. Mâu thuẫn này chứng minh khẳng định.

Nếu $R = 0$, thì $R$ không có iđêan nguyên tố nào, $n = 0$, và tích rỗng là $R = 0$. Vậy cho $R \neq 0$, và áp dụng khẳng định cho $I = 0$. Ta được các iđêan nguyên tố với $Q_1 \cdots Q_m = 0$, và $m \geq 1$, vì $R \neq 0$.

Cho $P$ là một iđêan nguyên tố bất kỳ. Khi đó $Q_1 (Q_2 \cdots Q_m) = 0 \subseteq P$, nên $Q_1 \subseteq P$ hoặc $Q_2 \cdots Q_m \subseteq P$. Bằng quy nạp theo $m$, ta được $Q_j \subseteq P$ với một $j$ nào đó.

1. Cho $P$ là một iđêan nguyên tố tối tiểu. Khi đó $Q_j \subseteq P$ với một $j$ nào đó, và $Q_j = P$ do tính tối tiểu. Vậy mọi iđêan nguyên tố tối tiểu đều có mặt trong danh sách $Q_1, \dots, Q_m$.

2. Theo @lem:prsr-minimal-exist, mỗi $Q_j$ chứa một iđêan nguyên tố tối tiểu $P_{i_j}$. Khi đó $P_{i_1} \cdots P_{i_m} \subseteq Q_1 \cdots Q_m = 0$.

3. Theo @lem:prsr-minimal-exist, mỗi iđêan nguyên tố chứa một iđêan nguyên tố tối tiểu. Vậy giao của mọi iđêan nguyên tố bằng giao $N$ của các iđêan nguyên tố tối tiểu. Vì $N \subseteq P_{i_j}$ với mỗi $j$, phần 2 cho $N^m \subseteq P_{i_1} \cdots P_{i_m} = 0$.
:::

@fig:prsr-minimal vẽ cây các iđêan trong chứng minh của khẳng định.

::: figure fig:prsr-minimal {fig=a18-prsr-minimal width=0.9}
Cây trong chứng minh của @thm:prsr-minimal-primes. Một iđêan $I$ không nguyên tố tách thành $A' = A + I$ và $B' = B + I$ với $A' B' \subseteq I$. Việc tách dừng lại ở các iđêan nguyên tố, vì các iđêan lớn dần và $R$ là Noether trái. Tích của các lá, đọc từ trái sang phải, nằm trong $I$.
:::

Thứ tự của các thừa số trong phần 2 là quan trọng. Trong vành tam giác $T$ trên $\mathbb{Z}$, với ký hiệu của @ex:prsr-triangular, ta có
$$ (0, b, c)(a', b', 0) = (0, 0, 0) \quad \text{và} \quad (a, b, 0)(0, b', c') = (0, ab' + bc', 0) . $$
Vậy $(\ker \alpha)(\ker \gamma) = 0$, nhưng $(\ker \gamma)(\ker \alpha) = N \neq 0$, vì $(1, 0, 0)(0, b', 0) = (0, b', 0)$. Định lý áp dụng được cho $T$: một iđêan trái của $T$ là một nhóm con của $T \cong \mathbb{Z}^3$, và $\mathbb{Z}^3$ là một $\mathbb{Z}$-môđun Noether theo A4, @prop:noeth-fg-module. Vậy $\operatorname{Nil}_*(T) = \ker \alpha \cap \ker \gamma = N$, và $N^2 = 0$.

Điều kiện dây chuyền là cần thiết. Trong vành $R$ của @ex:prsr-nil-not-nilpotent, căn nguyên tố không lũy linh. Các iđêan $R x^{1/2^k}$ của vành này tạo thành một dây chuyền không dừng: iđêan $R x^{1/2^k}$ là không gian con sinh bởi các $x^q$ với $q \geq 1/2^k$, nên nó không chứa $x^{1/2^{k+1}}$.

::: check chk:prsr-minimal-primes

1. Tìm các iđêan nguyên tố tối tiểu của $\mathbb{Z} \times \mathbb{Z}$ và một tích của chúng bằng $0$.
2. Trong $T$, tính $(\ker \alpha)^2$.
3. Một vành $R \neq 0$ có đúng một iđêan nguyên tố tối tiểu $P$. $P$ có bằng $\operatorname{Nil}_*(R)$ không?
:::
