---
title: Quan hệ là tập các cặp
source: content/F1-proofs/06-relations/01-relations-as-pairs.md
source_hash: "812af78f"
translator: agent
reviewed_by: ""
---

Lấy các số từ 1 đến 6, và với mỗi cặp số, hỏi xem số thứ nhất có chia hết số thứ hai hay không. Số 2 chia hết 6, nhưng 6 không chia hết 2. Số 1 chia hết cả sáu số. Để ghi lại mọi câu trả lời, chỉ cần liệt kê các cặp $(a, b)$ có câu trả lời là “có”. Danh sách này chính là quan hệ.

## Định nghĩa

::: definition def:relation (Quan hệ)
Cho $A$ và $B$ là hai tập hợp. Một **quan hệ** từ $A$ đến $B$ là một tập con $R$ của tích Descartes $A \times B$. Khi $(a, b) \in R$, ta viết $a \mathrel{R} b$ và nói rằng $a$ có quan hệ với $b$. Một quan hệ từ $A$ đến $A$ được gọi là một quan hệ trên $A$.
:::

::: lean def:relation
:::

Như vậy, một quan hệ chỉ là một tập các cặp có thứ tự, không hơn. Định nghĩa không đòi hỏi một công thức hay một quy tắc nào. Mọi tập con của $A \times B$ đều là một quan hệ, kể cả tập rỗng và toàn bộ tích. Trong thực hành, ta thường cho một quan hệ bằng một điều kiện, và khi đó $R$ là tập các cặp thỏa mãn điều kiện ấy.

::: example ex:rel-divides (Quan hệ chia hết trên sáu số)
Cho $A = \{1, 2, 3, 4, 5, 6\}$, và cho $a \mathrel{D} b$ nghĩa là $a$ chia hết $b$. Khi đó $D$ là tập gồm 14 cặp
$$ \begin{gathered} (1,1), (1,2), (1,3), (1,4), (1,5), (1,6), (2,2), (2,4), (2,6), \\ (3,3), (3,6), (4,4), (5,5), (6,6) . \end{gathered} $$
Chẳng hạn, $2 \mathrel{D} 4$ đúng còn $4 \mathrel{D} 2$ sai.
:::

::: example ex:rel-everyday (Những quan hệ bạn đã biết)
1. Quan hệ $<$ trên $\mathbb{R}$ là tập các cặp $(x, y)$ với $x < y$. Trong mặt phẳng, đó là nửa mặt phẳng nằm phía trên đường thẳng $y = x$.
2. Trên tập lũy thừa $\mathcal{P}(X)$ của một tập $X$, quan hệ bao hàm là quan hệ gồm các cặp $(S, T)$ với $S \subseteq T$.
3. Gọi $P$ là tập những người sống trong một thị trấn và $L$ là tập các ngôn ngữ ở đó. “Người $p$ nói ngôn ngữ $\ell$” là một quan hệ từ $P$ đến $L$. Một người có thể nói nhiều ngôn ngữ, hoặc không nói ngôn ngữ nào.
4. Trên một tập $A$ bất kỳ, quan hệ bằng nhau là quan hệ $\{(a, a) : a \in A\}$. Ta gọi nó là đường chéo của $A$ và viết là $\Delta_A$.
:::

## Bảng và đồ thị có hướng

Một quan hệ trên một tập hữu hạn nhỏ có hai cách vẽ tốt. Trong một bảng, ô ở hàng $a$ và cột $b$ ghi số 1 khi $a \mathrel{R} b$ và ghi số 0 khi không. @fig:relation-grid trình bày quan hệ của @ex:rel-divides dưới dạng này.

::: figure fig:relation-grid {fig=f1-relation-grid width=0.42}
Quan hệ “$a$ chia hết $b$” trên $\{1, \dots, 6\}$ dưới dạng bảng. Ô ở hàng $a$ và cột $b$ bằng 1 khi $a$ chia hết $b$. Đường chéo được tô đậm chỉ chứa số 1, vì mỗi số đều chia hết chính nó.
:::

Trong một đồ thị có hướng, mỗi phần tử là một chấm, và có một mũi tên đi từ $a$ đến $b$ khi $a \mathrel{R} b$. Một cặp $(a, a)$ trở thành một khuyên nhỏ tại $a$. @fig:relation-digraph vẽ cùng quan hệ đó dưới dạng đồ thị có hướng.

::: figure fig:relation-digraph {fig=f1-relation-digraph width=0.42}
Quan hệ “$a$ chia hết $b$” trên $\{1, \dots, 6\}$ dưới dạng đồ thị có hướng. Các mũi tên đi từ 1 đến mọi số khác, và mỗi số có một khuyên, vì nó chia hết chính nó.
:::

Ba dạng này mang cùng một thông tin. Danh sách các cặp là định nghĩa. Bảng tiện cho máy tính, và về sau nó trở thành một ma trận. Đồ thị tiện cho mắt nhìn: các tính chất ở mục sau hiện ra thành những mẫu hình của các mũi tên.

## Hàm là quan hệ

Theo @def:graph-of-function, một hàm $f \colon A \to B$ có một đồ thị $\Gamma_f$, là một tập con của $A \times B$. Vậy đồ thị của mỗi hàm là một quan hệ từ $A$ đến $B$. Những quan hệ nào đến từ hàm? Đó đúng là những quan hệ mà trong đó mỗi $a \in A$ có quan hệ với đúng một $b \in B$. Trong đồ thị có hướng, từ mỗi phần tử của $A$ có đúng một mũi tên đi ra. Quan hệ tổng quát hơn hàm: một phần tử có thể có nhiều mũi tên đi ra, hoặc không có mũi tên nào.

## Quan hệ ngược

Mỗi quan hệ đều có thể đọc theo chiều ngược lại.

::: example ex:rel-inverse (Đọc một quan hệ theo chiều ngược lại)
Với một quan hệ $R$ từ $A$ đến $B$, quan hệ ngược là
$$ R^{-1} = \{(b, a) \in B \times A : (a, b) \in R\} . $$
Như vậy $b \mathrel{R^{-1}} a$ nghĩa là $a \mathrel{R} b$. Quan hệ ngược của $<$ trên $\mathbb{R}$ là $>$. Quan hệ ngược của “$a$ chia hết $b$” là “$b$ là một bội của $a$”. Quan hệ ngược của “$p$ nói $\ell$” là “$\ell$ được nói bởi $p$”. Trong một đồ thị có hướng, bạn nhận được $R^{-1}$ khi quay ngược mọi mũi tên, và trong một bảng, khi đổi hàng thành cột.
:::

Mọi quan hệ đều có quan hệ ngược, nhưng một hàm chỉ có hàm ngược khi nó là song ánh (@thm:bijective-iff-inverse). Quan hệ ngược của đồ thị một hàm luôn là một quan hệ, nhưng thường không phải là đồ thị của một hàm.

::: check chk:rel-pairs
1. Cho $A = \{1, 2, 3\}$ và cho $a \mathrel{R} b$ nghĩa là $a < b$. Hãy viết $R$ dưới dạng một tập các cặp. Tập $A \times A$ có bao nhiêu cặp, và bao nhiêu cặp trong số đó thuộc $R$?
2. Trên một tập có 2 phần tử có bao nhiêu quan hệ?
3. Cho $R = \{(1, 2), (2, 2), (3, 1)\}$ trên $\{1, 2, 3\}$. Hãy viết $R^{-1}$. $R$ có phải là đồ thị của một hàm từ $\{1, 2, 3\}$ vào chính nó không? Còn $R^{-1}$ thì sao?
:::
