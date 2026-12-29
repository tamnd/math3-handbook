---
title: "Dàn đến từ đâu"
source: content/A14-lattices-universal-algebra/01-lattices-and-closure/09-ltc-next.md
source_hash: "5f4d1ab6"
translator: agent
reviewed_by: ""
---

Trong chương này, ta đã gặp dàn ở bốn chỗ. Dàn xuất hiện dưới dạng các họ tập đóng, các tập sắp thứ tự có hội và giao, các đại số có hai phép toán, và các tập điểm bất động của các ánh xạ bảo toàn thứ tự. Mục này nói các ý tưởng này dẫn tới đâu.

## Điểm bất động trong tin học

Điểm bất động nhỏ nhất mô tả những gì một chương trình có thể đạt tới. Cho $S$ là một tập hữu hạn các trạng thái, cho $s_0 \in S$ là một trạng thái bắt đầu, và cho $s \to t$ có nghĩa là chương trình có thể đi từ $s$ tới $t$ trong một bước. Trên $\mathcal{P}(S)$, định nghĩa
$$ F(X) = \{s_0\} \cup \{t \in S : s \to t \text{ với ít nhất một } s \in X\} . $$ {#eq:ltc-reach}
Ánh xạ $F$ bảo toàn thứ tự. Cho $\mathrm{Reach}$ là tập các trạng thái mà một lần chạy từ $s_0$ có thể đạt tới sau hữu hạn bước. Khi đó $F(\mathrm{Reach}) = \mathrm{Reach}$, vì một trạng thái đạt tới được khi và chỉ khi nó là $s_0$ hoặc nằm một bước sau một trạng thái đạt tới được. Nếu $F(X) \subseteq X$ thì $s_0 \in X$, và $X$ chứa mỗi trạng thái nằm một bước sau một trạng thái của $X$. Bằng quy nạp theo số bước, $X$ chứa mỗi trạng thái đạt tới được. Vậy $\mathrm{Reach} \subseteq \bigwedge \{X : F(X) \subseteq X\}$, và theo @thm:ltc-knaster-tarski, tập $\mathrm{Reach}$ là điểm bất động nhỏ nhất của $F$. Xích Kleene $\varnothing \subseteq F(\varnothing) \subseteq F^2(\varnothing) \subseteq \cdots$ của @eq:ltc-kleene mỗi lần thêm các trạng thái xa thêm một bước. Đó là việc tìm các trạng thái đạt tới được theo thứ tự khoảng cách.

Điểm bất động lớn nhất mô tả các lần chạy không bao giờ dừng. Đặt $G(X) = \{s \in S : s \to t \text{ với ít nhất một } t \in X\}$. Nếu $X \subseteq G(X)$ thì từ mỗi trạng thái của $X$ có một bước tới một trạng thái của $X$, nên một lần chạy có thể ở lại trong $X$ mãi mãi. Ngược lại, tập $I$ các trạng thái bắt đầu một lần chạy vô hạn thỏa mãn $I \subseteq G(I)$. Vậy $I$ là tập lớn nhất với $X \subseteq G(X)$, và theo dạng đối ngẫu của @thm:ltc-knaster-tarski, nó là điểm bất động lớn nhất của $G$. Các công cụ kiểm tra chương trình tính các tập như vậy bằng phép lặp của @eq:ltc-kleene và dạng đối ngẫu của nó.

## Dàn liên tục và miền

Một dàn đại số là một dàn đầy đủ trong đó mỗi phần tử là hội của các phần tử compact. Các dàn liên tục tạo thành một lớp rộng hơn. Chúng là chủ đề của một bài báo năm 1972 của Dana Scott có tên như vậy [@scott1972]. Trong lý thuyết miền, một chương trình biểu thị một phần tử của một dàn đầy đủ hoặc của một tập sắp thứ tự có liên quan, gọi là một miền. Một định nghĩa đệ quy biểu thị điểm bất động nhỏ nhất của một ánh xạ bảo toàn thứ tự. Cuốn sách này không đi sâu hơn vào lý thuyết miền.

## Chương tiếp theo

Các dàn của chương này khác nhau ở các luật mà chúng thỏa mãn. Trong dàn các tập con của một tập, $x \wedge (y \vee z) = (x \wedge y) \vee (x \wedge z)$ với mọi $x, y, z$. Trong dàn các tập đóng của @ex:ltc-three-points, luật này không đúng: lấy $x = \{1\}$, $y = \{2\}$ và $z = \{3\}$. Khi đó $x \wedge (y \vee z) = \{1\}$, nhưng $(x \wedge y) \vee (x \wedge z) = \varnothing$. Chương 2 hỏi luật nào đúng trong dàn nào, và nó tìm ra hai dàn nhỏ quyết định câu hỏi này.

::: check chk:ltc-next

1. Cho $S = \{a, b, c, d\}$ với trạng thái bắt đầu $a$ và các bước $a \to b$, $b \to a$ và $c \to d$. Hãy tính xích Kleene của ánh xạ $F$ của @eq:ltc-reach, và tìm điểm bất động nhỏ nhất của nó.
2. Với cùng các bước đó, hãy tìm điểm bất động lớn nhất của ánh xạ $G$.
3. Trong dàn các tập đóng của @ex:ltc-three-points, hãy tính $\{1\} \vee (\{2\} \wedge \{3\})$ và $(\{1\} \vee \{2\}) \wedge (\{1\} \vee \{3\})$.
:::
