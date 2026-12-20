---
title: Vô hạn và thay thế
source: content/F3-set-theory/01-paradoxes-axioms/05-zfc-infinity-replacement.md
source_hash: "7d1cc682"
translator: agent
reviewed_by: ""
---

Mỗi tập mà các tiên đề của Mục 1.3 và 1.4 cho từ $\emptyset$ đều hữu hạn. Tiên đề cặp, tiên đề hợp và tiên đề tập lũy thừa đưa tập hữu hạn tới tập hữu hạn, và tiên đề tách làm cho các tập nhỏ đi. Vậy không tiên đề nào trong số này cho một tập vô hạn, và Mục 1.7 chỉ ra rằng chúng không thể cho. Mục này thêm hai tiên đề. Tiên đề vô hạn cho một tập vô hạn. Tiên đề thay thế cho ảnh của một tập qua bất kỳ hàm nào mà một công thức định nghĩa.

## Tập quy nạp và tiên đề vô hạn

Với một tập $x$, đặt $S(x) = x \cup \{x\}$, *số kế tiếp* của $x$. Nó là một tập theo tiên đề cặp và tiên đề hợp. Từ $\emptyset$ phép lấy số kế tiếp cho
$$ \emptyset, \quad S(\emptyset) = \{\emptyset\}, \quad S(\{\emptyset\}) = \{\emptyset, \{\emptyset\}\}, \quad \{\emptyset, \{\emptyset\}, \{\emptyset, \{\emptyset\}\}\}, \quad \dots $$
Các tập này có $0, 1, 2, 3, \dots$ phần tử. Chương 2 biến chúng thành các số tự nhiên $0, 1, 2, 3, \dots$, với $n + 1 = S(n)$.

::: definition def:zfc-inductive (Tập quy nạp)
Một tập $I$ là một **tập quy nạp** nếu $\emptyset \in I$ và $S(x) \in I$ với mỗi $x \in I$.
:::

::: lean def:zfc-inductive
:::

Một tập quy nạp chứa $\emptyset$, $S(\emptyset)$, $S(S(\emptyset))$, và cứ thế. Các tập này đều khác nhau (@exr:zfc-successors-differ), nên một tập quy nạp là vô hạn. Chưa có gì trong các tiên đề cho tới đây nói rằng có một tập như vậy.

::: definition def:zfc-infinity (Tiên đề vô hạn)
**Tiên đề vô hạn** phát biểu rằng có một tập quy nạp:
$$ \exists I \, \bigl( \emptyset \in I \wedge \forall x \, (x \in I \to S(x) \in I) \bigr) . $$
:::

::: lean def:zfc-infinity
:::

Trong công thức, $\emptyset \in I$ đại diện cho $\exists e \, (e \in I \wedge \forall z \, \neg (z \in e))$, và $S(x) \in I$ cho một công thức cùng loại. Một tập quy nạp có thể có nhiều phần tử hơn các tập $\emptyset, S(\emptyset), \dots$. Tập quy nạp nhỏ nhất không có phần tử nào khác. Nó là giao của mọi tập quy nạp, là một tập theo @prop:zfc-intersection-set: chọn một tập quy nạp $I$, và đặt
$$ \omega = \{x \in I : x \in J \text{ for each inductive set } J\} . $$
Chương 2 chứng minh rằng $\omega$ là tập quy nạp, rằng nó nằm trong mọi tập quy nạp, và rằng nó là tập $\mathbb{N}$ của F1, cùng với nguyên lý quy nạp của nó. Ở đây ta chỉ cần sự tồn tại của nó.

## Thay thế

Cho $A$ là một tập và $F$ là một hàm lớp, cho bởi một công thức $\psi(x, y)$ sao cho với mỗi $x \in A$ có đúng một $y$ với $\psi(x, y)$. Ta viết $F(x)$ cho $y$ này. Ảnh $F[A] = \{F(x) : x \in A\}$ có phải là một tập không? Các tiên đề cho tới đây không nói như vậy. Tiên đề tách cần một tập chứa mọi giá trị $F(x)$, và không có gì cho một tập như thế.

::: definition def:zfc-replacement (Sơ đồ tiên đề thay thế)
**Sơ đồ tiên đề thay thế** có một tiên đề cho mỗi công thức $\psi(x, y, p_1, \dots, p_k)$ mà trong đó $B$ không tự do. Nó nói: với mọi $p_1, \dots, p_k$ và $A$, nếu mỗi $x \in A$ có đúng một $y$ với $\psi(x, y, p_1, \dots, p_k)$, thì một tập $B$ nào đó chứa $y$ này với mỗi $x \in A$.
:::

::: lean def:zfc-replacement
:::

Với tiên đề tách, $B$ cho ảnh $F[A] = \{y \in B : \exists x \in A \; \psi(x, y)\}$. Vậy tiên đề thay thế nói: ảnh của một tập qua một hàm lớp là một tập. Bạn thay mỗi phần tử $x$ của $A$ bằng $F(x)$, và kết quả lại là một tập. @fig:zfc-replacement cho thấy hình ảnh này.

::: figure fig:zfc-replacement {fig=f3-zfc-replacement width=0.9}
Tiên đề thay thế. Một hàm lớp $F$, cho bởi một công thức, gửi mỗi phần tử của tập $A$ bên trái tới một tập trong lớp $\mathbf{V}$ bên phải. Các giá trị tạo thành tập $F[A]$, được vẽ có biên. Hai phần tử của $A$ có thể có cùng giá trị, nên $F[A]$ có thể có ít phần tử hơn $A$, nhưng không bao giờ nhiều hơn.
:::

::: example ex:zfc-replacement-tower (Một tập cần tiên đề thay thế)
Đặt $F(0) = \omega$ và $F(n + 1) = \mathcal{P}(F(n))$ với mỗi $n \in \omega$. Theo tiên đề thay thế, ảnh $\{\omega, \mathcal{P}(\omega), \mathcal{P}(\mathcal{P}(\omega)), \dots\}$ là một tập, và hợp của nó là một tập lớn hơn mỗi $\mathcal{P}^n(\omega)$. Để dùng tiên đề thay thế ta cần một công thức $\psi(n, y)$ nói rằng “$y = F(n)$”. Chương 2 viết nó bằng định lý đệ quy: $y = F(n)$ khi có một hàm $f$ với tập xác định $S(n)$, $f(0) = \omega$, $f(k + 1) = \mathcal{P}(f(k))$ với mỗi $k < n$, và $f(n) = y$. Không có tiên đề thay thế, các tiên đề của Zermelo không chứng minh được rằng tập này tồn tại (@exr:zfc-fraenkel).
:::

Tiên đề thay thế là tiên đề mà chữ F trong ZFC đại diện. Nó cũng chứa hai tiên đề trước đó.

::: proposition prop:zfc-replacement-separation (Tiên đề tách suy từ tiên đề thay thế)
Mỗi tiên đề tách suy ra từ các tiên đề thay thế và sự tồn tại của $\emptyset$.
:::

::: proof
Cho $A$ là một tập và $\varphi(x)$ là một công thức. Nếu không $x \in A$ nào thỏa $\varphi$, thì $\{x \in A : \varphi(x)\} = \emptyset$. Ngược lại, cố định $a \in A$ với $\varphi(a)$, và đặt
$$ \psi(x, y) \;=\; (\varphi(x) \wedge y = x) \vee (\neg \varphi(x) \wedge y = a) . $$
Với mỗi $x \in A$ có đúng một $y$ như vậy: chính tập $x$ nếu $\varphi(x)$, và $a$ trong trường hợp còn lại. Vậy $\psi$ định nghĩa một hàm lớp $F$ trên $A$. Ảnh $F[A]$ của nó chứa mỗi $x \in A$ với $\varphi(x)$, và giá trị $a$, cũng thỏa $\varphi$. Nó không chứa gì khác. Vậy $F[A] = \{x \in A : \varphi(x)\}$, và đây là một tập theo tiên đề thay thế.
:::

::: lean prop:zfc-replacement-separation
:::

::: proposition prop:zfc-pairing-from-replacement (Tiên đề cặp suy từ tiên đề thay thế)
Tiên đề cặp suy ra từ các tiên đề thay thế, tiên đề tập lũy thừa và sự tồn tại của $\emptyset$.
:::

::: proof
Tập $\mathcal{P}(\mathcal{P}(\emptyset)) = \{\emptyset, \{\emptyset\}\}$ có hai phần tử. Cho $a$ và $b$ là các tập, và đặt $\psi(x, y)$ là $(x = \emptyset \wedge y = a) \vee (x \ne \emptyset \wedge y = b)$. Nó định nghĩa một hàm lớp trên $\{\emptyset, \{\emptyset\}\}$ với các giá trị $a$ và $b$, nên theo tiên đề thay thế $\{a, b\}$ là một tập.
:::

::: lean prop:zfc-pairing-from-replacement
:::

Vậy tiên đề tách và tiên đề cặp không cần làm tiên đề khi ta đã có tiên đề thay thế. Phần lớn các sách vẫn giữ chúng, vì chúng dễ dùng và vì chúng cho thấy mỗi phần của lý thuyết làm gì. @fig:zfc-axiom-map cho thấy tiên đề nào chứng minh tiên đề nào.

::: figure fig:zfc-axiom-map {fig=f3-zfc-axiom-map width=0.9}
Tiên đề nào chứng minh tiên đề nào. Một mũi tên từ một nhóm tiên đề tới một tiên đề nói rằng nhóm đó chứng minh nó. Tiên đề thay thế cùng với tập rỗng chứng minh tiên đề tách, và tiên đề thay thế cùng với tiên đề tập lũy thừa chứng minh tiên đề cặp. Tiên đề tách cùng với một tập bất kỳ chứng minh sự tồn tại của tập rỗng. Tiên đề vô hạn và tiên đề hợp không suy ra từ các tiên đề khác.
:::

::: check chk:zfc-infinity-replacement
1. Hãy viết ra $S(S(S(\emptyset)))$, và đếm số phần tử của nó.
2. Tập $\{\emptyset, \{\emptyset\}\}$ có phải là tập quy nạp không? Hãy nêu lý do.
3. Đặt $F(x) = \{x\}$. $F[\{\emptyset, \{\emptyset\}\}]$ là gì? Nó có cần tiên đề thay thế không, hay tiên đề cặp và tiên đề hợp là đủ?
:::
