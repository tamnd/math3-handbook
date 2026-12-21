---
title: Bài tập
source: content/N4-ordinary-differential-equations/07-boundary-value/exercises.md
source_hash: "7a0ace08"
translator: agent
reviewed_by: ""
---

::: exercise exr:bvp-simple {level=1}
1. Giải $y'' = 1$ trên $[0, 1]$ với $y(0) = y(1) = 0$, và đối chiếu kết quả với @ex:bvp-green-tent.
2. Giải $y'' = 1$ trên $[0, 1]$ với $y(0) = 0$ và $y'(1) = 0$.
3. Chứng minh rằng $y'' = 1$ với $y'(0) = y'(1) = 0$ không có nghiệm, và giải thích điều này bằng @thm:bvp-alternative.
:::

::: exercise exr:bvp-which {level=1}
Với mỗi bài toán, xác định xem nó không có nghiệm, có đúng một nghiệm hay có vô số nghiệm, và tìm các nghiệm.

1. $y'' + y = 0$ trên $[0, \pi]$ với $y(0) = 0$ và $y'(\pi) = 1$.
2. $y'' + y = 0$ trên $[0, \pi]$ với $y'(0) = 0$ và $y'(\pi) = 1$.
3. $y'' + y = 0$ trên $[0, \frac{\pi}{2}]$ với $y(0) = 1$ và $y(\frac{\pi}{2}) = 0$.
4. $y'' + 4y = 0$ trên $[0, \pi]$ với $y(0) = y(\pi) = 0$.
:::

::: exercise exr:bvp-neumann {level=1}
Xét $-y'' = \lambda y$ trên $[0, \pi]$ với $y'(0) = y'(\pi) = 0$.

1. Với $\lambda = -\mu^2 < 0$, viết các nghiệm bằng $\cosh$ và $\sinh$, và chứng minh trực tiếp rằng chỉ $y = 0$ thỏa các điều kiện.
2. Tìm các trị riêng và hàm riêng, và so sánh với @prop:bvp-dirichlet-eigen.
:::

::: exercise exr:bvp-cable {level=1}
1. Chứng minh rằng $y = \frac1k \cosh\big( k (t - t_0) \big) + c$ là nghiệm của phương trình $y'' = k \sqrt{1 + y'^2}$ của dây cáp treo với mọi $t_0$ và $c$.
2. Tìm đường dây xích với $k = 1$ đi qua các điểm $(-1, 2)$ và $(1, 2)$, và điểm thấp nhất của nó.
3. Bây giờ các cột có độ cao khác nhau, $y(-1) = 0$ và $y(1) = 1$, với $k = 1$. Viết hai phương trình cho $t_0$ và $c$, và giải chúng bằng phương pháp số.
:::

::: exercise exr:bvp-green-mixed {level=2}
Xét $-y'' = g$ trên $[0, 1]$ với $y(0) = 0$ và $y'(1) = 0$.

1. Chứng minh rằng bài toán thuần nhất chỉ có nghiệm $0$.
2. Tìm $u$ và $v$ như trong @thm:bvp-green, và chứng minh rằng hàm Green của $-y''$ với các điều kiện này là $G(t, s) = \min(t, s)$.
3. Dùng nó để giải bài toán với $g = 1$, và đối chiếu kết quả với @exr:bvp-simple.
:::

::: exercise exr:bvp-green-helmholtz {level=2}
Xét $-y'' + y = g$ trên $[0, 1]$ với $y(0) = y(1) = 0$.

1. Chứng minh rằng hàm Green của nó là
$$ G(t, s) = \frac{\sinh\big( \min(t, s) \big) \, \sinh\big( 1 - \max(t, s) \big)}{\sinh 1} . $$
2. Kiểm tra rằng $G \ge 0$, như @prop:bvp-green-sign dự đoán, và rằng $G$ đối xứng.
3. Giải bài toán với $g = 1$, và chứng minh rằng nghiệm là $1 - \frac{\cosh(t - \frac12)}{\cosh \frac12}$.
:::

::: exercise exr:bvp-shooting-linear {level=2}
Xét $y'' = -y + t$ trên $[0, 1]$ với $y(0) = 0$ và $y(1) = 2$.

1. Tìm $y(t; m)$ ở dạng đóng và hàm $F(m)$ của @eq:bvp-miss.
2. Chứng minh rằng hệ số góc của nghiệm là $m = 1 + \frac{1}{\sin 1} = 2.18840$.
3. Thực hiện một bước cát tuyến từ $m_0 = 0$ và $m_1 = 1$, và giải thích bằng @prop:bvp-shooting tại sao nó cho đúng hệ số góc chính xác.
:::

::: exercise exr:bvp-tridiagonal-small {level=2}
Xét $-y'' = t$ trên $[0, 1]$ với $y(0) = y(1) = 0$, và lưới với $h = \frac14$.

1. Viết ba phương trình @eq:bvp-scheme, và giải chúng bằng tay theo @alg:bvp-tridiagonal. Cho các phần tử trụ $m_1$, $m_2$, $m_3$.
2. Tìm nghiệm chính xác, và chứng minh rằng các giá trị tính được là chính xác tại các điểm lưới. Giải thích điều này bằng chứng minh của @thm:bvp-finite-difference.
:::

::: exercise exr:bvp-solvability {level=2}
Xét $y'' + y = g$ trên $[0, \pi]$ với $y(0) = y(\pi) = 0$.

1. Với $g = \sin 2t$, kiểm tra điều kiện của @prop:bvp-solvability, và chứng minh rằng các nghiệm là $-\frac13 \sin 2t + c \sin t$.
2. Với $g = \sin t$, chứng minh rằng không có nghiệm.
3. Với $g = t - \frac{\pi}{2}$, xác định xem có nghiệm không, và tìm một nghiệm nếu có.
:::

::: exercise exr:bvp-compute {level=2 compute=true}
1. Lập trình @alg:bvp-shooting với bộ giải Runge-Kutta của riêng bạn, hoặc dùng gói Go `bvp`. Tính $F(m)$ với $y'' = \frac32 y^2$, $y(0) = 4$, $y(1) = 1$ với $m$ từ $-50$ tới $0$ theo bước $1$, xác định các chỗ đổi dấu, và tìm cả hai hệ số góc tới $8$ chữ số. Đối chiếu hệ số góc thứ nhất với nghiệm chính xác $4/(1 + t)^2$.
2. Giải $-y'' + y = 1$ trên $[0, 1]$ với $y(0) = y(1) = 0$ bằng @alg:bvp-tridiagonal với $n = 10, 20, 40, 80$. So sánh với nghiệm chính xác của @exr:bvp-green-helmholtz, và kiểm tra rằng sai số giảm khoảng $4$ lần khi $n$ tăng gấp đôi và luôn nằm dưới cận của @thm:bvp-finite-difference.
3. Giải cùng bài toán đó bằng phương pháp bắn, và so sánh hai phương pháp tại $t = \frac12$.
:::

::: exercise exr:bvp-lean {level=2 lean=true}
Tại $t = \frac12$, cái lều $G_0(\frac12, s)$ của @eq:bvp-green-tent bằng $\frac{s}{2}$ với $s \le \frac12$ và $\frac{1 - s}{2}$ với $s \ge \frac12$, và nghiệm của $-y'' = 1$ với các giá trị đầu mút bằng không có $y(\frac12) = \frac18$. Chứng minh trong Lean rằng
$$ \int_0^{1/2} \frac{s}{2} \, ds + \int_{1/2}^1 \frac{1 - s}{2} \, ds = \frac18 , $$
với các tích phân được viết bằng `intervalIntegral`.
:::

::: lean exr:bvp-lean
:::

::: exercise exr:bvp-periodic {level=3}
Xét $y'' + y = g$ trên $[0, 2\pi]$ với các điều kiện tuần hoàn $y(0) = y(2\pi)$, $y'(0) = y'(2\pi)$.

1. Chứng minh rằng bài toán thuần nhất có một không gian nghiệm có số chiều $2$.
2. Chứng minh rằng bài toán có nghiệm khi và chỉ khi $\int_0^{2\pi} g(t) \cos t \, dt = 0$ và $\int_0^{2\pi} g(t) \sin t \, dt = 0$. Dùng nghiệm $y_p(t) = \int_0^t \sin(t - s) g(s) \, ds$ với $y_p(0) = y_p'(0) = 0$.
3. Tìm mọi nghiệm với $g = \cos 2t$.
:::

::: exercise exr:bvp-maximum-q {level=3}
1. Chứng minh rằng $y = \sin t$ thỏa $y'' + q y \ge 0$ trên $[0, \pi]$ với $q = 1$ và có một cực đại bên trong, nên @thm:bvp-maximum không mở rộng được cho $q > 0$.
2. Cho $\omega = \frac32$. Chứng minh rằng $y = \frac{1}{\omega^2} \Big( \frac{\cos\big( \omega (t - \frac{\pi}{2}) \big)}{\cos \frac{\omega \pi}{2}} - 1 \Big)$ là nghiệm của $-y'' - \omega^2 y = 1$ trên $[0, \pi]$ với $y(0) = y(\pi) = 0$, và rằng $y(\frac{\pi}{2}) < 0$.
3. Bước nào của chứng minh @prop:bvp-green-sign thất bại với $q = -\omega^2$?
:::

::: exercise exr:bvp-monotone {level=3}
Cho $f$ liên tục trên $[a, b] \times \mathbb{R}$ và không giảm theo $y$ với mỗi $t$.

1. Chứng minh rằng $y'' = f(t, y)$ với $y(a) = \alpha$, $y(b) = \beta$ có nhiều nhất một nghiệm, trên mọi khoảng $[a, b]$.
2. Áp dụng điều này cho $y'' = y^3$ và cho $y'' = 2 \arctan y$.
3. Phương trình $y'' = \frac32 y^2$ của @fig:bvp-opening có hai nghiệm với cùng các giá trị đầu mút. Chỉ ra chỗ lập luận của phần thứ nhất thất bại với chúng.
:::

::: exercise exr:bvp-green-trace {level=3}
Cho $G_0$ là nhân @eq:bvp-green-tent.

1. Tính $\int_0^1 G_0(t, t) \, dt$.
2. Dùng @eq:bvp-green-eigen để chứng minh rằng các hệ số sin của $s \mapsto G_0(t, s)$ là $\frac{2 \sin n\pi t}{n^2 \pi^2}$.
3. Giả sử, như Chương 8 chứng minh, rằng $G_0(t, s) = \sum_{n \ge 1} \frac{2 \sin (n\pi t) \sin (n\pi s)}{n^2 \pi^2}$ với sự hội tụ đều trên hình vuông. Đặt $s = t$, lấy tích phân, và kết luận rằng $\sum_{n \ge 1} \frac{1}{n^2} = \frac{\pi^2}{6}$.
:::

::: exercise exr:bvp-fourier-tent {level=3}
1. Tính các hệ số $b_n$ của @ex:bvp-sine-series bằng hai lần lấy tích phân từng phần.
2. Giả sử, như Chương 8 chứng minh, rằng chuỗi sin của $t(1 - t)$ hội tụ tới $t(1 - t)$. Đặt $t = \frac12$ và chứng minh rằng
$$ 1 - \frac{1}{3^3} + \frac{1}{5^3} - \frac{1}{7^3} + \cdots = \frac{\pi^3}{32} . $$
3. Tính tổng của $10$ số hạng đầu tiên của chuỗi này, và so sánh với $\frac{\pi^3}{32}$.
:::

::: exercise exr:bvp-green-paper {level=4 source=green1828}
Tiểu luận năm 1828 của Green [@green1828] giải bài toán tìm thế $V$ bên trong một mặt kín khi biết các giá trị $\bar V$ của $V$ trên mặt. Trong Mục 5, ông đưa vào một hàm $U$ triệt tiêu trên mặt và có dáng điệu như $1/r$ gần một điểm $p$ bên trong, trong đó $r$ là khoảng cách tới $p$. Ông thu được $V$ tại $p$ dưới dạng một tích phân của $\bar V$ với đạo hàm theo pháp tuyến của $U$ trên mặt.

1. Đọc Mục 5, và giải thích $U$ là gì theo ngôn ngữ của một vật dẫn nối đất và một điện tích đơn vị tại $p$.
2. Trong một chiều, cho $-y'' = g$ trên $[0, 1]$ với $y(0) = \alpha$, $y(1) = \beta$. Áp dụng tích phân của đồng nhất thức Lagrange @eq:bvp-lagrange với $z = G_0(\cdot, s)$ trên $[0, s]$ và trên $[s, 1]$, và chứng minh rằng
$$ y(s) = \int_0^1 G_0(t, s) \, g(t) \, dt + \alpha \, \partial_t G_0(0, s) - \beta \, \partial_t G_0(1, s) = \int_0^1 G_0(t, s) \, g(t) \, dt + \alpha (1 - s) + \beta s . $$
3. Ghép các phần của công thức này với các phần của công thức Green: đối tượng nào đóng vai trò của $U$, và đối tượng nào đóng vai trò đạo hàm theo pháp tuyến của nó trên mặt?
:::

::: exercise exr:bvp-bratu-paper {level=4 source=bratu1914}
Bratu xử lý bài toán @eq:bvp-bratu trong các Mục 27 đến 31 của [@bratu1914], theo một phương pháp của Picard.

1. Chứng minh rằng @eq:bvp-bratu-solution là nghiệm của $u'' + \lambda e^u = 0$ với $u(0) = u(1) = 0$ khi $\theta = \sqrt{2\lambda} \cosh \frac{\theta}{4}$.
2. Chứng minh rằng đường thẳng và đường cong trong phương trình thứ hai tiếp xúc nhau khi $x \tanh x = 1$ với $x = \frac{\theta}{4}$. Giải phương trình này bằng phương pháp số, và chứng minh rằng $\lambda_c = 3.5138$.
3. Bratu phát biểu rằng có hai nghiệm khi $\lambda$ nhỏ hơn $(1.8745 \ldots)^2 / b^2$ trên một khoảng độ dài $b$, một nghiệm tại giá trị này và không có nghiệm nào khi lớn hơn. So sánh với phần thứ hai khi $b = 1$, và giải thích thừa số $1/b^2$ bằng một phép đổi biến $t = b \tau$.
4. Giải bài toán với $\lambda = 1$ bằng sai phân hữu hạn và phương pháp Newton, từ hai điểm xuất phát $y = 0$ và $y = 4 \sin \pi t$, và so sánh $u(\frac12)$ với bảng của @sec:bvp-nonlinear.
:::
