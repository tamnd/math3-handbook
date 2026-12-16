---
title: Bạn đã sẵn sàng chưa?
source: content/F3-set-theory/00-front/02-f3-are-you-ready.md
source_hash: "ca6cfde9"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này kiểm tra các kỹ năng mà cuốn sách này dùng từ F1 Chứng minh. Bài có 15 câu hỏi. Hãy làm với một cây bút chì và không dùng máy tính. Phần lớn mọi người cần khoảng 40 phút. Đáp án nằm ở cuối sách, trong @sec:f3-answers, và mỗi đáp án nêu tên mục của F1 dạy kỹ năng đó. Các câu hỏi dùng ký hiệu của F1, với $A \preceq B$ khi có một đơn ánh từ $A$ vào $B$ và $A \approx B$ khi có một song ánh.

Nếu bạn làm đúng 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn làm sai một câu, hãy đọc mục mà đáp án của câu đó nêu tên trước khi bạn tới chương của cuốn sách này cần đến nó. Câu 1 đến 6 cần đến từ Chương 1 trở đi. Câu 7 đến 9 và 14 cần cho Chương 2 đến 5, và câu 10 đến 13 cần cho Chương 6 đến 8. Câu 15 chỉ cần cho các mục Lean ở cuối các chương.

## Tập hợp

1. Cho $X = \{1, 2, 3, 4, 5, 6\}$, $A = \{1, 2, 3, 4\}$ và $B = \{3, 4, 5\}$. Hãy tính $A \cup B$, $A \cap B$, $A \setminus B$ và $X \setminus (A \cup B)$. Sau đó chứng minh rằng $(X \setminus A) \cap (X \setminus B) = X \setminus (A \cup B)$ với mọi tập $X$, $A$ và $B$.
2. Hãy viết ra $\mathcal{P}(\{0, 1\})$ và $\{0, 1\} \times \{a, b, c\}$. Nếu $A$ có $n$ phần tử, thì $\mathcal{P}(A)$ có bao nhiêu phần tử? Chứng minh rằng $\mathcal{P}(A) \cap \mathcal{P}(B) = \mathcal{P}(A \cap B)$ với mọi tập $A$ và $B$. Đẳng thức $\mathcal{P}(A) \cup \mathcal{P}(B) = \mathcal{P}(A \cup B)$ có luôn đúng không?

## Hàm

3. Cho $f, g \colon \mathbb{N} \to \mathbb{N}$ với $f(n) = 2n$, và $g(n) = n/2$ khi $n$ chẵn và $g(n) = (n - 1)/2$ khi $n$ lẻ. Hàm nào trong $f$ và $g$ là đơn ánh, và hàm nào là toàn ánh? Hãy tính $g \circ f$ và $f \circ g$. Sau đó chứng minh rằng hợp của hai đơn ánh là một đơn ánh.
4. Cho $f \colon \mathbb{Z} \to \mathbb{N}$ với $f(n) = |n|$. Hãy tìm hai nghịch đảo phải khác nhau của $f$. Vì sao $f$ không có nghịch đảo trái? F1 nêu tên một tiên đề cho một nghịch đảo phải của mỗi toàn ánh giữa các tập vô hạn. Đó là tiên đề nào?

## Quan hệ

5. Cho $A = \{1, 2, 3, 4, 5, 6\}$ với phân hoạch $\{\{1, 4\}, \{2, 5, 6\}, \{3\}\}$. Quan hệ tương đương của phân hoạch này có bao nhiêu cặp có thứ tự? Sau đó, trên $\mathbb{N} \times \mathbb{N}$, đặt $(a, b) \sim (c, d)$ khi $a + d = b + c$. Chứng minh rằng $\sim$ có tính bắc cầu.
6. Sắp thứ tự $\mathcal{P}(\{1, 2, 3\})$ bằng $\subseteq$. Hãy tìm mọi cận trên và cận trên nhỏ nhất của $\{\{1\}, \{2\}\}$. Sau đó bỏ tập $\{1, 2, 3\}$ đi. Những phần tử nào của tập còn lại là tối đại? Nó có phần tử lớn nhất không?

## Quy nạp và đệ quy

7. Chứng minh bằng quy nạp rằng $2^n > n$ với mỗi $n \in \mathbb{N}$. Sau đó chứng minh bằng quy nạp mạnh rằng mỗi số tự nhiên $n \ge 12$ là một tổng của các số 4 và 5.
8. Hãy phát biểu nguyên lý sắp thứ tự tốt của $\mathbb{N}$. Dùng nó để chứng minh rằng không có dãy số tự nhiên $n_0 > n_1 > n_2 > \dots$ giảm mãi mãi. Điều đó có đúng trong $\mathbb{Z}$ không? Nó có đúng trong tập các số hữu tỉ $q \ge 0$ không?
9. Đặt $B_0 = \emptyset$ và $B_{n+1} = B_n \cup \{B_n\}$ với mỗi $n \in \mathbb{N}$. Hãy viết ra $B_1$, $B_2$ và $B_3$, và đếm số phần tử của $B_3$. Chứng minh rằng $B_n \subseteq B_{n+1}$ với mỗi $n$. Định lý nào của F1 nói rằng hai đẳng thức này xác định đúng một dãy?

## Lực lượng

10. Chứng minh rằng tập mọi tập con hữu hạn của $\mathbb{N}$ là đếm được.
11. Cho $f \colon \mathbb{N} \to \mathcal{P}(\mathbb{N})$ với $f(n) = \{k(n + 1) : k \in \mathbb{N}\}$, tập các bội của $n + 1$. Hãy tìm tập $D = \{n \in \mathbb{N} : n \notin f(n)\}$, và kiểm tra rằng $D \ne f(n)$ với mỗi $n$. Sau đó chứng minh rằng tập mọi dãy gồm các số 0 và 1 là không đếm được.
12. Hãy phát biểu định lý Cantor về tập lũy thừa. Sau đó cho $U$ là một tập sao cho mọi tập con của $U$ đều là một phần tử của $U$. Hãy chỉ ra rằng có một toàn ánh từ $U$ lên $\mathcal{P}(U)$, và kết luận rằng không có tập $U$ nào như vậy.
13. Hãy phát biểu định lý Schröder-Bernstein. Dùng nó để chứng minh rằng $\mathbb{N} \times \mathbb{N} \approx \mathbb{N}$, với các ánh xạ $n \mapsto (n, 0)$ và $(m, n) \mapsto 2^m 3^n$.

## Các số tự nhiên

14. Cho $P = \{1, 2, 4, 8, \dots\}$ là tập các lũy thừa của 2, với $z = 1$ và $s(x) = 2x$. $(P, z, s)$ có phải là một hệ Peano không? Theo định lý đệ quy, có đúng một hàm $g \colon \mathbb{N} \to P$ với $g(0) = 1$ và $g(n + 1) = 2g(n)$. $g$ là hàm nào, và nó có phải là một song ánh không?

## Lean

15. Hãy viết một chứng minh Lean, theo kiểu của F1, Mục 12.4, cho `example {α : Type} (A B C : Set α) : A ∩ B ⊆ A ∪ C`. Hãy nói bằng lời mỗi dòng trong chứng minh của bạn làm gì.
