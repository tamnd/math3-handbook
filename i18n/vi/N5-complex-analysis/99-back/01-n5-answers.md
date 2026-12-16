---
title: Đáp án bài kiểm tra
source: content/N5-complex-analysis/99-back/01-n5-answers.md
source_hash: "26cd3cc5"
translator: agent
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

Đây là đáp án của @sec:n5-are-you-ready ở đầu cuốn sách. Sau mỗi đáp án, phần trong ngoặc nêu tên mục của N1, N2 hoặc N3 dạy kỹ năng đó. Nếu bạn làm sai một câu, hãy đọc mục đó, rồi làm lại câu hỏi.

1. Với chuỗi thứ nhất, tỉ số của hai số hạng là $\frac{(n + 1)^2}{n^2} \cdot \frac{|x|}{3}$, dần tới $\frac{|x|}{3}$. Tiêu chuẩn tỉ số cho hội tụ khi $|x| < 3$ và phân kỳ khi $|x| > 3$, nên bán kính là 3. Với chuỗi thứ hai, tỉ số là $\frac{|x|}{n + 1}$, dần tới 0 với mọi $x$. Vậy bán kính là vô hạn, và chuỗi hội tụ trên cả đường thẳng. (N1, Mục 4.4 và 15.1.)
2. Các chuỗi là $\sin x = \sum_{k \ge 0} \frac{(-1)^k x^{2k + 1}}{(2k + 1)!}$ và $\cos x = \sum_{k \ge 0} \frac{(-1)^k x^{2k}}{(2k)!}$, và cả hai có bán kính vô hạn. Đạo hàm của $\frac{x^{2k + 1}}{(2k + 1)!}$ là $\frac{x^{2k}}{(2k)!}$, nên chuỗi đạo hàm của $\sin x$ là chuỗi của $\cos x$. Một chuỗi lũy thừa lấy đạo hàm từng số hạng được bên trong khoảng hội tụ của nó, và chuỗi đạo hàm có cùng bán kính. (N1, Mục 15.3 và 16.5.)
3. Với $n \ge 2$ ta có $\frac{1}{n^2} \le \frac{1}{n(n - 1)} = \frac{1}{n - 1} - \frac{1}{n}$. Các tổng riêng của vế phải thu gọn được và luôn nhỏ hơn 1, nên chuỗi số hạng dương $\sum 1/n^2$ có các tổng riêng bị chặn và hội tụ. Các số hạng $\frac{1}{n}$ giảm về 0, nên tiêu chuẩn chuỗi đan dấu cho ta $\sum (-1)^n / n$ hội tụ. Chuỗi các giá trị tuyệt đối là chuỗi điều hòa, chuỗi này phân kỳ. (N1, Mục 4.3, 4.5 và 4.6.)
4. Tích phân thứ nhất là $\lim_{R \to \infty} (1 - e^{-R}) = 1$. Tích phân thứ hai phân kỳ, vì $\int_1^R \frac{dx}{x} = \ln R \to \infty$. Tích phân thứ ba là $\lim_{R \to \infty} \arctan R = \frac{\pi}{2}$. (N1, Mục 12.4.)
5. Giá trị là $\Gamma(1) = \int_0^\infty e^{-t} \, dt = 1$. Tích phân từng phần cho $\int_0^R t^x e^{-t} \, dt = -R^x e^{-R} + x \int_0^R t^{x - 1} e^{-t} \, dt$, và $R^x e^{-R} \to 0$ khi $R \to \infty$. Vậy $\Gamma(x + 1) = x \, \Gamma(x)$. Quy nạp theo $n$ khi đó cho $\Gamma(n + 1) = n \cdot (n - 1)! = n!$. (N1, Mục 12.7.)
6. Với $|x| \le 1$ các số hạng thỏa $\left| \frac{x^n}{n^2} \right| \le \frac{1}{n^2}$, và $\sum 1/n^2$ hội tụ theo Câu 3. Tiêu chuẩn M của Weierstrass cho hội tụ đều trên $[-1, 1]$. Mỗi số hạng liên tục, và giới hạn đều của các hàm liên tục là liên tục. (N1, Mục 14.3 và 14.5.)
7. Tại $x = 0$ mọi $f_n$ đều bằng 0. Với $x > 0$ hàm mũ tăng nhanh hơn mọi lũy thừa, nên $n x e^{-n x} \to 0$. Đạo hàm $f_n'(x) = n e^{-n x} (1 - n x)$ triệt tiêu tại $x = 1/n$, tại đó $f_n(1/n) = e^{-1}$. Vậy $\sup_{[0, 1]} |f_n| \ge e^{-1}$ với mọi $n$, và sự hội tụ không đều. Trên $[a, 1]$ sự hội tụ là đều. Với $n \ge 1/a$ hàm $f_n$ giảm trên $[a, 1]$, nên giá trị lớn nhất của nó ở đó là $f_n(a) = n a e^{-n a}$, dần tới 0. (N1, Mục 14.2, và N3, Mục 7.2.)
8. Đĩa mở là mở, nhưng không đóng và không compact. Đĩa đóng là đóng và bị chặn, nên nó compact. Đường thẳng là đóng, nhưng không mở, và không compact vì nó không bị chặn. Dải không mở cũng không đóng. Điểm $(1, 0)$ của dải không phải là một điểm trong, và giới hạn $(0, 0)$ của các điểm $(1/n, 0)$ của dải không nằm trong dải. Dải không compact. (N3, Mục 2.1, 2.3 và 4.5.)
9. Một hàm thực liên tục trên một không gian mêtric compact khác rỗng thì bị chặn, và đạt một giá trị lớn nhất và một giá trị nhỏ nhất. Hàm $f(x, y) = \frac{1}{1 - x^2 - y^2}$ liên tục trên đĩa mở và dần tới vô cùng tại đường tròn biên, nên nó không bị chặn. (N3, Mục 5.4.)
10. Cho $p$ và $q$ là hai điểm của hình vành. Đi từ $p$ dọc đường tròn bán kính $|p|$ tâm tại gốc tới điểm $|p| \, q / |q|$, rồi dọc tia tới $q$. Mọi điểm của đường đi này có môđun nằm giữa $|p|$ và $|q|$, nên đường đi nằm trong hình vành. Nửa mặt phẳng trên $\{y > 0\}$ và nửa mặt phẳng dưới $\{y < 0\}$ là mở, rời nhau và khác rỗng, và hợp của chúng là mặt phẳng bỏ đi đường thẳng. Vậy tập đó không liên thông. (N3, Mục 6.1 và 6.5.)
11. Họ này bị chặn bởi 1. Nó không đồng liên tục: $|f_n(\pi/(2n)) - f_n(0)| = 1$ với mọi $n$, trong khi khoảng cách $\pi/(2n)$ giữa hai điểm dần tới 0. Không có dãy con nào hội tụ đều. Một dãy hội tụ đều các hàm liên tục trên một khoảng compact là một tập compact tương đối của $C([0, \pi])$, và khi đó định lý Arzelà-Ascoli sẽ làm nó đồng liên tục. Cùng cặp điểm đó cho thấy không có dãy con nào đồng liên tục. (N3, Mục 10.1 và 10.3.)
12. Ma trận Jacobi là $\begin{pmatrix} 2x & -2y \\ 2y & 2x \end{pmatrix}$, và định thức của nó là $4x^2 + 4y^2$. (N2, Mục 4.4.)
13. Với $u$, $u_{xx} + u_{yy} = 2 - 2 = 0$. Với $v$, $v_{xx} = e^x \cos y$ và $v_{yy} = -e^x \cos y$, nên $v_{xx} + v_{yy} = 0$. (N2, Mục 6.6.)
14. Với $x = \cos t$ và $y = \sin t$ khi $0 \le t \le 2\pi$, hàm dưới dấu tích phân là $\sin^2 t + \cos^2 t = 1$, nên tích phân bằng $2\pi$. Định lý Green cho $\iint_D (1 - (-1)) \, dA = 2 \cdot \pi = 2\pi$, trong đó $D$ là đĩa đơn vị. (N2, Mục 12.2 và 13.5.)
15. Với $x = 2 \cos t$ và $y = 2 \sin t$, hàm dưới dấu tích phân là $\frac{4 \sin^2 t + 4 \cos^2 t}{4} = 1$, nên tích phân bằng $2\pi$. Số vòng quấn của đường tròn quanh gốc là 1. Đường tròn bán kính 1 tâm $(3, 0)$ nằm trong nửa mặt phẳng $x > 0$. Ở đó $\mathbf{F}$ là gradient của $\arctan(y/x)$, nên tích phân của nó quanh một đường cong đóng bằng 0. (N2, Mục 12.4 và 12.6.)
