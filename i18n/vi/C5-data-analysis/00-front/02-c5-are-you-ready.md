---
title: Bạn đã sẵn sàng chưa?
source: content/C5-data-analysis/00-front/02-c5-are-you-ready.md
source_hash: "37eee9c9"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này xem xét các kỹ năng mà cuốn sách dùng từ P2 Thống kê, C3 Đại số tuyến tính số, C4 Tối ưu hóa và D3 Lý thuyết đồ thị. Bài có 15 câu hỏi. Hãy làm với bút chì và không dùng máy tính, hoặc làm cùng một người bạn rồi so sánh. Phần lớn mọi người cần khoảng 45 phút. Đáp án nằm ở cuối sách, trong @sec:c5-answers, và mỗi đáp án nêu tên mục dạy kỹ năng đó.

Nếu bạn làm đúng từ 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn sai một câu, hãy đọc mục mà đáp án của câu đó nêu tên trước khi bạn đến chương của cuốn sách này cần đến nó. Câu 1, 2 và 8 cần cho Chương 2, và Câu 3 và 4 cần cho Chương 3. Câu 9, 10 và 12 cần cho Chương 4, Câu 5 cần cho Chương 5 và 8, và Câu 6 và 7 cần cho Chương 6. Câu 13 và 14 cần cho Chương 9, Câu 15 cần cho Chương 10, và Câu 11 cần cho Chương 2 và 11.

## Đại số tuyến tính và bình phương tối thiểu

1. Hãy khớp đường thẳng $y = a + bx$ theo bình phương tối thiểu với ba điểm $(0, 1)$, $(1, 2)$ và $(2, 4)$. Hãy viết ma trận thiết kế $X$, hệ phương trình chuẩn $X^{\mathsf T}X\beta = X^{\mathsf T}y$, và nghiệm của nó.
2. Ma trận thiết kế $X$ có hai cột $(1, 1, 1)$ và $(-1, 0, 1)$. Hãy tính ma trận mũ $H = X(X^{\mathsf T}X)^{-1}X^{\mathsf T}$. Hãy kiểm tra rằng $H^2 = H$, và tìm vết của $H$.
3. Hãy tìm một phân tích giá trị kỳ dị $A = U\Sigma V^{\mathsf T}$ của $A = \begin{bmatrix} 3 & 0 \\ 4 & 5 \end{bmatrix}$.
4. Một mẫu gồm hai biến có ma trận hiệp phương sai $S = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$. Hãy tìm các trị riêng và các vectơ riêng đơn vị của $S$. Tỷ phần nào của phương sai toàn phần nằm dọc vectơ riêng thứ nhất?

## Thống kê

5. Các số $2$, $4$ và $9$ là một mẫu từ một phân phối chuẩn với kỳ vọng $\mu$ và phương sai $\sigma^2$. Hãy viết hàm log hợp lý, và tìm các ước lượng hợp lý cực đại của $\mu$ và của $\sigma^2$.
6. Cho $n$ biến $X_1$ đến $X_n$ độc lập với kỳ vọng $\mu$ và phương sai $\sigma^2$. Hãy tìm độ chệch của ước lượng $\hat\sigma^2 = \frac{1}{n}\sum_{i=1}^n (X_i - \overline{X})^2$ của $\sigma^2$.
7. Hãy nói bằng lời cách bootstrap ước lượng sai số chuẩn của trung bình của một mẫu cỡ $n$. Ước lượng ấy tiến gần đến đâu khi số lần lấy mẫu lại lớn?

## Đại số tuyến tính số

8. Một ma trận khả nghịch $A$ cỡ 3 có các giá trị kỳ dị $20$, $2$ và $0.02$. Hãy tìm số điều kiện $\kappa_2(A)$ của nó. Nếu vế phải $b$ của $Ax = b$ thay đổi một lượng tương đối $10^{-6}$, thì thay đổi tương đối của $x$ có thể lớn đến đâu? $\kappa_2(A^{\mathsf T}A)$ bằng bao nhiêu?
9. Cho $A = \begin{bmatrix} 2 & 0 \\ 0 & 0.1 \end{bmatrix}$ và $b = (2, 1)$. Hãy tìm vectơ $x_\lambda$ cực tiểu hóa $\lVert Ax - b \rVert^2 + \lambda^2 \lVert x \rVert^2$ với $\lambda = 0.1$, bằng các hệ số lọc của SVD. Hãy so sánh nó với nghiệm $A^{-1}b$.

## Tối ưu hóa

10. Hãy cực tiểu hóa $x_1^2 + x_2^2$ với điều kiện $x_1 + x_2 \ge 1$. Hãy viết các điều kiện KKT, và giải chúng để tìm điểm và nhân tử.
11. Hãy viết bài toán đối ngẫu của bài toán quy hoạch tuyến tính: cực tiểu hóa $2x_1 + 3x_2$ với điều kiện $x_1 + x_2 \ge 1$, $x_1 + 3x_2 \ge 2$ và $x \ge 0$. Hãy giải cả hai bài toán, và kiểm tra rằng giá trị của chúng bằng nhau.
12. Hãy tìm dưới vi phân của $f(x) = |x|$ tại $x = 0$. Hãy dùng nó để cực tiểu hóa $\tfrac12 (x - 3)^2 + |x|$ và $\tfrac12 (x - \tfrac12)^2 + |x|$ trên đường thẳng thực.

## Đồ thị và xác suất

13. Hãy viết ma trận Laplace $L = D - A$ của tam giác $K_3$, và tìm các trị riêng của nó.
14. Hãy tìm các trị riêng của ma trận Laplace của đường đi với các đỉnh 1, 2 và 3 và các cạnh $\{1, 2\}$ và $\{2, 3\}$. Trị riêng nhỏ thứ hai là bao nhiêu, và một vectơ riêng ứng với nó làm gì trên ba đỉnh?
15. Một đồng xu cân đối được tung 100 lần. Hãy dùng bất đẳng thức Hoeffding để chặn xác suất số lần ra mặt ngửa nhiều nhất là 30 hoặc ít nhất là 70.
