---
title: Tập mở và tập đóng
source: content/N2-multivariable-calculus/02-open-sets-continuity/01-top-open-sets.md
source_hash: "7919786c"
translator: agent
reviewed_by: ""
---

Trên đường thẳng, một khoảng mở có chỗ trống ở cả hai phía của mỗi điểm của nó, và một khoảng đóng chứa các điểm mút của nó. Trong $\mathbb{R}^n$ các khoảng trở thành các hình cầu, và các điểm mút trở thành mép của một tập.

::: definition def:open-ball (Hình cầu mở và hình cầu đóng)
Cho $\mathbf{a} \in \mathbb{R}^n$ và $r > 0$. **Hình cầu mở** tâm $\mathbf{a}$ bán kính $r$ là tập
$$ B(\mathbf{a}, r) = \{ \mathbf{x} \in \mathbb{R}^n : \lVert \mathbf{x} - \mathbf{a} \rVert < r \} , $$
và **hình cầu đóng** là $\overline{B}(\mathbf{a}, r) = \{ \mathbf{x} \in \mathbb{R}^n : \lVert \mathbf{x} - \mathbf{a} \rVert \le r \}$.
:::

::: lean def:open-ball
:::

Trong $\mathbb{R}$ hình cầu mở $B(a, r)$ là khoảng $(a - r, a + r)$. Trong $\mathbb{R}^2$ nó là một hình tròn không có đường tròn bao quanh, và trong $\mathbb{R}^3$ là một khối cầu không có mặt cầu bao quanh. Định nghĩa dùng chuẩn Euclid. Một hình cầu của chuẩn max là một hình vuông hoặc một hình lập phương, và theo @thm:norms-equivalent mỗi hình cầu của một chuẩn chứa một hình cầu cùng tâm của chuẩn kia. Vậy mọi khái niệm của chương này, vốn chỉ đòi hỏi có một hình cầu nào đó nằm trong một tập, là như nhau với mọi chuẩn trên $\mathbb{R}^n$.

::: definition def:open-set (Tập mở)
Một tập $U \subseteq \mathbb{R}^n$ là **mở** nếu với mỗi $\mathbf{a} \in U$ có một $r > 0$ sao cho $B(\mathbf{a}, r) \subseteq U$.
:::

::: lean def:open-set
:::

::: definition def:closed-set (Tập đóng)
Một tập $F \subseteq \mathbb{R}^n$ là **đóng** nếu phần bù $\mathbb{R}^n \setminus F$ của nó là mở.
:::

::: lean def:closed-set
:::

Bán kính $r$ có thể phụ thuộc vào điểm. Gần mép của một hình tròn mở bán kính phải nhỏ, nhưng nó không bao giờ bằng 0.

::: proposition prop:top-balls-open (Hình cầu mở là mở, và hình cầu đóng là đóng)
Với mỗi $\mathbf{a} \in \mathbb{R}^n$ và $r > 0$, hình cầu $B(\mathbf{a}, r)$ là mở và hình cầu $\overline{B}(\mathbf{a}, r)$ là đóng.
:::

::: proof
Cho $\mathbf{x} \in B(\mathbf{a}, r)$ và $s = r - \lVert \mathbf{x} - \mathbf{a} \rVert > 0$. Với $\mathbf{y} \in B(\mathbf{x}, s)$ bất đẳng thức tam giác cho
$$ \lVert \mathbf{y} - \mathbf{a} \rVert \le \lVert \mathbf{y} - \mathbf{x} \rVert + \lVert \mathbf{x} - \mathbf{a} \rVert < s + \lVert \mathbf{x} - \mathbf{a} \rVert = r , $$
nên $B(\mathbf{x}, s) \subseteq B(\mathbf{a}, r)$. Với hình cầu đóng, cho $\mathbf{x}$ là một điểm của phần bù, nên $\lVert \mathbf{x} - \mathbf{a} \rVert > r$, và đặt $s = \lVert \mathbf{x} - \mathbf{a} \rVert - r > 0$. Với $\mathbf{y} \in B(\mathbf{x}, s)$,
$$ \lVert \mathbf{y} - \mathbf{a} \rVert \ge \lVert \mathbf{x} - \mathbf{a} \rVert - \lVert \mathbf{x} - \mathbf{y} \rVert > \lVert \mathbf{x} - \mathbf{a} \rVert - s = r . $$
Vậy $B(\mathbf{x}, s)$ nằm trong phần bù, và phần bù là mở.
:::

::: lean prop:top-balls-open
:::

::: example ex:top-open-closed-sets (Mở, đóng, hay không phải cả hai)
1. Nửa mặt phẳng $\{(x, y) : y > 0\}$ là mở: với một điểm $(a, b)$ có $b > 0$, hình cầu $B((a, b), b)$ nằm trong nó, vì mỗi điểm của hình cầu có $|y - b| < b$.
2. Nửa mặt phẳng $\{(x, y) : y \ge 0\}$ là đóng, vì phần bù $\{y < 0\}$ của nó là mở theo cùng lập luận.
3. Tập $\{(x, y) : 0 < x \le 1\}$ không mở cũng không đóng. Mỗi hình cầu quanh $(1, 0)$ chứa các điểm có $x > 1$, nên tập không mở. Mỗi hình cầu quanh $(0, 0)$, một điểm của phần bù, chứa các điểm của tập, nên phần bù không mở.
4. Một điểm đơn lẻ $\{\mathbf{a}\}$ là đóng, vì phần bù của nó là mở: với $\mathbf{x} \ne \mathbf{a}$ hình cầu $B(\mathbf{x}, \lVert \mathbf{x} - \mathbf{a} \rVert)$ không chứa $\mathbf{a}$.
5. Toàn không gian $\mathbb{R}^n$ và tập rỗng $\varnothing$ vừa mở vừa đóng. Tập rỗng là mở vì nó không có điểm nào để kiểm tra.
:::

::: pitfall
"Đóng" không phải là ngược lại của "mở". Một tập có thể mở, đóng, vừa mở vừa đóng, hoặc không mở cũng không đóng, như @ex:top-open-closed-sets cho thấy. Để chứng minh một tập là đóng, hãy chứng minh phần bù của nó là mở, hoặc dùng phép thử bằng dãy của @sec:top-sequences.
:::

::: proposition prop:top-unions-intersections (Hợp và giao)
1. Hợp của một họ bất kỳ các tập mở là mở, và giao của hữu hạn tập mở là mở.
2. Giao của một họ bất kỳ các tập đóng là đóng, và hợp của hữu hạn tập đóng là đóng.
:::

::: proof
1. Nếu $\mathbf{a}$ nằm trong hợp, nó nằm trong một trong các tập $U$, và một hình cầu $B(\mathbf{a}, r) \subseteq U$ nằm trong hợp. Nếu $\mathbf{a}$ nằm trong $U_1 \cap \dots \cap U_m$, có các hình cầu $B(\mathbf{a}, r_i) \subseteq U_i$. Hình cầu có bán kính nhỏ nhất $r = \min(r_1, \dots, r_m) > 0$ nằm trong mỗi $U_i$.
2. Phần bù của một giao là hợp của các phần bù, và phần bù của một hợp là giao của các phần bù, theo các luật De Morgan (@prop:sets-de-morgan-families). Áp dụng phần 1 cho các phần bù.
:::

::: lean prop:top-unions-intersections
:::

Chữ "hữu hạn" là quan trọng. Các hình cầu mở $B(\mathbf{0}, 1/k)$ với $k = 1, 2, 3, \dots$ có giao là $\{\mathbf{0}\}$, không phải là tập mở. Các hình cầu đóng $\overline{B}(\mathbf{0}, 1 - 1/k)$ có hợp là $B(\mathbf{0}, 1)$, không phải là tập đóng.

## Phần trong, bao đóng và biên

Mỗi tập $A$ có một phần mở lớn nhất và một tập đóng nhỏ nhất bao quanh nó. Khi đó các điểm của $\mathbb{R}^n$ chia thành ba loại, như trong @fig:top-interior-boundary.

::: definition def:interior (Phần trong)
Một điểm $\mathbf{a}$ là một [điểm trong]{.idx} của một tập $A \subseteq \mathbb{R}^n$ nếu có một hình cầu $B(\mathbf{a}, r)$ nằm trong $A$. **Phần trong** $\operatorname{int} A$ là tập các điểm trong của $A$.
:::

::: lean def:interior
:::

::: definition def:closure (Bao đóng)
**Bao đóng** $\overline{A}$ của một tập $A \subseteq \mathbb{R}^n$ là tập các điểm $\mathbf{a}$ sao cho mỗi hình cầu $B(\mathbf{a}, r)$ chứa một điểm của $A$.
:::

::: lean def:closure
:::

::: definition def:boundary (Biên)
**Biên** của một tập $A \subseteq \mathbb{R}^n$ là tập $\partial A = \overline{A} \setminus \operatorname{int} A$. Một điểm $\mathbf{a}$ nằm trong $\partial A$ khi mỗi hình cầu $B(\mathbf{a}, r)$ chứa một điểm của $A$ và một điểm của phần bù của $A$.
:::

::: lean def:boundary
:::

::: figure fig:top-interior-boundary {fig=n2-interior-boundary width=0.6}
Một tập $A$ của mặt phẳng và ba điểm. Một hình tròn nhỏ quanh điểm trong $\mathbf{a}$ nằm trong $A$. Mỗi hình tròn quanh điểm biên $\mathbf{b}$ gặp $A$ và phần bù của nó. Một hình tròn nhỏ quanh điểm $\mathbf{c}$ không gặp $A$, nên $\mathbf{c}$ không nằm trong bao đóng.
:::

Với hình tròn đơn vị mở $D = B(\mathbf{0}, 1)$ của mặt phẳng, $\operatorname{int} D = D$, bao đóng là hình tròn đóng $\overline{B}(\mathbf{0}, 1)$, và biên là đường tròn đơn vị. Hình tròn đóng có cùng phần trong, bao đóng và biên. Một tập cũng có thể có biên lớn. Cho $A$ là tập các điểm của mặt phẳng có hai tọa độ hữu tỉ. Mỗi hình cầu chứa các điểm của $A$ và các điểm không thuộc $A$, theo tính trù mật của các số hữu tỉ (@thm:reals-rationals-dense). Vậy $\operatorname{int} A = \varnothing$, $\overline{A} = \mathbb{R}^2$ và $\partial A = \mathbb{R}^2$.

::: proposition prop:top-interior-closure (Phần trong và bao đóng)
Cho $A \subseteq \mathbb{R}^n$. Khi đó:

1. $\operatorname{int} A$ là mở, và mỗi tập mở nằm trong $A$ thì nằm trong $\operatorname{int} A$;
2. $\overline{A}$ là đóng, và mỗi tập đóng chứa $A$ thì chứa $\overline{A}$;
3. $A$ là mở khi và chỉ khi $A = \operatorname{int} A$, và đóng khi và chỉ khi $A = \overline{A}$.
:::

::: proof
1. Cho $\mathbf{a} \in \operatorname{int} A$, với $B(\mathbf{a}, r) \subseteq A$. Mỗi điểm $\mathbf{x}$ của $B(\mathbf{a}, r)$ có một hình cầu $B(\mathbf{x}, s) \subseteq B(\mathbf{a}, r) \subseteq A$ theo @prop:top-balls-open, nên $\mathbf{x} \in \operatorname{int} A$. Do đó $B(\mathbf{a}, r) \subseteq \operatorname{int} A$, và $\operatorname{int} A$ là mở. Nếu $U \subseteq A$ là mở, mỗi điểm của $U$ có một hình cầu nằm trong $U$, do đó nằm trong $A$, nên $U \subseteq \operatorname{int} A$.
2. Một điểm không nằm trong $\overline{A}$ khi và chỉ khi có một hình cầu quanh nó không gặp $A$, tức là nằm trong phần bù $A^c$. Vậy phần bù của $\overline{A}$ là $\operatorname{int}(A^c)$, là mở theo phần 1, và $\overline{A}$ là đóng. Nếu $F \supseteq A$ là đóng, thì $F^c$ là một tập mở nằm trong $A^c$, nên $F^c \subseteq \operatorname{int}(A^c)$ theo phần 1, và $\overline{A} \subseteq F$.
3. Nếu $A$ là mở, phần 1 với $U = A$ cho $A \subseteq \operatorname{int} A$, và $\operatorname{int} A \subseteq A$ luôn đúng. Ngược lại $A = \operatorname{int} A$ là mở theo phần 1. Khẳng định về tập đóng suy ra theo cùng cách từ phần 2.
:::

::: lean prop:top-interior-closure
:::

::: check chk:top-open-sets
1. Tập $\{(x, y) : x^2 + y^2 < 1, \ x \ne 0\}$ có mở không? Nó có đóng không?
2. Tìm phần trong, bao đóng và biên của khoảng $[0, 1) \times \{0\}$ trong $\mathbb{R}^2$.
:::
