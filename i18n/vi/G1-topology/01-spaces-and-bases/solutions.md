---
title: Lời giải
source: content/G1-topology/01-spaces-and-bases/solutions.md
source_hash: "b0bc05ce"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:tsp-axioms
1. Không. Hợp $\{a\} \cup \{b\} = \{a, b\}$ không thuộc họ này.
2. Không. Phần bù của nó, tập các số lẻ, là vô hạn.
3. Cho $d$ là một mêtric trên $\{0, 1\}$ và $r = d(0, 1)$. Khi đó $B(0, r) = \{0\}$ là mở đối với $d$. Trong không gian Sierpiński, tập mở duy nhất chứa $0$ là $\{0, 1\}$.
:::

::: answer chk:tsp-closed
1. Các tập đóng là $\varnothing$, $\{0\}$ và $\{0, 1\}$. Với $\{1\}$, bao đóng là $\{0, 1\}$, phần trong là $\{1\}$ và biên là $\{0\}$. Với $\{0\}$, bao đóng là $\{0\}$, phần trong là $\varnothing$ và biên là $\{0\}$.
2. Theo quy tắc phần bù, $X \setminus \operatorname{int} A = \overline{X \setminus A}$. Do đó $\partial A = \overline{A} \cap (X \setminus \operatorname{int} A) = \overline{A} \cap \overline{X \setminus A}$, một giao của hai tập đóng.
3. Lấy $A = \mathbb{Q}$. Khi đó $\operatorname{int} A = \varnothing$, nên $\overline{\operatorname{int} A} = \varnothing$, còn $\overline{A} = \mathbb{R}$.
:::

::: answer chk:tsp-neighbourhoods
1. Tập $[0, 1]$ là một lân cận của $1/2$, vì $(0, 1) \subseteq [0, 1]$. Nó không là lân cận của $1$, vì mỗi khoảng mở quanh $1$ có những điểm lớn hơn $1$. Tập $\mathbb{Q}$ không là lân cận của $0$, vì mỗi khoảng mở quanh $0$ có những điểm vô tỉ.
2. Lân cận duy nhất của $0$ là $\{0, 1\}$, nên dãy hội tụ về $0$. Tập $\{1\}$ là một lân cận của $1$ không chứa số hạng nào (mọi số hạng đều bằng $0$), nên $1$ không là giới hạn.
3. Vì $\{x\}$ là một lân cận của $x$, một dãy hội tụ về $x$ đúng khi $x_n = x$ với mọi $n$ đủ lớn.
:::

::: answer chk:tsp-bases
1. Có. Nếu $U$ mở và $x \in U$ thì có một khoảng $(x - r, x + r)$ nằm trong $U$, và ta có thể lấy $r < 1/2$. Dùng phần 2 của @thm:tsp-basis-criterion.
2. Không: $[0, 1] \cap [1, 2] = \{1\}$ không chứa khoảng $[a, b]$ nào với $a < b$, nên tính chất 2 không thỏa. Với $a \le b$, họ này chứa các tập $[a, a] = \{a\}$. Khi đó nó là một cơ sở, và nó sinh ra tôpô rời rạc.
3. Phần bù $(-\infty, a) \cup [b, \infty)$ là hợp của các tập $[a - n, a)$ và $[b, b + n)$ với $n \ge 1$.
:::

::: answer chk:tsp-subbases
1. Một giao hữu hạn các tia $(a, \infty)$ lại là một tia như thế, hoặc là $\mathbb{R}$. Một hợp các tia $(a_i, \infty)$ là tia $(a, \infty)$ với $a = \inf a_i$, hoặc là $\mathbb{R}$. Vậy các tập mở là $\varnothing$, $\mathbb{R}$ và các tia $(a, \infty)$. Với các tia đóng, $[a, \infty) \cap (-\infty, a] = \{a\}$, nên mỗi điểm là mở và tôpô là rời rạc.
2. Có. Phần bù của nó là tập gồm $0$ và các số thứ tự kế tiếp. Mỗi điểm này là cô lập, nên phần bù là một hợp các tập mở.
3. Nó hội tụ về $(1/2, 1)$. Không có điểm $(1/2, t)$ nào nằm trên $(1/2, 1)$, nên mỗi tập mở quanh $(1/2, 1)$ chứa các điểm từ $(1/2, 1)$ đến một điểm $q$ nào đó với $q_1 > 1/2$. Khi $1/2 + 1/n < q_1$, điểm $(1/2 + 1/n, 0)$ nằm giữa hai điểm này.
:::

::: answer chk:tsp-link-n2
1. Có. Với $(a, b)$ mà $a > 0$, mỗi điểm $(x, y)$ của quả cầu $B((a, b), a)$ có $|x - a| < a$, nên $x > 0$. Quanh $(1, 5)$, lấy quả cầu bán kính $1$.
2. Có. Một quả cầu $B(x, r)$ nằm trong một tập mở $U$ chứa quả cầu $B(x, \min(r, 1/2))$, nên phần 2 của @thm:tsp-basis-criterion áp dụng được.
:::

## Bài tập

::: solution exr:tsp-five-families
1. Có. Một hợp các tia $(a_i, \infty)$ là $(\inf a_i, \infty)$ hoặc $\mathbb{R}$, và giao của hai tia là tia nhỏ hơn.
2. Không. Hợp các tia $[1/n, \infty)$ là $(0, \infty)$, tập này không thuộc họ.
3. Có. Các hợp của những phần tử khác rỗng và các giao của hai phần tử đều chứa $0$.
4. Không. Hợp các tập $\{n\}$ với $n \ge 1$ là $\mathbb{N} \setminus \{0\}$, tập này không hữu hạn và cũng không bằng $\mathbb{N}$.
5. Có. Nếu mỗi tập của một họ đóng dưới phép $n \mapsto -n$ thì các hợp và các giao của chúng cũng vậy.
:::

::: solution exr:tsp-two-points
Có bốn tôpô: $\{\varnothing, X\}$, $\{\varnothing, \{a\}, X\}$, $\{\varnothing, \{b\}, X\}$ và tôpô rời rạc. Với một mêtric $d$ và $r = d(a, b)$, các quả cầu $B(a, r) = \{a\}$ và $B(b, r) = \{b\}$ là mở. Vậy mỗi mêtric cho tôpô rời rạc, và chỉ có tôpô rời rạc là khả mêtric.
:::

::: solution exr:tsp-cofinite-closure
Các tập đóng là $\mathbb{Z}$ và các tập hữu hạn, và mỗi tập mở khác rỗng là vô hạn với phần bù hữu hạn. Các số chẵn tạo thành một tập vô hạn, nên bao đóng của nó là $\mathbb{Z}$. Phần trong của nó là $\varnothing$, vì các số lẻ tạo thành một tập vô hạn, và biên là $\mathbb{Z}$. Tập $\{0, 1, 2\}$ là đóng, phần trong của nó là $\varnothing$, và biên của nó là $\{0, 1, 2\}$. Tập $\mathbb{Z} \setminus \{0\}$ là mở và vô hạn, nên bao đóng của nó là $\mathbb{Z}$ và biên của nó là $\{0\}$.
:::

::: solution exr:tsp-order-nat
1. $\{0\} = (\leftarrow, 1)$ và $\{n\} = (n - 1, n + 1)$ với $n \ge 1$.
2. Cũng các tập đó cho thấy mỗi $\{n\}$ là mở. Không có điểm nào lớn hơn $\omega$, nên các tập cơ sở chứa $\omega$ là $[0, \omega]$ và các tia $(a, \to) = (a, \omega]$. Mỗi tập này chứa mọi $n > a$. Vậy $\{\omega\}$ không mở, và $n \to \omega$.
:::

::: solution exr:tsp-closure-union
1. Theo @prop:tsp-closure-limit-points, $x \notin \overline{A} \cup \overline{B}$ đúng khi có các tập mở $U \ni x$ không giao $A$ và $V \ni x$ không giao $B$. Khi đó $U \cap V$ là một tập mở quanh $x$ không giao $A \cup B$. Ngược lại, một tập mở quanh $x$ không giao $A \cup B$ thì không giao $A$ và không giao $B$.
2. Mỗi $A_i$ nằm trong hợp, nên $\overline{A_i}$ nằm trong bao đóng của hợp. Trong $\mathbb{R}$, các tập $\{1/n\}$ là đóng, và bao đóng của hợp của chúng chứa $0$.
3. $A \cap B$ nằm trong $\overline{A}$ và trong $\overline{B}$, là các tập đóng. Với $A = \mathbb{Q}$ và $B = \mathbb{R} \setminus \mathbb{Q}$, vế trái là $\varnothing$ và vế phải là $\mathbb{R}$.
:::

::: solution exr:tsp-cofinite-sequences
1. Một lân cận $N$ của $x$ chứa một tập mở có phần bù hữu hạn $F$. Mỗi giá trị trong $F$ chỉ xuất hiện hữu hạn lần, nên $x_n \notin F$ với mọi $n$ đủ lớn, và khi đó $x_n \in N$.
2. Giới hạn duy nhất là $0$. Cho $N$ là một lân cận của $0$, chứa một tập con mở có phần bù $F$ hữu hạn và không chứa $0$. Các số hạng $1, 2, 3, \dots$ mỗi số xuất hiện một lần, nên từ một chỉ số nào đó trở đi, mỗi số hạng hoặc bằng $0$ hoặc nằm ngoài $F$. Với $x \ne 0$, tập mở $\mathbb{N} \setminus \{0\}$ quanh $x$ bỏ sót vô hạn số hạng.
:::

::: solution exr:tsp-product-order
1. Các tập $X$ và $Y$ là hợp của các tập cơ sở, nên các tích phủ $X \times Y$. Nếu $(x, y) \in (B_1 \times C_1) \cap (B_2 \times C_2)$, chọn $B_3 \ni x$ trong $B_1 \cap B_2$ và $C_3 \ni y$ trong $C_1 \cap C_2$. Khi đó $(x, y) \in B_3 \times C_3 \subseteq (B_1 \times C_1) \cap (B_2 \times C_2)$.
2. Các tích là các hộp mở $(a, b) \times (c, d)$. Mỗi đĩa quanh một điểm chứa một hộp quanh điểm đó, và mỗi hộp chứa một đĩa. Theo @prop:tsp-finer-bases, hai cơ sở cho cùng một tôpô.
:::

::: solution exr:tsp-sorgenfrey
1. Phần bù của $[a, b)$ là mở theo @chk:tsp-bases. Vậy $(-\infty, 0)$, phần bù của tập mở $[0, \infty)$, là mở, và hai tập này rời nhau và phủ $\mathbb{R}$.
2. Một lân cận của $0$ chứa một khoảng $[0, \varepsilon)$ nào đó, và $1/n$ nằm trong khoảng đó khi $n > 1/\varepsilon$. Tôpô của $\mathbb{R}_{\ell}$ mịn hơn tôpô thông thường, nên một giới hạn trong $\mathbb{R}_{\ell}$ cũng là giới hạn trong $\mathbb{R}$, và chỉ $0$ là có thể. Nhưng $[0, 1)$ là một tập mở quanh $0$ không chứa số hạng $-1/n$ nào.
:::

::: solution exr:tsp-minimal-basis
Cho $\mathcal{B}$ là một cơ sở. Vì $U_x$ mở và chứa $x$, có một $B \in \mathcal{B}$ với $x \in B \subseteq U_x$. Tập mở $B$ chứa $x$, nên $U_x \subseteq B$, và $B = U_x$. Các tập $U_x$ tạo thành một cơ sở theo @thm:tsp-basis-criterion, vì mỗi tập mở $U \ni x$ chứa $U_x$.
:::

::: solution exr:tsp-interior-axioms
Các tập mở phải là các tập $U$ với $i(U) = U$, nên có nhiều nhất một tôpô. Các tập này tạo thành một tôpô. Trước hết, $i(X) = X$, và $i(\varnothing) \subseteq \varnothing$. Quy tắc cho $A \cap B$ cho ta giao của hai tập như thế. Quy tắc đó cũng cho thấy $A \subseteq B$ kéo theo $i(A) = i(A \cap B) = i(A) \cap i(B) \subseteq i(B)$. Nếu $i(U_j) = U_j$ với mỗi $j$ và $U = \bigcup_j U_j$, thì $U_j = i(U_j) \subseteq i(U)$, nên $U \subseteq i(U) \subseteq U$.

Phần trong của $A$ trong tôpô này là $i(A)$. Tập $i(A)$ là mở, vì $i(i(A)) = i(A)$, và nó nằm trong $A$. Nếu $U = i(U)$ nằm trong $A$ thì $U = i(U) \subseteq i(A)$. Vậy $i(A)$ là tập mở lớn nhất nằm trong $A$.
:::

::: solution exr:tsp-seven
1. Chứng minh của @thm:tsp-fourteen cho $cicU = cU$ với $U$ mở. Với $U = iB$, đẳng thức này là $cici = ci$. Với một tập đóng $F$, từ $iF \subseteq F$ ta có $ciF \subseteq F$ và $iciF \subseteq iF$. Ngoài ra, từ $iF \subseteq ciF$ ta có $iF \subseteq iciF$. Vậy $iciF = iF$, và với $F = cB$, đẳng thức này là $icic = ic$.
2. Vì $ii = i$ và $cc = c$, một từ theo $i$ và $c$ rút gọn được thành một từ xen kẽ. Theo phần 1, một từ xen kẽ có từ bốn chữ trở lên còn rút gọn được nữa. Các từ xen kẽ có nhiều nhất ba chữ là bảy từ trong danh sách.
3. Các tập là $A$, $iA = (0, 1) \cup (1, 2)$, $cA = [0, 2] \cup \{3\} \cup [4, 5]$, $icA = (0, 2) \cup (4, 5)$, $ciA = [0, 2]$, $iciA = (0, 2)$ và $cicA = [0, 2] \cup [4, 5]$. Hãy xem mỗi tập chứa những điểm nào trong các điểm $0$, $1$, $3$, $9/2$ và $4 + \sqrt{2}/2$. Bảy mẫu là 00110, 00000, 11111, 01011, 11000, 01000 và 11011, đôi một khác nhau.
:::

::: solution exr:tsp-fourteen-distinct
Quỹ đạo của $A$ dưới bao đóng và phần bù đóng dưới $i = kck$. Vậy nó chứa bảy tập của @exr:tsp-seven và các phần bù của chúng. Bảy tập này đôi một khác nhau và mỗi tập chứa $1/2$. Các phần bù của chúng đôi một khác nhau và không chứa $1/2$, nên đây là 14 tập khác nhau. Theo @thm:tsp-fourteen, không có thêm tập nào.
:::

::: hint exr:tsp-kuratowski-paper
Với phần 1, nếu $A \subseteq B$ thì $c(B) = c(A \cup B) = c(A) \cup c(B)$. Khi đó $A \subseteq (A \setminus B) \cup B$ cho $c(A) \subseteq c(A \setminus B) \cup c(B)$.
:::

::: hint exr:tsp-hausdorff-axioms
Với phần 1, cho $x \in U_y \cap U_z$. Tiên đề (C) cho các lân cận của $x$ nằm trong $U_y$ và nằm trong $U_z$, và (B) cho một lân cận thứ ba nằm trong cả hai. Với phần 2, mỗi $U_x$ là một tập cơ sở, nên nó mở. Ngược lại, một tập mở quanh $x$ chứa một tập cơ sở $U_y \ni x$, và (C) cho một $U_x \subseteq U_y$. Với phần 3, hãy thử tôpô thô trên hai điểm.
:::

::: solution exr:tsp-count-compute
1. Chương trình in ra 1, 1, 4, 29, 355, 6942 và 209 527.
2. Quy tắc $y \in U_x$ xác định một tiền thứ tự: nó phản xạ, và bắc cầu theo quy tắc thứ hai cho các tập $U_x$. Nó phản đối xứng đúng khi các tập $U_x$ đôi một khác nhau. Các số đếm là 1, 1, 3, 19, 219, 4231 và 130 023 với $n = 0, \dots, 6$.
3. Quỹ đạo lớn nhất có $2n$ tập với $1 \le n \le 6$.
4. Một đáp án có $U_0 = \{0, \dots, 6\}$, $U_1 = \{1, 2\}$, $U_2 = \{2\}$, $U_3 = \{3, 4\}$, $U_4 = \{4\}$, $U_5 = U_6 = \{5, 6\}$, và tập $A = \{2, 3, 5\}$.
:::

::: solution exr:tsp-lean
Mathlib có cả hai sự kiện:

```lean
example {X : Type*} [TopologicalSpace X] (s : Set X) :
    IsOpen s ↔ ∀ x ∈ s, s ∈ nhds x :=
  isOpen_iff_mem_nhds

example {X : Type*} [TopologicalSpace X] (s t : Set X) :
    closure (s ∪ t) = closure s ∪ closure t :=
  closure_union
```
:::
