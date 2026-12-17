---
title: Đáp án bài kiểm tra
source: content/N10-dynamical-systems/99-back/01-n10-answers.md
source_hash: "a8fedd21"
translator: agent
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

Đây là đáp án của @sec:n10-are-you-ready ở đầu sách. Sau mỗi đáp án, phần trong ngoặc nêu tên mục của N1, N2, N3, N4, G1, A1 hay A2 dạy kỹ năng đó. Nếu bạn làm sai một câu, hãy đọc mục đó, rồi làm lại câu hỏi.

1. $x_1 = \frac{1}{2}(1 + 2) = \frac{3}{2}$ và $x_2 = \frac{1}{2}\left(\frac{3}{2} + \frac{4}{3}\right) = \frac{17}{12}$. Nếu $x_n \to L > 0$, cho $n \to \infty$ trong quy tắc: $L = \frac{1}{2}(L + 2/L)$, nên $L^2 = 2$ và $L = \sqrt{2}$. Đây là phương pháp Newton cho $x^2 - 2$. (N1, Mục 13.4.)
2. Trên $[0, 1]$ hàm côsin giảm từ $1$ xuống $\cos 1 > 0$, nên nó biến $[0, 1]$ vào chính nó. Đạo hàm của nó là $-\sin x$, và $0 \le \sin x \le \sin 1 < 1$ trên đó. Theo định lý giá trị trung bình, $g$ là một ánh xạ co của không gian đầy đủ $[0, 1]$ với hằng số $\sin 1$. Vậy $\cos x = x$ có đúng một nghiệm trong $[0, 1]$, xấp xỉ $0.739085$, và mọi quỹ đạo $x, \cos x, \cos(\cos x), \ldots$ bắt đầu trong $[0, 1]$ đều hội tụ về nghiệm đó. (N3, Mục 8.1, và N1, Mục 13.3.)
3. Ở đây $f'(x) = 3x^2 - 1$, nằm trong $[-1, 2]$ với $x$ trong $[-1, 1]$. Vậy $|f'| \le 2$ trên khoảng đó, và định lý giá trị trung bình cho $|f(x) - f(y)| = |f'(c)| \, |x - y| \le 2|x - y|$. (N1, Mục 8.3.)
4. Ma trận Jacobi của $F$ là $\begin{pmatrix} 1 & 2y \\ 2x & 1 \end{pmatrix}$, bằng ma trận đơn vị tại $(0, 0)$. Các đạo hàm riêng của nó liên tục và ma trận đơn vị khả nghịch, nên định lý hàm ngược cho một ánh xạ ngược khả vi trên một lân cận của $F(0, 0) = (0, 0)$. (N2, Mục 8.3.)
5. Có. Trong cơ số 3, $\frac{1}{4} = 0.020202\ldots$, vì $\sum_{k \ge 1} 2 \cdot 9^{-k} = \frac{2}{9} \cdot \frac{9}{8} = \frac{1}{4}$. Khai triển chỉ dùng các chữ số 0 và 2, nên $\frac{1}{4}$ không bao giờ bị bỏ đi. Nó không phải là đầu mút của khoảng bị bỏ nào. (N3, Mục 4.7.)
6. Cho $(V_i)$ là một phủ mở của $f(X)$. Các tập $f^{-1}(V_i)$ mở và phủ $X$, nên hữu hạn tập trong số đó phủ $X$, và các $V_i$ tương ứng phủ $f(X)$. Hàm $x \mapsto d(x, f(x))$ liên tục, và tập các điểm bất động là tập không điểm của nó, tức là nghịch ảnh của tập đóng $\{0\}$. Vậy tập đó đóng. (N3, Mục 5.4.)
7. Cả hai. Tập đó là $\pi_0^{-1}(\{0\})$, trong đó $\pi_0(s) = s_0$ liên tục trong tôpô tích và $\{0\}$ mở trong không gian rời rạc $\{0, 1\}$. Vậy nó mở. Phần bù $\pi_0^{-1}(\{1\})$ của nó mở vì cùng lý do, nên nó cũng đóng. (G1, Mục 3.2.)
8. Đa thức đặc trưng là $(2 - \lambda)(1 - \lambda) - 1 = \lambda^2 - 3\lambda + 1$, với các nghiệm $\frac{3 \pm \sqrt{5}}{2}$, xấp xỉ $2.618$ và $0.382$. Tích của chúng là $\det A = 1$, nên một nghiệm lớn hơn 1 buộc nghiệm kia nằm trong $(0, 1)$. (A1, Mục 8.1.)
9. $J^n = \begin{pmatrix} 1 & n \\ 0 & 1 \end{pmatrix}$, bằng quy nạp: $J^{n+1} = J^n J = \begin{pmatrix} 1 & n + 1 \\ 0 & 1 \end{pmatrix}$. Phần tử $n$ tăng không bị chặn, dù cả hai giá trị riêng đều bằng 1. (A2, Mục 6.7.)
10. Đa thức đặc trưng là $\lambda^2 - \lambda - 1$, với các nghiệm $\frac{1 \pm \sqrt{5}}{2}$. Bán kính phổ là tỉ số vàng $\frac{1 + \sqrt{5}}{2} \approx 1.618$. Theo công thức Gelfand, $\|A^n\|^{1/n}$ dần tới bán kính phổ, với mọi chuẩn ma trận. (A2, Mục 13.2.)
11. $B^2 = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$, với mọi phần tử dương, nên $B$ là một ma trận không âm nguyên thủy. Theo định lý Perron-Frobenius, $B$ có một giá trị riêng dương đơn, lớn hơn môđun của mọi giá trị riêng khác, với một vectơ riêng có các thành phần dương. Ở đây nó là tỉ số vàng, với vectơ riêng $\left(\frac{1 + \sqrt{5}}{2}, 1\right)$. (A2, Mục 13.6.)
12. $x(t) = (a e^{-t}, \, b e^{2t})$ với $(a, b) = x(0)$. Nghiệm dần tới $0$ khi và chỉ khi $b = 0$, tức là khi nó bắt đầu trên trục thứ nhất. Gốc tọa độ là một điểm yên ngựa. (N4, Mục 2.4.)
13. Các điểm cân bằng là $(0, 0)$, $(1, 0)$ và $(-1, 0)$. Ma trận Jacobi là $\begin{pmatrix} 0 & 1 \\ 1 - 3x^2 & 0 \end{pmatrix}$. Tại $(0, 0)$ các giá trị riêng của nó là $\pm 1$, nên gốc tọa độ là một điểm yên ngựa hyperbolic. Tại $(1, 0)$ chúng là $\pm i\sqrt{2}$, nên tuyến tính hóa không quyết định được gì. Hàm $H = \frac{1}{2}y^2 - \frac{1}{2}x^2 + \frac{1}{4}x^4$ là một tích phân đầu có cực tiểu địa phương chặt tại $(1, 0)$, nên các quỹ đạo gần $(1, 0)$ là các đường cong đóng và $(1, 0)$ là một tâm. (N4, Mục 9.2 và 11.3.)
14. Dọc theo các nghiệm, $\dot V = 2x(-x + y) + 2y(-x - y^3) = -2x^2 - 2y^4$. Đại lượng này âm trừ tại gốc tọa độ, và $V$ dương trừ tại gốc tọa độ. Vậy $V$ là một hàm Lyapunov chặt và gốc tọa độ ổn định tiệm cận. Vì $V \to \infty$ khi $|(x, y)| \to \infty$, mọi nghiệm đều dần tới gốc tọa độ. (N4, Mục 10.3.)
15. Đường tròn $r = 1$ là một quỹ đạo tuần hoàn có chu kỳ $2\pi$. Đặt $u = r^{-2}$. Khi đó $u' = -2(u - 1)$, nên $u(t) = 1 + (u(0) - 1)e^{-2t}$. Sau một vòng, $t = 2\pi$, điều này cho $P(r) = \left(1 + (r^{-2} - 1)e^{-4\pi}\right)^{-1/2}$. Khi đó $P(1) = 1$ và $P'(1) = e^{-4\pi} < 1$, nên điểm bất động $1$ của $P$ hút và quỹ đạo tuần hoàn ổn định. Nó hút mọi quỹ đạo trừ điểm cân bằng tại gốc tọa độ. (N4, Mục 12.6.)
