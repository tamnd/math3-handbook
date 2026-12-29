---
title: "Bạn đã sẵn sàng chưa?"
source: content/A14-lattices-universal-algebra/00-front/02-a14-are-you-ready.md
source_hash: "3e10fd5e"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này kiểm tra các kỹ năng mà cuốn sách này dùng từ A3 Nhóm, A4 Vành, F1 Chứng minh, F2 Lôgic, F3 Lý thuyết tập hợp, G1 Tôpô và N1 Giải tích. Bài có 16 câu hỏi. Hãy làm với bút chì, và viết đầy đủ mỗi chứng minh. Phần lớn mọi người cần khoảng 60 phút. Đáp án nằm ở cuối cuốn sách, trong @sec:a14-answers, và mỗi đáp án nêu tên mục dạy kỹ năng đó.

Nếu bạn làm đúng từ 13 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn làm sai một câu, hãy đọc mục mà đáp án của câu đó nêu tên trước khi bạn tới chương của cuốn sách này cần đến nó. Câu 1 và các Câu 14 đến 16 được dùng từ Chương 1 trở đi. Câu 5 và 6 được dùng từ Chương 2 trở đi, và các Câu 2 đến 4 và 7 đến 9 được dùng từ Chương 6 trở đi. Các Câu 10 đến 13 chỉ được dùng ở các Chương 3, 4 và 10.

## Nhóm và vành

1. Trong nhóm đối xứng $S_3$, cho $A_3 = \{e, (1\,2\,3), (1\,3\,2)\}$ và $H = \{e, (1\,2)\}$. Chứng minh rằng $A_3$ là một nhóm con chuẩn tắc và $H$ thì không. Nhóm thương $S_3 / A_3$ có bao nhiêu phần tử, và đó là nhóm nào?
2. Ánh xạ $\mathbb{Z}[x] \to \mathbb{Z}$ biến một đa thức $f$ thành $f(2)$ là một đồng cấu vành. Tìm hạt nhân của nó. Định lý đẳng cấu thứ nhất nói gì về $\mathbb{Z}[x] / (x - 2)$?
3. Tìm iđêan của vành $\mathbb{Z} \times \mathbb{Z}$ sinh bởi $(2, 3)$. Sau đó chứng minh rằng mỗi iđêan của $\mathbb{Z} \times \mathbb{Z}$ có dạng $m\mathbb{Z} \times n\mathbb{Z}$ với các số nguyên $m, n \ge 0$ nào đó.
4. Tìm mọi số nguyên $x$ với $x \equiv 2 \pmod 3$ và $x \equiv 3 \pmod 5$. Định lý phần dư Trung Hoa cho đẳng cấu vành nào đối với $\mathbb{Z}/15\mathbb{Z}$?

## Lôgic

5. Dùng các tiên đề của đại số Boole để chứng minh $a \wedge (a' \vee b) = a \wedge b$ với mọi $a$ và $b$.
6. Chứng minh rằng mỗi siêu lọc của đại số Boole $\mathcal{P}(X)$ của một tập hữu hạn $X$ là tập các tập con chứa một phần tử cố định của $X$. $\mathcal{P}(\{1, 2, 3\})$ có bao nhiêu siêu lọc?
7. Một ngôn ngữ có một ký hiệu hàm hai ngôi $f$ và một ký hiệu hằng $c$. $f(x, f(c, y))$ có phải là một hạng thức không? Trong cấu trúc có tập nền $\mathbb{Z}$, với $f$ được đọc là phép cộng và $c$ được đọc là 1, hãy tìm giá trị của hạng thức này khi $x$ là 2 và $y$ là 5.
8. $\mathbb{N}$ có phải là tập nền của một cấu trúc con của cấu trúc $(\mathbb{Z}, +, 0)$ trong ngôn ngữ có $+$ và $0$ không? Nếu ngôn ngữ có thêm ký hiệu một ngôi $-$, được đọc là $a \mapsto -a$, thì nó có còn là tập nền của một cấu trúc con không?
9. Cho $U$ là một siêu lọc trên $\mathbb{N}$ chứa tập các số chẵn. Với mỗi $n$, cho $A_n$ là nhóm $\mathbb{Z}/2\mathbb{Z}$ khi $n$ chẵn và $\mathbb{Z}/3\mathbb{Z}$ khi $n$ lẻ. Câu $\forall x \, (x + x = 0)$ có đúng trong siêu tích $\prod_n A_n / U$ không?

## Tôpô

Bốn câu hỏi này chỉ cần ở các Chương 3, 4 và 10.

10. Chứng minh rằng một tập con compact của một không gian Hausdorff là tập đóng. Dùng điều này để chứng minh rằng khoảng $(0, 1]$ không phải là một tập con compact của $\mathbb{R}$.
11. Ánh xạ $t \mapsto (\cos 2\pi t, \sin 2\pi t)$ từ $[0, 1)$ lên đường tròn là một song ánh liên tục. Nó có phải là một phép đồng phôi không? Giả thiết nào của định lý về song ánh liên tục từ một không gian compact không được thỏa mãn?
12. Vì sao khối lập phương Cantor $\{0, 1\}^{\mathbb{N}}$ compact? Chứng minh rằng tập các dãy $a$ với $a_0 = 1$ vừa mở vừa đóng trong nó.
13. Một tập trụ của $\{0, 1\}^{\mathbb{N}}$ là một tập các dãy $a$ với $a_0 = e_0, \dots, a_{n-1} = e_{n-1}$, với một $n$ nào đó và các $e_0, \dots, e_{n-1}$ nào đó trong $\{0, 1\}$. Chứng minh rằng mỗi tập con vừa mở vừa đóng là một hợp hữu hạn các tập trụ, tất cả có cùng một $n$.

## Tập hợp và số

14. Trên tập $\{1, 2, 3, 4, 5, 6\}$, cho $a \sim b$ khi $a$ và $b$ có cùng số dư khi chia cho 3. Viết các lớp của quan hệ tương đương này. Một tập có ba phần tử có bao nhiêu quan hệ tương đương?
15. Cho $R$ là một vành giao hoán có 1, và cho $I$ là một iđêan với $1 \notin I$. Dùng bổ đề Zorn để chứng minh rằng $I$ nằm trong một iđêan tối đại. Chứng minh dùng $1 \notin I$ ở chỗ nào?
16. Cho $S$ là tập các số hữu tỉ $q$ với $q^2 < 2$. Cận trên đúng của $S$ trong $\mathbb{R}$ là gì? $S$ có cận trên đúng trong $\mathbb{Q}$ không?
