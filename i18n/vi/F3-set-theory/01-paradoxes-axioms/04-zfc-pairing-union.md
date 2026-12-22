---
title: Cặp, hợp và tập lũy thừa
source: content/F3-set-theory/01-paradoxes-axioms/04-zfc-pairing-union.md
source_hash: "7ad9da26"
translator: agent
reviewed_by: ""
---

Tiên đề tách chỉ tạo ra các tập nhỏ hơn: mỗi tập mà nó cho là một tập con của một tập mà bạn đã có. Áp dụng cho $\emptyset$, nó không cho gì mới, vì mỗi tập con của $\emptyset$ là $\emptyset$. Để dựng các tập lớn hơn ta cần các tiên đề nói rằng các tập lớn hơn tồn tại. Mục này đưa ra ba tiên đề như vậy. Với chúng, từ $\emptyset$ ta dựng được các tập $\{\emptyset\}$, $\{\emptyset, \{\emptyset\}\}$ và mọi tập hữu hạn mà bạn viết được bằng dấu ngoặc nhọn.

## Cặp

::: definition def:zfc-pairing (Tiên đề cặp)
**Tiên đề cặp** phát biểu rằng với hai tập bất kỳ $a$ và $b$ có một tập chứa cả hai:
$$ \forall a \, \forall b \, \exists c \, (a \in c \wedge b \in c) . $$
:::

::: lean def:zfc-pairing
:::

Tiên đề cho một tập $c$ nào đó có $a$ và $b$ ở trong, có thể cùng với các phần tử khác. Sau đó tiên đề tách cắt ra $\{x \in c : x = a \vee x = b\}$, có đúng các phần tử $a$ và $b$. Theo tiên đề ngoại diên nó là duy nhất, và ta viết nó là $\{a, b\}$, *cặp* của $a$ và $b$. Với $a = b$ ta được $\{a, a\} = \{a\}$, *tập đơn tử* của $a$.

Nhiều sách phát biểu tiên đề với chữ “đúng”: có một tập mà các phần tử của nó đúng là $a$ và $b$. Dạng yếu của tiên đề dễ kiểm tra trong một mô hình hơn, và cùng với tiên đề tách nó cho dạng mạnh. Ta dùng cùng khuôn mẫu này cho hợp và tập lũy thừa.

::: example ex:zfc-first-sets (Các tập đầu tiên)
Từ $\emptyset$, tiên đề cặp cho $\{\emptyset\}$, rồi $\{\{\emptyset\}\}$ và $\{\emptyset, \{\emptyset\}\}$. Các tập này đều khác nhau. Tập $\emptyset$ không có phần tử nào, $\{\emptyset\}$ và $\{\{\emptyset\}\}$ mỗi tập có một phần tử, và chúng khác nhau vì $\emptyset \ne \{\emptyset\}$. Tập $\{\emptyset, \{\emptyset\}\}$ có hai phần tử. Vậy tiên đề cặp tạo ra vô hạn tập, nhưng mỗi tập có nhiều nhất hai phần tử.
:::

## Hợp

::: definition def:zfc-union (Tiên đề hợp)
**Tiên đề hợp** phát biểu rằng với mỗi tập $A$ có một tập chứa mỗi phần tử của mỗi phần tử của $A$:
$$ \forall A \, \exists U \, \forall Y \, \forall x \, \bigl( (x \in Y \wedge Y \in A) \to x \in U \bigr) . $$
:::

::: lean def:zfc-union
:::

Với tiên đề tách ta được tập $\bigcup A = \{x \in U : \exists Y \in A \; x \in Y\}$, *hợp* của $A$. Các phần tử của nó là các phần tử của các phần tử của $A$. Với hai tập, $A \cup B = \bigcup \{A, B\}$. Đây là phép hợp của F1, và nó cần hai tiên đề: tiên đề cặp để lập $\{A, B\}$, và tiên đề hợp để mở nó ra. @fig:zfc-pairing-union cho thấy cả hai tiên đề như các phép toán trên cây.

::: figure fig:zfc-pairing-union {fig=f3-zfc-pairing-union width=0.95}
Các tập được vẽ thành cây: các con của một nút là các phần tử của nó. Trái: cặp $\{a, b\}$ là một gốc mới đặt trên $a$ và $b$. Phải: hợp $\bigcup A$ bỏ đi tầng trên cùng của $A$. Các phần tử của nó là các cháu của gốc của $A$, và một phần tử xuất hiện dưới hai con chỉ được tính một lần.
:::

::: example ex:zfc-union-small (Một phép hợp)
Cho $A = \{\{1, 2\}, \{2, 3\}, \{4\}\}$. Khi đó $\bigcup A = \{1, 2, 3, 4\}$. Cho $B = \{\emptyset, \{\emptyset\}\}$. Các phần tử của nó là $\emptyset$, không có phần tử nào, và $\{\emptyset\}$, có phần tử là $\emptyset$. Vậy $\bigcup B = \{\emptyset\}$. Ngoài ra $\bigcup \emptyset = \emptyset$ và $\bigcup \{a\} = a$ với mỗi tập $a$.
:::

Với tiên đề cặp và tiên đề hợp ta được mỗi tập hữu hạn mà ta liệt kê được. Tập $\{a, b, c\}$ là $\{a, b\} \cup \{c\}$, và $\{a_1, \dots, a_n\}$ là $\{a_1, \dots, a_{n-1}\} \cup \{a_n\}$. Đây là một phép đệ quy trong siêu ngôn ngữ: với mỗi danh sách mà bạn viết ra, các tiên đề cho tập đó. Chương 2 biến các số tự nhiên thành tập, và khi đó “với mỗi $n$” trở thành một phát biểu bên trong lý thuyết.

## Tập lũy thừa

::: definition def:zfc-power-set (Tiên đề tập lũy thừa)
**Tiên đề tập lũy thừa** phát biểu rằng với mỗi tập $A$ có một tập chứa mỗi tập con của $A$:
$$ \forall A \, \exists P \, \forall x \, (x \subseteq A \to x \in P) . $$
:::

::: lean def:zfc-power-set
:::

Với tiên đề tách ta được $\mathcal{P}(A) = \{x \in P : x \subseteq A\}$, *tập lũy thừa* của $A$, mà các phần tử của nó đúng là các tập con của $A$. Theo @thm:cantor-power-set nó lớn hơn $A$: không có toàn ánh nào từ $A$ lên $\mathcal{P}(A)$. Vậy tiên đề tập lũy thừa là tiên đề đầu tiên làm cho các tập lớn hơn về cỡ, chứ không chỉ về số lượng.

::: example ex:zfc-power-small (Tập lũy thừa của các tập nhỏ)
$\mathcal{P}(\emptyset) = \{\emptyset\}$, vì tập con duy nhất của $\emptyset$ là $\emptyset$. Khi đó $\mathcal{P}(\{\emptyset\}) = \{\emptyset, \{\emptyset\}\}$ và
$$ \mathcal{P}(\{\emptyset, \{\emptyset\}\}) = \{\emptyset, \{\emptyset\}, \{\{\emptyset\}\}, \{\emptyset, \{\emptyset\}\}\} . $$
Mỗi bước từ $A$ tới $\mathcal{P}(A)$ đưa một tập có $n$ phần tử tới một tập có $2^n$ phần tử, nên các cỡ là $0, 1, 2, 4, 16, 65536$, và cứ thế. Mục 1.7 đếm các tập này bằng một chương trình.
:::

Tiên đề tập lũy thừa không vô hại như vẻ ngoài của nó. Nó nói rằng mọi tập con của $A$ tạo thành một tập, nhưng nó không nói có những tập con nào. Với $A$ hữu hạn ta liệt kê được chúng. Với $A = \omega$, tập các số tự nhiên của Mục 1.5, các tập con của $\omega$ gồm mọi tập mà ta định nghĩa được và nhiều tập mà ta không định nghĩa được. Các câu hỏi về $\mathcal{P}(\omega)$, như giả thuyết continuum của Chương 8, không được các tiên đề quyết định.

## Tích cần các tiên đề này

Tích $A \times B$ của F1 là một tập các cặp có thứ tự. Chương 2 định nghĩa cặp $(a, b)$ là tập $\{\{a\}, \{a, b\}\}$. Nếu $a \in A$ và $b \in B$, thì $\{a\}$ và $\{a, b\}$ là các tập con của $A \cup B$, nên $(a, b)$ là một tập con của $\mathcal{P}(A \cup B)$. Vậy $A \times B$ được cắt ra bằng tiên đề tách từ $\mathcal{P}(\mathcal{P}(A \cup B))$. Cả bốn tiên đề của mục này và Mục 1.3 đều tham gia.

::: check chk:zfc-pairing-union
1. Hãy tính $\bigcup \{\{\emptyset\}, \{\emptyset, \{\emptyset\}\}\}$ và $\bigcup \bigcup \{\{\{\emptyset\}\}\}$.
2. Chỉ ra rằng $\bigcup \mathcal{P}(A) = A$ với mỗi tập $A$.
3. Sự tồn tại của $\{a, b, c\}$ dùng những tiên đề nào?
:::
