---
title: "Bạn đã sẵn sàng chưa?"
source: content/P8-high-dimensional-probability/00-front/02-p8-are-you-ready.md
source_hash: "ac9e5873"
translator: agent
reviewed_by: ""
---

Bài này kiểm tra xem bạn đã có những kỹ năng mà cuốn sách dùng hay chưa. Các kỹ năng đó đến từ P3 Lý thuyết xác suất và N7 Giải tích hàm, và từ A1, N3, N6 và P1 trong bao đóng của chúng. Bài có 15 câu hỏi. Hãy làm bài với một cây bút chì và một máy tính bỏ túi. Phần lớn mọi người cần khoảng 60 phút. Đáp án nằm ở cuối sách, trong @sec:p8-answers, và mỗi đáp án nêu tên mục dạy kỹ năng đó.

Nếu bạn làm đúng từ 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn sai một câu, hãy đọc mục mà đáp án nêu tên trước khi đến chương của cuốn sách này cần kỹ năng đó. Các Câu 4, 6, 9 và 10 cần từ Chương 1 trở đi, và các Câu 5, 8 và 11 cần từ Chương 2 trở đi. Các Câu 13 và 14 cần cho Chương 3, Câu 7 cần cho Chương 4, và Câu 15 cần cho Chương 5. Các Câu 1, 2 và 3 cần cho Chương 6, và Câu 12 cần cho Chương 8.

## Ma trận và lưới

1. Gọi $A$ là ma trận có các hàng $(3, 0)$ và $(4, 5)$. Hãy tìm các giá trị kỳ dị, chuẩn toán tử và chuẩn Frobenius của nó.
2. Cho $A$ và $B$ là các ma trận đối xứng $n \times n$ sao cho $B - A$ là nửa xác định dương. Hãy chứng tỏ rằng giá trị riêng lớn nhất của $A$ không vượt quá giá trị riêng lớn nhất của $B$.
3. Vì sao mặt cầu đơn vị $S$ của $\mathbb{R}^n$ chứa một tập hữu hạn $M$ sao cho mỗi điểm của $S$ có khoảng cách đến $M$ không vượt quá $\frac{1}{2}$? Cho $f$ là một phiếm hàm tuyến tính trên $\mathbb{R}^n$ với $|f(x)| \le 1$ cho mỗi $x \in M$. Hãy chứng tỏ rằng $|f(x)| \le 2$ với mỗi $x \in S$.

## Tích phân và chuẩn

4. Cho $Y \ge 0$ là một biến ngẫu nhiên với $\mathbb{P}(Y > t) \le 2e^{-t^2}$ cho mọi $t > 0$. Hãy viết $\mathbb{E}[Y^2]$ thành một tích phân của đuôi, và chứng tỏ rằng $\mathbb{E}[Y^2] \le 2$.
5. Một điểm được chọn trong hình cầu đơn vị của $\mathbb{R}^n$ theo phân phối đều. Xác suất để khoảng cách từ điểm đó đến mặt cầu nhỏ hơn $1/n$ là bao nhiêu? Giới hạn của xác suất này khi $n \to \infty$ là bao nhiêu?
6. Giả sử $\mathbb{E}[X^4] < \infty$. Hãy dùng bất đẳng thức Hölder cho $X^2 = |X|^{2/3}\,|X|^{4/3}$ để chứng tỏ rằng $\mathbb{E}[X^2]^3 \le \mathbb{E}[|X|]^2\,\mathbb{E}[X^4]$.

## Giải tích hàm

7. Cho $K$ là một tập lồi đóng trong $\mathbb{R}^n$ và $x$ là một điểm sao cho $\langle x, y\rangle \le \sup_{z \in K}\langle z, y\rangle$ với mọi $y \in \mathbb{R}^n$. Hãy chứng tỏ rằng $x \in K$.
8. Hãy chứng tỏ rằng $\sum_i |x_i| \le \sqrt{s}\,|x|$ với mỗi vectơ $x \in \mathbb{R}^n$ có không quá $s$ phần tử khác 0. Hãy viết $\sum_i |x_i|$ thành giá trị lớn nhất của $\langle x, y\rangle$ trên một tập các vectơ $y$.

## Xác suất

9. Một đồng xu cân đối được tung 100 lần. Hãy tìm cận trên cho xác suất có ít nhất 70 mặt ngửa bằng bất đẳng thức Chebyshev và bằng bất đẳng thức Hoeffding.
10. Cho $g$ là một biến chuẩn tắc. Hãy tìm $\mathbb{E}[e^{\lambda g}]$, và chứng tỏ rằng $\mathbb{P}(g \ge t) \le e^{-t^2/2}$ với $t \ge 0$. Bây giờ cho $g_1, \ldots, g_{1000}$ là các biến chuẩn tắc, không nhất thiết độc lập. Hãy chứng tỏ rằng xác suất để có ít nhất một trong các biến đó lớn hơn 5.3 là nhỏ hơn $1/1000$.
11. Cho $g$ là một vectơ Gauss chuẩn tắc trong $\mathbb{R}^n$, $U$ là một ma trận trực giao, và $u$ và $v$ là hai vectơ. Phân phối của $Ug$ là gì? Hiệp phương sai của $\langle g, u\rangle$ và $\langle g, v\rangle$ là gì, và khi nào hai biến này độc lập?
12. Cho $(B_t)$ là một chuyển động Brown. Hãy tìm chuẩn của $B_t - B_s$ trong $L^2$. Biến $B_1 - B_{1/2}$ có độc lập với $B_{1/2}$ không?
13. Cho $X$ và $Y$ là hai biến độc lập và khả tích với $\mathbb{E}[Y] = 0$, và cho $\varphi$ là một hàm lồi với $\mathbb{E}|\varphi(X + Y)| < \infty$ và $\mathbb{E}|\varphi(X)| < \infty$. Hãy chứng tỏ rằng $\mathbb{E}[\varphi(X)] \le \mathbb{E}[\varphi(X + Y)]$.
14. Lấy $10^4$ số độc lập và theo phân phối đều từ một tập có $10^4$ phần tử. Gọi $Z$ là số các giá trị khác nhau trong các số đó. Giá trị của $Z$ có thể thay đổi nhiều nhất bao nhiêu nếu một lần lấy mẫu thay đổi? Hãy tìm cận trên cho xác suất để $|Z - \mathbb{E}[Z]| \ge 400$.
15. Gọi $S_n$ là tổng của $n$ dấu ngẫu nhiên độc lập. Giới hạn của $\mathbb{E}[f(S_n/\sqrt{n})]$ là gì nếu $f$ là một hàm liên tục bị chặn? Hàm $f(x) = x^2$ không bị chặn. Giới hạn cho hàm này là gì, và vì sao kết quả đó không phải là hệ quả trực tiếp của định lý?
