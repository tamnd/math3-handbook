---
title: Bạn đã sẵn sàng chưa?
source: content/N9-partial-differential-equations/00-front/02-n9-are-you-ready.md
source_hash: "dd95e8e4"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này kiểm tra các kỹ năng mà cuốn sách này dùng từ N4 Phương trình vi phân thường và N8 Giải tích Fourier. Bài cũng kiểm tra các kỹ năng từ N2, N5, N6 và N7, những cuốn sách mà hai cuốn đó dựa vào. Bài có 15 câu hỏi. Hãy làm với bút chì và không dùng máy tính. Phần lớn mọi người cần khoảng 45 phút. Đáp án nằm ở cuối cuốn sách, trong @sec:n9-answers, và mỗi đáp án nêu tên mục dạy kỹ năng đó.

Nếu bạn làm đúng từ 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn làm sai một câu, hãy đọc mục mà đáp án của câu đó nêu tên trước khi bạn tới chương của cuốn sách này cần đến nó. Câu 1, 2 và 8 cần từ Chương 1 trở đi, và Câu 4 cần từ Chương 2 trở đi. Câu 3, 7 và 11 cần cho Chương 3, và Câu 6 cho Chương 4. Câu 9, 10 và 14 cần cho Chương 5, Câu 5 và 13 cho Chương 7, Câu 12 cho Chương 8, và Câu 15 cho Chương 11.

## Nhiều biến

1. Gọi $B$ là hình cầu đơn vị của $\mathbb{R}^3$, với pháp tuyến đơn vị hướng ra ngoài $\nu$ trên biên của nó, và đặt $F(x) = x$. Hãy tính $\int_B \operatorname{div} F \, dx$ và $\int_{\partial B} F \cdot \nu \, dS$. Định lý nào nói rằng chúng bằng nhau?
2. Hãy áp dụng toán tử Laplace cho $x^2 + y^2 - 2z^2$ trên $\mathbb{R}^3$. Sau đó áp dụng nó cho $1/|x|$ tại một điểm $x \neq 0$ của $\mathbb{R}^3$. Hãy viết $r = |x|$ và dùng $\Delta w(r) = w''(r) + \frac{2}{r}w'(r)$.
3. Hãy tính $\int_B |x|^2 \, dx$ trên hình cầu đơn vị $B$ của $\mathbb{R}^3$ trong tọa độ cầu. Trung bình của $|x|^2$ trên $B$ bằng bao nhiêu?

## Phương trình vi phân thường

4. Hãy giải $x' = x^2$ với $x(0) = a > 0$. Nghiệm tồn tại trên khoảng nào chứa 0? Câu trả lời nói gì về dòng của trường $x^2$ trên $\mathbb{R}$?
5. Hãy tìm mọi số $\lambda$ sao cho $-y'' = \lambda y$ với $y(0) = y(1) = 0$ có một nghiệm khác 0, và tìm các nghiệm đó. Vì sao không có $\lambda \le 0$ nào trong số chúng?
6. Hàm Green của $-y'' = f$ với $y(0) = y(1) = 0$ là $G(x, s) = x(1 - s)$ với $x \le s$ và $s(1 - x)$ với $s \le x$. Hãy tính $y(x) = \int_0^1 G(x, s) \, ds$ và kiểm tra rằng $-y'' = 1$.

## Giải tích phức

7. Hàm $u(x, y) = e^x \cos y$ là phần thực của một hàm chỉnh hình. Đó là hàm nào? Hãy tìm trung bình của $u$ trên đường tròn bán kính 3 tâm 0.
8. Cho $f$ chỉnh hình trong hình tròn $|z| < 2$ với $|f| \le 1$ ở đó. Hãy đưa ra một chặn trên cho $|f^{(k)}(0)|$ đúng với mọi $f$ như vậy.

## Độ đo và không gian Hilbert

9. Hãy tính $\int_{\mathbb{R}^n} e^{-|x|^2/(4t)} \, dx$ với $t > 0$.
10. Cho $g$ bị chặn và đo được trên $\mathbb{R}$, và đặt $F(t) = \int_{\mathbb{R}} e^{-tx^2} g(x) \, dx$ với $t > 0$. Hãy chứng tỏ rằng $F'(t) = -\int_{\mathbb{R}} x^2 e^{-tx^2} g(x) \, dx$. Bạn cần chặn trên nào ở gần một $t_0 > 0$ cho trước?
11. Cho $\eta$ là một hàm trơn trên $\mathbb{R}$, không âm, triệt tiêu bên ngoài $(-1, 1)$ và có tích phân bằng 1. Đặt $\eta_\varepsilon(x) = \varepsilon^{-1}\eta(x/\varepsilon)$ với $0 < \varepsilon < 1$, và đặt $g = 1_{[-1, 1]}$. Hàm $\eta_\varepsilon * g$ bằng 1 ở đâu, và bằng 0 ở đâu?
12. Đặt $\ell(f) = \int_0^1 x f(x) \, dx$ trên không gian Hilbert thực $L^2[0, 1]$. Hãy tìm hàm $w$ với $\ell(f) = \langle f, w \rangle$ với mọi $f$, và tìm $\|\ell\|$.
13. Cho $e_1, e_2, \ldots$ là một hệ trực chuẩn đầy đủ của một không gian Hilbert, và đặt $T(\sum a_k e_k) = \sum k^{-2} a_k e_k$. Vì sao toán tử $T$ compact? Hãy tìm giá trị lớn nhất của $\langle Tv, v \rangle$ trên các vectơ đơn vị $v$ trực giao với $e_1$.

## Giải tích Fourier

14. Hãy tìm một nghiệm $u(\theta, t)$ của $u_t = u_{\theta\theta}$ trên đường tròn với $u(\theta, 0) = \cos\theta + \cos 3\theta$. Tại $\theta = 0$ và $t = 1$, số hạng nào trong hai số hạng của nó lớn hơn, và lớn hơn bao nhiêu lần?
15. Hãy dùng biến đổi Fourier của N8, $\hat{f}(\xi) = \int f(x)\,e^{-2\pi i x\xi}\,dx$. Cho $f$ là một hàm Schwartz trên $\mathbb{R}$. Phương trình $u - u'' = f$ có một nghiệm Schwartz $u$. Hãy tìm $\hat{u}$ theo $\hat{f}$. Vì sao mẫu số không bao giờ bằng 0, và điều gì hỏng với $u + u'' = f$?
