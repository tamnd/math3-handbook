---
title: "Bạn đã sẵn sàng chưa?"
source: content/N13-harmonic-analysis/00-front/02-n13-are-you-ready.md
source_hash: "4dee0db0"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này kiểm tra các kỹ năng mà cuốn sách dùng từ N8 Giải tích Fourier, và từ N3, N6 và N7 trong bao đóng của nó. Bài có 15 câu hỏi. Hãy làm bằng bút chì, không dùng máy tính. Phần lớn mọi người cần khoảng 60 phút. Đáp án ở cuối sách, trong @sec:n13-answers, và mỗi đáp án nêu tên mục dạy kỹ năng đó.

Nếu bạn làm đúng từ 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn sai một câu, hãy đọc mục mà đáp án của nó nêu tên trước khi bạn đến chương của cuốn sách này cần kỹ năng đó. Các câu 1, 2, 3 và 5 cần từ Chương 1 trở đi, và các câu 4, 6 và 7 cần từ Chương 2 trở đi. Các câu 8, 10, 12 và 14 cần cho Chương 3, câu 13 cần cho Chương 4, và câu 11 cần cho Chương 5. Câu 9 cần cho Chương 7, và câu 15 cần cho Chương 10.

## Độ đo và các không gian $L^p$

1. Cho $a > 0$ và $f(x) = |x|^{-a}$ trên $\mathbb{R}^3$. Với những $p \ge 1$ nào thì $f$ thuộc $L^p$ của hình cầu đơn vị, và với những số mũ nào thì nó thuộc $L^p$ của phần bù của hình cầu đơn vị? Tìm độ đo của tập mà trên đó $f > t$, với $t > 0$.
2. Cho $f$ đo được trên $\mathbb{R}$ với $0 \le f \le 1$, và giả sử tập mà trên đó $f > t$ có độ đo không quá $A/t$ với mọi $t > 0$. Chứng minh rằng $\int f^2 \, dx \le 2A$.
3. Cho $f \in L^1(\mathbb{R}^n)$ và $\alpha > 0$, và cho $B_1, \ldots, B_N$ là các hình cầu sao cho trung bình của $|f|$ trên mỗi hình cầu đó lớn hơn $\alpha$. Chứng minh rằng hợp của các hình cầu có độ đo không quá $\frac{3^n}{\alpha}\int |f| \, dx$. Vì sao bạn không thể cộng độ đo của tất cả các hình cầu?
4. Cho $1 < p < \infty$ và $g \in L^p(\mathbb{R})$, và đặt $h(x) = \int_{x-1}^x g(y) \, dy$. Chứng minh rằng $|h(x)| \le \lVert g \rVert_{L^p}$ với mỗi $x$, và $\lVert h \rVert_{L^p} \le \lVert g \rVert_{L^p}$.
5. Cho $f \in L^1(\mathbb{R})$ và $A_k f(x) = k\int_x^{x + 1/k} f(y) \, dy$. Giới hạn của $A_k f(x)$ với hầu khắp $x$ là gì? $A_k f$ có hội tụ trong $L^1(\mathbb{R})$ không? Hãy nói vì sao.

## Giải tích hàm

6. Cho $1 < p < \infty$, và cho $g$ là một hàm trên $\mathbb{R}^n$ khả tích trên mỗi hình cầu. Giả sử $\left|\int fg \, dx\right| \le A\lVert f \rVert_{L^p}$ với mỗi hàm $f$ đo được, bị chặn và bằng 0 bên ngoài một hình cầu. Điều gì suy ra cho $g$? Định lý nào nói rằng mỗi phiếm hàm bị chặn trên $L^p$ đến từ một hàm như vậy?
7. Một ánh xạ tuyến tính $T$ được định nghĩa trên các hàm liên tục có giá compact, và $\lVert Tf \rVert_{L^2} \le 3\lVert f \rVert_{L^2}$ với mỗi hàm đó. Chứng minh rằng $T$ có đúng một mở rộng liên tục lên $L^2(\mathbb{R}^n)$. Nếu $Tf_k \to Tf$ trong $L^2$, thì $Tf_k(x)$ có hội tụ với hầu khắp $x$ không?
8. Cho $S_1, S_2, \ldots$ là các toán tử tuyến tính bị chặn trên một không gian Banach $X$. Nếu $S_N f$ hội tụ với mọi $f \in X$, bạn biết gì về các chuẩn $\lVert S_N \rVert$? Bây giờ giả sử các chuẩn này không quá $C$, và $S_N f \to f$ với mọi $f$ trong một tập con trù mật. Chứng minh rằng $S_N f \to f$ với mọi $f \in X$.
9. Cho $f_k$ là một dãy với $\lVert f_k \rVert \le 1$ trong $L^p(0, 1)$. Bạn nói được gì về một dãy con nếu $1 < p < \infty$? Dùng $f_k = k\,1_{(0, 1/k)}$ để cho thấy điều này sai với $p = 1$.

## Giải tích Fourier

10. Dùng biến đổi $\hat{f}(\xi) = \int f(x)\,e^{-2\pi i x\xi} \, dx$. Tìm $\hat{f}$ với $f$ là hàm chỉ thị của $[-\frac{1}{2}, \frac{1}{2}]$. Tìm $\int |\hat{f}|^2 \, d\xi$ mà không lấy tích phân. Vì sao $\hat{f}$ không khả tích?
11. Cho $f$ là một hàm Schwartz trên $\mathbb{R}^n$ và $g(x) = f(2^j x)$. Biểu diễn $\hat{g}$ theo $\hat{f}$. Nếu $\hat{f}(\xi) = 0$ với $|\xi| > 1$, thì $\hat{g}$ có thể khác 0 ở đâu? $\lVert g \rVert_{L^p}/\lVert f \rVert_{L^p}$ bằng bao nhiêu?
12. Biến đổi Hilbert $H$ trên $L^2(\mathbb{R})$ có nhân tử $-i\operatorname{sign}\xi$. Chứng minh rằng $\lVert Hf \rVert_{L^2} = \lVert f \rVert_{L^2}$ và $H(Hf) = -f$. Hàm $f(x) = 1/(1 + x^2)$ có biến đổi $\pi e^{-2\pi|\xi|}$. Tìm $Hf$.
13. Với một hàm Schwartz $u$ trên $\mathbb{R}^2$, viết $\partial_1\partial_2 u$ dưới dạng một toán tử nhân tử $T_m$ áp dụng vào $\Delta u$. Tìm $m$ và chuẩn của $T_m$ trên $L^2(\mathbb{R}^2)$.
14. Tìm biến đổi Fourier của $\cos 2\pi x$ như một phân bố ôn hòa trên $\mathbb{R}$. Vì sao hàm này không có biến đổi theo nghĩa của $L^1$ hay $L^2$?
15. Cho $f$ là một hàm Schwartz trên $\mathbb{R}^n$, và cho $u$ là nghiệm của $\partial_t u = i\Delta u$ với $u(x, 0) = f(x)$. Tìm $\hat{u}(\xi, t)$. Vì sao $\lVert u(\cdot, t) \rVert_{L^2}$ không phụ thuộc vào $t$? Chặn $|u(x, t)| \le (4\pi|t|)^{-n/2}\lVert f \rVert_{L^1}$ nói gì về một sóng bắt đầu trong một tập nhỏ?
