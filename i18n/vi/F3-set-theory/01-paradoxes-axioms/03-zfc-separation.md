---
title: Ngoại diên, tách và tập rỗng
source: content/F3-set-theory/01-paradoxes-axioms/03-zfc-separation.md
source_hash: "69c4e06e"
translator: agent
reviewed_by: ""
---

$\{1, 2\}$ có phải là cùng một tập với $\{2, 1, 1\}$ không? Trong F1 câu trả lời là có, vì một tập được xác định bởi các phần tử của nó (@prop:extensionality). Trong ZFC đây là tiên đề đầu tiên. Tiên đề thứ hai là dạng an toàn của quy tắc tạo tập ở Mục 1.1. Với hai tiên đề này ta có tập rỗng, các phép giao và hiệu, và định lý đầu tiên của lý thuyết tập hợp: không có tập của mọi tập.

## Ngoại diên

::: definition def:zfc-extensionality (Tiên đề ngoại diên)
**Tiên đề ngoại diên** phát biểu rằng hai tập có cùng các phần tử thì bằng nhau:
$$ \forall a \, \forall b \, \bigl( \forall x \, (x \in a \leftrightarrow x \in b) \to a = b \bigr) . $$
:::

::: lean def:zfc-extensionality
:::

Chiều đảo, rằng các tập bằng nhau có cùng các phần tử, là một luật của logic: các đối tượng bằng nhau có cùng các tính chất. Vậy một tập được xác định bởi các phần tử của nó, và không điều gì khác về nó có ý nghĩa: không phải thứ tự ta liệt kê chúng, và không phải số lần ta liệt kê chúng. Các tập $\{1, 2\}$ và $\{2, 1, 1\}$ có cùng các phần tử, nên chúng bằng nhau.

Tiên đề ngoại diên là công cụ để chứng minh hai tập bằng nhau. Để chỉ ra $a = b$, bạn chỉ ra $a \subseteq b$ và $b \subseteq a$. Đây là phương pháp của F1, Mục 4.2, và giờ nó dựa trên một tiên đề.

## Tách

::: definition def:zfc-separation (Sơ đồ tiên đề tách)
Với mỗi công thức $\varphi(x, p_1, \dots, p_k)$ mà trong đó $b$ không tự do, **sơ đồ tiên đề tách** có tiên đề
$$ \forall p_1 \dots \forall p_k \, \forall A \, \exists b \, \forall x \, \bigl( x \in b \leftrightarrow (x \in A \wedge \varphi(x, p_1, \dots, p_k)) \bigr) . $$
:::

::: lean def:zfc-separation
:::

Tiên đề cho $\varphi$ nói rằng, với mỗi tập $A$ và mỗi cách chọn các tham số, lớp $\{x \in A : \varphi(x)\}$ là một tập. Theo tiên đề ngoại diên tập này là duy nhất, và ta viết nó là $\{x \in A : \varphi(x)\}$. Khác biệt so với quy tắc tạo tập ngây thơ là tập $A$. Tiên đề tách không lập tập hợp tất cả các tập có một tính chất. Nó cắt các tập có tính chất đó ra từ một tập mà bạn đã có. @fig:zfc-separation cho thấy sự khác biệt.

::: figure fig:zfc-separation {fig=f3-zfc-separation width=0.9}
Trái: tiên đề tách. Bên trong một tập $A$ cho trước, các phần tử thỏa $\varphi$ tạo thành tập $\{x \in A : \varphi(x)\}$, được tô đậm. Phải: quy tắc tạo tập ngây thơ lấy các tập có tính chất $\varphi$ từ lớp $\mathbf{V}$ của mọi tập, lớp này không có biên, và kết quả không nhất thiết là một tập.
:::

Tiên đề tách là một sơ đồ: một tiên đề cho mỗi công thức $\varphi$. Một lý thuyết có vô hạn tiên đề không phải là vấn đề. Một chứng minh là hữu hạn, nên nó chỉ dùng hữu hạn tiên đề trong số đó.

## Tập rỗng

Tiên đề tách cần một tập để bắt đầu. Logic của cuốn sách này giả định rằng có ít nhất một đối tượng, và tiên đề vô hạn trong Mục 1.5 cũng cho một tập. Vậy có một tập $A$ nào đó tồn tại.

::: proposition prop:zfc-empty-unique (Tập rỗng)
Có đúng một tập không có phần tử nào.
:::

::: proof
Cho $A$ là một tập. Theo tiên đề tách với công thức $x \ne x$, tập $e = \{x \in A : x \ne x\}$ tồn tại. Mỗi $x$ thỏa $x = x$, nên $e$ không có phần tử nào. Nếu $e'$ là một tập khác không có phần tử nào, thì $e$ và $e'$ có cùng các phần tử, và $e = e'$ theo tiên đề ngoại diên.
:::

::: lean prop:zfc-empty-unique
:::

Ta viết $\emptyset$ cho tập này. Chứng minh cho thấy một khuôn mẫu hay gặp. Một tiên đề cho một tập có một tính chất, và tiên đề ngoại diên làm cho tập đó duy nhất, để ta có thể đặt tên cho nó.

## Giao và hiệu

Với các tập $A$ và $B$, tiên đề tách cho
$$ A \cap B = \{x \in A : x \in B\}, \qquad A \setminus B = \{x \in A : x \notin B\} . $$
Cả hai đều là tập con của $A$. Hợp $A \cup B$ không có dạng này, vì các phần tử của nó không nhất thiết nằm trong một tập cho trước. Mục 1.4 có được nó từ tiên đề hợp.

Tiên đề tách cũng cho giao của một tập khác rỗng các tập. Nếu $\mathcal{F}$ là một tập và $\mathcal{F} \ne \emptyset$, giao của nó là lớp các tập nằm trong mọi phần tử của $\mathcal{F}$.

::: proposition prop:zfc-intersection-set (Giao của một tập các tập)
Cho $\mathcal{F}$ là một tập khác rỗng. Khi đó lớp $\bigcap \mathcal{F} = \{x : \forall F \in \mathcal{F} \; x \in F\}$ là một tập.
:::

::: proof
Chọn $A \in \mathcal{F}$. Mỗi $x$ trong lớp đều thuộc $A$. Vậy lớp bằng $\{x \in A : \forall F \in \mathcal{F} \; x \in F\}$, là một tập theo tiên đề tách với tham số $\mathcal{F}$.
:::

::: lean prop:zfc-intersection-set
:::

Chứng minh không dùng được cho $\mathcal{F} = \emptyset$. Mỗi tập $x$ thỏa “$x \in F$ với mọi $F \in \emptyset$”, nên $\bigcap \emptyset$ sẽ là lớp của mọi tập. Theo định lý tiếp theo, lớp đó không phải là một tập.

## Không có tập của mọi tập

::: theorem thm:zfc-no-universal-set (Không có tập của mọi tập)
Với mỗi tập $A$, tập $\{x \in A : x \notin x\}$ không phải là một phần tử của $A$. Vậy không tập nào chứa mọi tập, và lớp $\mathbf{V}$ của mọi tập là một lớp thực sự.
:::

::: proof
Đặt $r = \{x \in A : x \notin x\}$, là một tập theo tiên đề tách. Giả sử $r \in A$. Nếu $r \in r$, thì $r$ thuộc $A$ và thỏa $x \notin x$, nên $r \notin r$. Nếu $r \notin r$, thì $r$ thuộc $A$ và thỏa $x \notin x$, nên $r \in r$. Cả hai trường hợp đều sai, nên $r \notin A$. Nếu một tập $U$ nào đó chứa mọi tập, thì $r = \{x \in U : x \notin x\}$ sẽ là một phần tử của $U$, điều mà phần đầu của chứng minh loại trừ.
:::

::: lean thm:zfc-no-universal-set
:::

Đây là lập luận của Russell, giờ có một tập $A$ ở trong đó. Với quy tắc tạo tập ngây thơ lập luận này là một mâu thuẫn. Với tiên đề tách nó là một định lý: mỗi tập đều bỏ sót một tập nào đó. Bằng cách này các tiên đề biến mỗi nghịch lý của Mục 1.1 thành một chứng minh rằng một lớp nào đó là lớp thực sự.

::: example ex:zfc-separation-small (Một trường hợp nhỏ)
Cho $A = \{\emptyset, \{\emptyset\}\}$. Không phần tử nào là phần tử của chính nó, nên $r = \{x \in A : x \notin x\} = A$. Thật vậy $A \notin A$, vì $A$ có hai phần tử và không phần tử nào trong đó là $A$. Định lý nói điều tương tự cho mỗi tập: một tập nào đó, ở đây là chính $A$, không thuộc $A$.
:::

::: check chk:zfc-separation
1. Dùng tiên đề ngoại diên để chỉ ra rằng $\{a, a\} = \{a\}$, trong đó $\{a\}$ là tập có phần tử duy nhất là $a$.
2. Hãy viết $A \setminus (A \setminus B)$ như một tập cho bởi tiên đề tách từ $A$, và chỉ ra rằng nó bằng $A \cap B$.
3. Cho $\mathcal{F} = \{\{1, 2, 3\}, \{2, 3, 4\}, \{3, 4, 5\}\}$. Hãy tính $\bigcap \mathcal{F}$.
:::
