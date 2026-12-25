---
title: "Đáp án bài kiểm tra"
source: content/N16-ergodic-theory/99-back/01-n16-answers.md
source_hash: "3aa016c4"
translator: agent
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

Đây là đáp án cho @sec:n16-are-you-ready ở đầu sách. Sau mỗi đáp án, phần trong ngoặc nêu tên mục dạy kỹ năng đó trong một cuốn sách trước. Nếu bạn sai một câu, hãy đọc mục đó, rồi làm lại câu hỏi.

1. Hầu mọi điểm chỉ thuộc hữu hạn tập trong số đó. Theo định lý hội tụ đơn điệu, $\int \sum 1_{A_n} \, dm = \sum m(A_n) < \infty$, nên tổng này hữu hạn hầu khắp nơi. Với ví dụ, hãy đặt các khoảng $[s_{n - 1}, s_n)$ có độ dài $1/n$ cạnh nhau trên đường thẳng, với $s_0 = 0$, rồi rút gọn chúng theo môđun 1. Tổng các số $1/n$ là vô hạn, nên các khoảng đi vòng quanh đường tròn vô hạn lần, và mỗi vòng phủ mọi điểm. (N6, Mục 6.7.)
2. Tập các điểm $x$ với $T(x) \in [a, b)$ là $[\frac{a}{2}, \frac{b}{2}) \cup [\frac{a + 1}{2}, \frac{b + 1}{2})$. Độ đo của nó là $b - a$. Vậy độ đo ảnh của $m$ bằng $m$ trên mọi khoảng $[a, b)$. Các khoảng này tạo thành một π-hệ sinh ra các tập Borel, và hai độ đo xác suất bằng nhau trên một π-hệ như vậy thì bằng nhau. Vậy độ đo ảnh là $m$. (N6, các Mục 2.6 và 4.7.)
3. Giới hạn là 0 với mỗi $x$, nhưng mỗi tích phân bằng 1. Không hàm khả tích nào nằm trên mọi $f_n$. Giá trị lớn nhất $\sup_n f_n(x)$ ít nhất là $\frac{1}{x} - 1$ với $0 < x < 1$, và hàm này không khả tích. Bổ đề Fatou nói rằng $\int \liminf f_n \, dm \le \liminf \int f_n \, dm$, ở đây là $0 \le 1$. (N6, các Mục 6.3 và 6.4.)
4. Ta có $\int_0^1 \frac{dx}{1 + x} = \log 2$, nên $\nu$ có khối lượng 1. Mật độ dương ở mọi nơi. Vậy $\nu(A) = 0$ khi và chỉ khi $m(A) = 0$. Mật độ của $m$ đối với $\nu$ là nghịch đảo $(1 + x)\log 2$. (N6, Mục 9.5.)
5. Đó là $x + \int_0^1 y^2 \, dy = x + \frac{1}{3}$. Với một phân hoạch hữu hạn, kỳ vọng có điều kiện là hằng trên mỗi tập $P$ của phân hoạch. Giá trị của nó ở đó là trung bình $\frac{1}{m(P)}\int_P f$, trong đó $m(P)$ là diện tích của $P$. (N6, Mục 9.7, và P3, Mục 9.1.)
6. Vì $g - Pg$ trực giao với $M$ và $Pf \in M$, ta có $\langle Pf, g \rangle = \langle Pf, Pg \rangle$. Tương tự, $\langle f, Pg \rangle = \langle Pf, Pg \rangle$. Phép chiếu lên các hàm hằng cho hằng số $\int f \, d\mu$, vì $f - \int f \, d\mu$ trực giao với mỗi hàm hằng. (N7, Mục 2.3.)
7. Gọi $c_n$ là hệ số của $e^{2\pi inx}$. Hàm đã dịch có các hệ số $c_n e^{2\pi in/3}$. Vậy $c_n = 0$ trừ khi $n$ là một bội của 3. Nếu ta dịch theo một số vô tỉ $\alpha$, thì $e^{2\pi in\alpha} \ne 1$ với mỗi $n \ne 0$. Vậy chỉ còn lại $c_0$, và $f$ là hằng hầu khắp nơi. (N7, các Mục 2.5 và 2.6.)
8. Với $f$ liên tục, tích phân $\int f \, d\mu_n = \frac{1}{n}\sum_{k = 0}^{n - 1} f(k/n)$ là một tổng Riemann, nên $\mu_n$ hội tụ đến độ đo Lebesgue. Định lý Banach-Alaoglu cho dãy con, vì $C([0, 1])$ là khả li. Giới hạn cũng là một độ đo xác suất, như hàm 1 cho thấy. (N7, Mục 7.5.)
9. Công thức $\cos 2\pi(x - y) = \cos 2\pi x\cos 2\pi y + \sin 2\pi x\sin 2\pi y$ cho thấy miền giá trị của $K$ được sinh bởi $\cos 2\pi x$ và $\sin 2\pi x$. Cả hai là các hàm riêng với trị riêng $\frac{1}{2}$, nên đây là trị riêng duy nhất khác 0, và không gian riêng của nó có số chiều 2. Một không gian riêng vô hạn chiều với $\lambda \ne 0$ sẽ chứa một dãy trực chuẩn $e_n$. Khi đó các ảnh $\lambda e_n$ không có dãy con hội tụ nào, nên $K$ không compact. (N7, các Mục 10.2 và 10.5.)
10. Biến cố thứ nhất là một biến cố đuôi, vì việc thay đổi kết quả của hữu hạn lần tung không ảnh hưởng đến nó. Xác suất của nó là 1. Biến cố thứ hai phụ thuộc vào các lần tung đầu tiên, nên nó không phải là một biến cố đuôi. Xác suất của nó là $\frac{1}{2} + \frac{1}{8} + \frac{1}{32} + \cdots = \frac{2}{3}$. Luật đó nói rằng với các biến ngẫu nhiên độc lập, mỗi biến cố đuôi có xác suất 0 hoặc 1. (P3, Mục 3.5.)
11. Dãy $f_n$ hội tụ đến $f$ hầu khắp nơi và trong $L^1$. Với một hàm chỉ thị, điều này nói rằng với hầu mọi điểm $x$ của $A$, tỉ lệ của $A$ trong khoảng nhị phân chứa $x$ dần tới 1. Vậy có một khoảng nhị phân được $A$ lấp đầy hơn 99 phần trăm. (P3, Mục 11.5.)
12. Phương trình $p = 0.7p + 0.6(1 - p)$ cho $p = \frac{2}{3}$, nên phân phối dừng là $(\frac{2}{3}, \frac{1}{3})$. Đường đi có xác suất $\frac{2}{3} \cdot 0.3 \cdot 0.6 = 0.12$. A1 viết chuyển vị của ma trận này, với các cột có tổng bằng 1. (A1, Mục 9.1, và P3, Mục 12.1.)
13. Tổng là phần thực của $e^{2\pi ix}\sum_{n = 0}^{N - 1} e^{2\pi in\alpha}$. Tổng cấp số nhân có môđun $\left|\frac{e^{2\pi iN\alpha} - 1}{e^{2\pi i\alpha} - 1}\right| \le \frac{2}{2\,|\sin \pi\alpha|}$. Vậy các trung bình dần tới $0 = \int_0^1 f(x) \, dx$, và chúng dần tới đó đều theo $x$. (N10, các Mục 1.6 và 11.3.)
14. Một điểm với $\sigma^n x = x$ lặp lại một từ độ dài $n$, nên có $2^n$ điểm như vậy. Để có một quỹ đạo trù mật, hãy viết nối tiếp nhau mọi từ hữu hạn gồm 0 và 1. Trước hết là các từ độ dài 1, rồi các từ độ dài 2, và cứ thế. Đặt ký hiệu 0 vào mỗi chỗ ở bên trái. Số các từ là 2, 3, 5, 8 và 13. Đó là các số Fibonacci, nên entropy là $\log\frac{1 + \sqrt{5}}{2}$. (N10, các Mục 8.2 đến 8.4 và 10.2.)
15. Các điểm 0 và $\frac{1}{3}$ là hồi quy, vì chúng tuần hoàn: $\frac{1}{3} \mapsto \frac{2}{3} \mapsto \frac{1}{3}$. Quỹ đạo của $\frac{1}{4}$ là $\frac{1}{4}, \frac{1}{2}, 0, 0, \ldots$, và nó không quay lại gần $\frac{1}{4}$. Tập $\{\frac{1}{3}, \frac{2}{3}\}$ là cực tiểu. (N10, Mục 11.6.)
