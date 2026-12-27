---
title: "Bạn đã sẵn sàng chưa?"
source: content/N24-integral-equations/00-front/02-n24-are-you-ready.md
source_hash: "14d666c5"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này kiểm tra các kỹ năng mà cuốn sách này lấy từ N7 Giải tích hàm, N8 Giải tích Fourier, N5 Giải tích phức, N2 Giải tích nhiều biến và A2 Đại số tuyến tính nâng cao. Bài có 15 câu hỏi. Hãy làm với bút chì. Phần lớn mọi người cần khoảng 75 phút. Đáp án nằm ở cuối cuốn sách, trong @sec:n24-answers, và mỗi đáp án nêu tên mục dạy kỹ năng đó.

Nếu bạn làm đúng từ 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn sai một câu, hãy đọc mục mà đáp án của câu đó nêu tên trước khi bạn học tới chương cần đến mục đó trong cuốn sách này. Câu 1, 6 và 8 cần cho Chương 1. Câu 2, 3, 5 và 15 cần cho Chương 2, còn câu 13 và 14 cần cho Chương 5. Câu 7, 9 và 10 cần cho Chương 6, câu 4 cần cho Chương 7, còn câu 11 và 12 cần cho Chương 8.

## Toán tử

1. Cho $(Ku)(x) = \int_0^1 x y \, u(y) \, dy$ trên $C[0, 1]$ với chuẩn sup. Tìm chuẩn của $K$. Vì sao phương trình $u - \frac12 K u = g$ có đúng một nghiệm với mỗi $g \in C[0, 1]$? Tìm nghiệm ấy với $g = 1$.
2. Trong các toán tử sau trên $L^2(0, 1)$, những toán tử nào là compact? (a) $u \mapsto x u(x)$. (b) $u \mapsto \int_0^x u(y) \, dy$. (c) $u \mapsto u - \int_0^1 u(y) \, dy$. Một toán tử compact biến một dãy hội tụ yếu tới 0 thành một dãy như thế nào?
3. Cho $K$ là một toán tử compact trên một không gian Banach. Giả sử phương trình $u - Ku = 0$ chỉ có nghiệm $u = 0$. Bạn nói được gì về phương trình $u - Ku = g$? Bây giờ cho $Ku = \int_0^1 u(y) \, dy$ trên $L^2(0, 1)$. Với những $g$ nào thì $u - Ku = g$ có nghiệm, và mọi nghiệm khi đó là gì?
4. Toán tử $L$ trên $\ell^2$ đưa $(x_0, x_1, x_2, \ldots)$ tới $(x_1, x_2, x_3, \ldots)$. Tìm hạt nhân, ảnh và chỉ số của $L$. Chỉ số của $L^3$ là bao nhiêu? Chỉ số của $L^3 + K$ với một toán tử compact $K$ là bao nhiêu?
5. Cho $(Vu)(x) = \int_0^x u(y) \, dy$ trên $L^2(0, 1)$. Các giá trị kỳ dị của $V$ là $\frac{2}{(2n - 1)\pi}$ với $n = 1, 2, \ldots$. Tìm chuẩn Hilbert-Schmidt của $V$ từ nhân của toán tử này. Từ đó suy ra giá trị của tổng nào?
6. Một đặc trưng của một đại số Banach giao hoán là gì? Hàm $a(\theta) = \frac52 - 2\cos\theta$ có chuỗi Fourier hội tụ tuyệt đối và không có không điểm. Bổ đề Wiener nói gì về $\frac1a$? Kiểm tra điều đó bằng công thức $\sum_{k \in \mathbb{Z}} r^{|k|} e^{ik\theta} = \frac{1 - r^2}{1 + r^2 - 2r\cos\theta}$ với $r = \frac12$.

## Chuỗi Fourier và tích phân Fourier

7. Cho $f(\theta) = \sum_{k \ge 0} 2^{-k} e^{ik\theta}$. Tìm trung bình của $|f|^2$ trên đường tròn. Những dãy số $c_k$, $k \in \mathbb{Z}$, nào là dãy các hệ số Fourier của một hàm thuộc $L^2$ của đường tròn?
8. Tìm $\int_{-\infty}^\infty e^{-|x|} e^{i\omega x} \, dx$ với $\omega$ thực. Cho $k(x) = e^{-|x|}$. Cũng tích phân ấy, nhưng với tích chập $k * k$, bằng bao nhiêu? Giới hạn của tích phân khi $\omega \to \infty$ là gì nếu thay $e^{-|x|}$ bằng một hàm bất kỳ thuộc $L^1(\mathbb{R})$?
9. Biến đổi Hilbert $H$ trên $L^2(\mathbb{R})$ nhân biến đổi Fourier với $-i \operatorname{sgn} \xi$. Toán tử $H^2$ là gì? Chuẩn của $Hf$ là bao nhiêu? Toán tử $H$ có compact không?

## Giải tích phức

10. Đường tròn đơn vị có hướng dương. Tìm $F(z) = \frac{1}{2\pi i} \int_{|\tau| = 1} \frac{\tau + 1/\tau}{\tau - z} \, d\tau$ với $|z| < 1$ và với $|z| > 1$. Hiệu của hai công thức tại một điểm $z$ của đường tròn là gì?
11. Cho $a(z) = z^2 + \frac{z}{2}$. Đường cong $a(e^{i\theta})$, $0 \le \theta \le 2\pi$, quấn quanh điểm 0 bao nhiêu vòng? Đường cong này quấn quanh điểm 1 bao nhiêu vòng?
12. Một hàm nguyên $f$ thỏa mãn $|f(z)| \le 5 + |z|^{3/2}$ với mọi $z$. Hàm $f$ có thể là những hàm nào? Hàm $f$ là gì nếu $f$ tiến tới 0 khi $z \to \infty$?
13. Tìm hàm $u$ điều hòa trong hình tròn đơn vị, liên tục trên hình tròn đóng, và bằng $3 + \cos 2\theta$ trên đường tròn. Vì sao chỉ có một hàm như vậy? Làm thế nào để tìm $u(0)$ mà không cần công thức của $u$?

## Hai chiều và ma trận

14. Cho $D$ là một miền có biên là một đường cong đóng trơn $\Gamma$, với pháp tuyến $n$ hướng ra ngoài. Cho $u$ là một hàm điều hòa trong một lân cận của miền đóng. Chỉ ra rằng $\int_\Gamma \partial_n u \, ds = 0$. Tích phân của $\partial_n \log |x|$ trên một đường tròn có tâm 0 bằng bao nhiêu? Vì sao đây không phải là một mâu thuẫn?
15. Cho $\mu_1, \ldots, \mu_N$ là các trị riêng của một ma trận phức $A = (a_{ij})$, tính cả bội. So sánh $\sum |\mu_j|^2$ với $\sum |a_{ij}|^2$ đối với ma trận có các hàng $(1, 1)$ và $(0, 1)$. Chứng minh rằng tổng thứ nhất không bao giờ lớn hơn tổng thứ hai.
