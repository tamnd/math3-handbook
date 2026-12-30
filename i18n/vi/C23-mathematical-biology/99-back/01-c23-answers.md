---
title: Đáp án bài kiểm tra
source: content/C23-mathematical-biology/99-back/01-c23-answers.md
source_hash: "ae538999"
translator: agent
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

Đây là đáp án của @sec:c23-are-you-ready ở đầu cuốn sách. Sau mỗi đáp án, phần trong ngoặc ghi tên mục của một cuốn sách trước dạy kỹ năng đó. Nếu bạn sai một câu, hãy đọc mục đó, rồi làm lại câu hỏi.

1. Các điểm cân bằng là 0, $\frac14$ và 1. Vế phải âm trên $(0, \frac14)$, dương trên $(\frac14, 1)$ và âm trên $(1, \infty)$. Với $x < 0$ nó dương. Vậy 0 và 1 hút các nghiệm ở gần, còn $\frac14$ đẩy chúng. Từ $0.2$ nghiệm dần tới 0, và từ $0.3$ nó dần tới 1. (N4, Mục 1.5.)
2. Điểm cân bằng là $(1, 1)$. Ma trận tại đó có các hàng $(-1, -1)$ và $(1, 0)$, với vết $-1$ và định thức 1. Các trị riêng của nó là $\frac12(-1 \pm i\sqrt3)$. Các phần thực âm, nên điểm cân bằng ổn định tiệm cận. Các trị riêng không phải là số thực, nên các nghiệm ở gần quay quanh nó. (N4, các Mục 2.4 và 9.2.)
3. Trường mới là $\left(\frac{2 - x - y}{y}, \frac{x - 1}{x}\right)$. Độ phân kỳ của nó là $-\frac1y$, âm trong cả miền. Theo tiêu chuẩn Dulac, không quỹ đạo khép kín nào nằm trong miền này. (N4, Mục 11.7.)
4. $V' = 2xy + 2y(-x - y) = -2y^2$. Nó bằng 0 trên đường thẳng $y = 0$. Trên đường thẳng này $y' = -x$, nên một nghiệm ở lại trên đó phải có $x = 0$. Nguyên lý bất biến LaSalle nói rằng mỗi nghiệm bị chặn dần tới tập các nghiệm như vậy, và tập này là gốc tọa độ. Mỗi nghiệm bị chặn, vì $V$ không tăng. (N4, Mục 10.5.)
5. Các số đó là $\lambda_n = n^2\pi^2/L^2$ với $n = 1, 2, 3, \ldots$, cùng với $u_n(x) = \sin(n\pi x/L)$. Giá trị nhỏ nhất của thương là $\lambda_1 = \pi^2/L^2$, và $u_1$ đạt giá trị đó. Đây là nguyên lý Rayleigh. (N4, các Mục 7.5 và 8.7.)
6. Các điểm bất động là 0 và $0.6$. Đạo hàm $f'(x) = 2.5(1 - 2x)$ bằng $2.5$ tại 0 và bằng $-0.5$ tại $0.6$. Vậy 0 đẩy và $0.6$ hút. Nói chung, đạo hàm tại $1 - 1/a$ là $2 - a$, và nó đi qua $-1$ tại $a = 3$. Với $a$ lớn hơn 3 một chút, điểm bất động đẩy, và một chu trình có chu kỳ 2 ở gần nó hút. Đây là một rẽ nhánh nhân đôi chu kỳ. (N10, các Mục 1.4, 5.5 và 7.1.)
7. Trong tọa độ cực, $\rho' = \rho(\mu - \rho^2)$ và $\theta' = 1$. Với $\mu > 0$ có một quỹ đạo khép kín, đường tròn bán kính $\sqrt\mu$, và nó hút mọi nghiệm trừ gốc tọa độ. Với $\mu \le 0$ không có quỹ đạo khép kín nào, và mỗi nghiệm dần tới gốc tọa độ. Sự thay đổi tại $\mu = 0$ là một rẽ nhánh Hopf. (N10, Mục 5.4.)
8. Vết là 1 và định thức là $-2$, nên các trị riêng là 2 và $-1$. Các vectơ $w = (2, 1)$ và $v = (1, 1)$ có các tính chất đã nêu, và $v^{\mathsf T}w = 3$. Phần của $x$ dọc theo $w$ là $\frac{v^{\mathsf T}x}{v^{\mathsf T}w}\,w$, và phần còn lại được nhân với $-\frac12$ trong mỗi bước. Vậy giới hạn là $\frac{x_1 + x_2}{3}(2, 1)$. Định lý Perron-Frobenius cho một giới hạn như vậy với mỗi ma trận nguyên thủy. (A2, Mục 13.6.)
9. Điểm xuất phát là một bội của nhân nhiệt tại thời điểm 1, nên $u(x, t) = \frac{1}{\sqrt{1 + t}}\,e^{-x^2/(4D(1 + t))}$. Với phương trình thứ hai, hãy đặt $u = e^{rt}w$. Khi đó $u_t = rw e^{rt} + w_t e^{rt}$, nên $w$ là nghiệm của $w_t = Dw_{xx}$ với cùng điểm xuất phát. Một nghiệm là $e^{rt}$ nhân với nghiệm thứ nhất. (N9, Mục 5.2.)
10. Hiệu $w = u - v$ là nghiệm của phương trình nhiệt, và nó bằng 0 tại cả hai đầu. Theo nguyên lý cực đại cho phương trình nhiệt, $w$ đạt giá trị lớn nhất và giá trị nhỏ nhất của nó tại $t = 0$ hoặc tại một đầu. Vậy $\lvert u - v \rvert \le \delta$ tại mọi thời điểm về sau. (N9, Mục 5.5.)
11. Với $K_t(x) = (4\pi t)^{-1/2}e^{-x^2/(4t)}$, công thức là $u(x, t) = \int_0^t \int_{\mathbb{R}} K_{t - s}(x - y) f(y, s) \, dy \, ds$. Đây là nguyên lý Duhamel. Với $f = 1$, tích phân bên trong bằng 1, nên $u = t$, và $u_t = 1 = u_{xx} + 1$. (N9, Mục 5.3.)
12. Trung bình là $\frac14 + 2 \cdot \frac12 = \frac54$. Xác suất $q$ để dòng bị tuyệt chủng là nghiệm nhỏ nhất trong $[0, 1]$ của $q = \frac14 + \frac14 q + \frac12 q^2$. Đây là $2q^2 - 3q + 1 = 0$, với các nghiệm $\frac12$ và 1. Vậy $q = \frac12$. (P4, Mục 8.2.)
13. Lần reo đầu tiên đến sau $t$ với xác suất $e^{-at}e^{-bt}$, nên thời điểm của nó có phân phối mũ với cường độ $a + b$. Đồng hồ thứ nhất reo trước với xác suất $\int_0^\infty ae^{-at}e^{-bt} \, dt = \frac{a}{a + b}$. Quần thể này là quá trình Yule. Trung bình $m(t)$ của nó thỏa mãn $m' = \lambda m$ với $m(0) = 1$, nên $m(t) = e^{\lambda t}$. (P4, các Mục 6.2 đến 6.4.)
14. Tuổi thọ trung bình là 1 năm. Theo định lý đổi mới Blackwell, số lần hỏng trung bình trong một khoảng có độ dài 1, ở xa điểm xuất phát, gần bằng $1/1 = 1$. Câu trả lời này không còn đúng với một phân phối có dạng lưới, chẳng hạn khi mỗi bóng đèn sống đúng 1 năm. Khi đó các lần hỏng chỉ xảy ra vào các năm nguyên, và số lần hỏng trung bình trong một khoảng có độ dài $\frac12$ không có giới hạn. (P4, Mục 7.4.)
15. Vốn là một martingale cho đến khi bạn dừng, và nó bị chặn, nên $3 = 10P$, và xác suất là $P = \frac{3}{10}$. Với $p \ne \frac12$, hãy đặt $\theta = (1 - p)/p$. Khi đó $\theta^{X_n}$ là một martingale, trong đó $X_n$ là vốn, và $\theta^3 = P\theta^{10} + (1 - P)$. Vậy $P = \frac{1 - \theta^3}{1 - \theta^{10}}$. (P3, Mục 10.5.)
