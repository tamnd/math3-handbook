---
title: Đáp án bài kiểm tra
source: content/N4-ordinary-differential-equations/99-back/01-n4-answers.md
source_hash: "ca8b1948"
translator: agent
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

Đây là đáp án của @sec:n4-are-you-ready ở đầu sách. Sau mỗi đáp án, phần trong ngoặc nêu tên mục của N1, N2, N3, A1 hay A2 dạy kỹ năng đó. Nếu bạn làm sai một câu, hãy đọc mục đó, rồi làm lại câu hỏi.

1. Tách biến: $y^{-2} \, dy = t \, dt$, nên $-1/y = t^2/2 + C$. Tại $t = 0$ điều này cho $C = -1$, và khi đó $y = \frac{2}{2 - t^2}$. Nghiệm tồn tại trên $(-\sqrt{2}, \sqrt{2})$, và $y \to \infty$ ở cả hai đầu. (N1, Mục 17.3.)
2. Nhân với $e^{2t}$: $(e^{2t} y)' = e^{3t}$. Lấy tích phân từ 0 đến $t$ để được $e^{2t} y = \frac{1}{3}(e^{3t} - 1)$, nên $y = \frac{1}{3}(e^{t} - e^{-2t})$. (N1, Mục 17.4.)
3. Theo định lý giá trị trung bình, $\sin y - \sin z = \cos c \, (y - z)$ với một $c$ nằm giữa $y$ và $z$, và $|\cos c| \le 1$. Hàm $g(y) = y^2$ không Lipschitz trên $\mathbb{R}$, vì $\frac{g(y) - g(z)}{y - z} = y + z$ không bị chặn. Trên $[-R, R]$ ta có $|y + z| \le 2R$, nên $g$ Lipschitz với hằng số $2R$. (N1, Mục 17.6, và N3, Mục 5.5.)
4. Ở đây $A^2 = -I$, nên chuỗi của $e^{tA}$ tách thành các lũy thừa chẵn và lẻ: $e^{tA} = \cos t \, I + \sin t \, A = \begin{pmatrix} \cos t & \sin t \\ -\sin t & \cos t \end{pmatrix}$. (A1, Mục 9.5.)
5. Đa thức đặc trưng là $(\lambda - 1)^2 - 4$, nên các giá trị riêng là $3$ và $-1$, với các vectơ riêng $(1, 1)$ và $(1, -1)$. Viết $(1, 0) = \frac{1}{2}(1, 1) + \frac{1}{2}(1, -1)$. Khi đó $x(t) = \frac{1}{2} e^{3t} (1, 1) + \frac{1}{2} e^{-t} (1, -1)$. (A1, Mục 8.4 và 9.4.)
6. Viết $J = 2I + N$ với $N = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$. Các ma trận $2I$ và $N$ giao hoán và $N^2 = 0$, nên $e^{tJ} = e^{2t}(I + tN) = e^{2t} \begin{pmatrix} 1 & t \\ 0 & 1 \end{pmatrix}$. (A2, Mục 6.7.)
7. Có. Ma trận đối xứng với các giá trị riêng $3$ và $1$, cả hai đều dương. Ngoài ra, $2x^2 + 2xy + 2y^2 = x^2 + y^2 + (x + y)^2 > 0$ với $(x, y) \ne (0, 0)$. (A1, Mục 12.4.)
8. Ma trận Jacobi là $Df(x, y) = \begin{pmatrix} 1 - y & -x \\ y & -1 + x \end{pmatrix}$. Tại $(0, 0)$ nó là $\begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$, và tại $(1, 1)$ nó là $\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$. (N2, Mục 4.4.)
9. Gradient là $(3x^2 - 3, \, 2y)$, bằng không tại $(1, 0)$ và $(-1, 0)$. Ma trận Hesse là $\begin{pmatrix} 6x & 0 \\ 0 & 2 \end{pmatrix}$. Tại $(1, 0)$ nó xác định dương, nên $(1, 0)$ là một cực tiểu địa phương. Tại $(-1, 0)$ nó có các giá trị riêng $-6$ và $2$, nên $(-1, 0)$ là một điểm yên ngựa. (N2, Mục 7.3 và 7.4.)
10. Có. Hàm $\phi(x, y) = x^2 y + y^3$ có $\nabla \phi = (2xy, \, x^2 + 3y^2) = F$. (N2, Mục 12.5.)
11. Đường cong đi quanh đường tròn đơn vị hai lần theo chiều dương, nên số vòng quấn của nó quanh gốc tọa độ là 2. (N2, Mục 12.6.)
12. Theo định lý giá trị trung bình, $|g(x) - g(y)| \le \frac{1}{2} |x - y|$, vì $|g'(x)| = \frac{1}{2} |\sin x| \le \frac{1}{2}$. Vậy $g$ là một ánh xạ co với hằng số $\frac{1}{2}$, và $\mathbb{R}$ đầy đủ. Phương trình $2x = \cos x$ nói rằng $x = g(x)$, nên nó có đúng một nghiệm thực, và phép lặp $x_{n+1} = g(x_n)$ hội tụ tới nghiệm đó từ mọi điểm xuất phát. (N3, Mục 8.1.)
13. Với $|x| \le R$, các số hạng thỏa mãn $\left|\frac{x^n}{n!}\right| \le \frac{R^n}{n!}$. Chuỗi $\sum \frac{R^n}{n!}$ hội tụ theo tiêu chuẩn tỉ số, nên tiêu chuẩn M của Weierstrass cho sự hội tụ đều trên $[-R, R]$. (N1, Mục 14.5.)
14. Tỉ số của số hạng có chỉ số $n + 1$ với số hạng có chỉ số $n$ có giá trị tuyệt đối $\frac{x^2}{4(n + 1)^2}$, tiến tới 0 với mọi $x$. Vậy bán kính hội tụ là vô hạn. Từ $\Gamma(s + 1) = s \, \Gamma(s)$ ta được $\Gamma(5/2) = \frac{3}{2} \cdot \frac{1}{2} \cdot \Gamma(1/2) = \frac{3\sqrt{\pi}}{4}$. (N1, Mục 15.1 và 12.7.)
15. Dùng $\sin(mt) \sin(nt) = \frac{1}{2}\bigl(\cos((m - n)t) - \cos((m + n)t)\bigr)$. Khi $m \ne n$, cả hai côsin có tích phân là các hàm sin triệt tiêu tại $0$ và tại $\pi$, nên tích phân bằng $0$. Khi $m = n$, số hạng thứ nhất bằng $\frac{1}{2}$, và tích phân bằng $\frac{\pi}{2}$. (N1, Mục 12.3.)
