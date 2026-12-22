---
title: "Bạn đã sẵn sàng chưa?"
source: content/C6-signal-processing/00-front/02-c6-are-you-ready.md
source_hash: "3334e9ac"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này kiểm tra các kỹ năng mà cuốn sách này dùng từ N8 Giải tích Fourier, C3 Đại số tuyến tính số, P1 Xác suất, C4 Tối ưu hóa, C1 Giải tích số, N5 Giải tích phức và A1 Đại số tuyến tính. Nó có 15 câu hỏi, và mỗi câu chỉ cần vài dòng. Hãy làm với một cây bút chì và không dùng máy tính. Hãy dành khoảng 45 phút. Các đáp án ở cuối sách, trong @sec:c6-answers, và mỗi đáp án nêu tên mục dạy kỹ năng đó.

Nếu bạn làm đúng 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn làm sai một câu, hãy đọc mục mà đáp án của nó nêu tên trước khi đến chương của cuốn sách này cần mục đó. Các câu 1, 4 và 8 cần từ Chương 1 trở đi, và câu 2 cần từ Chương 2 trở đi. Các câu 3, 5, 7 và 9 cần cho Chương 3, câu 6 cần cho Chương 4, và câu 14 cần cho Chương 5. Các câu 11 và 13 cần cho các Chương 8 đến 10, và các câu 10, 12 và 15 cần cho các Chương 9 và 10.

## Biến đổi Fourier

1. Cho $f(x) = 1$ với $-\frac12 \le x \le \frac12$ và $f(x) = 0$ với các $x$ khác. Tìm $\hat f(\xi) = \int f(x)\, e^{-2\pi i x \xi}\, dx$ với $\xi \ne 0$ và với $\xi = 0$.
2. Một hàm liên tục $f \in L^2(\mathbb{R})$ có băng tần giới hạn trong $[-1, 1]$. Các giá trị của nó tại các điểm $n/2$, $n \in \mathbb{Z}$, có xác định $f$ không? Định lý nào nói điều đó, và với $W$ nào?
3. Tính $A_k = \sum_{n=0}^{3} a_n e^{-2\pi i k n/4}$ với $k = 0, 1, 2, 3$ và các số $(a_0, a_1, a_2, a_3) = (1, 0, 0, 0)$.
4. Cho $f$ là hàm của câu 1, và cho $g(x) = 1$ với $0 \le x \le 1$ và $g(x) = 0$ với các $x$ khác. Tìm $\int \overline{\hat f(\xi)}\, \hat g(\xi)\, d\xi$ mà không tính $\hat g$. Hãy đọc tích phân này như một tích vô hướng trong $L^2(\mathbb{R})$.

## Đại số tuyến tính trên máy tính

5. Tìm số điều kiện theo chuẩn 2 của ma trận đường chéo với các phần tử $4$, $1$ và $\frac12$.
6. Tìm đường thẳng $y = a + bt$ khớp tốt nhất với các điểm $(0, 1)$, $(1, 2)$ và $(2, 4)$ theo nghĩa bình phương tối thiểu.
7. Một ma trận đối xứng xác định dương cỡ 100 chỉ có các giá trị riêng 1, 2 và 5. Trong số học chính xác, phương pháp gradient liên hợp đến được nghiệm sau nhiều nhất bao nhiêu bước?

## Xác suất

8. Các biến $X_1, \dots, X_{100}$ độc lập, và mỗi biến có phương sai 4. Tìm phương sai và độ lệch chuẩn của trung bình của chúng.
9. Cho $X$ có phân phối chuẩn với trung bình 10 và phương sai 9. Tìm $\mathbb{P}(X > 16)$, biết $\Phi(2) = 0.9772$ với $\Phi$ là hàm phân phối chuẩn tắc.
10. Mỗi biến cố trong 20 biến cố có xác suất không quá 0.002. Bạn nói được gì về xác suất để ít nhất một biến cố xảy ra? Các biến cố có phải độc lập không?

## Tối ưu lồi

11. Tìm mọi dưới gradient của $f(x) = |x|$ tại $x = 0$. Dùng chúng để chỉ ra rằng $x = 0$ làm cho $|x| + \frac{x}{2}$ nhỏ nhất trên $\mathbb{R}$.
12. Viết bài toán đối ngẫu của quy hoạch tuyến tính: làm cho $x_1 + 2x_2$ nhỏ nhất với các ràng buộc $x_1 + x_2 \ge 3$ và $x_1, x_2 \ge 0$. Tìm giá trị tối ưu của cả hai bài toán.
13. Tìm $x$ làm cho $\frac12 (x - 3)^2 + |x|$ nhỏ nhất. Đáp án là gì khi thay $3$ bằng $0.5$?

## Số phức và không gian null

14. Tìm thặng dư của $\dfrac{1}{z^2 - 1}$ tại $z = 1$. Dùng nó để tìm tích phân của hàm này trên đường tròn $|z - 1| = 1$, đi một vòng ngược chiều kim đồng hồ.
15. Tìm không gian null của ma trận $\begin{pmatrix} 1 & 2 & 0 \\ 0 & 1 & 1 \end{pmatrix}$.
