---
title: "Đáp án bài kiểm tra"
source: content/N24-integral-equations/99-back/01-n24-answers.md
source_hash: "6df35c9b"
translator: agent
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

Đây là đáp án của @sec:n24-are-you-ready ở đầu cuốn sách. Sau mỗi đáp án, phần trong ngoặc nêu tên mục của một cuốn sách trước dạy kỹ năng đó. Nếu bạn làm sai một câu, hãy đọc mục đó, rồi làm lại câu hỏi.

1. Chuẩn này là $\max_x \int_0^1 x y \, dy = \frac12$. Vậy $\frac12 K$ có chuẩn $\frac14 < 1$, và chuỗi Neumann cho một nghịch đảo bị chặn của $I - \frac12 K$. Với $g = 1$, viết $u = 1 + \frac{c}{2} x$ với $c = \int_0^1 y u(y) \, dy = \frac12 + \frac{c}{6}$. Vậy $c = \frac35$ và $u = 1 + \frac{3x}{10}$. (N7, Mục 3.2 và 3.3.)
2. Chỉ có (b) là compact. Trên các hàm bằng 0 với $x < \frac12$, toán tử (a) thỏa mãn $\|xu\| \ge \frac12 \|u\|$, và không gian các hàm này có số chiều vô hạn. Toán tử (c) là $I$ trừ đi một toán tử compact, mà $I$ không compact. Một toán tử compact biến sự hội tụ yếu tới 0 thành sự hội tụ tới 0 theo chuẩn. (N7, Mục 9.2.)
3. Phương trình có đúng một nghiệm với mỗi $g$, và nghịch đảo của $I - K$ bị chặn. Trong ví dụ, hãy lấy tích phân hai vế của phương trình. Để có nghiệm thì cần $\int_0^1 g = 0$, và khi đó các nghiệm là $u = g + c$ với hằng số $c$ bất kỳ. Vậy số hằng số tự do và số điều kiện đều bằng 1. (N7, Mục 9.5.)
4. Hạt nhân có số chiều 1 và gồm các bội của $(1, 0, 0, \ldots)$. Ảnh là toàn bộ $\ell^2$. Vậy chỉ số là 1. Chỉ số của một tích là tổng các chỉ số, nên $L^3$ có chỉ số 3, và một toán tử compact $K$ không làm thay đổi chỉ số này. (N7, Mục 9.7.)
5. Nhân bằng 1 khi $y < x$ và bằng 0 khi $y > x$, nên bình phương của chuẩn là $\frac12$. Đây cũng là tổng các bình phương của các giá trị kỳ dị. Vậy $\sum_{n \ge 1} \frac{4}{(2n-1)^2 \pi^2} = \frac12$, tức là $1 + \frac19 + \frac1{25} + \cdots = \frac{\pi^2}{8}$. (N7, Mục 10.4 và 10.5.)
6. Đặc trưng là một ánh xạ tuyến tính tới $\mathbb{C}$ có tính nhân và khác 0. Theo bổ đề Wiener, $\frac1a$ cũng có chuỗi Fourier hội tụ tuyệt đối. Với $r = \frac12$, mẫu số của công thức là $\frac54 - \cos\theta = \frac{a}{2}$. Vậy $\frac1a = \frac23 \sum_k 2^{-|k|} e^{ik\theta}$. (N7, Mục 11.3 và 11.4.)
7. Theo đẳng thức Parseval, trung bình là $\sum_{k \ge 0} 4^{-k} = \frac43$. Các số $c_k$ là các hệ số của một hàm thuộc $L^2$ khi và chỉ khi $\sum |c_k|^2$ hữu hạn. (N8, Mục 3.3.)
8. Tích phân là $\frac{1}{1 - i\omega} + \frac{1}{1 + i\omega} = \frac{2}{1 + \omega^2}$. Với tích chập, tích phân bằng tích của hai biến đổi, tức là $\frac{4}{(1 + \omega^2)^2}$. Với mỗi hàm thuộc $L^1(\mathbb{R})$, giới hạn là 0, theo bổ đề Riemann-Lebesgue. (N8, Mục 5.2 và 5.3.)
9. Ta có $H^2 = -I$, vì $(-i \operatorname{sgn} \xi)^2 = -1$ với $\xi \ne 0$. Theo định lý Plancherel, $\|Hf\| = \|f\|$. Toán tử $H$ không compact, vì $H^2 = -I$ không compact. (N8, Mục 6.6.)
10. Với $|z| < 1$, số hạng $\tau$ cho $z$ theo công thức Cauchy. Số hạng $\frac1\tau$ cho $\frac1z - \frac1z = 0$ từ các thặng dư tại $z$ và tại 0, và cũng cho 0 khi $z = 0$. Vậy $F(z) = z$. Với $|z| > 1$, số hạng $\tau$ cho 0, và thặng dư tại 0 cho $F(z) = -\frac1z$. Hiệu là $z + \frac1z$, tức là mật độ tại $z$. (N5, Mục 4.1 và 6.2.)
11. Theo nguyên lý acgumen, số vòng quấn quanh $\lambda$ là số không điểm của $a - \lambda$ trong hình tròn, vì $a$ không có cực điểm. Với $\lambda = 0$, các không điểm là 0 và $-\frac12$, nên đáp số là 2. Với $\lambda = 1$, các không điểm xấp xỉ $0.78$ và $-1.28$, nên đáp số là 1. (N5, Mục 3.6 và 7.2.)
12. Hàm $f$ là một đa thức bậc không quá 1, theo ước lượng Cauchy cho các hệ số. Nếu $f$ tiến tới 0 thì $f$ bị chặn, nên $f$ là hằng số theo định lý Liouville, và hằng số đó là 0. (N5, Mục 4.3.)
13. Ta có $u = 3 + r^2 \cos 2\theta$, phần thực của $3 + z^2$. Hiệu của hai nghiệm bằng 0 trên đường tròn, nên bằng 0 trong hình tròn theo nguyên lý cực đại. Giá trị $u(0) = 3$ là trung bình của các giá trị biên. (N5, Mục 8.2 đến 8.4.)
14. Theo định lý Green ở dạng thông lượng, tích phân này là $\iint_D \Delta u \, dA = 0$. Với $\log |x|$ và một đường tròn bán kính $R$, tích phân là $\frac1R \cdot 2\pi R = 2\pi$. Hàm $\log |x|$ không điều hòa trong một lân cận của hình tròn đóng, vì hàm này không có giá trị tại 0. (N2, Mục 13.6.)
15. Các trị riêng là 1 và 1, nên hai tổng là 2 và 3. Để chứng minh, chọn một ma trận unita $U$ sao cho $T = U^*AU$ là ma trận tam giác. Đường chéo của $T$ gồm các trị riêng, nên $\sum |\mu_j|^2$ nhiều nhất bằng tổng các bình phương môđun của mọi phần tử của $T$. Tổng này là vết của $T^*T$, bằng vết của $A^*A$, và vết đó là $\sum |a_{ij}|^2$. (A2, Mục 9.1.)
