---
title: "Bạn đã sẵn sàng chưa?"
source: content/N16-ergodic-theory/00-front/02-n16-are-you-ready.md
source_hash: "97f4c61a"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này kiểm tra các kỹ năng mà cuốn sách dùng từ N6 Độ đo, N7 Giải tích hàm, N10 Hệ động lực và P3 Lý thuyết xác suất. Bài có 15 câu hỏi. Hãy làm bằng bút chì, không dùng máy tính. Phần lớn mọi người cần khoảng 60 phút. Đáp án ở cuối sách, trong @sec:n16-answers, và mỗi đáp án nêu tên mục dạy kỹ năng đó.

Nếu bạn làm đúng từ 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn sai một câu, hãy đọc mục mà đáp án của nó nêu tên trước khi bạn đến chương của cuốn sách này cần kỹ năng đó. Các câu 2, 4, 7, 10, 12 và 14 cần từ Chương 1 trở đi. Câu 15 cần cho Chương 2, và các câu 1, 3, 5, 6 và 13 cần cho Chương 3. Câu 9 cần cho Chương 4, câu 8 cần cho Chương 5, và câu 11 cần cho Chương 8.

## Độ đo và tích phân

Ở đây $m$ là độ đo Lebesgue trên $[0, 1)$.

1. Cho $A_1, A_2, \ldots$ là các tập con đo được của $[0, 1)$ với $\sum m(A_n) < \infty$. Bao nhiêu tập trong số đó chứa một điểm $x$ điển hình? Hãy đưa ra các tập $A_n$ với $m(A_n) = 1/n$ sao cho mọi điểm của $[0, 1)$ thuộc vô hạn tập trong số đó.
2. Cho $T(x) = 2x \bmod 1$ trên $[0, 1)$. Tìm độ đo ảnh của $m$ qua $T$. Bạn có thể làm điều này chỉ với độ đo của các khoảng. Định lý nào nói rằng các khoảng là đủ?
3. Cho $f_n = n\,1_{(0, 1/n)}$ trên $[0, 1)$. Tìm $\lim_n f_n(x)$ với mỗi $x$, và tìm $\lim_n \int f_n \, dm$. Giả thiết nào của định lý hội tụ bị trội không thỏa mãn? Bổ đề Fatou nói gì ở đây?
4. Cho $\nu$ là độ đo trên $[0, 1)$ có mật độ $\frac{1}{(1 + x)\log 2}$ đối với $m$. Chứng minh rằng $\nu$ là một độ đo xác suất có cùng các tập không với $m$. Tìm mật độ của $m$ đối với $\nu$.
5. Cho $f(x, y) = x + y^2$ trên hình vuông đơn vị với độ đo Lebesgue. Tìm kỳ vọng có điều kiện của $f$ theo tọa độ thứ nhất. Kỳ vọng có điều kiện của một hàm theo một phân hoạch của hình vuông thành hữu hạn tập có độ đo dương là gì?

## Giải tích hàm

6. Cho $P$ là phép chiếu trực giao của một không gian Hilbert lên một không gian con đóng $M$. Chứng minh rằng $\langle Pf, g \rangle = \langle f, Pg \rangle$ với mọi $f$ và $g$. Trong $L^2$ của một độ đo xác suất $\mu$, hàm $Pf$ là gì nếu $M$ là không gian các hàm hằng?
7. Cho $f \in L^2[0, 1)$ với $f(x + \frac{1}{3} \bmod 1) = f(x)$ với hầu mọi $x$. Những hệ số Fourier nào của $f$ có thể khác 0? Điều gì suy ra cho $f$ nếu thay số $\frac{1}{3}$ bằng một số vô tỉ?
8. Cho $\mu_n = \frac{1}{n}\sum_{k = 0}^{n - 1} \delta_{k/n}$, trong đó $\delta_a$ là khối lượng điểm tại $a$. Dãy $\mu_n$ hội tụ đến độ đo nào trên $[0, 1]$ trong tôpô yếu-sao? Định lý nào cho một dãy con hội tụ của mọi dãy độ đo xác suất trên $[0, 1]$?
9. Cho $Kf(x) = \int_0^1 \cos(2\pi(x - y))\,f(y) \, dy$ trên $L^2[0, 1)$. Tìm mọi trị riêng khác 0 của $K$, cùng với các không gian riêng của chúng. Vì sao một trị riêng $\lambda \ne 0$ của một toán tử compact có không gian riêng hữu hạn chiều?

## Xác suất

10. Hãy tung một đồng xu cân đối lặp đi lặp lại. Biến cố nào trong hai biến cố sau là một biến cố đuôi: “ký hiệu 1 xuất hiện vô hạn lần”, hay “ký hiệu 1 đầu tiên xuất hiện ở một vị trí lẻ”? Tìm xác suất của mỗi biến cố. Luật 0-1 Kolmogorov nói gì?
11. Cho $f \in L^1[0, 1)$, và cho $f_n(x)$ là trung bình của $f$ trên khoảng nhị phân độ dài $2^{-n}$ chứa $x$. Theo hai nghĩa nào thì $f_n$ hội tụ đến $f$? Cho $f$ là hàm chỉ thị của một tập $A$ có độ đo dương. Điều này nói gì về tỉ lệ của $A$ trong các khoảng nhị phân nhỏ?
12. Một xích Markov trên các trạng thái 0 và 1 có ma trận với các hàng $(0.7, 0.3)$ và $(0.6, 0.4)$. Mỗi hàng ứng với trạng thái mà từ đó xích bắt đầu một bước. Tìm phân phối dừng của nó. Nếu xích bắt đầu với phân phối này, xác suất của đường đi $0, 1, 0$ là bao nhiêu?

## Hệ động lực

13. Cho $\alpha$ là số vô tỉ và $f(x) = \cos 2\pi x$. Chứng minh rằng
$$ \left| \frac{1}{N}\sum_{n = 0}^{N - 1} f(x + n\alpha) \right| \le \frac{1}{N\,|\sin \pi\alpha|} $$
với mỗi $x$. Điều này nói gì về các trung bình của $f$ dọc theo các quỹ đạo của phép quay theo $\alpha$?
14. Cho $\sigma$ là phép dịch trên các dãy hai phía gồm các ký hiệu 0 và 1. Có bao nhiêu điểm thỏa mãn $\sigma^n x = x$? Hãy mô tả một điểm có quỹ đạo trù mật. Có bao nhiêu từ độ dài 1, 2, 3, 4 và 5 không có hai ký hiệu 1 đứng cạnh nhau? Entropy tôpô của phép dịch trên các dãy có tính chất này là bao nhiêu?
15. Cho $T(x) = 2x \bmod 1$ trên đường tròn. Những điểm nào trong các điểm $0$, $\frac{1}{4}$ và $\frac{1}{3}$ là điểm hồi quy? Hãy đưa ra một tập cực tiểu của $T$ có đúng hai điểm.
