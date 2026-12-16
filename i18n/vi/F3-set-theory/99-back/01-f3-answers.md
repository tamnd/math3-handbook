---
title: Đáp án bài kiểm tra
source: content/F3-set-theory/99-back/01-f3-answers.md
source_hash: "e1399169"
translator: agent
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

Đây là đáp án của @sec:f3-are-you-ready ở đầu sách. Sau mỗi đáp án, phần trong ngoặc nêu tên mục của F1 dạy kỹ năng đó. Nếu bạn làm sai một câu, hãy đọc mục đó, rồi làm lại câu hỏi.

1. $A \cup B = \{1, 2, 3, 4, 5\}$, $A \cap B = \{3, 4\}$, $A \setminus B = \{1, 2\}$ và $X \setminus (A \cup B) = \{6\}$. Với đẳng thức, $x \in (X \setminus A) \cap (X \setminus B)$ nói rằng $x \in X$, $x \notin A$ và $x \notin B$. Điều này giống như $x \in X$ và không phải ($x \in A$ hoặc $x \in B$), tức là $x \in X \setminus (A \cup B)$. Hai tập có cùng các phần tử, nên chúng bằng nhau. Đây là một trong các luật De Morgan. (F1, Mục 4.3 và 4.4.)
2. $\mathcal{P}(\{0, 1\}) = \{\emptyset, \{0\}, \{1\}, \{0, 1\}\}$, và $\{0, 1\} \times \{a, b, c\}$ có sáu cặp $(0, a)$, $(0, b)$, $(0, c)$, $(1, a)$, $(1, b)$ và $(1, c)$. Nếu $A$ có $n$ phần tử, thì $\mathcal{P}(A)$ có $2^n$ phần tử. Một tập $S$ thuộc $\mathcal{P}(A) \cap \mathcal{P}(B)$ khi và chỉ khi $S \subseteq A$ và $S \subseteq B$, tức là $S \subseteq A \cap B$. Đẳng thức thứ hai có thể sai: với $A = \{0\}$ và $B = \{1\}$, tập $\{0, 1\}$ thuộc $\mathcal{P}(A \cup B)$ nhưng không thuộc $\mathcal{P}(A) \cup \mathcal{P}(B)$. (F1, Mục 4.2 và 4.6.)
3. $f$ là đơn ánh, vì $2m = 2n$ cho $m = n$, và nó không là toàn ánh, vì 1 không phải là một giá trị. $g$ là toàn ánh, vì $g(2n) = n$, và nó không là đơn ánh, vì $g(0) = g(1) = 0$. $g \circ f$ là hàm đồng nhất của $\mathbb{N}$. $f \circ g$ gửi $n$ tới $n$ khi $n$ chẵn và tới $n - 1$ khi $n$ lẻ. Nếu $f$ và $g$ là các đơn ánh và $g(f(a)) = g(f(b))$, thì $f(a) = f(b)$ vì $g$ là đơn ánh, và khi đó $a = b$ vì $f$ là đơn ánh. (F1, Mục 5.3 và 5.4.)
4. Các hàm $h_1(n) = n$ và $h_2(n) = -n$ từ $\mathbb{N}$ vào $\mathbb{Z}$ là các nghịch đảo phải, vì $f(h_1(n)) = f(h_2(n)) = n$. Một hàm có nghịch đảo trái thì là đơn ánh, và $f$ thì không, vì $f(1) = f(-1)$. Tiên đề đó là tiên đề chọn. (F1, Mục 5.5 và 10.8.)
5. Quan hệ có $2^2 + 3^2 + 1^2 = 14$ cặp: mỗi khối có $k$ phần tử cho $k^2$ cặp. Với tính bắc cầu, cho $a + d = b + c$ và $c + f = d + e$. Cộng hai đẳng thức cho $a + d + c + f = b + c + d + e$, và giản ước $c + d$ cho $a + f = b + e$, nên $(a, b) \sim (e, f)$. (F1, Mục 6.2, 6.4 và 11.3.)
6. Các cận trên của $\{\{1\}, \{2\}\}$ là các tập chứa 1 và 2: $\{1, 2\}$ và $\{1, 2, 3\}$. Tập nhỏ nhất trong chúng là $\{1, 2\}$. Sau khi bỏ $\{1, 2, 3\}$ đi, các phần tử tối đại là $\{1, 2\}$, $\{1, 3\}$ và $\{2, 3\}$. Không có phần tử lớn nhất, vì không tập nào còn lại chứa cả ba tập đó. (F1, Mục 6.6 và 6.7.)
7. Với $n = 0$, $2^0 = 1 > 0$. Nếu $2^n > n$, thì $2^{n+1} = 2^n + 2^n > n + 1$, vì $2^n \ge 1$. Với khẳng định thứ hai, $12 = 4 + 4 + 4$, $13 = 4 + 4 + 5$, $14 = 4 + 5 + 5$ và $15 = 5 + 5 + 5$. Với $n \ge 16$, số $n - 4 \ge 12$ là một tổng của các số 4 và 5 theo giả thiết quy nạp, và thêm một số 4 nữa cho $n$. (F1, Mục 7.2 và 7.3.)
8. Mỗi tập khác rỗng các số tự nhiên có một phần tử nhỏ nhất. Nếu $n_0 > n_1 > n_2 > \dots$ là một dãy số tự nhiên, thì tập $\{n_0, n_1, n_2, \dots\}$ sẽ có một phần tử nhỏ nhất $n_k$, nhưng $n_{k+1} < n_k$. Trong $\mathbb{Z}$ dãy $-1 > -2 > -3 > \dots$ giảm mãi mãi. Trong các số hữu tỉ $q \ge 0$ dãy $1 > 1/2 > 1/4 > \dots$ cũng vậy. (F1, Mục 7.4.)
9. $B_1 = \{\emptyset\}$, $B_2 = \{\emptyset, \{\emptyset\}\}$ và $B_3 = \{\emptyset, \{\emptyset\}, \{\emptyset, \{\emptyset\}\}\}$, có 3 phần tử. Với mỗi $n$, $B_{n+1} = B_n \cup \{B_n\}$ chứa $B_n$ như một tập con theo định nghĩa của phép hợp, và không cần quy nạp. Định lý đệ quy nói rằng hai đẳng thức xác định đúng một dãy. (F1, Mục 7.5 và 11.1.)
10. Với mỗi $n$, đặt $F_n = \mathcal{P}(\{0, 1, \dots, n\})$. Mỗi $F_n$ là hữu hạn, với $2^{n+1}$ phần tử. Mỗi tập con hữu hạn của $\mathbb{N}$ hoặc có một phần tử lớn nhất $n$, hoặc là rỗng, nên nó nằm trong một $F_n$ nào đó. Vậy tập các tập con hữu hạn là hợp của đếm được các tập hữu hạn $F_n$, và nó đếm được. Bạn cũng có thể liệt kê nó: liệt kê $F_0$, rồi các tập mới của $F_1$, rồi các tập mới của $F_2$, và cứ thế. (F1, Mục 10.3 và 10.4.)
11. $n \in f(n)$ nói rằng $n + 1$ chia hết $n$, điều chỉ đúng với $n = 0$. Vậy $D = \{1, 2, 3, \dots\}$. Với $n = 0$, $f(0) = \mathbb{N}$ chứa 0, còn $D$ thì không. Với $n \ge 1$, $n$ thuộc $D$ nhưng không thuộc $f(n)$. Với phần thứ hai, cho $s_0, s_1, s_2, \dots$ là một danh sách các dãy gồm các số 0 và 1, và đặt $t(n) = 1 - s_n(n)$. Khi đó $t$ khác mỗi $s_n$ tại vị trí $n$, nên danh sách bỏ sót $t$. Không danh sách nào chứa mọi dãy. (F1, Mục 10.5 và 10.6.)
12. Định lý Cantor nói rằng với mỗi tập $A$ không có toàn ánh nào từ $A$ lên $\mathcal{P}(A)$. Cho $U$ như trong câu hỏi. Gửi mỗi $x \in U$ là tập con của $U$ tới $x$, và gửi mỗi $x \in U$ khác tới $\emptyset$. Mỗi tập con $S$ của $U$ là một phần tử của $U$, và nó được gửi tới chính nó, nên ánh xạ là một toàn ánh từ $U$ lên $\mathcal{P}(U)$. Điều này mâu thuẫn với định lý Cantor. Chương 1 dùng lập luận này để chỉ ra rằng không có tập của mọi tập. (F1, Mục 4.7 và 10.6.)
13. Nếu $A \preceq B$ và $B \preceq A$, thì $A \approx B$. Ánh xạ $n \mapsto (n, 0)$ là một đơn ánh từ $\mathbb{N}$ vào $\mathbb{N} \times \mathbb{N}$. Ánh xạ $(m, n) \mapsto 2^m 3^n$ là một đơn ánh từ $\mathbb{N} \times \mathbb{N}$ vào $\mathbb{N}$, vì phân tích ra thừa số nguyên tố là duy nhất. Vậy $\mathbb{N} \times \mathbb{N} \approx \mathbb{N}$. (F1, Mục 9.3 và 10.7.)
14. Có. $z = 1$ không phải là một giá trị của $s$, vì mỗi giá trị $2x$ đều ít nhất bằng 2. Ánh xạ $s$ là đơn ánh. Nếu một tập con của $P$ chứa 1 và đóng với $s$, thì nó chứa $2^n$ với mỗi $n$ theo quy nạp, nên nó là toàn bộ $P$. Hàm đó là $g(n) = 2^n$, và nó là một song ánh từ $\mathbb{N}$ lên $P$. (F1, Mục 11.1.)
15. Một chứng minh ở dưới đây.

    ```lean
    example {α : Type} (A B C : Set α) : A ∩ B ⊆ A ∪ C := by
      intro x hx
      left
      exact hx.1
    ```

    Dòng `intro x hx` nói “lấy $x \in A \cap B$”, và `hx` là sự kiện $x \in A \cap B$. Mục tiêu khi đó là $x \in A \cup C$. Tactic `left` chọn vế trái của phép hợp, nên mục tiêu trở thành $x \in A$. Hạng thức `hx.1` là phần thứ nhất của sự kiện $x \in A \cap B$, tức là $x \in A$, và `exact` đóng mục tiêu bằng nó. (F1, Mục 12.2 và 12.4.)
