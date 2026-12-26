---
title: Hợp và tích
source: content/F1-proofs/10-cardinality/04-unions-products.md
source_hash: "a5c9f65b"
translator: agent
reviewed_by: ""
---

Giả sử có hai khách sạn như ở phần mở đầu, cả hai đều kín phòng, và cả hai cùng đóng cửa vào mùa đông. Một khách sạn có nhận được toàn bộ khách của cả hai không? Có: xếp khách của khách sạn thứ nhất vào các phòng số chẵn và khách của khách sạn thứ hai vào các phòng số lẻ. Còn với vô số khách sạn kín phòng, mỗi khách sạn ứng với một số tự nhiên, thì sao? Mục này chỉ ra rằng câu trả lời vẫn là có, và chứng minh cần một phần nhỏ của tiên đề chọn.

## Tích và hợp hữu hạn

::: proposition prop:card-product-countable (Tích của các tập đếm được)
Nếu $A$ và $B$ đếm được, thì $A \times B$ đếm được.
:::

::: proof
Theo @prop:countable-iff-injection, lấy các hàm đơn ánh $f \colon A \to \mathbb{N}$ và $g \colon B \to \mathbb{N}$. Định nghĩa $h \colon A \times B \to \mathbb{N}$ bởi $h(a, b) = \pi(f(a), g(b))$, với hàm ghép cặp $\pi$ của @prop:card-pairing. Nếu $h(a, b) = h(a', b')$, thì $(f(a), g(b)) = (f(a'), g(b'))$ vì $\pi$ là đơn ánh, nên $f(a) = f(a')$ và $g(b) = g(b')$, và do đó $a = a'$ và $b = b'$. Vậy $h$ là đơn ánh, và $A \times B$ đếm được.
:::

::: lean prop:card-product-countable
:::

Bằng quy nạp theo $k$, một tích $A_1 \times \dots \times A_k$ của các tập đếm được là đếm được. Chẳng hạn $\mathbb{Z}^3$, tập các điểm trong không gian có tọa độ nguyên, là đếm được, và $\mathbb{Q}^k$ cũng đếm được với mỗi $k$.

::: proposition prop:card-union-two (Hợp của hai tập đếm được)
Nếu $A$ và $B$ đếm được, thì $A \cup B$ đếm được.
:::

::: proof
Lấy các hàm đơn ánh $f \colon A \to \mathbb{N}$ và $g \colon B \to \mathbb{N}$. Định nghĩa $h \colon A \cup B \to \mathbb{N}$ bởi
$$ h(x) = \begin{cases} 2 f(x) & \text{nếu } x \in A, \\ 2 g(x) + 1 & \text{nếu } x \in B \setminus A. \end{cases} $$
Mỗi phần tử của $A \cup B$ nhận đúng một giá trị, vì hai trường hợp không chồng lên nhau. Giả sử $h(x) = h(y)$. Nếu giá trị đó chẵn, thì $x, y \in A$ và $2f(x) = 2f(y)$, nên $x = y$. Nếu nó lẻ, thì $x, y \in B$ và $2g(x) + 1 = 2g(y) + 1$, nên $x = y$. Vậy $h$ là đơn ánh.
:::

::: lean prop:card-union-two
:::

Chứng minh này chính là kế hoạch mùa đông cho hai khách sạn. Bằng quy nạp, hợp của hữu hạn tập đếm được là đếm được.

## Hợp đếm được

::: proposition prop:card-countable-union (Hợp đếm được của các tập đếm được)
Cho $(A_k)_{k \in \mathbb{N}}$ là một họ các tập đếm được. Khi đó hợp $\bigcup_{k \in \mathbb{N}} A_k$ là đếm được.
:::

::: proof
Đặt $U = \bigcup_{k} A_k$ và $K = \{k \in \mathbb{N} \mid A_k \neq \varnothing\}$. Nếu $K$ rỗng, thì $U$ rỗng và đếm được. Nếu không, với mỗi $k \in K$, chọn một hàm toàn ánh $g_k \colon \mathbb{N} \to A_k$; hàm như vậy tồn tại theo @prop:countable-iff-injection. Định nghĩa $G \colon K \times \mathbb{N} \to U$ bởi $G(k, n) = g_k(n)$. Mỗi $x \in U$ nằm trong một $A_k$ nào đó, nên $k \in K$, và $x = g_k(n)$ với một $n$ nào đó. Vậy $G$ là toàn ánh. Tập $K \times \mathbb{N}$ là một tập con của $\mathbb{N} \times \mathbb{N}$, nên nó đếm được theo @prop:card-pairing và @cor:card-subset-countable. Do đó $U$ đếm được theo @cor:card-image-countable.
:::

::: lean prop:card-countable-union
:::

Với các khách sạn: vị khách thứ $n$ của khách sạn $k$ đi tới phòng $\pi(k, n)$. Mỗi phòng nhận nhiều nhất một khách, và có những phòng vẫn trống khi một số khách sạn chỉ có ít khách.

::: remark rem:card-countable-choice (Chỗ tiên đề chọn xuất hiện)
Chứng minh chọn một toàn ánh $g_k$ cho mỗi $k$, nên nó thực hiện vô số lần chọn, và không có quy tắc nào cho ta biết phải lấy toàn ánh nào. Mỗi tập $A_k$ có nhiều danh sách, và không điều gì trong giả thiết chỉ ra một danh sách cụ thể. Nguyên lý cho phép thực hiện một dãy lần chọn như vậy là tiên đề chọn đếm được. Đó là một dạng yếu của tiên đề chọn ở Chương 5. Năm 1963, Solomon Feferman và Azriel Lévy chỉ ra rằng nếu không có một dạng nào của tiên đề chọn, các tiên đề thông thường của lý thuyết tập hợp không chứng minh được mệnh đề này. Chúng thậm chí không loại trừ được khả năng $\mathbb{R}$ là hợp đếm được của các tập đếm được. Trong thực hành, các tập thường đi kèm với danh sách, và khi đó không cần đến phép chọn nào. Chẳng hạn $\mathbb{Q} = \bigcup_{b \geq 1} \{\frac ab \mid a \in \mathbb{Z}\}$, và danh sách $a \mapsto \frac{z(a)}{b}$ của mỗi phần được cho bởi một công thức. Các nhà toán học, và thư viện Mathlib của Lean, chấp nhận tiên đề chọn, và cuốn sách này cũng vậy. Khi một chứng minh dùng đến nó, ta sẽ nói rõ.
:::

## Danh sách hữu hạn

::: proposition prop:card-finite-sequences (Danh sách hữu hạn các số tự nhiên)
Cho $L$ là tập tất cả các danh sách hữu hạn $(a_1, \dots, a_k)$ gồm các số tự nhiên, với độ dài $k \geq 0$ bất kỳ. Khi đó $L$ là vô hạn đếm được.
:::

::: proof
Cho $p_1 = 2$, $p_2 = 3$, $p_3 = 5, \dots$ là các số nguyên tố theo thứ tự tăng dần. Gửi danh sách $(a_1, \dots, a_k)$ tới
$$ c(a_1, \dots, a_k) = p_1^{a_1 + 1} \, p_2^{a_2 + 1} \cdots p_k^{a_k + 1} , $$
và danh sách rỗng tới $c() = 1$. Giả sử hai danh sách có cùng giá trị $N$. Theo định lý cơ bản của số học (@thm:fundamental-theorem-arithmetic), $N$ chỉ có một cách phân tích ra thừa số nguyên tố. Độ dài của danh sách là số các số nguyên tố chia hết $N$, đó là $p_1, \dots, p_k$, vì mỗi số mũ $a_i + 1$ ít nhất bằng 1. Phần tử $a_i$ nhỏ hơn số mũ của $p_i$ một đơn vị. Vậy hai danh sách bằng nhau, và $c$ là đơn ánh. Do đó $L$ đếm được, và nó vô hạn, vì riêng các danh sách $(n)$ có độ dài 1 đã tạo thành một bản sao của $\mathbb{N}$.
:::

::: lean prop:card-finite-sequences
:::

Chẳng hạn $c(2, 0, 1) = 2^3 \cdot 3^1 \cdot 5^2 = 600$, và số $90 = 2 \cdot 3^2 \cdot 5$ là $c(0, 1, 0)$. Số $10 = 2 \cdot 5$ không phải là một giá trị của $c$, vì 3 không chia hết nó, và điều đó được phép: $c$ là đơn ánh, không phải toàn ánh. Các số mũ là $a_i + 1$ chứ không phải $a_i$, để một phần tử bằng 0 vẫn để lại số nguyên tố của nó trong phép phân tích, và các danh sách $(1)$ và $(1, 0)$ nhận các số khác nhau, $4$ và $12$.

Mệnh đề này có nhiều hệ quả. Mỗi văn bản hữu hạn là một danh sách hữu hạn các chữ cái, và các chữ cái của một bảng chữ cái hữu hạn bất kỳ có thể đánh số được. Vậy tập tất cả các văn bản hữu hạn trên một bảng chữ cái hữu hạn bất kỳ là đếm được. Tập này bao gồm mọi cuốn sách, mọi chứng minh và mọi chương trình máy tính mà bất kỳ ai có thể viết ra.

::: example ex:card-polynomials (Đa thức với hệ số nguyên)
Một đa thức $c_0 + c_1 x + \dots + c_k x^k$ với hệ số nguyên được cho bởi danh sách $(c_0, \dots, c_k)$ các hệ số của nó. Với song ánh $z \colon \mathbb{N} \to \mathbb{Z}$ của @ex:card-integers, các danh sách này tương ứng với các danh sách số tự nhiên. Vậy tập $\mathbb{Z}[x]$ các đa thức với hệ số nguyên là đếm được. @exr:card-algebraic-countable dùng điều này để chỉ ra rằng các số là nghiệm của những đa thức như vậy lập thành một tập đếm được.
:::

::: pitfall pit:card-infinite-product
Các tích trong mục này có hữu hạn thừa số. Tập tất cả các dãy vô hạn số tự nhiên, một tích vô hạn $\mathbb{N} \times \mathbb{N} \times \cdots$, là không đếm được, và tập các dãy vô hạn gồm các số 0 và 1 cũng vậy. Mục tiếp theo chứng minh điều này. Các danh sách hữu hạn thì đếm được; các dãy vô hạn thì không.
:::

::: pitfall pit:card-union-uncountable-index
@prop:card-countable-union nói về một họ được đánh chỉ số bởi $\mathbb{N}$. Hợp của không đếm được tập, mỗi tập một phần tử, có thể không đếm được: $\mathbb{R} = \bigcup_{x \in \mathbb{R}} \{x\}$.
:::

::: check chk:card-unions
1. Tính phòng của vị khách thứ 2 của khách sạn 3 trong kế hoạch mùa đông với đếm được khách sạn.
2. Tìm danh sách $(a_1, \dots, a_k)$ với $c(a_1, \dots, a_k) = 2^2 \cdot 3^4 \cdot 5 = 1620$.
3. Vì sao tập các điểm của mặt phẳng có tọa độ hữu tỉ là đếm được?
:::
