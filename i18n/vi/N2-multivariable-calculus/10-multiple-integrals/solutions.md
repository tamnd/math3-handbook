---
title: Lời giải
source: content/N2-multivariable-calculus/10-multiple-integrals/solutions.md
source_hash: "affc5937"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mult-boxes
1. Bốn hộp con là $[0, \tfrac12] \times [0, 1]$, $[\tfrac12, 1] \times [0, 1]$, $[0, \tfrac12] \times [1, 2]$ và $[\tfrac12, 1] \times [1, 2]$, mỗi hộp có diện tích $\tfrac12$. Hàm tăng theo $x$ và theo $y$, nên giá trị nhỏ nhất của nó trên một hộp con đạt tại đỉnh dưới bên trái và giá trị lớn nhất đạt tại đỉnh trên bên phải. Các giá trị nhỏ nhất là $0, \tfrac12, 1, \tfrac32$, nên $L(f, P) = \tfrac12 \cdot 3 = \tfrac32$. Các giá trị lớn nhất là $\tfrac32, 2, \tfrac52, 3$, nên $U(f, P) = \tfrac12 \cdot 9 = \tfrac92$. Tích phân, bằng 3, nằm giữa hai số đó.
2. Với mỗi phân hoạch $P$ của $Q$, mỗi $m_R$ và mỗi $M_R$ đều bằng $c$, nên $L(c, P) = U(c, P) = c \sum_R v(R) = c \, v(Q)$ theo @lem:mult-volume-sum. Vậy tích phân dưới và tích phân trên đều bằng $c \, v(Q)$.
:::

::: answer chk:mult-continuous
1. Đặt $\eta = f(\mathbf{a})/2 > 0$. Do tính liên tục, có một hộp $R \subseteq Q$ với $v(R) > 0$ chứa $\mathbf{a}$, trên đó $f \ge \eta$. Lấy một phân hoạch $P$ của $Q$ có $R$ là một trong các hộp con. Khi đó $\int_Q f \ge L(f, P) \ge \eta \, v(R) > 0$, vì $f \ge 0$ trên các hộp con khác.
2. Trên một hộp con có đường kính $\delta$, giá trị lớn nhất và giá trị nhỏ nhất của $f$ chênh nhau không quá $2\sqrt2 \, \delta$. Vậy $U(f, P) - L(f, P) \le 2\sqrt2 \, \delta \, v(Q) = 2\sqrt2 \, \delta$, và $\delta \le 0.01/(2\sqrt2) \approx 0.0035$ là đủ. Với các hình vuông cạnh $h$, đường kính là $h\sqrt2$, nên $h \le 0.0025$ là đủ, nghĩa là 400 khoảng trên mỗi cạnh.
:::

::: answer chk:mult-content
1. Biên là hợp của ba đoạn thẳng. Mỗi đoạn là đồ thị của một hàm liên tục trên một khoảng, $y = 0$ và $y = 1 - x$ với $x \in [0, 1]$, hoặc $x = 0$ với $y \in [0, 1]$. Theo @prop:content-zero-graph, mỗi đoạn có thể tích không, và hợp của ba tập có thể tích không thì có thể tích không.
2. Hàm bị chặn, và liên tục trừ trên đường tròn, tập có thể tích không. Vậy theo @thm:mult-integrable-content-zero, nó khả tích trên $D$. Hàm $f - 1$ bằng không ngoài đường tròn, nên tích phân của nó bằng 0, và $\int_D f = \int_D 1 = v(D)$. Giá trị 5 không làm thay đổi tích phân, bằng diện tích $\pi$ của hình tròn.
:::

::: answer chk:mult-fubini
1. Với $y$ ở trong: $\int_0^1 \int_1^2 (x^2 + y) \, dy \, dx = \int_0^1 (x^2 + \tfrac32) \, dx = \tfrac13 + \tfrac32 = \tfrac{11}{6}$. Với $x$ ở trong: $\int_1^2 \int_0^1 (x^2 + y) \, dx \, dy = \int_1^2 (\tfrac13 + y) \, dy = \tfrac13 + \tfrac32 = \tfrac{11}{6}$.
2. Theo @ex:mult-product, $\iiint_{[0,1]^3} xyz \, dV = (\tfrac12)^3 = \tfrac18$. Tiếp theo, $\iiint x \, dV = \tfrac12$ và $\iiint yz \, dV = \tfrac14$, nên tích phân thứ hai bằng $\tfrac34$.
:::

::: answer chk:mult-regions
1. Các đường cong cắt nhau tại $x = 0$ và $x = 1$, và $x^2 \le x$ giữa hai điểm đó. Xem như miền loại 1, diện tích là $\int_0^1 (x - x^2) \, dx = \tfrac12 - \tfrac13 = \tfrac16$. Xem như miền loại 2, $y \le x \le \sqrt y$ với $0 \le y \le 1$, và diện tích là $\int_0^1 (\sqrt y - y) \, dy = \tfrac23 - \tfrac12 = \tfrac16$.
2. Miền là tam giác $0 \le y \le x \le 1$. Theo thứ tự kia,
$$ \int_0^1 \int_0^x \sin(x^2) \, dy \, dx = \int_0^1 x \sin(x^2) \, dx = \Big[ -\tfrac12 \cos(x^2) \Big]_0^1 = \frac{1 - \cos 1}{2} \approx 0.2298 . $$
:::

::: answer chk:mult-mass
1. Diện tích là $\tfrac12$, và $\iint x \, dA = \int_0^1 x (1 - x) \, dx = \tfrac16$. Vậy $\bar x = \tfrac13$, và do tính đối xứng $x \leftrightarrow y$, cũng có $\bar y = \tfrac13$. Trọng tâm là $(\tfrac13, \tfrac13)$, trung bình cộng của ba đỉnh.
2. Khối lượng là $\iint (x + y) \, dA = \tfrac12 + \tfrac12 = 1$. Tiếp theo, $\iint x (x + y) \, dA = \tfrac13 + \tfrac14 = \tfrac{7}{12}$, nên $\bar x = \tfrac{7}{12}$, và do tính đối xứng $\bar y = \tfrac{7}{12}$. Khối tâm dịch chuyển từ $(\tfrac12, \tfrac12)$ về phía đỉnh nặng $(1, 1)$.
:::

::: answer chk:mult-cubature
1. Với $k = 1$, điểm duy nhất là $(\tfrac12, \tfrac12)$, và công thức cho $\tfrac12$, với sai số $\tfrac23 - \tfrac12 = \tfrac16$. Với $k = 2$, các điểm là $(\tfrac14, \tfrac14)$, $(\tfrac34, \tfrac14)$, $(\tfrac14, \tfrac34)$ và $(\tfrac34, \tfrac34)$, với các giá trị $\tfrac18, \tfrac58, \tfrac58, \tfrac98$. Trung bình của chúng là $\tfrac58 = 0.625$, với sai số $\tfrac{1}{24}$. Chia đôi các cạnh làm sai số giảm 4 lần, đúng như @prop:mult-midpoint-error dự đoán.
2. Công thức dùng $2^{20} = 1\,048\,576$ điểm. Phương pháp Monte Carlo có sai số chuẩn $\sigma \, v(Q)/\sqrt N = 1/\sqrt N$, bằng $0.01$ với $N = 10^4$, trong mọi số chiều.
:::

::: answer chk:mult-improper
1. Trên hình vuông $Q_a$, @ex:mult-product cho $\int_{-a}^a e^{-x^2} \, dx \cdot \int_{-a}^a e^{-4y^2} \, dy$. Với $u = 2y$, thừa số thứ hai là $\tfrac12 \int_{-2a}^{2a} e^{-u^2} \, du$. Khi $a \to \infty$, tích dần tới $\sqrt\pi \cdot \tfrac12 \sqrt\pi = \tfrac{\pi}{2}$.
2. Trên $[1, a]^2$, tích phân bằng $\big( \int_1^a x^{-2} \, dx \big)^2 = (1 - 1/a)^2$, tăng tới 1. Vậy tích phân hữu hạn và bằng 1.
:::

## Bài tập

::: solution exr:mult-box-practice
1. $\int_0^2 \int_0^1 (x^2 y + 3y^2) \, dy \, dx = \int_0^2 (\tfrac12 x^2 + 1) \, dx = \tfrac43 + 2 = \tfrac{10}{3}$.
2. Theo @ex:mult-product, tích phân bằng $\int_0^\pi \sin x \, dx \cdot \int_0^{\pi/2} \cos y \, dy = 2 \cdot 1 = 2$.
3. Thể tích của hộp là 6, và $\iiint x \, dV = 6 \cdot \tfrac12$, $\iiint y \, dV = 6 \cdot 1$, $\iiint z \, dV = 6 \cdot \tfrac32$. Vậy tích phân bằng $3 + 6 + 9 = 18$.
:::

::: solution exr:mult-region-practice
1. Tam giác là $0 \le x \le 2$, $0 \le y \le 2 - x$. Do tính đối xứng $x \leftrightarrow y$, tích phân bằng $2 \iint_D x \, dA = 2 \int_0^2 x (2 - x) \, dx = 2 \cdot \tfrac43 = \tfrac83$.
2. $\int_0^4 \int_0^{\sqrt x} y \, dy \, dx = \int_0^4 \tfrac12 x \, dx = 4$.
3. Các parabol cắt nhau khi $x^2 = 2 - x^2$, tại $x = \pm 1$. Diện tích là $\int_{-1}^1 (2 - 2x^2) \, dx = 4 - \tfrac43 = \tfrac83$.
:::

::: solution exr:mult-sums-practice
1. Hàm tăng theo cả hai biến, nên trên mỗi hình vuông đơn vị nó nhỏ nhất tại góc dưới bên trái và lớn nhất tại góc trên bên phải. Trên các hình vuông $[0,1] \times [0,1]$, $[1,2] \times [0,1]$, $[0,1] \times [1,2]$ và $[1,2] \times [1,2]$, các giá trị nhỏ nhất là $0, 1, 2, 3$ và các giá trị lớn nhất là $3, 4, 5, 6$. Mỗi hình vuông có diện tích 1, nên $L(f, P) = 6$ và $U(f, P) = 18$.
2. Các tâm là $(\tfrac12, \tfrac12)$, $(\tfrac32, \tfrac12)$, $(\tfrac12, \tfrac32)$ và $(\tfrac32, \tfrac32)$, với các giá trị $\tfrac32, \tfrac52, \tfrac72, \tfrac92$. Tổng trung điểm bằng $12$.
3. $\int_0^2 \int_0^2 (x + 2y) \, dy \, dx = \int_0^2 (2x + 4) \, dx = 4 + 8 = 12$, và $6 \le 12 \le 18$. Hàm có bậc 1, nên $f(\mathbf{c} + \mathbf{v}) - f(\mathbf{c}) = -\big( f(\mathbf{c} - \mathbf{v}) - f(\mathbf{c}) \big)$ với tâm $\mathbf{c}$ của một hình vuông. Hai điểm $\mathbf{c} + \mathbf{v}$ và $\mathbf{c} - \mathbf{v}$ đều nằm trong hình vuông, nên tích phân trên hình vuông bằng diện tích của nó nhân với $f(\mathbf{c})$. Đây cũng là @prop:mult-midpoint-error với $M = 0$.
:::

::: solution exr:mult-mass-practice
1. $m = \int_0^1 \int_0^1 (1 + x) \, dy \, dx = 1 + \tfrac12 = \tfrac32$.
2. $\iint x (1 + x) \, dA = \tfrac12 + \tfrac13 = \tfrac56$, nên $\bar x = \tfrac56 / \tfrac32 = \tfrac59$. Theo @ex:mult-product, $\iint y (1 + x) \, dA = \tfrac12 \cdot \tfrac32 = \tfrac34$, nên $\bar y = \tfrac12$. Khối tâm $(\tfrac59, \tfrac12)$ nằm bên phải tâm $(\tfrac12, \tfrac12)$ của hình vuông, vì mật độ tăng theo $x$, nên nửa bên phải nặng hơn. Mật độ không phụ thuộc vào $y$, nên $\bar y$ là tâm theo hướng đó.
3. Bình phương khoảng cách tới trục $z$ là $x^2 + y^2$. Vậy
$$ I = \iint (x^2 + y^2)(1 + x) \, dA = \int_0^1 (x^2 + x^3) \, dx + \int_0^1 (1 + x) \, dx \int_0^1 y^2 \, dy = \frac{7}{12} + \frac32 \cdot \frac13 = \frac{13}{12} . $$
:::

::: solution exr:mult-order-practice
1. Miền là $0 \le y \le 1$, $\sqrt y \le x \le 1$, cũng chính là $0 \le x \le 1$, $0 \le y \le x^2$. Vậy tích phân bằng $\int_0^1 x^2 \sqrt{1 + x^3} \, dx = \big[ \tfrac29 (1 + x^3)^{3/2} \big]_0^1 = \tfrac29 (2\sqrt2 - 1) \approx 0.4063$.
2. Miền là $0 \le x \le 1$, $0 \le y \le 2x$. Vậy tích phân bằng $\int_0^1 2x \, e^{x^2} \, dx = e - 1$.
3. Miền là $0 \le x \le y \le 1$. Vậy tích phân bằng $\int_0^1 \frac{\sin y}{y} \cdot y \, dy = 1 - \cos 1 \approx 0.4597$. Hàm $\frac{\sin y}{y}$ không có nguyên hàm sơ cấp, nên không thể tính bằng tay theo thứ tự ban đầu.
:::

::: solution exr:mult-cone
1. $\int_0^1 \int_0^{1-x} \int_0^{1-x-y} dz \, dy \, dx = \int_0^1 \int_0^{1-x} (1 - x - y) \, dy \, dx = \int_0^1 \tfrac12 (1 - x)^2 \, dx = \tfrac16$, như trong @ex:mult-tetrahedron với $a = b = c = 1$.
2. Đặt đỉnh tại gốc tọa độ và trục trên trục $z$. Lát cắt ở độ cao $z$ là một hình tròn bán kính $rz/h$, có diện tích $\pi r^2 z^2/h^2$. Theo @eq:mult-slices, thể tích là $\int_0^h \pi r^2 z^2/h^2 \, dz = \tfrac13 \pi r^2 h$.
3. Lát cắt ở độ cao $z$ là một hình vuông cạnh $sz/h$, nên thể tích là $\int_0^h s^2 z^2/h^2 \, dz = \tfrac13 s^2 h$. Trong cả hai trường hợp, thể tích bằng một phần ba diện tích đáy nhân với chiều cao.
:::

::: solution exr:mult-centroid
1. Diện tích là $\int_0^\pi \sin x \, dx = 2$. Miền đối xứng qua đường thẳng $x = \pi/2$, nên $\bar x = \pi/2$. Tiếp theo,
$$ \iint_D y \, dA = \int_0^\pi \int_0^{\sin x} y \, dy \, dx = \int_0^\pi \tfrac12 \sin^2 x \, dx = \frac{\pi}{4} , $$
nên $\bar y = \pi/8 \approx 0.39$.
2. Do tính đối xứng, $\bar x = \bar y = 0$. Lát cắt ở độ cao $z$ là một hình tròn bán kính $\sqrt{1 - z^2}$, nên
$$ \iiint z \, dV = \int_0^1 z \, \pi (1 - z^2) \, dz = \pi \Big( \frac12 - \frac14 \Big) = \frac{\pi}{4} , $$
và $\bar z = \frac{\pi/4}{2\pi/3} = \frac38$.
:::

::: solution exr:mult-parallel-axis
1. Khoảng cách từ $\mathbf{x} = (x, y, z)$ tới $L_0$ là $\sqrt{x^2 + y^2}$, và tới $L$ là $\sqrt{(x - s)^2 + y^2}$. Vậy
$$ I_L = \int_D \big( (x - s)^2 + y^2 \big) \rho = \int_D (x^2 + y^2) \rho - 2s \int_D x \rho + s^2 \int_D \rho = I_{L_0} - 0 + m s^2 , $$
vì $\int_D x \rho = m \bar x = 0$ khi khối tâm nằm trên trục $z$.
2. Đối với cạnh, $I = \iiint (x^2 + y^2) \, dV = \tfrac13 + \tfrac13 = \tfrac23$. Đối với trục song song đi qua tâm, $I_0 = \iiint \big( (x - \tfrac12)^2 + (y - \tfrac12)^2 \big) dV = \tfrac{1}{12} + \tfrac{1}{12} = \tfrac16$. Hai trục cách nhau $s = \sqrt2/2$, và $\tfrac16 + 1 \cdot \tfrac12 = \tfrac23$, đúng như phần 1 nói.
:::

::: solution exr:mult-improper-practice
1. Theo @ex:mult-product, $\iint_{[1,a]^2} (xy)^{-p} \, dA = \big( \int_1^a x^{-p} \, dx \big)^2$. Với $p > 1$, tích phân bên trong bằng $\frac{1 - a^{1-p}}{p - 1} \to \frac{1}{p - 1}$, nên tích phân bằng $\frac{1}{(p - 1)^2}$. Với $p = 1$ nó bằng $(\ln a)^2$, và với $p < 1$ nó bằng $\big( \frac{a^{1-p} - 1}{1 - p} \big)^2$. Cả hai đều dần tới vô cùng.
2. Cho $p > 2$. Với $x$ cố định,
$$ \int_1^a (x + y)^{-p} \, dy = \frac{(x + 1)^{1-p} - (x + a)^{1-p}}{p - 1} . $$
Tích phân của số hạng thứ hai trên $1 \le x \le a$ không quá $(a - 1)(a + 1)^{1-p}$, đại lượng này dần tới 0 vì $p > 2$. Vậy
$$ \iint_{[1,\infty)^2} (x + y)^{-p} \, dA = \frac{1}{p - 1} \int_1^\infty (x + 1)^{1-p} \, dx = \frac{2^{2-p}}{(p - 1)(p - 2)} . $$
Với $p = 3$, giá trị này là $\frac{1/2}{2 \cdot 1} = \frac14$.
3. Với $p = 2$, tích phân bên trong bằng $\frac{1}{x + 1} - \frac{1}{x + a}$, và
$$ \int_1^a \Big( \frac{1}{x + 1} - \frac{1}{x + a} \Big) dx = \ln \frac{a + 1}{2} - \ln \frac{2a}{a + 1} = \ln \frac{(a + 1)^2}{4a} \to \infty . $$
Với $p < 2$ ta có $(x + y)^{-p} \ge (x + y)^{-2}$, vì $x + y \ge 2 > 1$, nên các tích phân lớn hơn và cũng dần tới vô cùng. Để so sánh, $xy + 1 - x - y = (x - 1)(y - 1) \ge 0$ và $1 \le xy$ trên miền này, nên $x + y \le 2xy$ và $(x + y)^{-p} \ge 2^{-p} (xy)^{-p}$. Hàm dưới dấu tích phân của phần 2 là hàm lớn hơn, sai khác thừa số $2^{-p}$, nên nó cần một lũy thừa lớn hơn để có tích phân hữu hạn. Hình dung như sau: $x + y$ xấp xỉ tọa độ lớn hơn trong hai tọa độ, còn $xy$ đã lớn ngay khi cả hai tọa độ lớn vừa phải. Trên hình vuông $[1, a]^2$, hàm $(x + y)^{-p}$ không nhỏ hơn $(2a)^{-p}$ trên toàn bộ diện tích $(a - 1)^2$.
:::

::: solution exr:mult-differentiate-under
Hàm $\partial f/\partial x$ liên tục trên một hộp compact, nên nó liên tục đều (@thm:uniform-continuity-rn). Cho $\varepsilon > 0$, và lấy $\delta$ sao cho $|\partial_x f(s, y) - \partial_x f(t, y)| < \varepsilon$ khi $|s - t| < \delta$. Khi đó $|G(s) - G(t)| \le \varepsilon (d - c)$ khi $|s - t| < \delta$, nên $G$ liên tục.

Cố định $x$ trong $[a, b]$. Hàm $\partial_x f$ liên tục trên $[a, x] \times [c, d]$, nên theo @thm:fubini-box ta có thể đổi thứ tự:
$$ \int_a^x G(t) \, dt = \int_c^d \int_a^x \frac{\partial f}{\partial x}(t, y) \, dt \, dy = \int_c^d \big( f(x, y) - f(a, y) \big) \, dy = F(x) - F(a) . $$
Bước ở giữa là định lý cơ bản của giải tích (@thm:ftc-second) cho hàm $t \mapsto f(t, y)$. Vậy $F(x) = F(a) + \int_a^x G(t) \, dt$. Vì $G$ liên tục, dạng thứ nhất của định lý cơ bản (@thm:ftc-first) nói rằng $F$ khả vi với $F' = G$.

Đây là kết quả của @lem:tech-differentiate-under. Chứng minh ở đây thay ước lượng bằng định lý giá trị trung bình bởi một lần đổi thứ tự.
:::

::: solution exr:mult-graph-content-zero
1. Cho $\varepsilon > 0$ và lấy một phân hoạch $P$ của $[a, b]$ với $U(f, P) - L(f, P) < \varepsilon$. Trên khoảng $[x_{i-1}, x_i]$, đồ thị nằm trong hình chữ nhật $[x_{i-1}, x_i] \times [m_i, M_i]$, có diện tích $(M_i - m_i)(x_i - x_{i-1})$. Tổng các diện tích này là $U(f, P) - L(f, P) < \varepsilon$. (Một hình chữ nhật với $m_i = M_i$ bị dẹt; hãy nới rộng nó một chút.) Vậy đồ thị có thể tích không.
2. Chia $[0, 1]$ thành $k$ khoảng $[\frac{j-1}{k}, \frac{j}{k}]$. Với $t$ trong khoảng thứ $j$, $\lVert \boldsymbol{\gamma}(t) - \boldsymbol{\gamma}(\tfrac{j}{k}) \rVert \le K/k$, nên ảnh của khoảng đó nằm trong hình vuông cạnh $2K/k$ có tâm tại $\boldsymbol{\gamma}(\tfrac jk)$. Tổng diện tích của $k$ hình vuông là $k \cdot 4K^2/k^2 = 4K^2/k$, nhỏ hơn $\varepsilon$ khi $k$ đủ lớn.
3. Cả hai tập đều bị chặn. Ta chứng minh rằng $\partial (D_1 \cap D_2) \subseteq \partial D_1 \cup \partial D_2$. Cho $\mathbf{x}$ không thuộc $\partial D_1$ và cũng không thuộc $\partial D_2$. Khi đó $\mathbf{x}$ là một điểm trong hoặc một điểm ngoài của mỗi $D_i$. Nếu nó là điểm trong của cả hai, một hình cầu nhỏ quanh $\mathbf{x}$ nằm trong $D_1 \cap D_2$. Nếu nó là điểm ngoài của một trong hai tập, một hình cầu nhỏ quanh $\mathbf{x}$ không giao với $D_1 \cap D_2$. Trong cả hai trường hợp, $\mathbf{x}$ không phải là điểm biên của $D_1 \cap D_2$. Một tập con của hợp hai tập có thể tích không thì có thể tích không, nên $D_1 \cap D_2$ đo được Jordan. Với $D_1 \setminus D_2 = D_1 \cap (\mathbb{R}^n \setminus D_2)$, dùng cùng lập luận với sự kiện $\mathbb{R}^n \setminus D_2$ có cùng biên với $D_2$.
:::

::: solution exr:mult-iterated-differ
1. Theo quy tắc đạo hàm của thương,
$$ \frac{\partial}{\partial y} \frac{y}{(x + y)^2} = \frac{(x + y) - 2y}{(x + y)^3} = \frac{x - y}{(x + y)^3} . $$
Với $x > 0$, $\int_0^1 f(x, y) \, dy = \frac{1}{(x + 1)^2}$, và $\int_0^1 \frac{dx}{(1 + x)^2} = 1 - \frac12 = \frac12$.
2. Vì $f(y, x) = -f(x, y)$, thứ tự kia cho $-\frac12$. Không có mâu thuẫn nào. Hàm không bị chặn gần gốc tọa độ: $f(x, 0) = 1/x^2$. Vậy nó không khả tích trên $[0, 1]^2$ theo nghĩa của chương này, và @thm:fubini-box không áp dụng được.
3. Hình vuông $[\delta, 1]^2$ không đổi qua phép đối xứng $(x, y) \mapsto (y, x)$, còn $f$ đổi dấu qua phép đối xứng đó. Vậy các đóng góp của một điểm và của điểm đối xứng với nó triệt tiêu nhau, và tích phân bằng 0. Các hình vuông $[\delta, 1]^2$ và hai tích phân lặp cho ba đáp số khác nhau. Đây chính là @pit:mult-improper-sign: $\iint |f| = \infty$ gần gốc tọa độ.
:::

::: solution exr:mult-cubature-compute
Tệp `examples/N2/cubature/exercise_test.go` tính cả hai phần. Kết quả của nó được chép dưới đây.

1. Các cột là $N$, sai số của công thức trung điểm, sai số của phương pháp Monte Carlo, và sai số chuẩn của phương pháp Monte Carlo. Giá trị đúng là $\pi(1 - e^{-1}) \approx 1.98587$.
```text
N=100      +0.02273  +0.04705  0.12548
N=900      +0.01498  +0.06236  0.04192
N=10000    +0.00089  +0.00793  0.01217
N=90000    +0.00004  -0.00251  0.00407
N=1000000  +0.00009  +0.00084  0.00122
```
Trong mặt phẳng, công thức trung điểm thắng ở mọi $N$. Sai số của nó không đều, vì hàm nhảy trên đường tròn, nhưng chúng nhỏ hơn nhiều so với sai số của phương pháp Monte Carlo. Các sai số Monte Carlo nằm trong khoảng hai lần sai số chuẩn, và sai số chuẩn giảm như $1/\sqrt N$.

2. Các cột là $k$, $N = k^6$, sai số tương đối của công thức trung điểm, sai số tương đối của phương pháp Monte Carlo, và sai số chuẩn tương đối của nó.
```text
k=2  N=64      -0.0605  -0.0735  0.0820
k=3  N=729     -0.0274  +0.0181  0.0291
k=4  N=4096    -0.0155  +0.0000  0.0119
k=5  N=15625   -0.0099  -0.0013  0.0061
k=6  N=46656   -0.0069  +0.0024  0.0036
```
Từ $N = 64$ đến $N = 46\,656$, tức là tăng $729 = 3^6$ lần, sai số của công thức trung điểm giảm $8.8$ lần, nên hệ số góc là $\ln 8.8/\ln 729 \approx 0.33$. Đây là tốc độ $k^{-2} = N^{-2/6} = N^{-1/3}$ của @prop:mult-midpoint-error. Sai số chuẩn giảm $23$ lần, hệ số góc khoảng $0.48$, gần với $\frac12$. Sai số chuẩn của phương pháp Monte Carlo nhỏ hơn sai số của công thức trung điểm từ khoảng $N = 4000$ trở đi. Trong không gian 6 chiều, phương pháp Monte Carlo đã là phương pháp tốt hơn, và khoảng cách tăng theo số chiều.
:::

::: solution exr:mult-fubini-lean
```lean
import Mathlib.MeasureTheory.Integral.Prod
import Mathlib.MeasureTheory.Function.LocallyIntegrable

open MeasureTheory

example (f : ℝ × ℝ → ℝ) (hf : Continuous f) (a b c d : ℝ) :
    ∫ p in Set.Icc a b ×ˢ Set.Icc c d, f p
      = ∫ x in Set.Icc a b, ∫ y in Set.Icc c d, f (x, y) := by
  have hi : IntegrableOn f (Set.Icc a b ×ˢ Set.Icc c d) (volume.prod volume) :=
    hf.continuousOn.integrableOn_compact (isCompact_Icc.prod isCompact_Icc)
  exact setIntegral_prod f hi

example (f : ℝ × ℝ → ℝ) (hf : Continuous f) (a b c d : ℝ) :
    ∫ x in Set.Icc a b, ∫ y in Set.Icc c d, f (x, y)
      = ∫ y in Set.Icc c d, ∫ x in Set.Icc a b, f (x, y) := by
  have hi : IntegrableOn f (Set.Icc a b ×ˢ Set.Icc c d) (volume.prod volume) :=
    hf.continuousOn.integrableOn_compact (isCompact_Icc.prod isCompact_Icc)
  rw [IntegrableOn, ← Measure.prod_restrict] at hi
  exact integral_integral_swap hi
```
Trong cả hai chứng minh, bước đầu tiên là tính khả tích: một hàm liên tục trên một tập compact thì khả tích. Bổ đề `Measure.prod_restrict` viết lại độ đo trên hình chữ nhật thành tích của các độ đo trên hai cạnh, là dạng mà `integral_integral_swap` cần.
:::

::: solution exr:mult-basel
1. Với $0 \le x, y \le a$ ta có $0 \le xy \le a^2 < 1$, nên $\frac{1}{1 - xy} = \sum_{n \ge 1} (xy)^{n-1}$, và chuỗi hội tụ đều trên $[0, a]^2$. Vậy ta có thể lấy tích phân từng số hạng, và theo @ex:mult-product
$$ \iint_{[0,a]^2} (xy)^{n-1} \, dA = \Big( \frac{a^n}{n} \Big)^2 = \frac{a^{2n}}{n^2} . $$
Khi $a \to 1$, vế trái tăng tới tích phân suy rộng, vì hàm dưới dấu tích phân dương. Mỗi số hạng $a^{2n}/n^2$ tăng tới $1/n^2$ và không vượt quá $1/n^2$, nên tổng dần tới $\sum 1/n^2$. (Cố định $N$: tổng không nhỏ hơn $\sum_{n \le N} a^{2n}/n^2$, biểu thức dần tới $\sum_{n \le N} 1/n^2$, và không lớn hơn $\sum 1/n^2$.)
2. Tương tự, $\frac{1}{1 - x^2 y^2} = \sum_{k \ge 0} (xy)^{2k}$, và $\iint_{[0,a]^2} (xy)^{2k} \, dA = \frac{a^{4k+2}}{(2k + 1)^2}$.
3. Đặt $S = \sum 1/n^2$ và gọi $O$ là tổng theo các $n$ lẻ. Tổng theo các $n = 2m$ chẵn là $\sum 1/(4m^2) = S/4$. Vậy $S = O + S/4$ và $S = \frac43 O$.
4. Cho $(u, v)$ thuộc $T$. Khi đó $0 < v < \frac{\pi}{2} - u$, nên $\cos v > \cos(\frac{\pi}{2} - u) = \sin u > 0$, và $0 < x < 1$. Tương tự $0 < y < 1$. Để tìm ánh xạ ngược của $\Phi$, bình phương $x \cos v = \sin u$ và $y \cos u = \sin v$. Với $p = \sin^2 u$ và $q = \sin^2 v$, ta được $x^2 (1 - q) = p$ và $y^2 (1 - p) = q$, nên
$$ p = \frac{x^2 (1 - y^2)}{1 - x^2 y^2} , \qquad q = \frac{y^2 (1 - x^2)}{1 - x^2 y^2} . $$
Cả hai đều thuộc $(0, 1)$, và chúng xác định $u$ và $v$ trong $(0, \frac{\pi}{2})$. Vậy $\Phi$ là đơn ánh. Với $(x, y)$ trong $(0, 1)^2$, các $u$ và $v$ này thỏa mãn $\cos v = \sin u / x > \sin u$, nên $u + v < \frac{\pi}{2}$, và $\Phi$ ánh xạ $T$ lên hình vuông. Ma trận Jacobi là
$$ \begin{pmatrix} \frac{\cos u}{\cos v} & \frac{\sin u \sin v}{\cos^2 v} \\[2pt] \frac{\sin u \sin v}{\cos^2 u} & \frac{\cos v}{\cos u} \end{pmatrix} , $$
với định thức $1 - \frac{\sin^2 u \sin^2 v}{\cos^2 u \cos^2 v} = 1 - x^2 y^2$. Theo @thm:change-of-variables áp dụng trên các phần compact của $T$ mà $\Phi$ ánh xạ lên các hình vuông $[0, a]^2$, và qua giới hạn $a \to 1$,
$$ \iint_{[0,1]^2} \frac{dA}{1 - x^2 y^2} = \iint_T \frac{1 - x^2 y^2}{1 - x^2 y^2} \, du \, dv = v(T) = \frac12 \Big( \frac{\pi}{2} \Big)^2 = \frac{\pi^2}{8} . $$
5. Theo các phần 2 và 4, $O = \pi^2/8$, và theo phần 3, $S = \frac43 \cdot \frac{\pi^2}{8} = \frac{\pi^2}{6}$.
:::

::: hint exr:mult-differentiate-under
Viết $f(x, y) - f(a, y)$ thành tích phân của $\partial f/\partial x$ theo biến thứ nhất, rồi đổi thứ tự.
:::

::: hint exr:mult-graph-content-zero
Ở phần 1, diện tích của hình chữ nhật trên một khoảng của $P$ là đóng góp của khoảng đó vào $U - L$. Ở phần 3, một điểm là điểm trong hoặc điểm ngoài đối với mỗi tập không thể là điểm biên của giao của chúng.
:::

::: hint exr:mult-iterated-differ
Hàm đổi dấu khi $x$ và $y$ đổi chỗ cho nhau.
:::

::: hint exr:mult-basel
Ở phần 4, bất đẳng thức $\cos v > \sin u$ tương đương với $v < \frac{\pi}{2} - u$ với các góc trong $(0, \frac{\pi}{2})$. Với định thức, viết các phần tử ngoài đường chéo theo $x$ và $y$: tích của chúng bằng $x^2 y^2$ nhân với $\frac{\cos u \cos v}{\cos u \cos v}$.
:::
