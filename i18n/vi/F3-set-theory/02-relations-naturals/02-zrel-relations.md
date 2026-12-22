---
title: Tích và quan hệ như những tập hợp
source: content/F3-set-theory/02-relations-naturals/02-zrel-relations.md
source_hash: "9320dae4"
translator: agent
reviewed_by: ""
---

Trong F1, tích Descartes $A \times B$ là tập tất cả các cặp $(a, b)$ với $a \in A$ và $b \in B$ (@def:cartesian-product). Bây giờ các cặp là tập hợp, nên ta phải hỏi xem tập hợp các cặp này có phải là một tập không. Không tiên đề nào của Chương 1 tạo ra nó một cách trực tiếp. Tiên đề tách có thể cắt nó ra từ một tập lớn hơn, nếu ta tìm được một tập chứa mọi cặp đó. Tiên đề tập lũy thừa cho ta một tập như vậy.

## Tích

::: proposition prop:zrel-product-set (Tích là một tập)
Với mọi tập $A$ và $B$ có đúng một tập mà các phần tử của nó là các cặp $(a, b)$ với $a \in A$ và $b \in B$.
:::

::: proof
Cho $a \in A$ và $b \in B$. Khi đó $\{a\}$ và $\{a, b\}$ là các tập con của $A \cup B$, nên chúng là phần tử của $\mathcal{P}(A \cup B)$. Vậy $(a, b) = \{\{a\}, \{a, b\}\}$ là một tập con của $\mathcal{P}(A \cup B)$, và là một phần tử của $\mathcal{P}(\mathcal{P}(A \cup B))$. Tiên đề tách với công thức $\exists a \in A \; \exists b \in B \; z = (a, b)$ cắt ra từ tập này các phần tử $z$ là cặp loại đó. Theo tiên đề ngoại diên, chỉ có một tập như vậy.
:::

::: lean prop:zrel-product-set
:::

::: definition def:zrel-product (Tích)
*Tích* của các tập $A$ và $B$ là tập của @prop:zrel-product-set:
$$ A \times B = \{z \in \mathcal{P}(\mathcal{P}(A \cup B)) : \exists a \in A \; \exists b \in B \; z = (a, b)\} . $$
:::

::: lean def:zrel-product
:::

Chứng minh dùng năm tiên đề: tiên đề cặp và tiên đề hợp cho $A \cup B$, tiên đề tập lũy thừa hai lần, tiên đề tách một lần, và tiên đề ngoại diên cho tính duy nhất. @fig:zrel-product-inside cho thấy các kích thước trong một trường hợp nhỏ. Tập $\mathcal{P}(\mathcal{P}(A \cup B))$ rất lớn, còn tích chỉ là một phần nhỏ của nó.

::: figure fig:zrel-product-inside {fig=f3-zrel-product-inside width=0.95}
Tích nằm trong một tập lũy thừa kép, với $A = \{a, b\}$ và $B = \{c\}$. Trái: tám tập con của $A \cup B = \{a, b, c\}$; bốn tập tô màu nhấn xuất hiện trong các cặp. Phải: $\mathcal{P}(\mathcal{P}(A \cup B))$ có $2^8 = 256$ phần tử. Tiên đề tách giữ lại hai phần tử là các cặp $(a, c)$ và $(b, c)$, và bỏ đi các tập như $\{\{a\}\}$, là cặp $(a, a)$ nhưng có $a \notin B$.
:::

::: example ex:zrel-product-small (Một tích nhỏ)
Cho $A = \{0, 1\}$ và $B = \{0\}$, với $0 = \emptyset$ và $1 = \{0\}$. Khi đó
$$ A \times B = \{(0, 0), (1, 0)\} = \{\{\{0\}\}, \{\{1\}, \{0, 1\}\}\} . $$
Tích của một tập có $m$ phần tử với một tập có $n$ phần tử có $mn$ phần tử, như trong F1 (@prop:sets-product-size), vì theo @thm:zrel-pair các cách chọn $a$ và $b$ khác nhau cho các cặp khác nhau.
:::

## Quan hệ

F1 gọi một tập con của $A \times B$ là một quan hệ từ $A$ tới $B$ (@def:relation). Trong ZFC ta cũng muốn nói về một quan hệ mà không phải nêu $A$ và $B$ trước, nên ta gọi mọi tập các cặp là một quan hệ.

Một *quan hệ* là một tập $R$ mà mọi phần tử của nó đều là cặp có thứ tự. Ta viết $x \mathrel{R} y$ thay cho $(x, y) \in R$. *Tập xác định* và *tập giá trị* của nó là
$$ \operatorname{dom} R = \{x : \exists y \; (x, y) \in R\}, \qquad \operatorname{ran} R = \{y : \exists x \; (x, y) \in R\} . $$

Chúng được viết như các lớp. Chúng có phải là tập không? Tiên đề tách cần một tập chứa chúng, và tiên đề hợp cho ta một tập như vậy. Nếu $(x, y) \in R$ thì $\{x, y\} \in (x, y)$, nên $\{x, y\} \in \bigcup R$, và khi đó $x, y \in \bigcup \bigcup R$. Vậy
$$ \operatorname{dom} R = \{x \in \textstyle\bigcup \bigcup R : \exists y \; (x, y) \in R\}, $$
và tương tự với $\operatorname{ran} R$. Cả hai đều là tập theo tiên đề tách, và $R \subseteq \operatorname{dom} R \times \operatorname{ran} R$.

::: example ex:zrel-union-union (Hợp của một quan hệ)
Cho $R = \{(0, 1), (1, 2)\}$, với $2 = \{0, 1\}$. Các phần tử của các cặp là $\{0\}$, $\{0, 1\}$, $\{1\}$ và $\{1, 2\}$, nên
$$ \textstyle\bigcup R = \{\{0\}, \{0, 1\}, \{1\}, \{1, 2\}\}, \qquad \bigcup \bigcup R = \{0, 1, 2\} . $$
Ở đây $\operatorname{dom} R = \{0, 1\}$ và $\operatorname{ran} R = \{1, 2\}$, và $\bigcup \bigcup R$ là hợp của chúng. Điều này đúng với mọi quan hệ: phép hợp thứ nhất mở các cặp ra, và phép hợp thứ hai mở các tập $\{x\}$ và $\{x, y\}$.
:::

## Các phép toán trên quan hệ

Các phép toán của F1 trên quan hệ cho ra tập theo cùng cách. Mỗi quan hệ mới được tiên đề tách cắt ra từ một tích mà ta đã có.

- *Nghịch đảo* của $R$ là $R^{-1} = \{(y, x) : (x, y) \in R\}$, một tập con của $\operatorname{ran} R \times \operatorname{dom} R$.
- *Hợp thành* của $R$ và $S$ là $S \circ R = \{(x, z) : \exists y \; ((x, y) \in R \wedge (y, z) \in S)\}$, một tập con của $\operatorname{dom} R \times \operatorname{ran} S$.
- *Thu hẹp* của $R$ trên một tập $C$ là $R \restriction C = \{(x, y) \in R : x \in C\}$, một tập con của $R$.
- *Ảnh* của $C$ qua $R$ là $R[C] = \{y : \exists x \in C \; (x, y) \in R\}$, một tập con của $\operatorname{ran} R$.

Ở mỗi dòng, tập trong dấu ngoặc được viết như một lớp, và các chữ sau nó nêu tên một tập chứa nó. Tiên đề tách từ tập đó cho quan hệ mới như một tập. Đây là khuôn mẫu của cả chương: để chứng tỏ một tập hợp là một tập, hãy tìm một tập chứa nó, rồi cắt nó ra.

## Quan hệ tương đương và tập thương

Một quan hệ tương đương trên $A$ là một quan hệ $E \subseteq A \times A$ có tính phản xạ, đối xứng và bắc cầu, như trong F1, Chương 6. Lớp của $a \in A$ là $[a] = \{x \in A : x \mathrel{E} a\}$, một tập con của $A$ theo tiên đề tách. Tập thương là tập các lớp:
$$ A/E = \{X \in \mathcal{P}(A) : \exists a \in A \; X = [a]\} . $$
Mỗi lớp là một tập con của $A$, nên tập thương được cắt ra từ $\mathcal{P}(A)$. Đây là bước dựng $\mathbb{Z}$ và $\mathbb{Q}$ trong Mục 2.7, nên các tập thương của F1 (@def:quotient-set) là các tập của ZF.

::: check chk:zrel-relations
1. Hãy liệt kê các phần tử của $\{0, 1\} \times \{1\}$ dưới dạng cặp Kuratowski.
2. Với $R = \{(0, 1), (1, 1)\}$, hãy tính $\bigcup R$, $\bigcup \bigcup R$, $\operatorname{dom} R$ và $R^{-1}$.
3. Tiên đề tách tìm $R \circ R$ bên trong tập nào, với một quan hệ $R$?
:::
