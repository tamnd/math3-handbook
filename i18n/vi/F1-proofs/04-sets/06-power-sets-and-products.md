---
title: Tập lũy thừa và tích
source: content/F1-proofs/04-sets/06-power-sets-and-products.md
source_hash: "e9dfc843"
translator: agent
reviewed_by: ""
---

Mục này tạo ra hai tập hợp mới từ các tập hợp cho trước. Tập thứ nhất gom mọi tập con của một tập hợp. Tập thứ hai gom mọi cặp có một thành phần lấy từ mỗi tập trong hai tập hợp. Cả hai đều lớn hơn nhiều so với các tập hợp ban đầu, và ta đếm các phần tử của chúng.

## Tập lũy thừa

::: definition def:power-set (Tập lũy thừa)
**Tập lũy thừa** của một tập hợp $A$ là tập hợp mọi tập con của $A$:
$$ \mathcal{P}(A) = \{S \mid S \subseteq A\} . $$
:::

Vậy $S \in \mathcal{P}(A)$ có cùng nghĩa với $S \subseteq A$. Các phần tử của $\mathcal{P}(A)$ là các tập hợp. Tập rỗng và $A$ luôn là hai trong số chúng, theo @prop:sets-subset-basics.

::: example ex:sets-small-power-sets (Các tập lũy thừa nhỏ)
$\mathcal{P}(\{1, 2\}) = \{\varnothing, \{1\}, \{2\}, \{1, 2\}\}$, có 4 phần tử. $\mathcal{P}(\{1\}) = \{\varnothing, \{1\}\}$, có 2 phần tử. $\mathcal{P}(\varnothing) = \{\varnothing\}$, có 1 phần tử: tập rỗng có một tập con, chính nó. Còn $\mathcal{P}(\{1, 2, 3\})$ có 8 phần tử
$$ \varnothing, \ \{1\}, \ \{2\}, \ \{3\}, \ \{1, 2\}, \ \{1, 3\}, \ \{2, 3\}, \ \{1, 2, 3\} . $$
:::

Các số đếm 1, 2, 4, 8 gợi ý một quy luật, và quy luật đó đúng.

::: proposition prop:sets-power-set-size (Số các tập con)
Nếu một tập hữu hạn $A$ có $n$ phần tử, thì $\mathcal{P}(A)$ có $2^n$ phần tử.
:::

::: proof
Viết $A = \{a_1, a_2, \dots, a_n\}$ với các $a_i$ đôi một khác nhau. Để chọn một tập con $S$ của $A$, ta trả lời $n$ câu hỏi: $a_1$ có thuộc $S$ không? $a_2$ có thuộc $S$ không? Và cứ thế đến $a_n$. Mỗi câu hỏi có hai câu trả lời, có hoặc không. Vậy có $2 \cdot 2 \cdots 2 = 2^n$ danh sách câu trả lời. Mỗi danh sách câu trả lời cho một tập con, đó là tập các $a_i$ có câu trả lời là có. Hai danh sách khác nhau cho hai tập con khác nhau, vì chúng khác nhau ở câu trả lời cho một $a_i$ nào đó, và khi đó $a_i$ thuộc tập con này nhưng không thuộc tập con kia. Mỗi tập con đến từ một danh sách: danh sách các câu trả lời của chính nó. Vậy các tập con ứng một đối một với các danh sách, và có $2^n$ tập con.
:::

::: lean prop:sets-power-set-size
:::

Chứng minh đã đếm bằng một quy tắc mà bạn biết từ chương trình phổ thông: hai lựa chọn, rồi hai lựa chọn, và cứ thế, cho $2^n$ kết quả. Chương 7 đưa ra một chứng minh bằng quy nạp không dựa vào quy tắc này, và @exr:sets-power-set-induction chuẩn bị cho chứng minh đó. @fig:power-set-cube vẽ các danh sách câu trả lời với $n = 3$ như các đỉnh của một hình lập phương. Một đỉnh $(x_1, x_2, x_3)$, với $x_i = 1$ nghĩa là có và $x_i = 0$ nghĩa là không, đại diện cho một tập con.

::: figure fig:power-set-cube {fig=f1-power-set-cube width=0.55}
Tám tập con của $\{1, 2, 3\}$ là tám đỉnh của một hình lập phương. Mỗi tọa độ cho biết một phần tử thuộc tập con (1) hay không (0). Một cạnh nối hai tập con khác nhau ở đúng một phần tử, và đường đi được đánh dấu lần lượt thêm 1, rồi 2, rồi 3.
:::

## Cặp có thứ tự

Một tập hợp không có thứ tự: $\{1, 2\} = \{2, 1\}$. Nhưng thứ tự thường có ý nghĩa. Điểm $(1, 2)$ của mặt phẳng không phải là điểm $(2, 1)$.

::: definition def:sets-ordered-pair (Cặp có thứ tự)
Một **cặp có thứ tự** $(a, b)$ gồm một thành phần thứ nhất $a$ và một thành phần thứ hai $b$. Hai cặp có thứ tự bằng nhau khi các thành phần thứ nhất của chúng bằng nhau và các thành phần thứ hai của chúng bằng nhau:
$$ (a, b) = (c, d) \quad\text{khi và chỉ khi}\quad a = c \text{ và } b = d . $$
:::

Vậy $(1, 2) \neq (2, 1)$, trong khi $\{1, 2\} = \{2, 1\}$. Ngoài ra, $(1, 1)$ là một cặp có hai thành phần bằng nhau, trong khi $\{1, 1\} = \{1\}$ chỉ có một phần tử. Tương tự, một bộ ba có thứ tự $(a, b, c)$ có ba thành phần, và một danh sách $(a_1, \dots, a_n)$ có độ dài $n$ có $n$ thành phần theo thứ tự.

::: remark rem:sets-kuratowski
Có thể dựng một cặp từ các tập hợp. Năm 1921, Kazimierz Kuratowski đề xuất $(a, b) = \{\{a\}, \{a, b\}\}$. Tập hợp này nhớ được thành phần nào đứng trước: $a$ thuộc cả hai phần tử của nó, còn $b$ chỉ thuộc một, trừ khi $a = b$. Với định nghĩa này, quy tắc của @def:sets-ordered-pair trở thành một định lý, và @exr:sets-kuratowski yêu cầu bạn chứng minh nó. Trong cuốn sách này, ta không cần định nghĩa đó. Ta chỉ dùng quy tắc.
:::

## Tích Descartes

::: definition def:cartesian-product (Tích Descartes)
**Tích Descartes** của hai tập hợp $A$ và $B$ là tập hợp mọi cặp có thứ tự có thành phần thứ nhất thuộc $A$ và thành phần thứ hai thuộc $B$:
$$ A \times B = \{(a, b) \mid a \in A \text{ và } b \in B\} . $$
:::

Tên gọi này để tôn vinh René Descartes, người đã mô tả mỗi điểm của mặt phẳng bằng một cặp số. Mặt phẳng của hình học phổ thông là $\mathbb{R} \times \mathbb{R}$, mà ta viết là $\mathbb{R}^2$. Tương tự, $A \times A$ là $A^2$, và $A_1 \times \dots \times A_n$ là tập hợp các danh sách $(a_1, \dots, a_n)$ với $a_i \in A_i$ với mỗi $i$.

::: example ex:sets-small-product (Tích của hai tập hợp nhỏ)
Cho $A = \{1, 2, 3\}$ và $B = \{p, q\}$. Khi đó
$$ A \times B = \{(1, p), (2, p), (3, p), (1, q), (2, q), (3, q)\}, $$
có $3 \cdot 2 = 6$ phần tử. @fig:product-grid vẽ chúng thành một lưới điểm. Tích $B \times A$ chứa các cặp $(p, 1)$, $(p, 2)$, và cứ thế. Đó là những cặp khác, nên $A \times B \neq B \times A$.
:::

::: figure fig:product-grid {fig=f1-product-grid width=0.55}
Tích $\{1, 2, 3\} \times \{p, q\}$ dưới dạng một lưới: các phần tử của $A$ trên trục nằm ngang, các phần tử của $B$ trên trục thẳng đứng, và mỗi cặp là một điểm. Hàng được tô đậm chứa các cặp có thành phần thứ hai là $q$, tức là tập $A \times \{q\}$.
:::

Lưới trong hình có một hàng cho mỗi phần tử của $B$, và mỗi hàng chứa một cặp cho mỗi phần tử của $A$. Cách đếm này đúng với mọi tập hữu hạn.

::: proposition prop:sets-product-size (Số các cặp)
Nếu $A$ có $m$ phần tử và $B$ có $n$ phần tử, thì $A \times B$ có $mn$ phần tử: $\lvert A \times B \rvert = \lvert A \rvert \cdot \lvert B \rvert$.
:::

::: proof
Với mỗi $b \in B$, các cặp có thành phần thứ hai là $b$ là các cặp $(a, b)$ với $a \in A$. Có $m$ cặp như vậy, mỗi cặp ứng với một $a$, và chúng đôi một khác nhau, vì các thành phần thứ nhất của chúng khác nhau. Với hai phần tử khác nhau $b$ và $b'$ của $B$, hàng của $b$ và hàng của $b'$ không có cặp chung nào, vì các thành phần thứ hai của chúng khác nhau. Mỗi cặp của $A \times B$ nằm trong hàng của thành phần thứ hai của nó. Vậy $A \times B$ là hợp của $n$ hàng rời nhau, mỗi hàng có $m$ cặp, và nó có $mn$ phần tử.
:::

Nếu $A$ hoặc $B$ là rỗng, thì không có cặp nào cả: $A \times \varnothing = \varnothing \times B = \varnothing$. Điều này khớp với phép đếm $m \cdot 0 = 0$.

::: check chk:sets-power-products
1. Liệt kê các phần tử của $\mathcal{P}(\{a, b, c\})$ có đúng hai phần tử. $\mathcal{P}(\mathcal{P}(\{1\}))$ có bao nhiêu phần tử?
2. Liệt kê $\{0, 1\} \times \{0, 1\}$. $\{0, 1\}^3$ có bao nhiêu phần tử?
3. $(1, \{2\})$ có phải là một phần tử của $\{1, 2\} \times \mathcal{P}(\{2\})$ không?
:::
