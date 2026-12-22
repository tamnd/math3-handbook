---
title: "Lời giải"
source: content/N9-partial-differential-equations/09-hamilton-jacobi-equation/solutions.md
source_hash: "555608ca"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:phj-opening
1. Trên đường thẳng $x_1 = 0$, nơi cả hai điểm đều gần nhất, và tại hai điểm của $K$. Tại một điểm của $K$, hàm số là $|x - y|$, hàm này không có đạo hàm tại $x = y$.
2. Ta có $u(x) = \frac{x_2}{2}$. Khi đó $|\nabla u| = \frac12 = \frac1c$.
:::

::: answer chk:phj-characteristics
1. Ở đây $F = p_1 + p_2^2$. Vậy $x_1' = 1$, $x_2' = 2p_2$, $z' = p_1 + 2p_2^2$, và $p_1' = p_2' = 0$. Trên một dải, $z' = p_2^2$.
2. Với $u(x, 0) = x$, ta cần $q_1 = 1$ và $q_1^2 + q_2^2 = 4$, nên $q = (1, \sqrt3)$ hoặc $q = (1, -\sqrt3)$. Với $u(x, 0) = 3x$, ta sẽ cần $q_1 = 3$ và $q_2^2 = -5$, nên không có độ dốc nào và không có nghiệm.
:::

::: answer chk:phj-envelopes
1. Điều kiện là $x - \frac{1}{a^2} = 0$, nên $a = x^{-1/2}$ và $u = 2\sqrt x$. Hàm này giải $u = xu' + \frac{1}{u'}$.
2. Điều kiện là $x - at = 0$, nên $a = \frac xt$ và $u = \frac{x^2}{t} - \frac{x^2}{2t} = \frac{x^2}{2t}$.
:::

::: answer chk:phj-eikonal
1. Pháp tuyến bên trái hướng về tâm, và $\kappa = 1$. Mọi tiêu điểm đều nằm ở tâm.
2. Ta cần $\sin \theta_2 = 2 \sin \theta_1 < 1$, nên $|\theta_1| < 30^\circ$.
:::

::: answer chk:phj-hamilton
1. Ta có $x' = p$ và $p' = -1$. Vậy $p = p_0 - t$ và $x = x_0 + p_0t - \frac{t^2}{2}$, đó là chuyển động của một vật rơi.
2. Với mọi thời gian. Ở đây $H' \circ g' = g'$ không giảm, nên các đường thẳng @eq:phj-lines tách xa nhau, và thời điểm $T$ của @thm:pfo-breaking là vô hạn.
:::

::: answer chk:phj-duality
1. Ta có $L(q) = \max_p \big( p \cdot (q - b) - \frac12 |p|^2 \big) = \frac12 |q - b|^2$.
2. Với $q > 0$, cực đại đạt tại $p = \log q$, và $L(q) = q \log q - q$. Với $q < 0$ thì $pq - e^p \to \infty$ khi $p \to -\infty$. Với $q = 0$, cận trên đúng $0$ không đạt được. Hàm $e^p$ không siêu tuyến tính khi $p \to -\infty$.
:::

::: answer chk:phj-hopf-lax
1. Ta có $L(q) - K|q| = |q| \big( \frac12 |q| - K \big) > 0 = L(0)$ với $|q| > 2K$.
2. Với $q = \frac{x - y}{t}$, ta có $u = \min_q \big( tL(q) + b \cdot x - tb \cdot q \big) = b \cdot x - t \max_q (b \cdot q - L(q)) = b \cdot x - tH(b)$. Các đường đặc trưng @eq:phj-lines có độ dốc $b$ với mọi $\xi$ và cho $u = b \cdot \xi + t(b \cdot DH(b) - H(b)) = b \cdot x - tH(b)$.
:::

::: answer chk:phj-uniqueness
1. Cả hai đều nửa lõm. Một cực tiểu của các hàm tuyến tính có hằng số $0$, vì vế trái của @eq:phj-semiconcave không vượt quá $0$. Với $\cos x$, đạo hàm cấp hai không vượt quá $1$, nên $C = 1$ dùng được.
2. Tại các điểm $(0, t)$ với $t > 0$. Ở đó vế trái bằng $2|z|$ với $z$ nhỏ. Tại $|x| = \frac t2$, điểm gãy hướng lên.
:::

::: answer chk:phj-computing
1. Ta có $U = \frac12 \sqrt2 = 0.7071$. Đây là khoảng cách tới đường thẳng đi qua hai điểm kề có giá trị $0$.
2. Nó bắt đầu tại $-\infty$, và mỗi giao điểm là một số hữu hạn. Vậy giao điểm luôn nằm bên phải vị trí nơi nó bắt đầu.
:::

## Bài tập

::: solution exr:phj-square-hamiltonian
Ở đây $H(p) = p^2$ và $H'(p) = 2p$. Theo @eq:phj-lines, đường đặc trưng xuất phát từ $\xi$ là $x = \xi + 2pt$ với $p = g'(\xi)$, và $u = g(\xi) + t(2p^2 - p^2) = g(\xi) + p^2t$. Với $g = x^2$, ta có $p = 2\xi$ và $x = \xi(1 + 4t)$, nên
$$ u = \xi^2 + 4\xi^2t = \xi^2(1 + 4t) = \frac{x^2}{1 + 4t} . $$
Kiểm tra: $u_t = -\frac{4x^2}{(1 + 4t)^2}$ và $(u_x)^2 = \frac{4x^2}{(1 + 4t)^2}$.
:::

::: solution exr:phj-quartic
Hàm $pq - \frac{p^4}{4}$ lớn nhất tại $p^3 = q$. Vậy $L(q) = q^{4/3} - \frac14 q^{4/3} = \frac34 |q|^{4/3}$. Đây là @ex:phj-powers với $a = 4$ và $b = \frac43$. Với cực đại thứ hai, hàm $pq - \frac34 |q|^{4/3}$ lõm theo $q$ với đạo hàm $p - q^{1/3}$, trong đó căn có cùng dấu với $q$. Đạo hàm này bằng $0$ tại $q = p^3$, và giá trị là $p^4 - \frac34 p^4 = \frac{p^4}{4} = H(p)$.
:::

::: solution exr:phj-outside-disc
Độ dốc trên đường tròn vuông góc với nó và có độ dài $1$, nên tại điểm $y$ độ dốc bằng $y$ hoặc $-y$. Các đường đặc trưng là các đường thẳng $x = (1 + s)y$ hoặc $x = (1 - s)y$ với $u = s$. Điều này cho $u = |x| - 1$ hoặc $u = 1 - |x|$. Có đúng hai nghiệm lớp $C^2$ trên $|x| \ge 1$. Thật vậy, hàm $\nabla u(y) \cdot y$ liên tục trên đường tròn và chỉ nhận các giá trị $1$ và $-1$, nên nó có một dấu. Khi đó @prop:phj-characteristics xác định $u$ trên mỗi tia, vì đường đặc trưng với độ dốc $\pm y$ chính là tia này, với $s$ dương hoặc âm, và nó nằm lại trong miền.
:::

::: solution exr:phj-parabola-data
Ta cực tiểu hóa $\frac{(x - y)^2}{2t} + y^2$ theo $y$. Đạo hàm là $\frac{y - x}{t} + 2y$, bằng $0$ tại $y = \frac{x}{1 + 2t}$. Khi đó $x - y = \frac{2tx}{1 + 2t}$ và
$$ u = \frac{2tx^2}{(1 + 2t)^2} + \frac{x^2}{(1 + 2t)^2} = \frac{x^2}{1 + 2t} . $$
Kiểm tra: $u_t = -\frac{2x^2}{(1 + 2t)^2}$ và $\frac12 (u_x)^2 = \frac12 \cdot \frac{4x^2}{(1 + 2t)^2}$. Cực tiểu tồn tại vì hàm số dần tới $\infty$ khi $|y|$ tăng. Điều kiện Lipschitz chỉ được dùng để chặn miền chứa các điểm cực tiểu.
:::

::: solution exr:phj-exponential
Trên trục, $u = 1$ và $u_x = 0$, nên $u_y = 1$ hoặc $u_y = -1$. Theo @thm:phj-local, mỗi lựa chọn cho một nghiệm gần một điểm của trục. Hàm $v = \log u$ xác định gần trục, vì ở đó $u > 0$, và $\nabla v = \frac{\nabla u}{u}$. Vậy $|\nabla v| = 1$ và $v = 0$ trên trục. Các nghiệm là $v = \pm y$, và $u = e^y$ hoặc $u = e^{-y}$. Có hai nghiệm.
:::

::: solution exr:phj-clairaut-plane
1. Gradient của mặt phẳng là $(a, b)$, và $xa + yb + f(a, b)$ chính là $u$.
2. Điều kiện @eq:phj-envelope là $(x, y) = -\nabla f(a, b)$. Với $f$ thứ nhất, điều kiện này cho $(a, b) = (x, y)$ và $u = x^2 + y^2 - \frac12 (x^2 + y^2) = \frac12 (x^2 + y^2)$. Với $f$ thứ hai, đặt $w = \sqrt{1 + a^2 + b^2}$. Khi đó $(x, y) = -\frac{(a, b)}{w}$, nên $1 - x^2 - y^2 = \frac{1}{w^2}$, và
$$ u = -\frac{a^2 + b^2}{w} + w = \frac1w = \sqrt{1 - x^2 - y^2} . $$
Các mặt phẳng là các mặt phẳng tiếp xúc của nửa trên của mặt cầu đơn vị.
:::

::: solution exr:phj-smooth-duality
Với $q$ cố định, hàm $p \cdot q - H(p)$ liên tục và dần tới $-\infty$ khi $|p| \to \infty$, nên nó có một điểm cực đại $p$. Tại đó $DH(p) = q$. Vậy $DH$ là toàn ánh. Nó là đơn ánh, vì với $p \ne r$
$$ (DH(p) - DH(r)) \cdot (p - r) = \int_0^1 (p - r) \cdot D^2H(r + s(p - r))(p - r) \, ds > 0 . $$
Ma trận $D^2H$ khả nghịch, nên ánh xạ ngược $P$ thuộc lớp $C^1$ (@thm:inverse-function). Bây giờ $L(q) = P(q) \cdot q - H(P(q))$. Ta lấy đạo hàm:
$$ L_{q_i} = P_i + \sum_k \big( q_k - H_{p_k}(P) \big) \frac{\partial P_k}{\partial q_i} = P_i , $$
vì $DH(P(q)) = q$. Vậy $DL = P$, $L$ thuộc lớp $C^2$, và $D^2L(q) = D^2H(P(q))^{-1}$, ma trận này lại xác định dương. Vậy $L$ lồi. Nó siêu tuyến tính, vì $L(q) \ge M|q| - \max_{|p| = M} H(p)$ với mỗi $M > 0$. Do đó $p \cdot q - L(q)$ có một cực đại theo $q$ với $p$ cố định. Tại đó $p = DL(q) = P(q)$, nên $q = DH(p)$, và giá trị là $p \cdot q - (p \cdot q - H(p)) = H(p)$. Phần 2 đúng với $q = DH(p)$ (@prop:ext-convex-tangent), vì $H$ lồi.
:::

::: solution exr:phj-ellipse
Đặt $\gamma = (a\cos\theta, b\sin\theta)$ và $w = \sqrt{a^2\sin^2\theta + b^2\cos^2\theta}$, độ dài của $\gamma'$. Pháp tuyến đơn vị hướng vào trong là $-\frac1w (b\cos\theta, a\sin\theta)$, và độ cong là $\frac{ab}{w^3}$. Vậy tiêu điểm là
$$ \gamma - \frac{w^2}{ab}(b\cos\theta, a\sin\theta) = \Big( \frac{a^2 - w^2}{a}\cos\theta , \; \frac{b^2 - w^2}{b}\sin\theta \Big) = \Big( \frac{a^2 - b^2}{a}\cos^3\theta , \; -\frac{a^2 - b^2}{b}\sin^3\theta \Big) . $$
Nó thỏa mãn $(aX)^{2/3} + (bY)^{2/3} = (a^2 - b^2)^{2/3}$. Khoảng cách tới đường cong dọc theo pháp tuyến là $\frac{w^3}{ab}$. Khoảng cách này nhỏ nhất tại nơi $\sin\theta = 0$, với giá trị $\frac{b^2}{a}$. Vậy các tiêu điểm đầu tiên là $\big( {\pm\frac{a^2 - b^2}{a}}, 0 \big)$. Với $a = 2$ và $b = 1$, khoảng cách là $\frac12$, và các điểm là $(\pm\frac32, 0)$, hai đầu mút của đoạn thẳng tô đậm.
:::

::: solution exr:phj-lipschitz-slope
1. Với mỗi $y$, giá trị $tL(\frac{x - y}{t}) + g(y)$ không vượt quá giá trị ứng với $g_1$. Vậy các cực tiểu có cùng thứ tự.
2. Đặt $r = |x - y| > 0$ và $y' = y + \lambda(x - y)$ với $0 < \lambda < 1$. Khi đó $|x - y'| = (1 - \lambda)r$ và $g(y') \le g(y) + K\lambda r$. Vì $y$ là một điểm cực tiểu nên
$$ \frac{r^2}{2t} + g(y) \le \frac{(1 - \lambda)^2r^2}{2t} + g(y) + K\lambda r . $$
Vậy $(2\lambda - \lambda^2)\frac{r^2}{2t} \le K\lambda r$. Ta chia cho $\lambda r$ và cho $\lambda \to 0$. Điều này cho $\frac rt \le K$.
:::

::: solution exr:phj-steps
1. Với $m = 1$, đây là định nghĩa. Giả sử khẳng định đúng với $m - 1$ bước. Theo @eq:phj-steps với $s = t - \frac tm$, ta được $u(x, t) = \min_{y_{m-1}} \big\{ \frac tm L\big( \frac mt (x - y_{m-1}) \big) + u(y_{m-1}, s) \big\}$. Thay $u(y_{m-1}, s)$ bằng công thức với $m - 1$ bước, mỗi bước có độ dài $\frac{s}{m - 1} = \frac tm$.
2. Với một bước, $u(0, 1) = \min_y \{ (y^2 - 1)^2 + 2|y| \}$. Với $r = |y| \le 1$, giá trị là $1 + 2r(1 - r) + r^4 \ge 1$, và với $r \ge 1$ thì giá trị ít nhất là $2$. Vậy $u(0, 1) = 1$, đạt tại $y = 0$. Với hai bước, ta đi từ $y_0 = 0$ tới $y_1 = \frac12$ rồi quay về $0$. Các vận tốc là $1$ và $-1$, với $L = 0$, và $g(0) = 0$. Vậy giá trị là $0$, và nó không thể nhỏ hơn, vì $L$ và $g$ không âm. Vận tốc trung bình của đường đi này là $0$, và $L(0) = 1 > \frac12 L(1) + \frac12 L(-1)$. Với một $L$ lồi, việc quay đầu không bao giờ có lợi.
:::

::: solution exr:phj-stability
Đặt $c = \sup |g - g_1|$, và giả sử nó hữu hạn. Khi đó $g \le g_1 + c$. Công thức với $g_1 + c$ cho $v + c$. Theo phần 1 của @exr:phj-lipschitz-slope, mà chứng minh của nó dùng được cho mọi $H$ ở đây, ta có $u \le v + c$. Ta đổi vai trò của $g$ và $g_1$ và được $|u - v| \le c$.

Cho $H$ thuộc lớp $C^2$ và lồi đều. Dữ kiện là các hàm Lipschitz bị chặn $g$ với khoảng cách $\sup |g - g_1|$. Các nghiệm là các hàm Lipschitz bị chặn tại $t = 0$ và có các tính chất 2 và 3 của @thm:phj-unique. Khoảng cách giữa chúng là $\sup |u - v|$ trên $\mathbb{R}^n \times [0, \infty)$, hữu hạn nhờ chặn trên. Với mỗi $g$ có đúng một nghiệm, và nhờ chặn trên, nghiệm phụ thuộc liên tục vào $g$.
:::

::: solution exr:phj-semiconcave-data
Cho $y$ là một điểm cực tiểu của $u(x, t)$. Với $x + z$, ta dùng $y + z$, và với $x - z$, ta dùng $y - z$. Cả ba vận tốc đều bằng $\frac{x - y}{t}$, nên các số hạng chứa $L$ triệt tiêu nhau:
$$ u(x + z, t) - 2u(x, t) + u(x - z, t) \le g(y + z) - 2g(y) + g(y - z) \le C|z|^2 . $$
Không cần một chặn trên nào cho $L$, nên $H$ không cần lồi đều. Trong @prop:phj-semiconcave, cả ba đường đi đều bắt đầu tại cùng một $y$, và tính lồi của $H$ cho chặn trên.
:::

::: solution exr:phj-oscillator
Các phương trình là $x' = p$ và $p' = -x$. Với $x(0) = \xi$ và $p(0) = g'(\xi) = 0$, ta được $x = \xi\cos t$ và $p = -\xi\sin t$. Giá trị thỏa mãn $z' = p^2 - H = \frac12 (p^2 - x^2) = -\frac12 \xi^2\cos 2t$, nên $z = -\frac14 \xi^2\sin 2t = -\frac12 \xi^2\sin t\cos t$. Với $\xi = \frac{x}{\cos t}$, điều này là
$$ u(x, t) = -\tfrac12 x^2\tan t . $$
Kiểm tra: $u_t = -\frac{x^2}{2\cos^2 t}$ và $\frac12 (u_x^2 + x^2) = \frac12 x^2(\tan^2 t + 1) = \frac{x^2}{2\cos^2 t}$. Tại $t = \frac\pi2$, mọi đường đặc trưng gặp nhau tại $x = 0$, và $u(x, t) \to -\infty$ với mỗi $x \ne 0$. Nghiệm trơn kết thúc với mọi $x$ tại cùng một thời điểm.
:::

::: solution exr:phj-many-solutions
1. Ta lấy $u_m(x, t) = \min(0, m|x| - m^2t)$. Tại nơi hàm này âm và $x \ne 0$, ta có $u_t = -m^2$ và $u_x = \pm m$. Tại nơi $|x| > mt$, hàm bằng $0$. Các điểm còn lại nằm trên ba nửa đường thẳng. Hàm này Lipschitz với $u_m(x, 0) = 0$.
2. Hầu khắp nơi ta có $u_t = -(u_x)^2 \le 0$. Theo định lý Fubini, với hầu hết mọi $x$, điều này đúng với hầu hết mọi $t$. Với một $x$ như vậy, hàm Lipschitz $u(x, \cdot)$ là tích phân của đạo hàm của nó (@thm:ldiff-ftc), nên $u(x, t) \le u(x, 0) = 0$. Các $x$ này trù mật và $u$ liên tục, nên $u \le 0$ tại mọi nơi.
:::

::: solution exr:phj-hamilton1828
1. Nếu $\nu = \nabla V$ với $V \in C^2$ thì $D\nu = D^2V$ đối xứng. Nếu $D\nu$ đối xứng thì $\nu$ là một trường đóng trên một hình cầu, và @thm:poincare-lemma cho một thế vị $V$. Thế vị này thuộc lớp $C^2$, vì gradient của nó thuộc lớp $C^1$. Khi đó $|\nabla V| = |\nu| = 1$. Theo @prop:phj-characteristics với $F = \frac12 (|p|^2 - 1)$, các đường đặc trưng thỏa mãn $x' = p$ và $p' = 0$. Vậy chúng là các đường thẳng theo hướng $\nu(x)$, và $\nu$ không đổi dọc theo mỗi đường.
2. Cho $w(x) \in S$ là điểm phản xạ của tia đi tới $x$. Ta giả sử $w$ thuộc lớp $C^1$. Khi đó $V(x) = |w - O| + |x - w|$, với $e = \frac{w - O}{|w - O|}$ và $e' = \frac{x - w}{|x - w|}$. Với một vectơ $h$, đặt $\dot w = Dw(x)h$, vectơ này tiếp xúc với $S$. Đạo hàm của $V$ theo hướng $h$ là
$$ e \cdot \dot w + e' \cdot (h - \dot w) = e' \cdot h + (e - e') \cdot \dot w = e' \cdot h , $$
vì $e - e'$ vuông góc với $S$. Vậy $\nabla V = e'$.
3. Phát biểu cần tìm là các tia phản xạ cắt các mặt $V = \text{hằng số}$ theo góc vuông. Hãy so sánh cách Hamilton suy ra nó với phần 2.
:::

::: solution exr:phj-hopf1965
1. Gradient theo $x$ là $p$ và đạo hàm theo $t$ là $-H(p)$.
2. Với mọi $y$ và $p$, ta có $tL(\frac{x - y}{t}) \ge p \cdot (x - y) - tH(p)$ và $g(y) \ge p \cdot y - G(p)$. Tổng là $\ge p \cdot x - G(p) - tH(p)$. Vậy giá trị Hopf-Lax ít nhất bằng vế phải với mỗi $p$. Bây giờ cho $y$ là một điểm cực tiểu, $q = \frac{x - y}{t}$ và $p = \nabla g(y)$. Vì $g$ lồi nên $g(r) \ge g(y) + p \cdot (r - y)$ với mọi $r$, do đó $G(p) = p \cdot y - g(y)$. Ta khẳng định rằng $L(q) + H(p) = p \cdot q$. Cho $q'$ là một vectơ và cho $0 < \lambda < 1$. Với điểm $y - \lambda t(q' - q)$, vận tốc là $q + \lambda(q' - q)$. Cực tiểu tại $y$ và tính lồi của $L$ cho
$$ \lambda t \big( L(q') - L(q) \big) \ge tL(q + \lambda(q' - q)) - tL(q) \ge g(y) - g\big( y - \lambda t(q' - q) \big) . $$
Ta chia cho $\lambda t$ và cho $\lambda \to 0$: $L(q') - L(q) \ge p \cdot (q' - q)$. Vậy $p \cdot q - L(q)$ là cực đại của $p \cdot q' - L(q')$, tức là $H(p)$. Với $p$ này, cả hai bất đẳng thức đều trở thành đẳng thức.
3. Điểm cần tìm là công thức cho một nghiệm tại hầu hết mọi điểm, mặc dù $H$ không lồi. Bước chính rất ngắn. Cho $u$ khả vi tại $(x, t)$, và cho $p$ là một điểm cực đại ở đó. Hàm $p \cdot x' - G(p) - t'H(p)$ không vượt quá $u(x', t')$, với dấu bằng tại $(x, t)$. Vậy cả hai có cùng các đạo hàm tại đó, tức là $\nabla u = p$ và $u_t = -H(p)$.
:::

::: solution exr:phj-points
Chương trình `Distance` trong `examples/N9/hopflax/hopflax.go` cho các số sau.

| $h$ | sai số lớn nhất | sai số chia cho $h \lvert\log h\rvert$ | số vòng |
| --- | --- | --- | --- |
| $\frac{1}{20}$ | $0.0341$ | $0.228$ | $3$ |
| $\frac{1}{40}$ | $0.0221$ | $0.239$ | $3$ |
| $\frac{1}{80}$ | $0.0136$ | $0.249$ | $3$ |
| $\frac{1}{160}$ | $0.0082$ | $0.258$ | $3$ |

Sai số lớn hơn một bội của $h$ một chút, giống như với một nguồn. Số vòng không tăng, và vòng cuối cùng chỉ xác nhận rằng không có gì thay đổi. Sai số lớn nhất ở cạnh dưới gần $x_1 = 0.54$, xa các nguồn và gần đường thẳng mà trên đó hai nguồn có cùng khoảng cách.
:::

::: solution exr:phj-lean
Bình phương chuẩn của $p - q$ không âm, và `norm_sub_sq_real` khai triển nó.

```lean
import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith

theorem young_half {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (p q : E) : inner ℝ p q ≤ ‖p‖ ^ 2 / 2 + ‖q‖ ^ 2 / 2 := by
  have h := norm_sub_sq_real p q
  linarith [sq_nonneg ‖p - q‖]
```
:::
