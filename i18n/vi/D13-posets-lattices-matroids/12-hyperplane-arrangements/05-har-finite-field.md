---
title: "Các điểm trên một trường hữu hạn"
source: content/D13-posets-lattices-matroids/12-hyperplane-arrangements/05-har-finite-field.md
source_hash: "5fcf51f2"
translator: agent
reviewed_by: ""
---

@sec:har-opening đã đếm các điểm của $\mathbb{F}_p^2$ không nằm trên đường thẳng nào của trường hợp 1 và tìm được giá trị của đa thức đặc trưng tại $t = p$. Mục này chứng minh điều đó cho mọi sắp xếp trên $\mathbb{Q}$ và mọi số nguyên tố $p$ nằm ngoài một tập hữu hạn được chỉ rõ. Trong mục này, $p$ luôn là một số nguyên tố.

## Rút gọn modulo một số nguyên tố

Cho $\mathcal{A}$ là một sắp xếp trong $\mathbb{Q}^n$. Nhân mỗi phương trình với một mẫu số chung của các hệ số của nó. Khi đó $a_H \in \mathbb{Z}^n$ và $b_H \in \mathbb{Z}$ với mỗi $H \in \mathcal{A}$. Hai phương trình có thể xác định cùng một siêu phẳng: $x + y = 1$ và $2x + 2y = 2$ cho cùng một đường thẳng của $\mathbb{Q}^2$, và $\mathcal{A}$ chỉ chứa đường thẳng này một lần, với một phương trình được chọn. Cho $\bar{a}_H \in \mathbb{F}_p^n$ và $\bar{b}_H \in \mathbb{F}_p$ là các số dư modulo $p$. Nếu $\bar{a}_H \neq 0$, đặt $H_p = \{ x \in \mathbb{F}_p^n : \bar{a}_H \cdot x = \bar{b}_H \}$.

Việc rút gọn có thể phá vỡ cấu trúc. Các điểm $x = 0$ và $x = 3$ của $\mathbb{Q}$ là hai siêu phẳng song song. Modulo $3$, cả hai phương trình trở thành $x = 0$, và hai siêu phẳng trở thành một. Ta cần một phép thử phát hiện những số nguyên tố như vậy.

Với $k \ge 1$, một *định thức con* cỡ $k \times k$ của một ma trận là định thức của một ma trận con có $k$ hàng và $k$ cột. Định thức con cỡ $0 \times 0$ bằng $1$.

::: lemma lem:har-minors (Hạng tính bằng các định thức con) {lean="none: Mathlib has `Matrix.rank` and `Matrix.det` but not this statement in this form; planned for Math3/D13/Ch12Arrangements.lean, which is not written yet"}
Trên mọi trường, hạng của một ma trận $A$ là số $k$ lớn nhất sao cho $A$ có một định thức con cỡ $k \times k$ khác không.
:::

::: proof
Cho $\operatorname{rank} A = \rho$. Cho $S$ là một ma trận con cỡ $k \times k$ với $\det S \neq 0$. Theo @thm:det-invertible, $S$ khả nghịch, nên các cột của nó độc lập. Khi đó $k$ cột của $A$ chứa các cột của $S$ cũng độc lập, và $k \le \rho$ theo @thm:row-rank-column-rank. Ngược lại, không gian hàng của $A$ có số chiều $\rho$, nên có $\rho$ hàng nào đó của $A$ độc lập. Chúng lập thành một ma trận $\rho \times n$ có hạng $\rho$, và ma trận này có $\rho$ cột độc lập. Các cột này lập thành một ma trận con cỡ $\rho \times \rho$ có hạng $\rho$. Ma trận con đó khả nghịch, và định thức của nó khác $0$.
:::

Cho $A$ là một ma trận có các phần tử nguyên, và cho $\bar{A}$ là rút gọn của nó modulo $p$. Mỗi định thức con của $A$ là một số nguyên. Theo công thức @thm:det-formula, một định thức là một tổng các tích có dấu của các phần tử, nên định thức con của $\bar{A}$ là số dư của định thức con tương ứng của $A$. Do đó $\operatorname{rank} \bar{A} \le \operatorname{rank} A$, vì mọi định thức con của $A$ có cỡ lớn hơn hạng đều là số nguyên $0$. Nếu có một định thức con khác không của $A$, có cỡ $\operatorname{rank} A$ và không chia hết cho $p$, thì $\operatorname{rank} \bar{A} = \operatorname{rank} A$ theo @lem:har-minors.

Với mỗi $\mathcal{B} \subseteq \mathcal{A}$, chọn một định thức con khác không $m_{\mathcal{B}}$ của $A_{\mathcal{B}}$ có cỡ $\operatorname{rank} A_{\mathcal{B}}$, và một định thức con khác không $m'_{\mathcal{B}}$ của $[A_{\mathcal{B}} \mid b_{\mathcal{B}}]$ có cỡ $\operatorname{rank} [A_{\mathcal{B}} \mid b_{\mathcal{B}}]$. Đặt
$$ N = \prod_{\mathcal{B} \subseteq \mathcal{A}} m_{\mathcal{B}} \, m'_{\mathcal{B}} , $$ {#eq:har-bad-primes}
đây là một số nguyên khác không. Với hai điểm $0$ và $3$ của $\mathbb{Q}$, tập gồm cả hai điểm có $[A_{\mathcal{B}} \mid b_{\mathcal{B}}] = \bigl[\begin{smallmatrix} 1 & 0 \\ 1 & 3 \end{smallmatrix}\bigr]$ với định thức con $3$, và mọi định thức con còn lại có thể được chọn bằng $1$. Vậy $N = 3$.

::: theorem thm:har-finite-field (Đếm điểm) {lean="none: Mathlib has `ZMod` and `Fintype.card` but no arrangements; planned for Math3/D13/Ch12Arrangements.lean, which is not written yet"}
Cho $\mathcal{A}$ là một sắp xếp trong $\mathbb{Q}^n$ với các phương trình có hệ số nguyên, cho $N$ như trong @eq:har-bad-primes, và cho $p$ là một số nguyên tố không chia hết $N$.

1. Mỗi $\bar{a}_H$ khác $0$, và $H \mapsto H_p$ là đơn ánh. Vậy $\mathcal{A}_p = \{ H_p : H \in \mathcal{A} \}$ là một sắp xếp trong $\mathbb{F}_p^n$.
2. Với mỗi $\mathcal{B} \subseteq \mathcal{A}$, đặt $\mathcal{B}_p = \{ H_p : H \in \mathcal{B} \}$. Khi đó $\operatorname{rank} \mathcal{B}_p = \operatorname{rank} \mathcal{B}$. Tập $\mathcal{B}_p$ là tập con tâm khi và chỉ khi $\mathcal{B}$ là tập con tâm, và trong trường hợp này $\dim \bigcap \mathcal{B}_p = \dim \bigcap \mathcal{B}$.
3. Số điểm của $\mathbb{F}_p^n$ không nằm trên siêu phẳng nào của $\mathcal{A}_p$ là $\chi(\mathcal{A}, p)$.
:::

::: proof
*Phần 1.* Với $\mathcal{B} = \{H\}$, định thức con $m_{\mathcal{B}}$ là một phần tử khác không của $a_H$, và $p$ không chia hết nó, nên $\bar{a}_H \neq 0$. Cho $H \neq K$ trong $\mathcal{A}$ và $\mathcal{B} = \{H, K\}$. Vì $H \neq K$, vectơ $(a_K, b_K)$ không phải là một bội của $(a_H, b_H)$, nên $[A_{\mathcal{B}} \mid b_{\mathcal{B}}]$ có hạng $2$. Số nguyên tố $p$ không chia hết $m'_{\mathcal{B}}$, nên rút gọn của ma trận này cũng có hạng $2$. Vậy $(\bar{a}_K, \bar{b}_K)$ không phải là một bội của $(\bar{a}_H, \bar{b}_H)$, và $H_p \neq K_p$ theo @lem:har-same-hyperplane, phần 1, trên $\mathbb{F}_p$.

*Phần 2.* Số nguyên tố $p$ không chia hết $m_{\mathcal{B}}$ và cũng không chia hết $m'_{\mathcal{B}}$. Vậy $A_{\mathcal{B}}$ và $[A_{\mathcal{B}} \mid b_{\mathcal{B}}]$ giữ nguyên hạng khi rút gọn modulo $p$. Theo @cor:consistency trên $\mathbb{Q}$ và trên $\mathbb{F}_p$, hoặc cả $\mathcal{B}$ và $\mathcal{B}_p$ đều là tập con tâm, hoặc cả hai đều không phải. Các số chiều bằng nhau theo @eq:har-dim.

*Phần 3.* Áp dụng @prop:mob-inclusion-exclusion cho các tập $H_p$ trong $\mathbb{F}_p^n$, ta có
$$ \Bigl\lvert \mathbb{F}_p^n \setminus \bigcup_{H \in \mathcal{A}} H_p \Bigr\rvert = \sum_{\mathcal{B} \subseteq \mathcal{A}} (-1)^{\lvert \mathcal{B} \rvert} \, \Bigl\lvert \bigcap \mathcal{B}_p \Bigr\rvert . $$
Một không gian con afin khác rỗng $v + V$ của $\mathbb{F}_p^n$ có số chiều $d$ thì có $p^d$ điểm, vì mỗi vectơ của $V$ là một tổ hợp của một cơ sở gồm $d$ vectơ theo một cách duy nhất. Theo phần 2, vế phải là tổng của $(-1)^{\lvert \mathcal{B} \rvert} p^{\dim \bigcap \mathcal{B}}$ theo các tập con tâm $\mathcal{B}$. Theo @eq:har-whitney, tổng này là $\chi(\mathcal{A}, p)$.
:::

Theo phần 2 và @eq:har-whitney trên $\mathbb{F}_p$, ta cũng có $\chi(\mathcal{A}_p, t) = \chi(\mathcal{A}, t)$. Chỉ có hữu hạn số nguyên tố chia hết $N$. Một đa thức khác không bậc $d$ có nhiều nhất $d$ nghiệm, nên một đa thức được xác định bởi các giá trị của nó tại vô hạn số nguyên tố. Vì vậy, để tính $\chi(\mathcal{A}, t)$, ta có thể đếm các điểm không nằm trên siêu phẳng nào với mọi số nguyên tố đủ lớn, và tìm một đa thức theo $p$ cho số đếm này. Đây là **phương pháp trường hữu hạn** [@athanasiadis1996].

::: example ex:har-four-lines (Bốn đường thẳng qua một điểm)
Cho $\mathcal{A}$ gồm các đường thẳng $x = 0$, $y = 0$, $x = y$ và $x = -y$ trong $\mathbb{Q}^2$. Cho $p$ là số lẻ. Một điểm không nằm trên đường thẳng nào khi $x \neq 0$ và $y \notin \{0, x, -x\}$, và ba giá trị này khác nhau. Vậy số đếm là $(p - 1)(p - 3)$, và $\chi(\mathcal{A}, t) = (t - 1)(t - 3)$. Với $p = 2$, số đếm là $0$, trong khi $\chi(\mathcal{A}, 2) = -1$. Ở đây $p = 2$ chia hết định thức con $2$ của hai đường thẳng $x = y$ và $x = -y$, và modulo $2$ hai đường thẳng này trở thành một.
:::

@fig:har-points cho thấy phép đếm của @sec:har-opening với $p = 7$.

::: figure fig:har-points {fig=d13-har-points width=0.5}
Tất cả $49$ điểm của $\mathbb{F}_7^2$, với $x$ hướng sang phải và $y$ hướng lên trên, cùng các đường thẳng $x = 0$, $y = 0$ và $x + y = 1$ của trường hợp 1 trong @sec:har-opening. Các điểm nằm trên một đường thẳng được vẽ rỗng. Có $31 = 7^2 - 3 \cdot 7 + 3$ điểm được tô đặc, và chúng không nằm trên đường thẳng nào.
:::

::: check chk:har-finite-field

1. Cho $\mathcal{A}$ gồm các điểm $0$, $2$ và $6$ của $\mathbb{Q}$, với các phương trình $x = 0$, $x = 2$ và $x = 6$. Những số nguyên tố nào chia hết $N$ với mọi cách chọn các định thức con? Với những số nguyên tố nào thì số đếm khác $\chi(\mathcal{A}, p)$?
2. Đếm các điểm của $\mathbb{F}_p^2$ không nằm trên đường thẳng nào trong các đường thẳng $x = 0$, $y = 0$ và $x + y = 0$, với mỗi số nguyên tố $p$. Có thể chọn các định thức con để $N = 1$ không?
3. Trong @ex:har-four-lines, @thm:har-finite-field có áp dụng được cho $p = 3$ không? So sánh số đếm với $\chi(\mathcal{A}, 3)$.
:::
