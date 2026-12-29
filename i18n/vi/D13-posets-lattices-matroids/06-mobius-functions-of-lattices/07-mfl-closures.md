---
title: "Bao đóng và tập dưới"
source: content/D13-posets-lattices-matroids/06-mobius-functions-of-lattices/07-mfl-closures.md
source_hash: "be6fbd7b"
translator: agent
reviewed_by: ""
---

Mục này chuyển hàm Möbius từ một dàn sang các phần tử đóng của một toán tử bao đóng. Sau đó mục này tính hàm Möbius của một dàn các tập dưới, và dùng nó để giải thích các giá trị của đa thức thứ tự tại các số nguyên âm.

## Toán tử bao đóng

Một *toán tử bao đóng* trên một dàn hữu hạn $L$ là một ánh xạ $x \mapsto \overline{x}$ trên $L$ thỏa mãn $x \le \overline{x}$, $\overline{x} \le \overline{y}$ khi $x \le y$, và $\overline{\overline{x}} = \overline{x}$. Với dàn gồm mọi tập con của một tập $E$, đó là ba tính chất của @sec:dml-closure. Một phần tử $x$ là *đóng* nếu $\overline{x} = x$. Gọi $Q$ là tập các phần tử đóng, với thứ tự của $L$, và gọi $\mu_Q$ là hàm Möbius của nó. Phần tử $\hat{1}$ luôn đóng, vì $\hat{1} \le \overline{\hat{1}} \le \hat{1}$.

::: proposition prop:mfl-closure (Bao đóng và hàm Möbius) {lean="none: Mathlib has `ClosureOperator` and `IncidenceAlgebra.mu`, but not this result; planned for Math3/D13/Ch06Mobius.lean, which is not written yet"}
Cho $x \mapsto \overline{x}$ là một toán tử bao đóng trên một dàn hữu hạn $L$, với tập $Q$ gồm các phần tử đóng. Cho $x \in L$ và $w \in Q$, và đặt $\mu_Q(x, w) = 0$ khi $x \in Q$ và $x \not\le w$. Khi đó

$$ \sum_{z \ge x, \; \overline{z} = w} \mu(x, z) = \begin{cases} \mu_Q(x, w) & \text{nếu } x \in Q, \\ 0 & \text{nếu } x < \overline{x}. \end{cases} $$ {#eq:mfl-closure}
:::

::: proof
Cố định $x$, và với $w \in Q$, gọi $F(w)$ là vế trái của @eq:mfl-closure. Cho $v \in Q$. Với $z \in L$, ta có $\overline{z} \le v$ khi và chỉ khi $z \le v$: nếu $z \le v$, thì $\overline{z} \le \overline{v} = v$, và nếu $\overline{z} \le v$, thì $z \le \overline{z} \le v$. Vậy

$$ \sum_{w \in Q, \; w \le v} F(w) = \sum_{z \ge x, \; \overline{z} \le v} \mu(x, z) = \sum_{x \le z \le v} \mu(x, z) = \delta(x, v) . $$

Các phương trình này, mỗi phương trình cho một $v \in Q$, xác định từng giá trị $F(v)$ một theo một mở rộng tuyến tính của $Q$. Nếu $x \notin Q$, thì $\delta(x, v) = 0$ với mọi $v \in Q$, nên $F = 0$. Nếu $x \in Q$, thì $F(w) = 0$ trừ khi $w \ge x$, vì $\overline{z} \ge z \ge x$. Vậy các phương trình trở thành $\sum_{x \le w \le v} F(w) = \delta(x, v)$, và $w \mapsto \mu_Q(x, w)$ cũng thỏa mãn chúng. Do đó $F(w) = \mu_Q(x, w)$.
:::

Phần 1 của @thm:mfl-weisner là một trường hợp của kết quả này. Cho $a > \hat{0}$, và đặt $\overline{x} = x \vee a$. Các phần tử đóng là các phần tử của $[a, \hat{1}]$, và $\hat{0}$ không đóng. Vậy @eq:mfl-closure với $x = \hat{0}$ chính là @eq:mfl-weisner. Tổng quát hơn, khi $x = \hat{0}$ và $w = \hat{1}$, công thức này cho biết: nếu $\overline{\hat{0}} \ne \hat{0}$, thì tổng các giá trị $\mu(\hat{0}, z)$ trên các phần tử $z$ thỏa mãn $\overline{z} = \hat{1}$ bằng $0$.

::: example ex:mfl-closure-three (Một toán tử bao đóng trên ba điểm)
Lấy toán tử bao đóng trong phần tự kiểm tra của @sec:dml-closure, trên các tập con của $\{1, 2, 3\}$: $\overline{\varnothing} = \varnothing$, và $\overline{X} = X \cup \{3\}$ khi $X \ne \varnothing$. Ở đây $\varnothing$ là tập đóng. Các tập đóng là $\varnothing$, $3$, $13$, $23$ và $123$, và các giá trị Möbius của $Q$ tính từ $\varnothing$ là $1$, $-1$, $0$, $0$, $0$. @fig:mfl-closure cho thấy @eq:mfl-closure với $x = \varnothing$ tạo ra chúng như thế nào. Chẳng hạn, các tập có bao đóng $123$ là $12$ và $123$, và $\mu(\varnothing, 12) + \mu(\varnothing, 123) = 1 - 1 = 0$. Với $x = 1$, một tập không đóng, các tập $z \ge 1$ có bao đóng $13$ là $1$ và $13$, và $\mu(1, 1) + \mu(1, 13) = 1 - 1 = 0$.
:::

::: figure fig:mfl-closure {fig=d13-mfl-closure width=0.8}
Bên trái: các tập con của $\{1, 2, 3\}$ với các giá trị $\mu(\varnothing, z)$. Các tập đóng là các chấm lớn, và mỗi đường dày nối một tập không đóng với bao đóng của nó. Bên phải: các tập đóng với các giá trị $\mu_Q(\varnothing, w)$. Mỗi giá trị bên phải là tổng các giá trị bên trái của các tập có bao đóng đó.
:::

## Hàm Möbius của một dàn các tập dưới

Cho $P$ là một tập sắp thứ tự hữu hạn, và cho $J(P)$ là dàn các tập dưới của nó (@def:brk-down-sets), với $\hat{0} = \varnothing$ và $\hat{1} = P$.

::: proposition prop:mfl-down-sets (Hàm Möbius của các tập dưới) {lean="none: Mathlib has `LowerSet` and `IncidenceAlgebra.mu`, but not this result; planned for Math3/D13/Ch06Mobius.lean, which is not written yet"}
Cho $D \subseteq E$ là các tập dưới của một tập sắp thứ tự hữu hạn $P$. Khi đó $\mu(D, E) = (-1)^{\lvert E \setminus D \rvert}$ nếu $E \setminus D$ là một phản xích, và $\mu(D, E) = 0$ trong trường hợp còn lại.
:::

::: proof
Đặt $R = E \setminus D$, với thứ tự của $P$. Ta chỉ ra rằng $F \mapsto F \setminus D$ là một đẳng cấu từ đoạn $[D, E]$ của $J(P)$ lên $J(R)$. Cho $F$ là một tập dưới với $D \subseteq F \subseteq E$. Nếu $p \le q$ với $q \in F \setminus D$ và $p \in R$, thì $p \in F \setminus D$. Vậy $F \setminus D$ là một tập dưới của $R$. Ngược lại, cho $G$ là một tập dưới của $R$, và cho $p \le q$ với $q \in D \cup G$. Nếu $q \in D$, thì $p \in D$. Nếu $q \in G$ và $p \notin D$, thì $p \in E$, vì $E$ là một tập dưới, nên $p \in R$ và do đó $p \in G$. Vậy $D \cup G$ là một tập dưới. Hai ánh xạ là ngược của nhau và bảo toàn quan hệ bao hàm.

Vậy $\mu(D, E) = \mu_{J(R)}(\varnothing, R)$. Các nguyên tử của $J(R)$ là các tập $\{p\}$ với $p$ tối tiểu trong $R$, và một hội của các nguyên tử là một tập gồm các phần tử tối tiểu. Nếu $R$ là một phản xích, thì $J(R)$ là dàn gồm mọi tập con của $R$, và @thm:mob-boolean cho $(-1)^{\lvert R \rvert}$. Nếu $R$ không phải là một phản xích, thì $R$ không phải là một tập gồm các phần tử tối tiểu của $R$, nên nó không phải là một hội của các nguyên tử, và @cor:mfl-atoms cho $0$.
:::

Với $D = \varnothing$ và $E = P$, ta được $\mu(\varnothing, P) = (-1)^{\lvert P \rvert}$ nếu $P$ là một phản xích, và $0$ trong trường hợp còn lại. Theo phần 3 của @prop:brk-zeta-values và @prop:brk-zeta-order, giá trị này là $\Omega(P, -1)$. Với $P = 2 + 1$ (@ex:brk-two-one), tập $P$ không phải là một phản xích, nên $\Omega(2 + 1, -1) = 0$, đúng như @eq:lnx-omega-two-one cho. Bây giờ ta tìm mọi giá trị tại các số âm.

## Luật thuận nghịch cho đa thức thứ tự

::: definition def:mfl-strict-order-polynomial (Đa thức thứ tự ngặt) {lean="none: planned for Math3/D13/Ch06Mobius.lean, which is not written yet"}
Cho $P$ là một tập sắp thứ tự hữu hạn, và cho $m \ge 0$. Khi đó $\Omega^{\circ}(P, m)$ là số ánh xạ $f : P \to [m]$ sao cho $x < y$ kéo theo $f(x) < f(y)$. Các ánh xạ này *bảo toàn thứ tự ngặt*.
:::

Vậy $\Omega(P, m)$ đếm các ánh xạ với $x \le y \Rightarrow f(x) \le f(y)$, còn $\Omega^{\circ}(P, m)$ đếm các ánh xạ với $x < y \Rightarrow f(x) < f(y)$. Một ánh xạ bảo toàn thứ tự ngặt thì bảo toàn thứ tự.

::: theorem thm:mfl-reciprocity (Luật thuận nghịch cho đa thức thứ tự) {lean="none: Mathlib has no order polynomial; planned for Math3/D13/Ch06Mobius.lean, which is not written yet"}
Cho $P$ là một tập sắp thứ tự hữu hạn có $n$ phần tử. Với mỗi số nguyên $m \ge 1$,

$$ \Omega(P, -m) = (-1)^n \, \Omega^{\circ}(P, m) . $$ {#eq:mfl-reciprocity}

Vậy $\Omega^{\circ}(P, m)$ là một đa thức theo $m$.
:::

::: proof
Đặt $Q = J(P)$ và $\eta = \zeta - \delta$ trong đại số liên thuộc của $Q$. Ta tính $\mu^m(\varnothing, P)$ theo hai cách.

Cách thứ nhất. Theo @prop:mob-zeta-powers, $\eta^i(\varnothing, P)$ là số $b_i$ các xích $\varnothing = D_0 \subset \dots \subset D_i = P$, và $\eta^i = 0$ khi $i > n$. Từ $\zeta = \delta + \eta$ ta có $\mu = \sum_{j \ge 0} (-1)^j \eta^j$, vì tích của tổng hữu hạn này với $\delta + \eta$ bằng $\delta$. Một tích của $m$ tổng như vậy chứa $\eta^i$ một lần cho mỗi cách viết $i = j_1 + \dots + j_m$ với mọi $j_k \ge 0$. Có $\binom{m + i - 1}{i}$ cách, và $(-1)^i \binom{m + i - 1}{i} = \binom{-m}{i}$ xem như các đa thức. Vậy

$$ \mu^m(\varnothing, P) = \sum_{i \ge 0} b_i \binom{-m}{i} = Z(Q, -m) = \Omega(P, -m) , $$

theo phần 2 của @prop:brk-zeta-values và theo @prop:brk-zeta-order, xem như các đồng nhất thức giữa các đa thức.

Cách thứ hai. Theo định nghĩa của phép nhân,

$$ \mu^m(\varnothing, P) = \sum \mu(D_0, D_1) \, \mu(D_1, D_2) \cdots \mu(D_{m-1}, D_m) , $$

trong đó tổng lấy trên mọi dãy tập dưới $\varnothing = D_0 \subseteq D_1 \subseteq \dots \subseteq D_m = P$. Các lớp $D_k \setminus D_{k-1}$ có tổng kích thước bằng $n$. Theo @prop:mfl-down-sets, một hạng tử bằng $(-1)^n$ nếu mỗi lớp là một phản xích, và bằng $0$ trong trường hợp còn lại. Một dãy như vậy cho ánh xạ $f$, trong đó $f(x)$ là số $k$ nhỏ nhất với $x \in D_k$. Vì các $D_k$ là các tập dưới, $f$ bảo toàn thứ tự. Vì các lớp $f^{-1}(k)$ là các phản xích, $x < y$ cho $f(x) \ne f(y)$, nên $f(x) < f(y)$. Ngược lại, một ánh xạ $f$ bảo toàn thứ tự ngặt cho các tập dưới $D_k = \{x : f(x) \le k\}$, với các lớp là các phản xích. Vậy $\mu^m(\varnothing, P) = (-1)^n \, \Omega^{\circ}(P, m)$.
:::

Với $P = \varnothing$, cả hai vế của @eq:mfl-reciprocity đều bằng $1$. Với $m = 1$, một ánh xạ bảo toàn thứ tự ngặt vào $[1]$ chỉ tồn tại khi $P$ là một phản xích, và định lý cho lại @prop:mfl-down-sets với $D = \varnothing$ và $E = P$.

Ta kiểm tra định lý trên ba tập sắp thứ tự. Với một phản xích có $n$ phần tử, $\Omega(P, m) = m^n$, nên $\Omega(P, -m) = (-1)^n m^n$, và mọi ánh xạ đều bảo toàn thứ tự ngặt, nên $\Omega^{\circ}(P, m) = m^n$. Với một xích $x_1 < x_2$, $\Omega(P, m) = \binom{m + 1}{2}$ và $\Omega(P, -m) = \frac{(-m)(-m + 1)}{2} = \binom{m}{2}$, và số này đếm các cặp $f(x_1) < f(x_2)$. Với $2 + 1$, @eq:lnx-omega-two-one cho $\Omega(2 + 1, -m) = -\frac{m^2 (m - 1)}{2}$. Một ánh xạ bảo toàn thứ tự ngặt có $f(a) < f(b)$, theo $\binom{m}{2}$ cách, và $f(c)$ tùy ý, nên $\Omega^{\circ}(2 + 1, m) = \frac{m^2 (m - 1)}{2}$. @fig:mfl-reciprocity cho thấy các giá trị.

::: figure fig:mfl-reciprocity {fig=d13-mfl-reciprocity width=0.75}
Đa thức thứ tự $\Omega(2 + 1, m) = m^2 (m + 1)/2$ tại $m = -3, \dots, 3$. Tại $m = 1, 2, 3$, nó đếm các ánh xạ bảo toàn thứ tự: $1$, $6$, $18$. Tại $m = -1, -2, -3$, các giá trị $0$, $-2$, $-9$ của nó là $-\Omega^{\circ}(2 + 1, k)$ với $k = 1, 2, 3$.
:::

::: check chk:mfl-closures

1. Trong @ex:mfl-closure-three, kiểm tra @eq:mfl-closure cho tập đóng $x = 3$ và mỗi tập đóng $w \ge 3$.
2. Cho $P$ là tập sắp thứ tự chỉ có các quan hệ $a < c$ và $b < c$. Tìm $\mu(\varnothing, P)$, $\mu(\{a\}, P)$ và $\mu(\varnothing, \{a, b\})$ trong $J(P)$.
3. Với cùng tập $P$ đó, đếm các ánh xạ bảo toàn thứ tự ngặt vào $[2]$, và so sánh với $\Omega(P, -2)$.
:::
