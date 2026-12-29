---
title: Đáp án bài kiểm tra
source: content/G26-convex-geometry/99-back/01-g26-answers.md
source_hash: "39d8a38e"
translator: agent
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

Đây là đáp án của @sec:g26-are-you-ready ở đầu cuốn sách. Sau mỗi đáp án, phần trong ngoặc nêu tên mục của một cuốn trước dạy kỹ năng đó. Nếu bạn làm sai một câu, hãy đọc mục đó, rồi làm lại câu hỏi.

1. Các số $1, -1, -1, 1$ có tổng bằng 0, và $(0, 0) - (2, 0) - (0, 2) + (2, 2) = (0, 0)$. Mọi nghiệm khác là bội của nghiệm này. Trong trường hợp tổng quát, lấy $n + 2$ vectơ $(x_i, 1)$ trong $\mathbb{R}^{n+1}$. Số vectơ lớn hơn số chiều, nên chúng phụ thuộc tuyến tính. Một hệ thức giữa chúng có cả hai tính chất. (A1, Mục 5.1 và 5.4.)
2. Số chiều của $U + W$ là $4 + 3 - \dim(U \cap W)$, và nó ít nhất là 4 và nhiều nhất là 5. Vậy $\dim(U \cap W)$ là 2 hoặc 3. Nó bằng 3 nếu $W$ nằm trong $U$. (A1, Mục 5.7.)
3. $A(2, 1) = 6 \, (2, 1)$ và $A(1, -2) = (1, -2)$, nên $A$ có các giá trị riêng 6 và 1 với các vectơ riêng vuông góc. Trong các tọa độ $s$, $t$ dọc theo hai hướng này, điều kiện là $6s^2 + t^2 \le 1$. Vậy $E$ là một hình elip với một bán trục có độ dài $\frac{1}{\sqrt6}$ theo hướng $(2, 1)$ và một bán trục có độ dài 1 theo hướng $(1, -2)$. Diện tích của nó là $\frac{\pi}{\sqrt6}$, tức là $\pi$ chia cho $\sqrt{\det A}$. (A1, Mục 12.3 và 7.8.)
4. Ma trận Gram của $a$ và $b$ là $\begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$ với định thức 3, nên diện tích là $\sqrt3$. Ma trận có các hàng $a$, $b$, $c$ có định thức $1 \cdot (0 - 1) + 1 \cdot (0 - 1) = -2$. Vậy thể tích là 2. (A1, Mục 11.2 và 7.8.)
5. Ma trận Hesse $\begin{pmatrix} 2 & 1 \\ 1 & 2 \end{pmatrix}$ có các giá trị riêng 1 và 3 tại mọi điểm. Cả hai đều dương, nên $f$ lồi. Gradient tại $(1, 0)$ là $(2, 1)$ và $f(1, 0) = 1$. Mặt phẳng tiếp xúc là $z = 1 + 2(x - 1) + y$, và đồ thị của một hàm lồi nằm trên mặt phẳng ấy hoặc ở phía trên nó. (N2, Mục 7.7.)
6. Pháp tuyến $(1, 2, 2)$ có độ dài 3, nên khoảng cách là $\frac93 = 3$. Điểm gần nhất là $\frac{9}{9}(1, 2, 2) = (1, 2, 2)$. Với $(1, 1, 1)$, vế trái là $5 < 9$. Vậy điểm này nằm cùng phía với gốc tọa độ. (N2, Mục 1.5.)
7. Trên mặt cầu đơn vị, giá trị lớn nhất là độ dài 3 của vectơ $u = (1, 2, 2)$, đạt tại $\frac{u}{3}$. Trên ellipsoid, định lý Lagrange cho $(1, 2, 2) = \lambda \left(\frac{x}{2}, 2y, 2z\right)$. Vậy $(x, y, z) = \frac1\lambda (2, 1, 1)$, và phương trình của ellipsoid cho $\frac{3}{\lambda^2} = 1$. Giá trị lớn nhất đạt tại $\frac{1}{\sqrt3}(2, 1, 1)$, và nó bằng $\frac{6}{\sqrt3} = 2\sqrt3$. (N2, Mục 9.2.)
8. Lấy một điểm $q$ của $F$, và đặt $R = |q - p|$. Phần của $F$ nằm trong hình cầu đóng bán kính $R$ quanh $p$ là đóng và bị chặn, nên nó compact, và nó khác rỗng. Hàm liên tục $x \mapsto |x - p|$ có giá trị nhỏ nhất trên phần đó. Các điểm của $F$ nằm ngoài hình cầu thì ở xa hơn. Với đường tròn đơn vị và tâm $p = 0$ của nó, mọi điểm của đường tròn đều là điểm gần nhất. (N2, Mục 2.3 và 2.5.)
9. Hình tròn nằm trong hình vuông, nên chỉ cần xét các điểm của hình vuông. Góc $(1, 1)$ là điểm xa hình tròn nhất, với khoảng cách $\sqrt2 - 1 \approx 0.414$. Vậy khoảng cách Hausdorff là $\sqrt2 - 1$. (N3, Mục 8.6.)
10. Họ này bị chặn và đẳng liên tục, nên định lý Arzelà-Ascoli cho một dãy con hội tụ đều. Cả hai điều kiện còn đúng với giới hạn $f$, nên $|f(s)| \le 3$ và $|f(s) - f(t)| \le 3|s - t|$. Với $m \ne k$, tích phân của $(\sin(kt) - \sin(mt))^2$ trên $[0, 2\pi]$ bằng $2\pi$. Vậy giá trị lớn nhất của $|\sin(kt) - \sin(mt)|$ ít nhất là 1, và không dãy con nào hội tụ đều. (N3, Mục 10.1 và 10.3.)
11. Lát cắt của $T$ ở độ cao $z = t$ là một tam giác vuông có hai cạnh dài $1 - t$ và diện tích $\frac{(1 - t)^2}{2}$. Theo định lý Tonelli, thể tích là $\int_0^1 \frac{(1 - t)^2}{2} \, dt = \frac16$. Trong $\mathbb{R}^n$, cùng bước này và phép quy nạp cho $\int_0^1 \frac{(1 - t)^{n-1}}{(n - 1)!} \, dt = \frac{1}{n!}$. (N6, Mục 7.3.)
12. $f(x) > t$ đúng khi và chỉ khi $|x|^2 < 1 - t$, và hình tròn này có diện tích $\pi(1 - t)$. Vậy $\int f = \int_0^1 \pi (1 - t) \, dt = \frac{\pi}{2}$. (N6, Mục 7.6.)
13. Trong tọa độ cực, thể tích là $\int_{S^{n-1}} \int_0^{\rho(u)} t^{n-1} \, dt \, d\sigma(u) = \frac1n \int_{S^{n-1}} \rho(u)^n \, d\sigma(u)$. Với $\rho = 2$ và $n = 3$, giá trị này là $\frac13 \cdot 8 \cdot 4\pi = \frac{32\pi}{3}$, thể tích của hình cầu bán kính 2. (N6, Mục 11.4.)
14. $\mu$ có khối lượng 1 tại mỗi điểm trong bốn điểm. Theo định lý biểu diễn Riesz, đó là độ đo Borel hữu hạn duy nhất có tính chất này. Với $f$ liên tục, các số $\int f \, d\mu_k$ là các tổng Riemann của $\frac{1}{2\pi} \int_0^{2\pi} f(\cos t, \sin t) \, dt$. Vậy giới hạn yếu là độ dài cung chia cho $2\pi$. (N6, Mục 12.4 và 12.6.)
15. Mọi hàm tăng đều có đạo hàm hầu khắp nơi. Tích phân có thể nhỏ hơn $f(1) - f(0)$: hàm Cantor liên tục và tăng từ 0 tới 1, còn đạo hàm của nó bằng 0 hầu khắp nơi. Một hàm với $|f(s) - f(t)| \le C |s - t|$ thì liên tục tuyệt đối, và khi đó hai số bằng nhau. (N6, Mục 10.6 và 10.7.)
