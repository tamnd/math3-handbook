---
title: Bạn đã sẵn sàng chưa?
source: content/C3-numerical-linear-algebra/00-front/02-c3-are-you-ready.md
source_hash: "7f7a1e62"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này xem xét các kỹ năng mà cuốn sách dùng từ N2 Giải tích nhiều biến, A1 Đại số tuyến tính, A2 Đại số tuyến tính nâng cao và C1 Giải tích số. Bài có 15 câu hỏi. Hãy làm với bút chì và một máy tính bỏ túi, không dùng chương trình. Phần lớn mọi người cần khoảng 45 phút. Đáp án nằm ở cuối sách, trong @sec:c3-answers, và mỗi đáp án nêu tên mục dạy kỹ năng đó.

Nếu bạn làm đúng từ 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn sai một câu, hãy đọc mục mà đáp án của câu đó nêu tên trước khi bạn đến chương của cuốn sách này cần đến nó. Câu 1, 2, 12 và 13 cần từ Chương 1 trở đi. Câu 3 và 4 cần cho Chương 2, 3 và 8, câu 5 và 6 cho Chương 4, và câu 7 cho Chương 3 và 13. Câu 8 cần cho Chương 1 và 5, câu 9 cho Chương 6, 7, 10 và 12, và câu 10 cho Chương 6. Câu 11 cần cho Chương 9 và 13, câu 14 cho Chương 7 và 10, và câu 15 cho Chương 9 và 12.

## Chuẩn và phép phân tích

1. Tìm $\lVert x \rVert_1$, $\lVert x \rVert_2$ và $\lVert x \rVert_\infty$ với $x = (3, -4)$. Vẽ ba quả cầu đơn vị $\{x \in \mathbb{R}^2 : \lVert x \rVert \le 1\}$ trong cùng một hình, và dùng hình đó để giải thích vì sao $\lVert x \rVert_\infty \le \lVert x \rVert_2 \le \lVert x \rVert_1$.
2. Cho $A$ là ma trận có các hàng $(2, -1)$ và $(4, 3)$. Tìm $\lVert A \rVert_1$ và $\lVert A \rVert_\infty$, các chuẩn của $A$ như một ánh xạ của $\mathbb{R}^2$ với chuẩn 1 và với chuẩn max.
3. Tìm phân tích LU của ma trận có các hàng $(1, 2, 1)$, $(2, 5, 3)$ và $(1, 4, 6)$, không đổi chỗ hàng nào, và dùng nó để tìm định thức.
4. Phép khử trên một ma trận đầy cỡ $n$ nhân $n$ cần khoảng $2n^3/3$ phép toán. Với $n = 1000$, phép khử cần khoảng bao nhiêu phép toán? Thời gian dài hơn bao nhiêu lần khi $n$ tăng gấp đôi?
5. Tìm phép phản xạ Householder $H = I - 2vv^{\mathsf{T}}/(v^{\mathsf{T}} v)$ với $v = x - 5e_1$ cho $x = (3, 4)$. Kiểm tra rằng $Hx = (5, 0)$ và $H$ là đối xứng và trực giao.
6. Tìm nghiệm bình phương tối thiểu của $Ax = b$, trong đó $A$ có các hàng $(1, 0)$, $(1, 1)$ và $(1, 2)$ và $b = (1, 2, 2)$. Kiểm tra rằng phần dư $b - Ax$ trực giao với cả hai cột của $A$.
7. Tìm nhân tử Cholesky $L$ của ma trận có các hàng $(9, 3)$ và $(3, 5)$, sao cho $A = LL^{\mathsf{T}}$.
8. Tìm các giá trị kỳ dị của ma trận có các hàng $(2, 2)$ và $(-1, 1)$ từ các trị riêng của $A^{\mathsf{T}} A$, và tìm số điều kiện $\kappa_2(A)$.

## Trị riêng và phép lặp

9. Tìm các trị riêng và các vectơ riêng đơn vị của ma trận $A$ có các hàng $(2, 1)$ và $(1, 2)$, và viết $A = Q \Lambda Q^{\mathsf{T}}$. Sau đó tìm thương Rayleigh $x^{\mathsf{T}} A x / x^{\mathsf{T}} x$ của $x = (1, 0)$, và cho biết vì sao nó nằm giữa hai trị riêng.
10. Vẽ các đĩa Gershgorin của ma trận có các hàng $(4, 1, 0)$, $(0.5, -2, 0.5)$ và $(0, 1, 7)$. Chứng minh rằng mỗi đĩa chứa đúng một trị riêng, và giải thích vì sao cả ba trị riêng đều là số thực.
11. Với ma trận có các hàng $(4, 1)$ và $(1, 4)$, tìm ma trận lặp của phương pháp Jacobi và bán kính phổ của nó. Sai số giảm khoảng bao nhiêu lần ở mỗi bước?
12. Đơn vị làm tròn $u$ của độ chính xác kép IEEE là bao nhiêu? Giá trị tính được của $1 + 2^{-54}$ là gì, và vì sao?
13. Trong mô hình chuẩn $\operatorname{fl}(a \circ b) = (a \circ b)(1 + \delta)$ với $\lvert \delta \rvert \le u$, chứng minh rằng giá trị tính được của $(a + b) + c$ là tổng chính xác của các số $a(1 + \theta_1)$, $b(1 + \theta_2)$ và $c(1 + \theta_3)$ với $\lvert \theta_i \rvert \le \gamma_2$.
14. Thực hiện một bước của phương pháp lũy thừa cho ma trận có các hàng $(2, 1)$ và $(1, 2)$ từ $x_0 = (1, 0)$, và tìm thương Rayleigh của $x_1$. Phương pháp hội tụ tới trị riêng nào, và sai số của hướng giảm bao nhiêu lần ở mỗi bước?
15. Dùng công thức truy hồi $T_{k+1}(x) = 2x T_k(x) - T_{k-1}(x)$ với $T_0 = 1$ và $T_1 = x$ để tìm đa thức Chebyshev $T_3$. Tìm các giá trị của nó tại $1$, $1/2$, $-1/2$ và $-1$, và tại $2$.
