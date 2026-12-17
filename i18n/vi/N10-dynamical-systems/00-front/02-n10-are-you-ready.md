---
title: Bạn đã sẵn sàng chưa?
source: content/N10-dynamical-systems/00-front/02-n10-are-you-ready.md
source_hash: "a4ff488d"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này xem xét các kỹ năng mà cuốn sách dùng từ N1 Giải tích, N2 Giải tích nhiều biến, N3 Giải tích thực, N4 Phương trình vi phân thường, G1 Tôpô, A1 Đại số tuyến tính và A2 Đại số tuyến tính nâng cao. Bài có 15 câu hỏi. Hãy làm với bút chì và không dùng máy tính. Phần lớn mọi người cần khoảng 45 phút. Đáp án nằm ở cuối sách, trong @sec:n10-answers, và mỗi đáp án nêu tên mục dạy kỹ năng đó.

Nếu bạn làm đúng từ 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn sai một câu, hãy đọc mục mà đáp án của câu đó nêu tên trước khi bạn đến chương của cuốn sách này cần đến nó. Câu 1 đến 4 cần từ Chương 1 trở đi. Câu 5 đến 7 cần cho Chương 8 đến 10 và 13. Câu 8 đến 11 cần cho Chương 2, 3, 4, 8 và 12. Câu 12 đến 15 cần cho Chương 1 đến 5.

## Phép lặp và đạo hàm

1. Cho $x_{n+1} = \frac{1}{2}\left(x_n + \frac{2}{x_n}\right)$ với $x_0 = 1$. Tính $x_1$ và $x_2$. Chứng tỏ rằng nếu dãy có một giới hạn dương thì giới hạn đó là $\sqrt{2}$.
2. Chứng tỏ rằng $g(x) = \cos x$ biến $[0, 1]$ vào chính nó và $|g'(x)| \le \sin 1 < 1$ trên đó. Khi đó nguyên lý ánh xạ co nói gì về phương trình $\cos x = x$?
3. Cho $f(x) = x^3 - x$. Chứng tỏ rằng $|f(x) - f(y)| \le 2|x - y|$ với mọi $x$ và $y$ trong $[-1, 1]$.
4. Cho $F(x, y) = (x + y^2, \, y + x^2)$. Vì sao $F$ có một ánh xạ ngược khả vi gần $(0, 0)$?

## Tập compact và dãy

5. Số $\frac{1}{4}$ có thuộc tập Cantor bỏ một phần ba ở giữa không? Hãy viết khai triển của nó trong cơ số 3.
6. Cho $X$ là một không gian mêtric compact và $f \colon X \to X$ là một ánh xạ liên tục. Chứng tỏ rằng $f(X)$ compact và tập các điểm bất động $\{x : f(x) = x\}$ đóng.
7. Trang bị cho tập $\{0, 1\}^{\mathbb{N}}$ các dãy $s = (s_0, s_1, \ldots)$ tôpô tích, với $\{0, 1\}$ mang tôpô rời rạc. Tập các dãy có $s_0 = 0$ có mở không? Nó có đóng không?

## Ma trận

8. Tìm các giá trị riêng của $A = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$. Chứng tỏ rằng một giá trị lớn hơn 1 và giá trị kia nằm giữa 0 và 1.
9. Cho $J = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$. Tính $J^n$ với mọi $n \ge 1$.
10. Tìm bán kính phổ của $A = \begin{pmatrix} 0 & 1 \\ 1 & 1 \end{pmatrix}$. Giới hạn của $\|A^n\|^{1/n}$ khi $n \to \infty$ là gì?
11. Cho $B = \begin{pmatrix} 1 & 1 \\ 1 & 0 \end{pmatrix}$. Chứng tỏ rằng mọi phần tử của $B^2$ đều dương. Định lý Perron-Frobenius nói gì về giá trị riêng có môđun lớn nhất của $B$?

## Phương trình vi phân

12. Giải $x' = Ax$ với $A = \begin{pmatrix} -1 & 0 \\ 0 & 2 \end{pmatrix}$. Với những điểm bắt đầu nào thì nghiệm dần tới $0$ khi $t \to \infty$?
13. Tìm các điểm cân bằng của $x' = y$, $y' = x - x^3$. Phân loại điểm cân bằng tại $(0, 0)$ bằng tuyến tính hóa. Tuyến tính hóa nói gì tại $(1, 0)$, và một tích phân đầu cho biết thêm điều gì?
14. Chứng tỏ rằng $V(x, y) = x^2 + y^2$ là một hàm Lyapunov cho $x' = -x + y$, $y' = -x - y^3$ tại gốc tọa độ. Gốc tọa độ có ổn định tiệm cận không?
15. Trong tọa độ cực cho $r' = r(1 - r^2)$ và $\theta' = 1$. Tìm quỹ đạo tuần hoàn. Tính ánh xạ Poincaré $P$ trên nửa trục $x$ dương và $P'(1)$. Quỹ đạo tuần hoàn có ổn định không?
