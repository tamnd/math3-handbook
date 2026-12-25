---
title: "Các hệ quả"
source: content/T5-local-fields/12-hasse-minkowski/05-lhmk-consequences.md
source_hash: "a40c5f71"
translator: agent
reviewed_by: ""
---

Một định lý về nghiệm cũng là một định lý về giá trị và về sự tương đương. Bây giờ ta rút ra các kết luận này cho $\mathbb{Q}$. Trong mục này, mọi dạng đều không suy biến.

::: corollary cor:lhmk-meyer (Định lý Meyer) {lean="none: chứng minh cần định lý Hasse-Minkowski, mà Mathlib không có"}
Cho $Q$ là một dạng toàn phương hạng $n \geq 5$ trên $\mathbb{Q}$ nhận cả giá trị dương và giá trị âm. Khi đó $Q$ có nghiệm trên $\mathbb{Q}$.
:::

::: proof
Trên $\mathbb{R}$ có nghiệm vì $Q$ không xác định. Trên mỗi $\mathbb{Q}_p$ có nghiệm theo @thm:lqfm-isotropy. Vậy @thm:lhmk-hasse-minkowski cho một nghiệm trên $\mathbb{Q}$.
:::

**Định lý Meyer** đã được biết trước định lý Hasse-Minkowski. Nó nói rằng từ năm biến trở đi, các chỗ hữu hạn không gây trở ngại nào. Cận $5$ là tốt nhất: dạng $x^2 + y^2 + z^2 - 7w^2$ không xác định và không có nghiệm, theo @ex:lhmk-one-bad-place.

::: corollary cor:lhmk-represents (Giá trị) {lean="none: chứng minh cần định lý Hasse-Minkowski, mà Mathlib không có"}
Cho $Q$ là một dạng trên $\mathbb{Q}$ và $a \in \mathbb{Q}^\times$. Khi đó $Q$ biểu diễn $a$ trên $\mathbb{Q}$ khi và chỉ khi $Q$ biểu diễn $a$ trên $\mathbb{Q}_v$ với mỗi chỗ $v$.
:::

::: proof
Theo @cor:lqfm-represents, đây là một khẳng định về các nghiệm của $Q \perp \langle -a \rangle$, trên $\mathbb{Q}$ và trên mỗi $\mathbb{Q}_v$.
:::

## Sự tương đương

::: theorem thm:lhmk-equivalence (Tương đương tại mọi chỗ) {lean="none: chứng minh cần định lý Hasse-Minkowski, mà Mathlib không có"}
Cho $Q$ và $Q'$ là các dạng có cùng hạng trên $\mathbb{Q}$. Chúng tương đương trên $\mathbb{Q}$ khi và chỉ khi chúng tương đương trên $\mathbb{Q}_v$ với mỗi chỗ $v$.
:::

::: proof
Một chiều là hiển nhiên. Với chiều kia, ta dùng quy nạp theo hạng $n$. Với $n = 0$, không có gì phải chứng minh. Cho $n \geq 1$, và giả sử $Q$ và $Q'$ tương đương trên mỗi $\mathbb{Q}_v$. Chọn một số $a \in \mathbb{Q}^\times$ mà $Q$ biểu diễn trên $\mathbb{Q}$. Khi đó $Q$ biểu diễn $a$ trên mỗi $\mathbb{Q}_v$, và $Q'$ cũng vậy. Theo @cor:lhmk-represents, $Q'$ biểu diễn $a$ trên $\mathbb{Q}$. Vậy theo @eq:lqfm-split, ta có
$$ Q \cong \langle a \rangle \perp Q_1 , \qquad Q' \cong \langle a \rangle \perp Q_1' $$
trên $\mathbb{Q}$. Trên mỗi $\mathbb{Q}_v$, ta có thể giản ước $\langle a \rangle$ theo @thm:lqfm-cancellation. Vậy $Q_1$ và $Q_1'$ tương đương trên mỗi $\mathbb{Q}_v$. Theo giả thiết quy nạp, chúng tương đương trên $\mathbb{Q}$, nên $Q$ và $Q'$ cũng vậy.
:::

Trên $\mathbb{Q}_p$, hạng, biệt thức và bất biến Hasse xác định một dạng (@thm:lqfm-classification). Trên $\mathbb{R}$, ký số $(r, s)$ xác định dạng. Vậy lớp của $Q$ trên $\mathbb{Q}$ được cho bởi
$$ n , \qquad d(Q) \in \mathbb{Q}^\times/\mathbb{Q}^{\times 2} , \qquad (r, s) , \qquad \varepsilon_v(Q) \text{ với mọi } v . $$ {#eq:lhmk-invariants}
Chỉ cần biết $d(Q)$ trong $\mathbb{Q}^\times/\mathbb{Q}^{\times 2}$, vì nó cho biệt thức trong mỗi $\mathbb{Q}_v^\times/\mathbb{Q}_v^{\times 2}$. Chỉ có hữu hạn dấu $\varepsilon_v(Q)$ là $-1$.

::: example ex:lhmk-equivalence (Hai cặp dạng hai biến)
1. Các dạng $x^2 + 15y^2$ và $3x^2 + 5y^2$ có biệt thức $15$. Dạng thứ nhất có mọi dấu $(1, 15)_v = 1$. Với dạng thứ hai, $(3, 5)_3 = \left(\frac53\right) = -1$ và $(3, 5)_5 = \left(\frac35\right) = -1$. Vậy chúng không tương đương trên $\mathbb{Q}$. Chúng khác nhau tại các chỗ $3$ và $5$, và tương đương tại mọi chỗ khác.
2. Các dạng $2x^2 + 3y^2$ và $5x^2 + 30y^2$ có biệt thức $6$ và $150 = 6 \cdot 5^2$. Với $(2, 3)$ và với $(5, 30)$, dấu là $-1$ khi và chỉ khi chỗ là $2$ hoặc $3$. Cả hai dạng xác định dương. Vậy chúng tương đương. Một cơ sở cho thấy điều này gồm $(1, 1)$ với giá trị $2 + 3 = 5$, và $(3, -2)$ với giá trị $18 + 12 = 30$. Hai vectơ này trực giao, vì $2 \cdot 3 - 3 \cdot 2 = 0$.
:::

## Những bất biến nào xuất hiện?

Giữa các bất biến có những hệ thức. Các dấu $\varepsilon_v$ có tích bằng $1$, vì chúng là tích của các ký hiệu. Định lý sau nói rằng đây là hệ thức duy nhất giữa các chỗ khác nhau.

::: theorem thm:lhmk-existence (Dạng với các bất biến cho trước) {lean="none: chứng minh cần định lý Hasse-Minkowski, mà Mathlib không có"}
Cho $n \geq 1$, $d \in \mathbb{Q}^\times$, $r, s \geq 0$ với $r + s = n$, và cho $\varepsilon_v \in \{1, -1\}$ với mỗi chỗ $v$. Có một dạng trên $\mathbb{Q}$ hạng $n$ với biệt thức $d$, ký số $(r, s)$ và các bất biến Hasse $\varepsilon_v$ khi và chỉ khi các điều kiện sau đúng:

1. hầu hết các $\varepsilon_v$ bằng $1$, và $\prod_v \varepsilon_v = 1$;
2. nếu $n = 1$ thì mọi $\varepsilon_v$ bằng $1$; nếu $n = 2$ thì $\varepsilon_v = 1$ với mỗi $v$ sao cho $-d$ là bình phương trong $\mathbb{Q}_v$;
3. dấu của $d$ là $(-1)^s$, và $\varepsilon_\infty = (-1)^{s(s - 1)/2}$.
:::

::: proof
*Các điều kiện là cần.* Điều kiện 1 là công thức tích. Điều kiện 2 là @prop:lqfm-existence đối với các số nguyên tố. Với $v = \infty$ và $n = 2$, một dạng có $d < 0$ là không xác định và có $\varepsilon_\infty = 1$. Với điều kiện 3, ta viết dạng trên $\mathbb{R}$ thành $\langle 1, \dots, 1, -1, \dots, -1 \rangle$. Ký hiệu của một cặp là $-1$ khi và chỉ khi cả hai hệ số là $-1$, và có $s(s - 1)/2$ cặp như vậy.

*Các điều kiện là đủ.* Ta đi lên theo $n$. Trước hết, ta ghi lại một nhận xét cho $n \leq 3$: dấu của $d$ và $\varepsilon_\infty$ xác định $s$. Với $s = 0, 1, 2, 3$, các cặp $\bigl( (-1)^s, (-1)^{s(s - 1)/2} \bigr)$ là $(1, 1)$, $(-1, 1)$, $(1, -1)$ và $(-1, -1)$, và chúng khác nhau. Vậy với $n \leq 3$, một dạng có $d$ đúng và các $\varepsilon_v$ đúng thì có ký số đúng.

*Hạng $1$.* Dạng $\langle d \rangle$ có các bất biến cho trước.

*Hạng $2$.* Với mỗi $v$, có $x_v \in \mathbb{Q}_v^\times$ với $(-d, x_v)_v = \varepsilon_v$. Nếu $-d$ là bình phương trong $\mathbb{Q}_v$ thì theo điều kiện 2, $x_v = 1$ dùng được. Nếu không thì cả hai dấu đều xuất hiện. Theo điều kiện 1 và @thm:lhmk-given-symbols với $a_1 = -d$, có $x \in \mathbb{Q}^\times$ với $(-d, x)_v = \varepsilon_v$ với mọi $v$. Dạng $\langle x, xd \rangle$ có biệt thức $d$ và các bất biến Hasse
$$ (x, xd)_v = (x, -x)_v\,(x, -d)_v = \varepsilon_v . $$

*Hạng $3$.* Gọi $B$ là tập các chỗ với $\varepsilon_v = -(-d, -1)_v$. Theo điều kiện 1 và công thức tích, tập này hữu hạn. Theo xấp xỉ yếu, có $c \in \mathbb{Q}^\times$ sao cho $-cd$ không là bình phương trong $\mathbb{Q}_v$ với mọi $v \in B$. Ta tìm một dạng $g$ hạng $2$ với
$$ d(g) = cd , \qquad \varepsilon_v(g) = \varepsilon_v \cdot (c, -d)_v . $$ {#eq:lhmk-rank-two-part}
Theo công thức tích, điều kiện 1 đúng với $g$. Với điều kiện 2, giả sử $-cd$ là bình phương trong $\mathbb{Q}_v$. Khi đó $v \notin B$, và $c$ và $-d$ thuộc cùng một lớp bình phương. Vậy $(c, -d)_v = (-d, -d)_v = (-d, -1)_v = \varepsilon_v$, và $\varepsilon_v(g) = 1$. Với $v = \infty$, điều này cho thấy trường hợp $d(g) < 0$, $\varepsilon_\infty(g) = -1$ không xảy ra. Ba trường hợp còn lại ứng với các ký số $(2, 0)$, $(1, 1)$ và $(0, 2)$, nên điều kiện 3 đúng với một trong ba ký số ấy. Theo trường hợp hạng $2$, dạng $g$ tồn tại. Bây giờ $\langle c \rangle \perp g$ có biệt thức $c \cdot cd = d$, và theo @eq:lqfm-hasse-sum, nó có các bất biến
$$ \varepsilon_v(g) \cdot (c, cd)_v = \varepsilon_v \cdot (c, -d)_v \cdot (c, -d)_v = \varepsilon_v . $$

*Hạng $n \geq 4$.* Ta dùng quy nạp. Với hạng $n - 1 \geq 3$, điều kiện 2 không đòi hỏi gì. Nếu $r \geq 1$ thì $d$, $(r - 1, s)$ và các $\varepsilon_v$ thỏa mãn các điều kiện cho hạng $n - 1$. Gọi $f$ là một dạng với các bất biến này. Khi đó $\langle 1 \rangle \perp f$ có các bất biến cho trước, vì $(1, d)_v = 1$. Nếu $r = 0$ thì $s = n$. Ta tìm một dạng $f$ hạng $n - 1$ với
$$ d(f) = -d , \qquad \varepsilon_v(f) = \varepsilon_v \cdot (-1, -d)_v \quad \text{và ký số } (0, n - 1) . $$
Điều kiện 1 đúng. Dấu của $-d$ là $(-1)^{n - 1}$, nên $(-1, -d)_\infty = (-1)^{n - 1}$. Số mũ của $\varepsilon_\infty(f)$ là $\frac{n(n - 1)}2 - (n - 1) = \frac{(n - 1)(n - 2)}2$ modulo $2$, và đây là điều kiện 3. Vậy $f$ tồn tại, và $\langle -1 \rangle \perp f$ có các bất biến cho trước.
:::

::: example ex:lhmk-existence (Một dạng xác định với một số nguyên tố xấu)
Ta tìm một dạng xác định dương hạng $3$ với $d = 1$ có nghiệm trong $\mathbb{Q}_p$ với mọi $p$, trừ $p = 3$. Theo @thm:lqfm-isotropy, nó phải có $\varepsilon_v = (-1, -1)_v$ với $v \neq 3, \infty$ và $\varepsilon_3 = -(-1, -1)_3 = -1$. Vậy $\varepsilon_2 = \varepsilon_3 = -1$, và mọi dấu khác bằng $1$. Tích bằng $1$, và điều kiện 3 đúng với $s = 0$. Vậy có một dạng như vậy, và nó là duy nhất, sai khác một phép tương đương trên $\mathbb{Q}$.

Đó là dạng $x^2 + 3y^2 + 3z^2$. Biệt thức của nó là $9$, và các bất biến của nó là $(3, 3)_v = (3, -1)_v$, bằng $-1$ khi và chỉ khi $v = 2$ hoặc $v = 3$. Tại chỗ $2$ có nghiệm, vì $1^2 \cdot 3 + 2^2 \cdot 3 = 15$ và $-15 \equiv 1 \pmod 8$ là bình phương trong $\mathbb{Q}_2$.
:::

::: check chk:lhmk-consequences
1. Với những số nguyên $c \geq 1$ nào thì $x^2 + y^2 + z^2 + w^2 - cu^2$ có nghiệm trên $\mathbb{Q}$?
2. Các dạng $x^2 + 6y^2$ và $2x^2 + 3y^2$ có tương đương trên $\mathbb{Q}$ không?
3. Có hay không một dạng xác định dương hạng $4$ trên $\mathbb{Q}$ với $d = 1$ có nghiệm trong $\mathbb{Q}_p$ với mọi số nguyên tố $p$?
:::
