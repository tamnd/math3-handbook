---
title: Bạn đã sẵn sàng chưa?
source: content/P4-stochastic-processes/00-front/02-p4-are-you-ready.md
source_hash: "b5245e13"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này kiểm tra các kỹ năng mà cuốn sách dùng từ P3 Lý thuyết xác suất. Bài có 15 câu hỏi. Hãy làm bằng bút chì, không dùng máy tính, với một bảng phân phối chuẩn bên cạnh. Phần lớn mọi người cần khoảng 45 phút. Đáp án ở cuối sách, trong @sec:p4-answers, và mỗi đáp án ghi tên mục của P3 dạy kỹ năng đó.

Nếu bạn làm đúng từ 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn sai một câu, hãy đọc mục mà đáp án của nó ghi tên trước khi bạn đến chương của cuốn sách này cần đến kỹ năng đó. Các câu 1 và 2 cần từ Chương 1 trở đi, và Câu 2 cần lại trong các Chương 11 và 13. Câu 3 cần cho các Chương 2, 7 và 13. Các câu 4 và 5 cần cho Chương 13, và Câu 6 cho Chương 5. Câu 7 cần cho Chương 9. Câu 8 cần cho các Chương 3 và 12, và Câu 9 cho các Chương 12 và 13. Câu 10 cần cho Chương 8, và Câu 11 cho các Chương 2 và 4. Các câu 12 và 13 cần cho các Chương 5, 6 và 7. Các câu 14 và 15 cần cho các Chương 9 đến 13.

## Tính độc lập và luật mạnh số lớn

1. Cho $X$ và $Y$ độc lập và có phân phối đều trên $(0, 1)$. Phân phối của cặp $(X, Y)$ là gì? Hãy tính $\mathbb{P}(X + Y \le \frac12)$, và $\mathbb{P}(\max(X, Y) \le t)$ với $0 \le t \le 1$.
2. Cho $A_1, A_2, \ldots$ là các biến cố độc lập với $\mathbb{P}(A_n) = \frac1n$. Xác suất để vô hạn biến cố trong số đó xảy ra là bao nhiêu? Nó bằng bao nhiêu nếu thay vào đó $\mathbb{P}(A_n) = \frac{1}{n^2}$? Câu trả lời nào trong hai câu cần tính độc lập?
3. Cho $X_1, X_2, \ldots$ độc lập và có phân phối mũ với trung bình 2. Hãy tìm giới hạn hầu chắc chắn của $\frac1n (X_1 + \cdots + X_n)$ và của $\frac1n (X_1^2 + \cdots + X_n^2)$. Định lý nào cho các giới hạn đó?

## Hội tụ yếu và các phép biến đổi

4. Cho $\mu_n$ là phân phối đều trên các điểm $\frac1n, \frac2n, \ldots, 1$. Hãy chứng minh rằng $\mu_n$ hội tụ yếu về phân phối đều trên $[0, 1]$. Mỗi $\mu_n$ gán cho tập các số hữu tỉ khối lượng 1, còn giới hạn gán cho nó khối lượng 0. Vì sao điều này không mâu thuẫn?
5. Cho $\mu_n = \delta_{(-1)^n}$, khối lượng điểm tại $(-1)^n$. Họ $(\mu_n)$ có chặt không? Dãy $\mu_n$ có hội tụ yếu không? Họ các phân phối chuẩn $N(n, 1)$, với $n \ge 1$, có chặt không?
6. Hãy tính hàm đặc trưng của phân phối Poisson với trung bình $\lambda$. Dùng nó để tìm phân phối của $X + Y$, trong đó $X$ và $Y$ độc lập và có phân phối Poisson với trung bình $\lambda$ và $\nu$.

## Lấy điều kiện và martingale

7. Cho $X$ và $Y$ độc lập với phân phối $N(0, 1)$, và đặt $S = X + Y$. Hãy tìm $\mathbb{E}[X \mid S]$ và phân phối có điều kiện của $X$ khi biết $S = s$.
8. Một bước ngẫu nhiên đối xứng đơn giản trên $\{0, 1, \ldots, 10\}$ xuất phát tại 3 và dừng khi nó chạm 0 hoặc 10 lần đầu. Hãy dùng martingale và phép dừng tùy chọn để tìm xác suất nó dừng tại 10, và thời gian trung bình cho đến khi nó dừng.
9. Cho $S_n$ là bước ngẫu nhiên đối xứng đơn giản với $S_0 = 0$. Hãy dùng bất đẳng thức cực đại Doob để chặn $\mathbb{P}(\max_{k \le 100} \lvert S_k \rvert \ge 20)$. Bạn dùng martingale dưới nào?
10. Một quá trình phân nhánh bắt đầu với $Z_0 = 1$, và mỗi cá thể có 0 con với xác suất $\frac14$ và 2 con với xác suất $\frac34$. Gọi $m$ là số con trung bình. Hãy chứng minh rằng $W_n = Z_n / m^n$ là một martingale, và nói vì sao nó hội tụ hầu chắc chắn. Hãy tìm xác suất để quá trình bị tuyệt chủng, và suy ra một cận dưới cho $\mathbb{P}(\lim W_n = 0)$.

## Quá trình Markov và chuyển động Brown

11. Một xích trên các trạng thái $\{1, 2, 3\}$ có ma trận chuyển
$$ P = \begin{pmatrix} \frac12 & \frac12 & 0 \\ \frac14 & \frac12 & \frac14 \\ 0 & \frac12 & \frac12 \end{pmatrix} . $$
Hãy tìm phân phối dừng của nó. Phân phối của $X_n$ có hội tụ về phân phối đó từ mọi điểm xuất phát không?
12. Cho $N_t$ là một quá trình Poisson với cường độ 2, và gọi $T_1$ là thời điểm đến đầu tiên của nó. Hãy tìm phân phối của $T_1$ và trung bình của nó. Hãy tính $\mathbb{P}(N_1 = 3)$. Khi biết $N_1 = 1$, phân phối của $T_1$ là gì?
13. Một hàng đợi M/M/1 có cường độ đến $\lambda = 1$ và tốc độ phục vụ $\mu = 2$. Hãy tìm phân phối dừng của số khách trong hệ thống, và trung bình của nó. Thừa nhận định luật Little, hãy tìm thời gian trung bình mà một khách hàng ở trong hệ thống.
14. Cho $(B_t)$ là một chuyển động Brown. Hãy tính $\operatorname{Cov}(B_s, B_t)$ với $s, t \ge 0$, và phương sai của $B_1 + B_4$.
15. Với $0 \le s < t$, phân phối của $B_t - B_s$ là gì, và nó có độc lập với $B_s$ không? Hãy tính $\mathbb{P}(B_3 - B_1 > 2)$.
