---
title: Bạn đã sẵn sàng chưa?
source: content/P6-stochastic-calculus/00-front/02-p6-are-you-ready.md
source_hash: "b59d8a17"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này kiểm tra các kỹ năng mà cuốn sách dùng từ P3 Lý thuyết xác suất, P4 Quá trình ngẫu nhiên, N7 Giải tích hàm và N6 Độ đo. Bài có 15 câu hỏi. Hãy làm bằng bút chì, không dùng máy tính; bạn được dùng một bảng phân phối chuẩn. Phần lớn mọi người cần khoảng 60 phút. Đáp án ở cuối sách, trong @sec:p6-answers, và mỗi đáp án ghi tên mục dạy kỹ năng đó.

Nếu bạn làm đúng từ 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn sai một câu, hãy đọc mục mà đáp án của nó ghi tên trước khi bạn đến chương của cuốn sách này cần đến kỹ năng đó. Các câu 2, 3, 7 và 8 cần cho Chương 1, và các câu 11, 12 và 15 cho Chương 2. Câu 4 cần cho Chương 3, và Câu 9 cho các Chương 4 và 9. Các câu 5 và 6 cần cho Chương 5, và các câu 1 và 14 cho Chương 7. Câu 13 cần cho Chương 8, và Câu 10 cho Chương 12.

## Kỳ vọng có điều kiện và martingale

1. Cho $X$ và $Y$ là các biến ngẫu nhiên chuẩn tắc độc lập. Hãy tìm $\mathbb{E}[X \mid X + Y]$. Sai số bình phương trung bình $\mathbb{E}\big[(X - \mathbb{E}[X \mid X + Y])^2\big]$ là bao nhiêu? Vì sao ở đây kỳ vọng có điều kiện là một hàm tuyến tính của $X + Y$?
2. Một bước ngẫu nhiên đối xứng đơn giản xuất phát tại 0 và dừng khi nó chạm $-3$ hoặc $5$ lần đầu. Hãy dùng hai martingale để tìm xác suất nó dừng tại $5$ và số bước trung bình.
3. Cho $\xi_1, \xi_2, \ldots$ độc lập với $\mathbb{P}(\xi_k = 0) = \mathbb{P}(\xi_k = 2) = \frac12$, và đặt $M_n = \xi_1 \cdots \xi_n$. Hãy chứng minh rằng $(M_n)$ là một martingale. $M_n$ hội tụ hầu chắc chắn về đâu? Martingale này có khả tích đều không?
4. Cho $B$ là một chuyển động Brown với $B_0 = 0$ và bộ lọc $(\mathcal{F}_t)$ của chính nó. Hãy tìm $\operatorname{Var}(B_1 + B_2)$ và $\mathbb{E}[B_2^2 \mid \mathcal{F}_1]$. Hằng số $c$ nào làm cho $B_t^2 - ct$ là một martingale?

## Quá trình Gauss và quỹ đạo Brown

5. Cho $X_t = B_t - tB_1$ với $0 \le t \le 1$. Hãy tìm $\operatorname{Var}(X_t)$ và $\operatorname{Cov}(X_s, X_t)$ với $s \le t$. Quá trình này có tên là gì?
6. Hãy tìm $\mathbb{E}\big[(B_t - B_s)^4\big]$. Định lý Kolmogorov-Chentsov cho tính liên tục Hölder cấp nào với mômen này? Nó cho cấp nào nếu bạn dùng tất cả các mômen $\mathbb{E}\big[\lvert B_t - B_s \rvert^{2m}\big]$?
7. Cho $Q_n = \sum_{k=1}^{n} \big(B_{k/n} - B_{(k-1)/n}\big)^2$. Hãy tìm trung bình và phương sai của $Q_n$. Hãy chứng minh rằng $Q_{2^j} \to 1$ hầu chắc chắn khi $j \to \infty$.

## Dừng và chạm mức

8. Một chuyển động Brown xuất phát tại 0 và dừng tại thời điểm đầu tiên $\tau$ mà nó chạm $-1$ hoặc $2$. Hãy tìm $\mathbb{P}(B_\tau = 2)$ và $\mathbb{E}[\tau]$. Định lý nào cho phép bạn dùng các martingale tại thời điểm $\tau$?
9. Hãy dùng nguyên lý phản xạ để tìm $\mathbb{P}\big(\max_{0 \le s \le 1} B_s \ge 1\big)$ tới bốn chữ số thập phân.
10. Một chuyển động Brown trong $\mathbb{R}^3$ xuất phát tại một điểm $x$ với $\lvert x \rvert = 2$. Hãy tìm xác suất để có lúc nó chạm hình cầu đơn vị đóng. Hàm điều hòa nào cho câu trả lời? Với cùng điểm xuất phát, hãy tìm thời gian thoát trung bình khỏi hình cầu bán kính 3 tâm 0.

## Không gian Hilbert

11. Trong $L^2[0, 1]$, hãy tìm hình chiếu trực giao của $t^2$ lên không gian sinh bởi $1$ và $t$, và bình phương khoảng cách từ $t^2$ đến không gian này.
12. Cho $\varphi(f) = \int_0^{1/2} f(t)\,dt$ trên $L^2[0, 1]$. Hãy tìm chuẩn của $\varphi$ và hàm $g$ sao cho $\varphi(f) = \langle f, g \rangle$ với mọi $f$. Hãy nêu tên định lý.
13. Các hàm $e_k(t) = \sqrt{2}\sin(k\pi t)$, $k = 1, 2, \ldots$, là một cơ sở trực chuẩn của $L^2[0, 1]$. Hãy tìm các hệ số của hàm hằng 1, và dùng đẳng thức Parseval để tìm $\sum_{k \text{ lẻ}} \frac{1}{k^2}$.

## Độ đo

14. Cho $\varphi$ là mật độ chuẩn tắc. Hãy chứng minh rằng $\frac{d}{d\theta}\int_{\mathbb{R}} e^{\theta x}\varphi(x)\,dx = \theta e^{\theta^2/2}$, và nói định lý nào cho phép bạn lấy đạo hàm dưới dấu tích phân.
15. Cho $f_n \to f$ trong $L^2$ của một không gian xác suất. Bạn nói được gì về sự hội tụ hầu chắc chắn? Hãy đưa ra một ví dụ trong $L^2[0, 1]$ mà ở đó $f_n \to 0$ trong $L^2$ nhưng $f_n(t)$ không hội tụ với bất kỳ $t$ nào.
