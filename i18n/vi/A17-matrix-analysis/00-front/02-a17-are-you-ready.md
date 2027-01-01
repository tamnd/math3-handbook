---
title: "Bạn đã sẵn sàng chưa?"
source: content/A17-matrix-analysis/00-front/02-a17-are-you-ready.md
source_hash: "c2317e0b"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này kiểm tra các kỹ năng mà cuốn sách này dùng từ A2 Đại số tuyến tính nâng cao và N3 Giải tích thực, và từ A1 Đại số tuyến tính mà A2 cần. Bài có 15 câu hỏi. Hãy làm với bút chì và không dùng máy tính. Phần lớn mọi người cần khoảng 60 phút. Đáp án nằm ở cuối cuốn sách, trong @sec:a17-answers, và mỗi đáp án nêu tên mục dạy kỹ năng đó.

Nếu bạn làm đúng từ 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn làm sai một câu, hãy đọc mục mà đáp án của câu đó nêu tên trước khi bạn tới chương của cuốn sách này cần đến nó. Câu 1, 4, 5, 6, 8, 9 và 13 cần cho Chương 1, và Câu 2, 3 và 10 cho Chương 2. Câu 12 cần cho Chương 5, Câu 11 và 14 cho Chương 6, Câu 7 cho Chương 7, và Câu 15 cho Chương 8.

## Ma trận thực

1. Cho $A$ là ma trận có các hàng $(2, 1)$ và $(1, 2)$. Hãy tìm các trị riêng của nó và một cơ sở trực chuẩn gồm các vectơ riêng. Hãy viết $A$ dưới dạng $\lambda P + \mu Q$ với hai phép chiếu trực giao $P$ và $Q$.
2. Hãy tìm ma trận của phép chiếu trực giao từ $\mathbb{R}^2$ lên đường thẳng đi qua 0 và $(1, 2)$. Các trị riêng của nó là gì? Vết của một phép chiếu trực giao lên một không gian con có số chiều $k$ bằng bao nhiêu?
3. Với những số thực $t$ nào thì ma trận có các hàng $(1, t)$ và $(t, 4)$ xác định dương? Với $t = 1$, hãy viết nó dưới dạng $R^T R$ với một ma trận tam giác trên $R$ có đường chéo dương.

## Toán tử trên không gian phức

4. Cho $N$ có các hàng $(0, 1)$ và $(0, 0)$, và cho $M$ có các hàng $(1, -1)$ và $(1, 1)$. Ma trận nào trong hai ma trận này là chuẩn tắc? Các trị riêng của ma trận chuẩn tắc ấy là gì? Khi nào một ma trận tam giác trên là chuẩn tắc?
5. Định lý Schur nói gì về một ma trận phức $A$ cỡ $n \times n$? Hãy dùng nó để chỉ ra rằng $\sum_i \lvert \lambda_i \rvert^2 \le \lVert A \rVert_F^2$ với các trị riêng $\lambda_1, \dots, \lambda_n$. Hãy kiểm tra điều này cho ma trận có các hàng $(1, 2)$ và $(0, 3)$.
6. Cho $A = \operatorname{diag}(1, 1, 2)$, và cho $B$ có các hàng $(0, 1, 0)$, $(1, 0, 0)$ và $(0, 0, 5)$. Hãy chỉ ra rằng $AB = BA$, và tìm một cơ sở trực chuẩn trong đó cả hai ma trận đều là ma trận chéo.
7. Cho $A$ là ma trận của Câu 1. Hãy tìm căn bậc hai dương của nó. Có bao nhiêu ma trận Hermite $X$ thỏa mãn $X^2 = A$?
8. Cho $A$ có các hàng $(0, 2)$ và $(1, 0)$. Hãy tìm $\lvert A \rvert = (A^* A)^{1/2}$, các giá trị kỳ dị của $A$, và một ma trận unita $U$ với $A = U \lvert A \rvert$. Các giá trị kỳ dị có phải là các giá trị tuyệt đối của các trị riêng không?
9. Cho $J$ có các hàng $(1, 1)$ và $(0, 1)$. Hãy tìm chuẩn Frobenius của nó, chuẩn toán tử của nó ứng với độ dài Euclid, và bán kính phổ của nó.
10. Cho $A = \operatorname{diag}(5, 2, 0)$, và cho $E$ là một ma trận Hermite với $\lVert E \rVert \le 1/2$. Ba trị riêng của $A + E$ nằm trong những khoảng nào? Hãy viết trị riêng lớn thứ hai của một ma trận Hermite thành một giá trị lớn nhất của các giá trị nhỏ nhất.

## Tích của các không gian vectơ

11. Ma trận $A$ có các trị riêng 1 và 2, và $B$ có các trị riêng 3 và 5. Các trị riêng của tích Kronecker $A \otimes B$ và của $A \otimes I + I \otimes B$ là gì? Với những ma trận vuông $A$ và $B$ nào thì $AX - XB = Y$ có đúng một nghiệm $X$ với mỗi $Y$?
12. Cho $T = \operatorname{diag}(1, 2, 3)$ trên $\mathbb{C}^3$. Hãy tìm các trị riêng, vết và định thức của ánh xạ $\Lambda^2 T$ trên $\Lambda^2 \mathbb{C}^3$. Khi nào thì $v \wedge w = 0$?

## Giải tích trong không gian định chuẩn

13. Vì sao một hàm thực liên tục trên tập các ma trận unita cỡ $n \times n$ có giá trị lớn nhất? Hãy nêu một tập đóng và bị chặn trong không gian $\ell^2$ mà trên đó điều này có thể sai.
14. Cho $f(X) = X^2$ trên không gian các ma trận thực cỡ $n \times n$. Đạo hàm của $f$ tại $X$ là gì, xem như một ánh xạ tuyến tính? Vì sao mỗi ma trận ở gần $I$ có một căn bậc hai ở gần $I$?
15. Cho $\alpha(x) = 0$ với $x < 1/2$ và $\alpha(x) = 1$ với $x \ge 1/2$. Hãy tìm $\int_0^1 x^2 \, d\alpha(x)$. Ngoài một cận chung, điều kiện nào cho một dãy các hàm liên tục trên $[0, 1]$ một dãy con hội tụ đều?
