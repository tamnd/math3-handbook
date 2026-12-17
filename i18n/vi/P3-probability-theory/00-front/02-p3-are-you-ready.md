---
title: Bạn đã sẵn sàng chưa?
source: content/P3-probability-theory/00-front/02-p3-are-you-ready.md
source_hash: "969e0e6e"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này kiểm tra các kỹ năng mà cuốn sách dùng từ P1 Xác suất và N6 Độ đo. Bài có 15 câu hỏi. Hãy làm bằng bút chì, không dùng máy tính. Phần lớn mọi người cần khoảng 45 phút. Đáp án ở cuối sách, trong @sec:p3-answers, và mỗi đáp án ghi tên mục dạy kỹ năng đó.

Nếu bạn làm đúng từ 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn sai một câu, hãy đọc mục mà đáp án của nó ghi tên trước khi bạn đến chương của cuốn sách này cần đến kỹ năng đó. Các câu 1 đến 9 cần từ Chương 1 trở đi. Câu 10 cần cho Chương 1 và 3. Các câu 11 và 12 cần cho Chương 2, 3 và 4. Các câu 13 và 14 cần cho Chương 2 và 9. Câu 15 cần cho Chương 8, 9 và 11.

## Biến cố và phân phối

1. Trên $\Omega = \{1, 2, 3, 4, 5, 6\}$, gọi $\mathcal{A}$ là σ-đại số nhỏ nhất chứa các biến cố $\{1, 2\}$ và $\{1, 3\}$. Tìm các biến cố khác rỗng nhỏ nhất của $\mathcal{A}$, và đếm số biến cố của $\mathcal{A}$.
2. Cho $U$ có phân phối đều trên $(0, 1)$ và $\lambda > 0$. Tìm hàm phân phối của $X = -\frac{1}{\lambda} \log U$. Đó là phân phối nào?
3. Cho $X$ có phân phối hình học với $\mathbb{P}(X = k) = (1 - p)^{k - 1} p$ với $k = 1, 2, \ldots$, trong đó $0 < p < 1$. Tính $\mathbb{E}[X]$ từ công thức $\mathbb{E}[X] = \sum_{k \ge 0} \mathbb{P}(X > k)$.
4. Cho $A_1, A_2, \ldots$ là các biến cố với $\mathbb{P}(A_n) = \frac{1}{n^2}$. Xác suất để vô hạn biến cố trong số đó xảy ra là bao nhiêu? Định lý nào cho biết điều đó?

## Tổng và giới hạn

5. Cho $X_1, X_2, \ldots$ độc lập với trung bình $\mu$ và phương sai $\sigma^2$, và đặt $S_n = X_1 + \cdots + X_n$. Hãy đưa ra một cận trên cho $\mathbb{P}(|S_n / n - \mu| \ge \varepsilon)$, và suy ra luật yếu số lớn.
6. Tìm hàm sinh mômen của một biến Bernoulli với tham số $p$, và của một tổng $n$ biến như vậy độc lập với nhau. Phân phối nào có hàm sinh mômen thứ hai?
7. Một đồng xu cân đối được tung 10 000 lần. Dùng định lý giới hạn trung tâm để ước lượng xác suất có ít nhất 5100 lần ra mặt ngửa.
8. Gieo một con xúc xắc cân đối và gọi $N$ là số chấm xuất hiện. Sau đó tung $N$ đồng xu cân đối và gọi $H$ là số mặt ngửa. Tính $\mathbb{E}[H]$ bằng cách lấy điều kiện theo $N$.
9. Một xích Markov trên $\{1, 2\}$ có ma trận chuyển $\begin{pmatrix} 1 - a & a \\ b & 1 - b \end{pmatrix}$ với $0 < a, b < 1$. Tìm phân phối dừng của nó. Phân phối của $X_n$ có hội tụ về phân phối dừng từ mọi trạng thái ban đầu không?

## Độ đo và tích phân

10. Hai độ đo xác suất $\mu$ và $\nu$ trên các tập Borel của $\mathbb{R}$ cho cùng một giá trị trên mỗi nửa đường thẳng $(-\infty, x]$. Hãy giải thích vì sao $\mu = \nu$ trên mọi tập Borel. Chứng minh dùng tính chất nào của các nửa đường thẳng?
11. Tìm $\lim_{n \to \infty} \int_0^\infty e^{-x} \cos(x / n) \, dx$ và nêu tên định lý cho phép đưa giới hạn vào trong. Sau đó cho $f_n = n \cdot 1_{(0, 1/n)}$ trên $[0, 1]$. Tìm $\lim f_n(x)$ tại mỗi điểm và $\lim \int_0^1 f_n \, dx$. Vì sao cùng định lý đó không áp dụng được?
12. Cho $X$ và $Y$ độc lập và có phân phối đều trên $[0, 1]$. Tính $\mathbb{E}[\max(X, Y)]$ như một tích phân trên hình vuông đơn vị, và giải thích vì sao được dùng tích phân lặp.
13. Với những $p \ge 1$ nào thì $f(x) = x^{-1/3}$ thuộc $L^p(0, 1)$? Dùng bất đẳng thức Hölder để chứng minh rằng $\mathbb{E}|X| \le (\mathbb{E}[X^2])^{1/2}$ với mọi biến ngẫu nhiên $X$.
14. Với $k \ge 0$ và $0 \le j < 2^k$, gọi $f_{k, j}$ là hàm chỉ thị của $[j 2^{-k}, (j + 1) 2^{-k}]$ trên $[0, 1]$, và liệt kê các hàm này theo thứ tự $f_{0,0}, f_{1,0}, f_{1,1}, f_{2,0}, \ldots$. Dãy này có hội tụ về 0 theo độ đo không? Nó hội tụ về 0 tại những điểm nào? Tìm một dãy con hội tụ về 0 hầu khắp nơi.
15. Trên $[0, 1]$ với độ đo Lebesgue $m$, đặt $\nu(A) = \int_A 2x \, dx$. $\nu$ có liên tục tuyệt đối đối với $m$ không, và $d\nu / dm$ bằng gì? Khối lượng điểm $\delta_0$ có liên tục tuyệt đối đối với $m$ không?
