---
title: "Bạn đã sẵn sàng chưa?"
source: content/C13-monte-carlo-methods/00-front/02-c13-are-you-ready.md
source_hash: "a8574c24"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này kiểm tra các kỹ năng mà cuốn sách dùng từ P4 Quá trình ngẫu nhiên, P3 Lý thuyết xác suất, P1 Xác suất, C1 Giải tích số và N6 Độ đo. Bài có 16 câu hỏi. Hãy làm bằng bút chì và một máy tính bỏ túi, không dùng chương trình. Phần lớn mọi người cần khoảng một giờ. Đáp án ở cuối cuốn sách, trong @sec:c13-answers, và mỗi đáp án ghi tên mục dạy kỹ năng đó.

Nếu bạn làm đúng 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn làm sai một câu, hãy đọc mục mà đáp án của câu đó ghi tên trước khi tới chương của cuốn sách này cần đến nó. Các câu 8, 9, 14 và 16 cần cho Chương 1. Câu 12 cần cho Chương 2, Câu 7 cho các Chương 3 và 10, Câu 11 cho Chương 4, và Câu 14 lại cần cho Chương 5. Các câu 1, 2, 4 và 5 cần cho Chương 6, và Câu 13 cho Chương 7. Các câu 3, 6 và 10 cần cho Chương 8, và Câu 15 cho Chương 11.

## Xích trên một tập đếm được

Các câu 1 đến 4 dùng một xích trên các trạng thái $0, 1, 2, \ldots$. Từ một trạng thái $k \ge 1$, xích chuyển tới $k + 1$ với xác suất $\frac13$ và tới $k - 1$ với xác suất $\frac23$. Từ trạng thái 0, xích chuyển tới 1 với xác suất $\frac13$ và ở lại 0 với xác suất $\frac23$.

1. Hãy tìm phân phối dừng $\pi$ của xích này. Đây là một xích sinh tử.
2. Xích xuất phát tại 0. Hãy tìm giới hạn hầu chắc chắn của tỉ lệ các thời điểm $n < N$ có $X_n = 0$, khi $N \to \infty$. Hãy tìm giới hạn hầu chắc chắn của $\frac1N \sum_{n < N} X_n$. Định lý nào cho các giới hạn này?
3. Dùng tiêu chuẩn Foster với hàm $V(k) = k$ và tập $F = \{0\}$ để chỉ ra rằng xích hồi quy dương. Phép chứng minh cho ta cận nào cho thời gian trung bình để tới 0 từ $k$?
4. Hãy tìm thời gian quay lại trung bình $m_0$ về trạng thái 0 bằng công thức Kac. Kiểm tra giá trị này bằng một phép tính trực tiếp từ bước đầu tiên.
5. Người phục vụ của một hàng đợi lần lượt bận và rỗi. Các khoảng bận độc lập với trung bình 3 giờ, và các khoảng rỗi độc lập với trung bình 1 giờ. Người phục vụ kiếm được 20 cho mỗi giờ bận, và tốn 5 cho mỗi giờ, dù bận hay rỗi. Hãy tìm tỉ lệ dài hạn của thời gian người phục vụ bận, và lợi nhuận dài hạn trên mỗi giờ.
6. Một xích trên các trạng thái $\{0, 1\}$ chuyển sang trạng thái kia với xác suất $\frac14$ và ở lại với xác suất $\frac34$. Đặt $f(x) = x$. Cắt quỹ đạo tại các lần quay lại 0, và dùng các chu trình để tìm phương sai $\sigma^2$ trong định lý giới hạn trung tâm cho $\frac{1}{\sqrt{n}} \sum_{k < n} (f(X_k) - \frac12)$. Hãy so sánh nó với phương sai cho các giá trị độc lập có phân phối $\pi$.

## Các định lý giới hạn và martingale

7. Cho $X$ và $Y$ độc lập và có phân phối đều trên $[0, 1]$, và đặt $S = X + Y$. Hãy tìm $\mathbb{E}[X \mid S]$ và $\mathbb{E}[XY \mid X]$.
8. Cho $X_1, X_2, \ldots$ độc lập với mật độ $2x^{-3}$ trên $[1, \infty)$. Hãy tìm kỳ vọng và phương sai của $X_1$. Dãy $\frac1n (X_1 + \cdots + X_n)$ có hội tụ hầu chắc chắn không, và tới đâu?
9. Cho $Y_1, Y_2, \ldots$ độc lập, với $Y_k$ có phân phối đều trên $[-k, k]$. Đặt $S_n = Y_1 + \cdots + Y_n$ và $s_n^2 = \operatorname{Var} S_n$. Hãy tính $s_n^2$, kiểm tra điều kiện Lindeberg, và cho phân phối giới hạn của $S_n/s_n$.
10. Một bước ngẫu nhiên xuất phát tại 0, và mỗi bước là $+1$ với xác suất $\frac23$ và $-1$ với xác suất $\frac13$. Gọi $\tau$ là thời điểm đầu tiên bước ngẫu nhiên tới 3. Chỉ ra rằng $\mathbb{E}\tau < \infty$, và tìm $\mathbb{E}\tau$ bằng định lý dừng tùy chọn.
11. Cho $X_1, X_2, \ldots$ độc lập và có phân phối mũ với trung bình 1, và đặt $S_n = X_1 + \cdots + X_n$. Hãy tìm lôgarit của hàm sinh mômen $\Lambda(\lambda)$ của $X_1$, và phân phối nghiêng của $X_1$ với tham số $\lambda < 1$. Giá trị $\lambda$ nào cho kỳ vọng nghiêng bằng 2? Hãy viết $\mathbb{P}(A)$, với một biến cố $A$ phụ thuộc vào $X_1, \ldots, X_n$, dưới dạng một kỳ vọng theo phân phối nghiêng.

## Lấy mẫu

12. Dùng phương pháp loại bỏ từ phân phối đều trên $[0, 1]$ để lấy mẫu phân phối beta có mật độ $6x(1 - x)$ trên $[0, 1]$. Hãy cho hằng số $M$ nhỏ nhất, phép thử chấp nhận, xác suất chấp nhận, và số đề xuất trung bình cho một mẫu.
13. Cho $\pi = (\frac12, \frac13, \frac16)$ trên các trạng thái $\{1, 2, 3\}$. Từ mỗi trạng thái, phép đề xuất chọn một trong hai trạng thái còn lại, mỗi trạng thái với xác suất $\frac12$. Hãy viết ma trận chuyển của xích Metropolis, và kiểm tra điều kiện cân bằng chi tiết.

## Cầu phương, phương trình vi phân và tích phân

14. Hãy tính công thức hình thang ghép $T_4$ với bốn khoảng cho $\int_0^1 e^x \, dx$, và sai số của nó. Hãy so sánh sai số với cận từ công thức sai số của công thức hình thang. Bao nhiêu khoảng làm cận không quá $10^{-6}$?
15. Áp dụng phương pháp Euler với bước $h = 0.1$ cho $y' = -y$, $y(0) = 1$, đến thời điểm 1. Hãy so sánh $y_{10}$ với $e^{-1}$. Phương pháp có bậc bao nhiêu? Điều gì xảy ra với bước $h = 3$?
16. Một cặp $(X, Y)$ có mật độ $4xy$ trên $[0, 1]^2$. Hãy tính $\mathbb{P}(X + Y \le 1)$ và $\mathbb{E}[XY^2]$ dưới dạng tích phân lặp, và nêu tên định lý cho phép từng bước.
