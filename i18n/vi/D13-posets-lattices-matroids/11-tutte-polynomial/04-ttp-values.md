---
title: "Các giá trị"
source: content/D13-posets-lattices-matroids/11-tutte-polynomial/04-ttp-values.md
source_hash: "c3d12616"
translator: agent
reviewed_by: ""
---

Giá trị của $T$ tại một điểm là một tổng có trọng số theo các tập con của $E$. Tại một số điểm, phần lớn các trọng số bằng $0$ và các trọng số còn lại bằng $1$, và khi đó giá trị đếm một họ tập con. Tại những điểm khác, giá trị là một số đếm thuộc loại khác. @fig:ttp-plane cho thấy các điểm của mục này và của các mục sau.

::: figure fig:ttp-plane {fig=d13-ttp-plane width=0.7}
Mặt phẳng của các biến $x$ và $y$. Bốn chấm tại $(1, 1)$, $(2, 1)$, $(1, 2)$ và $(2, 2)$ lần lượt đếm các cơ sở, các tập độc lập, các tập sinh và mọi tập con. Chấm tại $(2, 0)$ đếm các định hướng không chu trình của một đồ thị. Trên đường thẳng $y = 0$, các giá trị cho đa thức sắc độ, và trên đường thẳng $x = 0$, chúng cho đa thức luồng của @sec:ttp-flows. Hypebol $(x - 1)(y - 1) = 2$ mang các đa thức trọng số của các mã nhị phân (@sec:ttp-codes).
:::

## Đếm các tập con

::: proposition prop:ttp-counts (Bốn số đếm) {lean="none: Mathlib has `Matroid.IsBase`, `Matroid.Indep` and `Matroid.Spanning` but no Tutte polynomial; planned for Math3/D13/Ch11Tutte.lean, which is not written yet"}
Cho $M$ là một matroid trên $E$. Khi đó $T(M; 1, 1)$ là số cơ sở của $M$, $T(M; 2, 1)$ là số tập độc lập, $T(M; 1, 2)$ là số tập sinh, và $T(M; 2, 2) = 2^{\lvert E \rvert}$.
:::

::: proof
Đặt $x = 2$ và $y = 1$ trong @eq:ttp-tutte. Thừa số $(x - 1)^{r(E) - r(A)}$ bằng $1$ với mọi $A$. Thừa số $(y - 1)^{\lvert A \rvert - r(A)}$ bằng $0^0 = 1$ khi $\lvert A \rvert = r(A)$ và bằng $0$ trong trường hợp còn lại, như đã giải thích sau @def:ttp-tutte. Vậy hạng tử của $A$ bằng $1$ khi và chỉ khi $A$ độc lập, và bằng $0$ trong trường hợp còn lại. Tại $(1, 2)$, hai vai trò đổi chỗ cho nhau: hạng tử bằng $1$ khi và chỉ khi $r(A) = r(E)$, tức là khi $A$ là tập sinh. Tại $(1, 1)$, hạng tử bằng $1$ khi và chỉ khi $A$ vừa độc lập vừa là tập sinh, tức là một cơ sở. Tại $(2, 2)$, mọi hạng tử đều bằng $1$.
:::

Thứ tự của các tọa độ dễ bị nhầm, nên đây là một phép kiểm tra với đồ thị $G$ của @eq:ttp-diamond. Tại $(2, 1)$, đa thức của nó cho $8 + 8 + 2 + 4 + 1 + 1 = 24$: đó là $24$ rừng của @sec:mtd-opening. Tại $(1, 2)$, nó cho $1 + 2 + 1 + 4 + 2 + 4 = 14$: $8$ cây khung, $5$ tập gồm bốn cạnh và toàn bộ tập cạnh. Với $K_4$, giá trị thứ nhất là $38$, tức là số rừng, và số cây khung là $16$. Theo @prop:ttp-duality, số tập độc lập của $M^{*}$ bằng số tập sinh của $M$, điều này cũng suy ra từ phần 2 của @thm:mdm-dual.

Với một đa đồ thị liên thông, giá trị $T(G; 1, 1)$ là số cây khung, và [[matrix-tree-theorem|định lý ma trận-cây]] của D3 (@thm:gmx-matrix-tree) cho số này dưới dạng một định thức. Vậy giá trị này của $T$ dễ tính. @sec:ttp-frontier nói thêm về những giá trị nào dễ tính.

## Đa thức đặc trưng và các cách tô màu

::: proposition prop:ttp-characteristic (Đa thức đặc trưng) {lean="none: Mathlib has no characteristic polynomial of a matroid; planned for Math3/D13/Ch11Tutte.lean, which is not written yet"}
Cho $M$ là một matroid có hạng $r$. Khi đó $\chi(M, t) = (-1)^{r} \, T(M; 1 - t, 0)$.
:::

::: proof
Đặt $x = 1 - t$ và $y = 0$ trong @eq:ttp-tutte. Hạng tử của $A$ trở thành
$$ (-t)^{r - r(A)} \, (-1)^{\lvert A \rvert - r(A)} = (-1)^{r} \, (-1)^{\lvert A \rvert} \, t^{r - r(A)} , $$
vì số mũ $r - 2r(A) + \lvert A \rvert$ của $-1$ có cùng tính chẵn lẻ với $r + \lvert A \rvert$. Vậy $(-1)^r T(M; 1 - t, 0) = \sum_{A} (-1)^{\lvert A \rvert} t^{r - r(A)}$, và theo @prop:glt-subsets, tổng này là $\chi(M, t)$.
:::

Nếu $M$ có một phần tử khuyên, thì cả hai vế đều bằng $0$. Vế trái bằng $0$ theo @def:glt-characteristic, và vế phải bằng $0$ vì một phần tử khuyên cho thừa số $y$ trong @thm:ttp-recursion. Với một đa đồ thị $G$ có $n$ đỉnh và $c$ thành phần liên thông, hạng là $n - c$, và @prop:glt-chromatic cho đa thức sắc độ
$$ P(G, t) = t^{c} \, \chi(M(G), t) = (-1)^{n - c} \, t^{c} \, T(G; 1 - t, 0) . $$ {#eq:ttp-chromatic}
Với đồ thị $G$ của @eq:ttp-diamond, có $n = 4$ đỉnh và $c = 1$ thành phần liên thông, ta có
$$ -t \bigl( (1 - t)^3 + 2(1 - t)^2 + (1 - t) \bigr) = -t (1 - t)(2 - t)^2 = t (t - 1)(t - 2)^2 , $$
chính là giá trị mà cây của @fig:ttp-tree đã cho.

## Các định hướng không chu trình

Một *định hướng* của một đa đồ thị gán cho mỗi cạnh một trong hai hướng của nó. Với một đồ thị đơn, đây là một định hướng theo nghĩa của @def:lcol-orientation. Một khuyên là một chu trình có hướng trong mọi định hướng. Một định hướng là *không chu trình* nếu nó không có chu trình có hướng nào. Gọi $a(G)$ là số định hướng không chu trình của $G$.

::: proposition prop:ttp-acyclic (Các định hướng không chu trình) {lean="none: Mathlib has no orientations of multigraphs and no Tutte polynomial; planned for Math3/D13/Ch11Tutte.lean, which is not written yet"}
Với mọi đa đồ thị $G$, ta có $a(G) = T(G; 2, 0)$.
:::

::: proof
Nếu $G$ có một khuyên, thì $a(G) = 0$, và $T(G; 2, 0) = 0$ vì theo @thm:ttp-recursion, khuyên đó cho thừa số $y$.

Cho $G$ không có khuyên, và cho $e$ và $f$ là hai cạnh song song. Trong một định hướng không chu trình, $e$ và $f$ hướng theo cùng một chiều, vì nếu không thì chúng tạo thành một chu trình có hướng có độ dài $2$. Vậy $a(G) = a(G \setminus e)$. Về phía $T$, cạnh $e$ không là khuyên, và nó không là cầu vì $f$ nối hai đầu mút của nó. Trong $G / e$, cạnh $f$ trở thành một khuyên, nên $T(G / e; 2, 0) = 0$. Theo phần 3 của @thm:ttp-recursion, $T(G; 2, 0) = T(G \setminus e; 2, 0)$. Lặp lại việc này cho đến khi không còn cạnh song song nào.

Vậy ta có thể giả sử rằng $G$ là một đồ thị đơn, có $n$ đỉnh và $c$ thành phần liên thông. D3 phát biểu định lý Stanley (@thm:vcol-stanley) trong Chương 5 của nó và chứng minh định lý này trong Chương 9 bằng xóa và co (@prop:dig-acyclic-recursion): $a(G) = (-1)^{n} P(G, -1)$. Theo @eq:ttp-chromatic tại $t = -1$, ta có
$$ (-1)^{n} P(G, -1) = (-1)^{n} (-1)^{n - c} (-1)^{c} \, T(G; 2, 0) = T(G; 2, 0) . $$
:::

Với $K_4$, công thức này cho $8 + 12 + 4 = 24$. Một định hướng không chu trình của $K_n$ chính là một thứ tự toàn phần trên các đỉnh, nên số đếm là $4! = 24$. Với đồ thị $G$ của @eq:ttp-diamond, nó cho $8 + 8 + 2 = 18$.

::: check chk:ttp-values

1. Tìm số cơ sở, số tập độc lập và số tập sinh của $U_{2,4}$ từ đa thức của nó trong @sec:ttp-recursion, và kiểm tra các số đó bằng cách đếm.
2. Tính $\chi(U_{2,3}, t)$ bằng @prop:ttp-characteristic.
3. Dùng @prop:ttp-acyclic để đếm các định hướng không chu trình của chu trình $C_n$. Kiểm tra đáp án: những định hướng nào của $C_n$ có một chu trình có hướng?
:::
