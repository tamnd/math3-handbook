---
title: Bạn đã sẵn sàng chưa?
source: content/P2-statistics/00-front/02-p2-are-you-ready.md
source_hash: "8968e476"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này xem xét các kỹ năng mà cuốn sách dùng từ P1 Xác suất, A1 Đại số tuyến tính, A2 Đại số tuyến tính nâng cao, N1 Giải tích và N2 Giải tích nhiều biến. Bài có 15 câu hỏi. Hãy làm với bút chì và không dùng máy tính, nhưng bạn có thể dùng một bảng của phân phối chuẩn. Phần lớn mọi người cần khoảng 45 phút. Đáp án nằm ở cuối sách, trong @sec:p2-answers, và mỗi đáp án nêu tên mục dạy kỹ năng đó.

Nếu bạn làm đúng từ 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn sai một câu, hãy đọc mục mà đáp án của câu đó nêu tên trước khi bạn đến chương của cuốn sách này cần đến nó. Câu 1 đến 4 và câu 7 cần từ Chương 1 trở đi. Câu 5, 6, 8, 10 và 14 cần cho Chương 2, và câu 3, 13 và 15 cần cho Chương 3 và 4. Câu 9, 11 và 12 cần cho Chương 10 đến 12.

## Xác suất

1. Tung một đồng xu cân đối 10 lần. Tìm xác suất được đúng 7 mặt ngửa, và xác suất được ít nhất 9 mặt ngửa.
2. $X$ và $Y$ có phương sai 4 và 9 và hiệp phương sai $-1$. Tìm $\operatorname{Var}(X + Y)$ và $\operatorname{Var}(2X - Y)$.
3. Gieo một con xúc xắc cân đối, và nó cho số $N$. Sau đó tung $N$ đồng xu cân đối, và $H$ là số mặt ngửa. Tìm $E H$ và $\operatorname{Var} H$ bằng quy tắc tháp và công thức của phương sai có điều kiện.
4. $X$ có phân phối chuẩn với kỳ vọng 10 và phương sai 4. Dùng $\Phi(1.5) = 0.9332$ để tìm $P(X > 13)$. Sau đó tìm số $c$ với $P(X \le c) = 0.975$, biết $\Phi(1.96) = 0.975$.
5. $X$ có hàm mật độ $f(x) = 4x^2 e^{-2x}$ với $x > 0$. Hãy nêu tên phân phối của nó, và tìm $E X$ và $\operatorname{Var} X$.
6. Hàm sinh mômen của phân phối Poisson với kỳ vọng $\lambda$ là $\exp(\lambda(e^t - 1))$. Dùng nó để chứng minh rằng tổng của hai biến Poisson độc lập với kỳ vọng $\lambda$ và $\mu$ có phân phối Poisson với kỳ vọng $\lambda + \mu$.
7. Gieo một con xúc xắc cân đối 600 lần. Dùng định lý giới hạn trung tâm với hiệu chỉnh liên tục để ước tính xác suất được ít nhất 115 lần mặt sáu.
8. $U$ có phân phối đều trên $(0, 1)$, và $X = -2 \log U$. Tìm $P(X > x)$ với $x > 0$, và nêu tên phân phối của $X$.

## Đại số tuyến tính

9. Cho $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$. Tìm các trị riêng của $A$ và một cơ sở trực chuẩn gồm các vectơ riêng. $A$ có xác định dương không?
10. Cho $u = \frac{1}{\sqrt 3}(1, 1, 1)$ trong $\mathbb{R}^3$ và $P = u u^\top$. Chứng minh rằng $P^\top = P$ và $P^2 = P$. Tìm vết và hạng của $P$ và của $I - P$. Với $x = (1, 2, 6)$, tìm $Px$ và $(I - P)x$.
11. Khớp đường thẳng $y = a + bx$ với các điểm $(0, 1)$, $(1, 3)$, $(2, 4)$ và $(3, 4)$ bằng bình phương tối thiểu. Viết các phương trình chuẩn, giải chúng, và tìm các phần dư.
12. Cho $S = \begin{bmatrix} 5 & 4 \\ 4 & 5 \end{bmatrix}$. Tìm căn bậc hai dương của $S$: ma trận dương $R$ với $R^2 = S$.

## Giải tích

13. Tìm các điểm tới hạn của $f(x, y) = x^2 + xy + y^2 - 3x$, và xác định mỗi điểm là cực đại, cực tiểu hay điểm yên ngựa.
14. Dùng tọa độ cực để chứng minh rằng $\int_{\mathbb{R}^2} e^{-(x^2 + y^2)/2} \, dx \, dy = 2\pi$. Suy ra giá trị của $\int_{-\infty}^{\infty} e^{-x^2/2} \, dx$.
15. Cho $\ell(p) = 7 \log p + 13 \log(1 - p)$ với $0 < p < 1$. Tìm điểm tại đó $\ell$ lớn nhất, và giá trị của $\ell''$ tại điểm đó.
