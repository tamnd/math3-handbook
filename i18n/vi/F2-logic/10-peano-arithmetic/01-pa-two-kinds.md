---
title: Hai loại tiên đề Peano
source: content/F2-logic/10-peano-arithmetic/01-pa-two-kinds.md
source_hash: "3ce1ade5"
translator: agent
reviewed_by: ""
---

F1 mô tả các số tự nhiên bằng một phần tử đầu $z$ và một hàm liền sau $s$. Một hệ Peano (@def:peano-system) là một tập $P$ với $z \in P$ và $s \colon P \to P$ sao cho $s$ là đơn ánh, $z$ không là một giá trị của $s$, và tiên đề quy nạp đúng:

$$ \text{với mỗi } A \subseteq P \text{: nếu } z \in A \text{ và } s(n) \in A \text{ với mỗi } n \in A \text{, thì } A = P . $$

Hai hệ Peano bất kỳ đều đẳng cấu (@exr:nq-peano-unique). Phép đẳng cấu được dựng bằng đệ quy (@thm:recursion-theorem), và tiên đề quy nạp chỉ ra rằng nó là toàn ánh. Vậy các tiên đề này không để lại sự tự do nào: mỗi cấu trúc thỏa chúng là một bản sao của $(\mathbb{N}, 0, n \mapsto n + 1)$.

## Quy nạp cho các tập định nghĩa được

Tiên đề quy nạp nói "với mỗi tập con $A$ của $P$". Một câu bậc nhất về một cấu trúc có các biến cho các phần tử, và không có biến cho các tập con. Vậy một ngôn ngữ bậc nhất không phát biểu được tiên đề này. Điều gần nhất nó làm được là một câu cho mỗi công thức. Cho $\varphi(x)$ là một công thức. Câu

$$ \bigl( \varphi(0) \wedge \forall x \, (\varphi(x) \to \varphi(S(x))) \bigr) \to \forall x \, \varphi(x) $$

nói rằng quy nạp đúng cho tập mà $\varphi$ định nghĩa. Với mọi công thức gộp lại, ta có quy nạp cho mỗi tập định nghĩa được. Trong @sec:pa-axioms, các công thức cũng có thể có tham số.

Điều này ít hơn nhiều so với quy nạp cho mọi tập con. Cho $\mathfrak{M}$ là một cấu trúc vô hạn cho một ngôn ngữ đếm được. Có đếm được công thức, và mỗi công thức với mỗi cách chọn tham số định nghĩa một tập. Khi tập nền đếm được, tập các bộ tham số cũng đếm được, và chỉ có đếm được tập con của $M$ là định nghĩa được. Nhưng $\mathcal{P}(M)$ không đếm được (@cor:card-power-nat-uncountable). Vậy các tiên đề bậc nhất chỉ phát biểu quy nạp cho một phần đếm được trong số không đếm được các tập con.

## Một cấu trúc phân biệt hai loại tiên đề

Chương 8 đã cho một mô hình $\mathfrak{M}$ của $\operatorname{Th}(\mathfrak{N})$ với một phần tử $c$ nằm trên mọi số hạng số (@prop:lsk-nonstandard-n). Mỗi câu có dạng như trên đều đúng trong $\mathfrak{N}$, vì $\mathbb{N}$ thỏa quy nạp cho mọi tập con. Vậy mỗi câu đó cũng đúng trong $\mathfrak{M}$.

Bây giờ cho $A$ là tập các giá trị $\bar{n}^{\mathfrak{M}}$ của các số hạng số trong $\mathfrak{M}$. Nó chứa $0^{\mathfrak{M}}$, và cùng với $\bar{n}^{\mathfrak{M}}$ nó chứa $S^{\mathfrak{M}}(\bar{n}^{\mathfrak{M}}) = \overline{n + 1}^{\mathfrak{M}}$. Nhưng $c \notin A$, nên $A \neq M$. Tiên đề quy nạp của F1 không đúng với $A$. Vậy $(M, 0^{\mathfrak{M}}, S^{\mathfrak{M}})$ không phải là một hệ Peano, mặc dù mọi câu quy nạp bậc nhất đều đúng trong nó. Do đó không có công thức nào định nghĩa $A$ trong $\mathfrak{M}$. @fig:pa-two-peanos cho thấy hai tình huống này, và @sec:pa-overspill chứng minh cùng sự kiện đó cho mỗi mô hình không chuẩn của số học Peano.

::: figure fig:pa-two-peanos {fig=f2-pa-two-peanos width=0.95}
Trái: trong một hệ Peano, mỗi tập chứa phần tử đầu và đóng với phép lấy phần tử liền sau là toàn bộ tập. Phải: trong một mô hình không chuẩn $\mathfrak{M}$, tập $A$ các giá trị của các số hạng số chứa $0$ và đóng với $S$, nhưng nó bỏ sót $c$ và các phần tử gần $c$. Quy nạp bậc nhất không áp dụng cho $A$, vì không có công thức nào định nghĩa nó.
:::

Hai loại tiên đề phục vụ những mục đích khác nhau. Các tiên đề của F1 mô tả chính xác $\mathbb{N}$, nhưng ngôn ngữ của chúng có biến cho các tập, và không có hệ chứng minh đầy đủ nào cho ngôn ngữ đó. Các tiên đề bậc nhất có hệ chứng minh của Chương 6, hệ này đầy đủ theo Chương 7. Nhưng theo tính compact, chúng có những mô hình không đẳng cấu với $\mathbb{N}$. Chương này nghiên cứu các tiên đề bậc nhất và các mô hình của chúng.

::: check chk:pa-two-kinds
1. Cho $\mathfrak{A} = (\mathbb{N} \cup \{\infty\}, 0, s)$ với $s(n) = n + 1$ và $s(\infty) = \infty$. Những tiên đề nào của @def:peano-system không đúng?
2. Cho $\varphi(x)$ là $x = 0 \vee \exists y \, (x = S(y))$. Viết câu quy nạp cho $\varphi$, và kiểm tra rằng nó đúng trong $\mathfrak{N}$.
3. Vì sao lập luận trên chỉ ra rằng tập các giá trị của các số hạng số không định nghĩa được trong $\mathfrak{M}$, ngay cả khi có tham số?
:::
