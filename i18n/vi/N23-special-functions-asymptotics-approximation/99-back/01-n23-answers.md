---
title: "Đáp án bài kiểm tra"
source: content/N23-special-functions-asymptotics-approximation/99-back/01-n23-answers.md
source_hash: "403baeb4"
translator: agent
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

Đây là đáp án của @sec:n23-are-you-ready ở đầu cuốn sách. Sau mỗi đáp án, phần trong ngoặc nêu tên mục của một cuốn sách trước dạy kỹ năng đó. Nếu bạn làm sai một câu, hãy đọc mục đó, rồi làm lại câu hỏi.

1. Đó là một điểm kỳ dị chính quy. Phương trình chỉ số là $r^2 = \frac19$, với các nghiệm $\frac13$ và $-\frac13$. Hiệu của chúng là $\frac23$, không phải là số nguyên. Vậy có hai nghiệm độc lập, mỗi nghiệm là $x^r$ nhân với một chuỗi lũy thừa. Chúng là các bội của các hàm Bessel $J_{1/3}$ và $J_{-1/3}$. (N4, Mục 6.4 đến 6.6.)
2. Theo công thức Abel, định thức Wronski $W$ thỏa mãn $W' = -\frac1x W$, nên $W(x) = \frac2x$. Hàm này không bị chặn ở gần 0. Định thức Wronski là $y_1 y_2' - y_1' y_2$, nên hai nghiệm và các đạo hàm của chúng không thể cùng bị chặn. (N4, Mục 5.3.)
3. Biến đổi $Y$ thỏa mãn $s Y - 1 + 2Y = \frac{1}{s + 1}$. Vậy $Y = \frac{s + 2}{(s + 1)(s + 2)} = \frac{1}{s + 1}$, và $y = e^{-t}$. Bước cuối dùng sự kiện sau: hai hàm liên tục có cùng biến đổi thì bằng nhau. N4 dùng điều này mà không chứng minh, và Mục 10.2 chứng minh nó. Bạn có thể kiểm tra nghiệm bằng cách thay nó vào phương trình. (N4, Mục 2.7.)
4. Hàm $u(x) = \sin(x - a)$ là nghiệm của $u'' + u = 0$ và có các không điểm $a$ và $a + \pi$. Hệ số $1 + \frac{1}{4x^2}$ lớn hơn 1. Vậy theo định lý so sánh Sturm, $y$ có một không điểm nằm giữa hai không điểm kề nhau của $u$. (N4, Mục 8.3.)
5. Tích phân bằng $\frac{\pi}{e} \approx 1.1557$. Hàm $\frac{e^{iz}}{z^2 + 1}$ có thặng dư $\frac{e^{-1}}{2i}$ tại $i$, và $2\pi i$ nhân với số này là $\frac{\pi}{e}$. Trên đường thẳng thực, phần thực của $e^{ix}$ là $\cos x$. Trong nửa mặt phẳng trên, $\lvert e^{iz} \rvert \le 1$, nên tích phân trên một nửa đường tròn lớn tiến tới 0. Ở đó hàm $\cos z$ tăng như $\frac12 e^{\operatorname{Im} z}$. (N5, Mục 6.2 và 6.5.)
6. Theo công thức phản xạ, tích này bằng $\frac{\pi}{\sin(\pi/4)} = \pi \sqrt2 \approx 4.4429$. Thặng dư của $\Gamma$ tại $-n$ là $\frac{(-1)^n}{n!}$, nên tại $-2$ nó bằng $\frac12$. (N5, Mục 12.4 và 12.5.)
7. Từ phía trên, $\operatorname{Log} z$ tiến tới $\ln 4 + \pi i$, và giới hạn là $2i$. Từ phía dưới, giới hạn là $-2i$. Với câu hỏi cuối, $zw = e^{3\pi i/2} = e^{-\pi i/2}$, nên $(zw)^{1/2} = e^{-\pi i/4}$. Nhưng $z^{1/2} w^{1/2} = e^{3\pi i/4}$, và đây là số đối của số kia. Quy tắc này sai ở đây. (N5, Mục 2.6 và 2.7.)
8. Hàm $\zeta$ có một cực điểm đơn tại 1 với thặng dư 1, và không có không điểm nào trên đường thẳng này. Vậy $-\frac{\zeta'}{\zeta}$ có một cực điểm đơn tại 1 với thặng dư 1 và chỉnh hình ở gần mọi điểm khác của đường thẳng. Hiệu trong câu hỏi chỉnh hình ở gần mỗi điểm của đường thẳng trừ điểm 1, và điểm kỳ dị của nó tại 1 bỏ được. (N5, Mục 7.1, 12.6 và 12.8.)
9. Giới hạn là $\int_0^\infty \frac{dx}{1 + x^2} = \frac{\pi}{2}$, vì $n \sin(x/n)$ tiến tới $x$. Định lý được dùng là định lý hội tụ bị trội với cận $\frac{1}{1 + x^2}$, vì $\lvert \sin t \rvert \le t$ với $t \ge 0$. Các hàm $f_n$ tiến tới 0 tại mỗi điểm, và mỗi hàm có tích phân bằng 1. Chúng không có cận khả tích chung, vì cận nhỏ nhất gần bằng $\frac1x$ khi $x$ nhỏ. (N6, Mục 6.4.)
10. Nó tồn tại với hầu khắp $x$, và chuẩn của $f * g$ nhiều nhất bằng tích các chuẩn của $f$ và $g$. Đây là định lý Tonelli cho $\lvert f(x - y) g(y) \rvert$, rồi định lý Fubini. Tích phân cuối tiến tới 0. (N6, Mục 7.3, 7.4, 8.4 và 8.6.)
11. Biến đổi đó là $\sqrt{\frac{\pi}{a}} \, e^{-\pi^2 \xi^2/a}$. Giá trị tại 0 là tích phân của hàm, nên $\int e^{-ax^2} \, dx = \sqrt{\frac{\pi}{a}}$. (N8, Mục 5.4.)
12. Hàm $f$ là tích chập của hàm chỉ thị của $\left[-\frac12, \frac12\right]$ với chính nó. Biến đổi của hàm chỉ thị này là $\frac{\sin \pi\xi}{\pi\xi}$, nên $\hat f(\xi) = \left(\frac{\sin \pi\xi}{\pi\xi}\right)^2$. Các không điểm của nó là các số nguyên khác 0. Nó khả tích, nên theo công thức nghịch đảo, $\int \hat f(\xi) \, d\xi = f(0) = 1$. (N8, Mục 5.3, 5.6 và 5.7.)
13. Với chuỗi thứ nhất, các tổng riêng là $1, 0, 1, 0, \ldots$, và các trung bình của chúng tiến tới $\frac12$. Tổng Abel là giới hạn của $\frac{1}{1 + r}$ khi $r$ tăng tới 1, và nó cũng bằng $\frac12$. Với chuỗi thứ hai, các tổng riêng là $1, -1, 2, -2, \ldots$. Các trung bình của chúng tới gần $\frac12$ sau một số lẻ số hạng, và bằng 0 sau một số chẵn số hạng, nên chúng không có giới hạn. Tổng Abel là giới hạn của $\frac{1}{(1 + r)^2}$, tức là $\frac14$. (N8, Mục 2.5 và 2.6.)
14. Công thức tổng Poisson cho $\sum_n e^{-\pi t n^2} = t^{-1/2} \sum_n e^{-\pi n^2/t}$ với $t > 0$. Với $t = \frac{1}{100}$, vế phải là $10 \left(1 + 2e^{-100\pi} + \cdots\right)$. Vậy tổng bằng 10, với sai số nhỏ hơn $10^{-130}$. Biến đổi Fourier của một hàm thuộc $L^1(\mathbb{R})$ liên tục và tiến tới 0 ở vô cùng, theo bổ đề Riemann-Lebesgue. (N8, Mục 5.2, 7.3 và 7.4.)
15. Sai số $x^3 - \frac34 x$ bằng $\frac14 T_3(x)$ với đa thức Chebyshev $T_3$. Giá trị tuyệt đối lớn nhất của nó trên $[-1, 1]$ là $\frac14$. Tại bốn điểm đã cho, nó bằng $-\frac14, \frac14, -\frac14, \frac14$. Nếu một đa thức $q$ bậc không quá 2 có sai số nhỏ hơn, thì $q - p$ có đúng các dấu này tại bốn điểm. Khi đó nó có ba không điểm, và điều này không thể xảy ra. (N3, Mục 14.7.)
