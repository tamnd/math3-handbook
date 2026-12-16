---
title: Lời giải
source: content/N5-complex-analysis/01-holomorphic/solutions.md
source_hash: "0dfe85f1"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hol-complex-field
1. $(1 + 2i)(3 - i) = 3 - i + 6i - 2i^2 = 5 + 5i$. Tiếp theo $(1 + i)^2 = 2i$, nên $(1 + i)^4 = (2i)^2 = -4$. Theo @eq:hol-inverse, $1/(3 + 4i) = (3 - 4i)/25$.
2. Với $z \neq 0$ ta có $z \bar z = |z|^2$, nên $1/z = \bar z / |z|^2$. Số này bằng $\bar z$ khi và chỉ khi $|z|^2 = 1$. Số $0$ không có nghịch đảo và có môđun $0$, nên nó không thuộc tập nào.
3. Chứng minh của @thm:hol-triangle cho $|z + w|^2 = |z|^2 + 2 \operatorname{Re}(z \bar w) + |w|^2$. Vậy đẳng thức xảy ra khi và chỉ khi $\operatorname{Re}(z \bar w) = |z \bar w|$, tức là khi $z \bar w$ là một số thực $\ge 0$. Với $z, w \neq 0$ điều này nghĩa là $w = tz$ với một số thực $t > 0$, như trong @exr:hol-parallelogram.
:::

::: answer chk:hol-polar
1. $-\sqrt3 + i = 2(\cos\frac{5\pi}{6} + i \sin\frac{5\pi}{6})$ với $\operatorname{Arg} = \frac{5\pi}{6}$. $-2i = 2(\cos(-\frac\pi2) + i \sin(-\frac\pi2))$ với $\operatorname{Arg} = -\frac\pi2$. $-1 - i = \sqrt2 (\cos(-\frac{3\pi}{4}) + i \sin(-\frac{3\pi}{4}))$ với $\operatorname{Arg} = -\frac{3\pi}{4}$.
2. $-8 = 8(\cos\pi + i \sin\pi)$, nên @eq:hol-roots cho $2(\cos\frac{\pi + 2\pi k}{3} + i \sin\frac{\pi + 2\pi k}{3})$ với $k = 0, 1, 2$. Đó là $1 + \sqrt3 i$, $-2$ và $1 - \sqrt3 i$.
3. Gọi $S$ là tổng và $e_1 = \cos\frac{2\pi}{n} + i \sin\frac{2\pi}{n}$. Phép nhân với $e_1$ hoán vị các căn bậc $n$ của đơn vị, vì $e_1 e_k = e_{k + 1}$ và $e_1 e_{n - 1} = e_0$. Vậy $e_1 S = S$. Vì $e_1 \neq 1$ khi $n \ge 2$, ta được $S = 0$.
:::

::: answer chk:hol-plane-topology
1. Đĩa thủng là tập mở và liên thông đường, nên nó là một miền. Dải là tập mở và lồi, nên nó là một miền. Tập thứ ba mở, nhưng nó là hợp của góc phần tư thứ nhất và thứ ba (đều mở) và không liên thông. Trên một đường đi từ $1 + i$ tới $-1 - i$ nằm trong tập này, phần thực sẽ đổi dấu, nên theo định lý giá trị trung gian nó sẽ triệt tiêu tại một điểm nào đó. Điểm đó không thuộc tập. Tập $\mathbb{C} \setminus \mathbb{Z}$ mở vì $\mathbb{Z}$ đóng, và mỗi điểm có thể nối bằng một đoạn thẳng với một điểm của đường thẳng $\operatorname{Im} z = 1$, nên tập này liên thông đường và là một miền.
2. Phần thực của chuỗi là $\sum_{m \ge 1} (-1)^m / (2m)$ và phần ảo là $\sum_{m \ge 0} (-1)^m / (2m + 1)$. Cả hai hội tụ theo tiêu chuẩn cho chuỗi đan dấu, nên chuỗi hội tụ. Nó không hội tụ tuyệt đối, vì $|i^n / n| = 1/n$ và chuỗi điều hòa phân kỳ.
3. $\big| |z_n| - |z| \big| \le |z_n - z|$ theo @thm:hol-triangle, và $|\bar z_n - \bar z| = |\overline{z_n - z}| = |z_n - z|$.
:::

::: answer chk:hol-riemann-sphere
1. $P(i) = \frac12 (0, 2, 0) = (0, 1, 0)$ và $P(1 + i) = \frac13 (2, 2, 1)$. Theo @eq:hol-stereographic-inverse, $P^{-1}(0, -\frac35, \frac45) = (-\frac35 i) / \frac15 = -3i$.
2. Theo @eq:hol-chordal, $\chi(0, \infty) = 2$, $\chi(1, -1) = 2 \cdot 2 / (\sqrt2 \sqrt2) = 2$ và $\chi(1, i) = 2\sqrt2 / 2 = \sqrt2$. Hai cặp đầu là các cặp điểm xuyên tâm đối của $S$.
3. Xích đạo $X_3 = 0$ là ảnh của đường tròn đơn vị $|z| = 1$. Đường tròn $X_1 = 0$ là ảnh của trục ảo cùng với $\infty$.
:::

::: answer chk:hol-complex-derivative
1. Theo @prop:hol-rules, $\big( (z^2 + 1)^3 \big)' = 3(z^2 + 1)^2 \cdot 2z = 6z(z^2 + 1)^2$, và $\big( z/(z - i) \big)' = \big( (z - i) - z \big) / (z - i)^2 = -i/(z - i)^2$ với $z \neq i$.
2. $\big( f(h) - f(0) \big) / h = h \bar h / h = \bar h$, và nó dần tới $0$. Vậy $f'(0) = 0$.
3. Không ở đâu cả. Thương $\operatorname{Re} h / h$ bằng $1$ khi $h$ thực và bằng $0$ khi $h$ thuần ảo, nên nó không có giới hạn tại $0$. Điều tương tự đúng tại mỗi điểm $a$, vì $\operatorname{Re}(a + h) - \operatorname{Re} a = \operatorname{Re} h$.
:::

::: answer chk:hol-cauchy-riemann
1. $z^3 = x^3 - 3xy^2 + i(3x^2 y - y^3)$. Vậy $u_x = 3x^2 - 3y^2 = v_y$ và $u_y = -6xy = -v_x$.
2. Ở đây $u = x^2 + a y^2$ và $v = bxy$. Phương trình $u_x = v_y$ trở thành $2x = bx$, nên $b = 2$. Phương trình $u_y = -v_x$ trở thành $2ay = -by = -2y$, nên $a = -1$. Khi đó hàm là $z^2$.
3. Theo quy tắc tích của @sec:hol-cauchy-riemann, với $\partial z / \partial \bar z = 0$ và $\partial \bar z / \partial \bar z = 1$, ta được $\partial (z^2 \bar z) / \partial \bar z = z^2$. Đại lượng này chỉ triệt tiêu tại $0$. Hàm có các đạo hàm riêng liên tục, nên nó có đạo hàm toàn phần ở mọi nơi, và theo @thm:hol-cauchy-riemann nó khả vi phức tại đúng một điểm $0$.
:::

::: answer chk:hol-holomorphic
1. Trên $\mathbb{C} \setminus \{i, -i\}$, nơi $z^2 + 1 \neq 0$.
2. Giả sử $f^2 = c$. Khi đó $|f| = \sqrt{|c|}$ là hằng, nên $f$ là hàm hằng theo @prop:hol-modulus-constant.
3. Không. Nếu $f = u + iv$ chỉnh hình thì $v_y = u_x = 2x$ và $v_x = -u_y = -2y$. Các đạo hàm riêng cấp một này của $v$ có các đạo hàm riêng liên tục, và $\partial_x v_y = 2$ trong khi $\partial_y v_x = -2$. Điều này mâu thuẫn với @thm:schwarz. Ngoài ra $\Delta u = 4 \neq 0$, nên $u$ không điều hòa.
:::

::: answer chk:hol-pictures
1. Với $z = t(1 + i)$, $t$ thực, ta được $z^2 = 2t^2 i$, nên ảnh qua $z^2$ là tia $\{ si : s \ge 0 \}$, được phủ hai lần. Với $t \neq 0$ ta được $1/z = (1 - i)/(2t)$, nên ảnh qua $1/z$ là đường thẳng $y = -x$ bỏ đi $0$; điểm $0$ của đường thẳng đi tới $\infty$.
2. $1/z = (x - iy)/(x^2 + y^2)$. Với $c \neq 0$, đường cong $x/(x^2 + y^2) = c$ là đường tròn tâm $\frac{1}{2c}$ bán kính $\frac{1}{2|c|}$, bỏ đi điểm $0$. Với $d \neq 0$, đường cong $-y/(x^2 + y^2) = d$ là đường tròn tâm $-\frac{i}{2d}$ bán kính $\frac{1}{2|d|}$, bỏ đi $0$. Các mức $0$ là hai trục tọa độ bỏ đi $0$. Hai đường tròn có tâm $p$ trên trục thực và $q$ trên trục ảo, với bán kính $|p|$ và $|q|$, thỏa $|p - q|^2 = |p|^2 + |q|^2$. Vậy tại mỗi điểm chung, hai bán kính vuông góc, và do đó hai đường tròn cũng vuông góc. Điều này phù hợp với @cor:hol-orthogonal-levels, vì $(1/z)' = -1/z^2 \neq 0$.
3. Bước $k = n/2$ cho $z = 0$, nơi $1/z$ không hữu hạn. Chương trình đóng mảnh tại đó và vẽ hai mảnh, trên các đoạn $[-\frac n2, -1]$ và $[1, \frac n2]$ của trục thực. Các điểm gần $0$ nhất cho các bước dài của ảnh, và khi một bước dài hơn $J$ thì một mảnh cũng được đóng tại đó, còn các mảnh chỉ có một điểm bị bỏ đi. Chương trình không bao giờ nối hai mảnh qua $\infty$.
:::

## Bài tập

::: solution exr:hol-arithmetic
1. $(1 + 5i)(2 - i) = 2 - i + 10i - 5i^2 = 7 + 9i$, và tổng là $10 + 7i$.
2. $\dfrac{1 + i}{2 - 3i} = \dfrac{(1 + i)(2 + 3i)}{13} = \dfrac{-1 + 5i}{13}$.
3. $2027 = 4 \cdot 506 + 3$, nên $i^{2027} = i^3 = -i$. Tiếp theo $(1 - i)^2 = -2i$, nên $(1 - i)^{10} = (-2i)^5 = -32 i^5 = -32 i$.
:::

::: solution exr:hol-moduli
1. $|3 + 4i| = 5$, $|(1 + i)^7| = (\sqrt2)^7 = 8\sqrt2$, và môđun thứ ba là $|2 + i|^3 / |1 - 2i|^2 = 5^{3/2} / 5 = \sqrt5$.
2. Phép liên hợp giữ nguyên tích và $\bar 1 = 1$, nên $\bar z \cdot \overline{1/z} = \overline{z \cdot (1/z)} = 1$, và $\overline{1/z} = 1/\bar z$. Với $n \ge 0$, $|z^n| = |z|^n$ suy ra từ $|zw| = |z||w|$ bằng quy nạp. Ngoài ra $|z| \cdot |1/z| = 1$, nên $|z^{-n}| = |1/z^n| = 1/|z|^n$.
3. Tập thứ nhất là tập các điểm cách đều $1$ và $-1$, tức là trục ảo. Vì $|z - i|^2 - |z + i|^2 = -4 \operatorname{Im} z$, tập thứ hai là nửa mặt phẳng trên $\operatorname{Im} z > 0$.
:::

::: solution exr:hol-polar-roots
1. $1 - \sqrt3 i = 2(\cos(-\frac\pi3) + i \sin(-\frac\pi3))$ với $\operatorname{Arg} = -\frac\pi3$, và $-5 = 5(\cos\pi + i \sin\pi)$ với $\operatorname{Arg} = \pi$.
2. $(1 - \sqrt3 i)^6 = 2^6 (\cos(-2\pi) + i \sin(-2\pi)) = 64$.
3. $i = \cos\frac\pi2 + i \sin\frac\pi2$, nên các căn bậc ba có acgumen $\frac\pi6$, $\frac{5\pi}{6}$ và $\frac{3\pi}{2}$. Đó là $\frac{\sqrt3}{2} + \frac i2$, $-\frac{\sqrt3}{2} + \frac i2$ và $-i$. Tiếp theo $-16 = 16(\cos\pi + i \sin\pi)$, nên các căn bậc bốn là $2(\cos(\frac\pi4 + \frac{k\pi}{2}) + i \sin(\frac\pi4 + \frac{k\pi}{2}))$. Đó là bốn số $\pm\sqrt2 \pm \sqrt2 i$.
:::

::: solution exr:hol-cr-check
1. $u = x^3 - 3xy^2 - 2x$ và $v = 3x^2 y - y^3 - 2y$. Khi đó $u_x = 3x^2 - 3y^2 - 2 = v_y$ và $u_y = -6xy = -v_x$. Các đạo hàm riêng liên tục, nên $f$ chỉnh hình trên $\mathbb{C}$ theo @thm:hol-cr-sufficient, với $f' = 3z^2 - 2$.
2. Với $r^2 = x^2 + y^2$ ta có $u = x/r^2$ và $v = -y/r^2$. Khi đó $u_x = (y^2 - x^2)/r^4 = v_y$ và $u_y = -2xy/r^4 = -v_x$, và chúng liên tục trên $\mathbb{C} \setminus \{0\}$. Vậy $f$ chỉnh hình ở đó, với $f' = u_x + i v_x = -(x - iy)^2 / r^4 = -\bar z^2 / |z|^4 = -1/z^2$.
3. $u = x^2$ và $v = y^2$, nên $u_y = 0 = -v_x$, còn $u_x = v_y$ trở thành $2x = 2y$. Các đạo hàm riêng liên tục, nên $f$ có đạo hàm toàn phần tại mỗi điểm (@thm:c1-implies-differentiable). Theo @thm:hol-cauchy-riemann, $f$ khả vi phức tại đúng các điểm của đường thẳng $y = x$, với $f'(x + ix) = 2x$. Đường thẳng không chứa đĩa nào, nên $f$ không chỉnh hình trên bất kỳ tập mở nào.
:::

::: solution exr:hol-parallelogram
1. $|z \pm w|^2 = |z|^2 \pm 2 \operatorname{Re}(z \bar w) + |w|^2$. Cộng hai đẳng thức lại. Các điểm $0$, $z$, $z + w$ và $w$ là các đỉnh của một hình bình hành có hai đường chéo $z + w$ và $z - w$. Vậy đẳng thức nói rằng tổng bình phương hai đường chéo bằng tổng bình phương bốn cạnh.
2. Theo phần 1, đẳng thức xảy ra khi và chỉ khi $\operatorname{Re}(z \bar w) = |z||w| = |z \bar w|$, tức là khi $z \bar w = s$ là một số thực $> 0$. Khi đó $w = s / \bar z = (s / |z|^2) z$. Ngược lại, $w = tz$ với $t > 0$ cho $|z + w| = (1 + t)|z| = |z| + |w|$.
3. $|1 - \bar w z|^2 = 1 - 2 \operatorname{Re}(\bar w z) + |w|^2 |z|^2$ và $|z - w|^2 = |z|^2 - 2 \operatorname{Re}(z \bar w) + |w|^2$. Các số hạng ở giữa bằng nhau, nên hiệu là $1 + |z|^2 |w|^2 - |z|^2 - |w|^2 = (1 - |z|^2)(1 - |w|^2) > 0$. Vì $|\bar w z| < 1$, số $1 - \bar w z$ khác $0$, và chia cho $|1 - \bar w z|^2$ ta được bất đẳng thức.
:::

::: solution exr:hol-inversion-sphere
1. $1/z = \bar z / |z|^2 = (x - iy)/|z|^2$ và $|1/z|^2 = 1/|z|^2$. Như trong lời giải trước, nhân cả tử và mẫu với $|z|^2$:
$$ P(1/z) = \frac{(2x, \; -2y, \; 1 - |z|^2)}{|z|^2 + 1} = R(P(z)) . $$
Ngoài ra $R(0, 0, -1) = (0, 0, 1)$, nên $R$ đổi chỗ $P(0)$ và $P(\infty) = N$.
2. Gọi $J$ là ánh xạ $z \mapsto 1/z$ của $\hat{\mathbb{C}}$. Phần 1 cho $P \circ J = R \circ P$. Phép quay $R$ giữ nguyên khoảng cách, nên $\chi(Jz, Jw) = |R P(z) - R P(w)| = |P(z) - P(w)| = \chi(z, w)$.
3. Cho $C$ là một đường tròn của $\mathbb{C}$, hoặc một đường thẳng cùng với $\infty$. Theo @thm:hol-stereographic-circles, $P(C)$ là một đường tròn trên $S$, là giao của $S$ với một mặt phẳng $\Pi$. Khi đó $R(P(C))$ là giao của $S$ với mặt phẳng $R(\Pi)$, lại là một đường tròn. Lại theo định lý, $J(C) = P^{-1}(R(P(C)))$ là một đường tròn của $\mathbb{C}$, hoặc một đường thẳng cùng với $\infty$. Nó là một đường thẳng khi và chỉ khi nó chứa $\infty = J(0)$, tức là khi $C$ đi qua $0$.
:::

::: solution exr:hol-where-differentiable
1. $u = x^2 + y^2$ và $v = 0$, nên @eq:hol-cauchy-riemann trở thành $2x = 0$ và $2y = 0$. Các đạo hàm riêng liên tục, nên $f$ có đạo hàm toàn phần ở mọi nơi, và theo @thm:hol-cauchy-riemann nó chỉ khả vi phức tại $0$, với $f'(0) = 0$.
2. $z \operatorname{Re} z = x^2 + ixy$, nên $u_x = 2x$, $v_y = x$, $u_y = 0$ và $v_x = y$. Các phương trình cho $x = 0$ và $y = 0$. Vậy $f$ chỉ khả vi phức tại $0$, với $f'(0) = 0$, và không chỉnh hình trên bất kỳ tập mở nào.
3. $f$ triệt tiêu trên cả hai trục, nên $u_x = u_y = 0$ tại $0$, và $v = 0$. Vậy các phương trình đúng tại $0$. Với $t > 0$ thực và $h = t(1 + i)$ ta được $\big( f(h) - f(0) \big)/h = t / (t(1 + i)) = (1 - i)/2$, còn với $h$ thực thì thương bằng $0$. Vậy thương không có giới hạn tại $0$. Theo @thm:hol-cauchy-riemann, $f$ không có đạo hàm toàn phần tại $0$.
:::

::: solution exr:hol-harmonic-conjugate
1. $u_{xx} + u_{yy} = 6x - 6x = 0$. Các phương trình đòi hỏi $v_y = u_x = 3x^2 - 3y^2$, nên $v = 3x^2 y - y^3 + \varphi(x)$. Khi đó $v_x = 6xy + \varphi'(x)$ phải bằng $-u_y = 6xy$, nên $\varphi$ là một hằng số $c$. Vậy $v = 3x^2 y - y^3 + c$ và $u + iv = z^3 + ic$.
2. $\Delta u = e^x \cos y - e^x \cos y - 0 = 0$. Tiếp theo $v_y = u_x = e^x \cos y - 2y$ cho $v = e^x \sin y - y^2 + \varphi(x)$, và $v_x = e^x \sin y + \varphi'(x) = -u_y = e^x \sin y + 2x$ cho $\varphi = x^2 + c$. Vậy $u + iv = E(z) + iz^2 + ic$, trong đó $E$ là hàm của @ex:hol-exponential-cr.
3. $\Delta u = 2 + 4 = 6 \neq 0$. Như trong lời đáp cho @chk:hol-holomorphic, một hàm $v$ với $v_y = u_x = 2x$ và $v_x = -u_y = -4y$ sẽ có $\partial_x v_y = 2$ và $\partial_y v_x = -4$, trái với @thm:schwarz.
:::

::: solution exr:hol-grid-compute
1. Ánh xạ là $f(z) = 1 - 2/(z + 1)$, với cực điểm $-1$, và $f(-1) = \infty$, $f(\infty) = 1$. Các đường thẳng $x = -1$ và $y = 0$ đi qua cực điểm. Trên các đường này chương trình gặp những giá trị không hữu hạn, hoặc những bước dài gần cực điểm, nên nó đóng một mảnh tại đó và vẽ mỗi ảnh thành hai mảnh. Chẳng hạn $f(-1 + iy) = 1 + 2i/y$, nên đường thẳng $x = -1$ đi tới đường thẳng $\operatorname{Re} w = 1$, và chương trình vẽ hai phần $\operatorname{Im} w \ge \frac12$ và $\operatorname{Im} w \le -\frac12$. Trục thực đi tới trục thực. Các đường thẳng khác đi tới các đường tròn qua $1$, theo @exr:hol-inversion-sphere và dạng của $f$.
2. Trục ảo đi tới đường tròn đơn vị bỏ đi $1$, và nửa mặt phẳng phải đi tới đĩa đơn vị mở. Thật vậy, $|f(z)| < 1$ khi và chỉ khi $|z - 1| < |z + 1|$, tức là khi $\operatorname{Re} z > 0$, và $|f(z)| = 1$ khi và chỉ khi $\operatorname{Re} z = 0$. Ngược lại, với $w \neq 1$, số $z = (1 + w)/(1 - w)$ có $f(z) = w$ và $\operatorname{Re} z = (1 - |w|^2)/|1 - w|^2$, số này dương khi $|w| < 1$ và bằng $0$ khi $|w| = 1$.
3. Ở đây $f'(z) = 2/(z + 1)^2$ và $f'(2 + i) = 2/(8 + 6i) = 0.16 - 0.12i$. Chương trình cho các độ lệch khoảng $5.0 \cdot 10^{-6}$, $5.0 \cdot 10^{-10}$ và $4.2 \cdot 10^{-11}$. Thương sai phân trung tâm có sai số cỡ $h^2$ theo công thức Taylor, nên lúc đầu độ lệch giảm $10^{-4}$ lần khi $h$ giảm $10^{-2}$ lần. Với $h$ nhỏ, sai số làm tròn, cỡ $10^{-16}/h$, lớn hơn, và tại $h = 10^{-8}$ độ lệch lại tăng lên khoảng $7 \cdot 10^{-9}$.
:::

::: solution exr:hol-lean
Chuẩn trong Mathlib chính là môđun, và các bổ đề cho trường định chuẩn và không gian tích trong áp dụng được cho $\mathbb{C}$. Bổ đề `Complex.mul_conj` cho $z \bar z$ dưới dạng số thực `Complex.normSq z`, và `Complex.normSq_eq_norm_sq` biến nó thành `‖z‖ ^ 2`. Đẳng thức hình bình hành đúng trong mọi không gian tích trong trên $\mathbb{R}$, và $\mathbb{C}$ là một không gian như vậy.

```lean
import Mathlib
open ComplexConjugate

example (z w : ℂ) : ‖z * w‖ = ‖z‖ * ‖w‖ := norm_mul z w

example (z w : ℂ) : ‖z + w‖ ≤ ‖z‖ + ‖w‖ := norm_add_le z w

example (z : ℂ) : z * conj z = ((‖z‖ ^ 2 : ℝ) : ℂ) := by
  rw [Complex.mul_conj, Complex.normSq_eq_norm_sq]

example (z w : ℂ) : ‖z + w‖ ^ 2 + ‖z - w‖ ^ 2 = 2 * ‖z‖ ^ 2 + 2 * ‖w‖ ^ 2 := by
  have := parallelogram_law_with_norm ℝ z w
  nlinarith [this]
```

Bổ đề `parallelogram_law_with_norm` phát biểu đẳng thức bằng các tích như `‖z + w‖ * ‖z + w‖`, và `nlinarith` biến chúng thành bình phương.
:::

::: solution exr:hol-cr-polar
1. Đặt $\omega = \cos\theta_0 + i \sin\theta_0$, nên $a = r_0 \omega$. Cho $\gamma$ là một đường cong khả vi với $\gamma(t_0) = a$. Theo @eq:hol-linear-approximation, $f(\gamma(t)) - f(a) = \big( f'(a) + r(\gamma(t) - a) \big) (\gamma(t) - a)$. Chia cho $t - t_0$ và cho $t \to t_0$: khi đó $(f \circ \gamma)'(t_0) = f'(a) \gamma'(t_0)$. Với tia $\gamma(r) = r\omega$ điều này cho $U_r + i V_r = f'(a) \omega$. Với đường tròn $\gamma(\theta) = r_0(\cos\theta + i \sin\theta)$ ta có $\gamma'(\theta_0) = i r_0 \omega$, nên $U_\theta + i V_\theta = i r_0 f'(a) \omega = i r_0 (U_r + i V_r)$. So sánh phần thực và phần ảo: $U_\theta = -r_0 V_r$ và $V_\theta = r_0 U_r$.
2. Suy ra từ $U_r + i V_r = f'(a) \omega$ và $\bar\omega \omega = 1$.
3. $U = \ln r$ và $V = \theta$ cho $U_r = 1/r = V_\theta / r$ và $V_r = 0 = -U_\theta / r$. Với $\theta = \operatorname{Arg} z \in (-\pi, \pi)$, công thức $\tan(\theta/2) = \sin\theta / (1 + \cos\theta) = y/(|z| + x)$ cho $\operatorname{Arg} z = 2\arctan\big( y/(|z| + x) \big)$, vì $|z| + x > 0$ ở ngoài $(-\infty, 0]$. Tính toán cho $v_x = -y/|z|^2$ và $v_y = x/|z|^2$, còn $u = \frac12 \ln(x^2 + y^2)$ cho $u_x = x/|z|^2$ và $u_y = y/|z|^2$. Các đạo hàm này liên tục và thỏa @eq:hol-cauchy-riemann, nên $f$ chỉnh hình theo @thm:hol-cr-sufficient. Theo phần 2, $f'(a) = \bar\omega \cdot \frac{1}{r_0} = 1/a$.
:::

::: solution exr:hol-line-constant
1. Hàm $g = (f - c)/w$ chỉnh hình trên $U$ và nhận giá trị thực, nên $\operatorname{Im} g = 0$ là hằng. Theo @prop:hol-modulus-constant, $g$ là hàm hằng, và do đó $f = c + wg$ cũng vậy.
2. Với $f = u + iv$, $(a - ib)(u + iv) = (au + bv) + i(av - bu)$. Vậy $\operatorname{Re}\big( (a - ib) f \big) = 0$, và $(a - ib) f$ là hàm hằng theo @prop:hol-modulus-constant. Vì $a - ib \neq 0$, $f$ là hàm hằng.
3. Khi đó hàm $(f + \bar f)/2 = \operatorname{Re} f$ chỉnh hình và nhận giá trị thực. Theo phần 1 nó là hằng, và do đó $f$ là hàm hằng theo @prop:hol-modulus-constant.
:::

::: solution exr:hol-angles
1. Như trong lời giải của @exr:hol-cr-polar, $(f \circ \gamma_j)'(0) = f'(a) \gamma_j'(0)$, và các vận tốc này khác $0$. Thương của các vận tốc mới là $f'(a) \gamma_2'(0) / \big( f'(a) \gamma_1'(0) \big) = \gamma_2'(0) / \gamma_1'(0)$, nên góc không đổi.
2. Các đường cong $\bar\gamma_j$ có vận tốc $\overline{\gamma_j'(0)}$, với thương $\overline{\gamma_2'(0) / \gamma_1'(0)}$. Phép liên hợp đổi dấu mỗi acgumen (@def:hol-argument).
3. Cho các đường thẳng là $\{ t v_j : t \in \mathbb{R} \}$ với $|v_j| = 1$ và $v_2 / v_1 = \cos\alpha + i \sin\alpha$. Ảnh của chúng là các tia $\{ s v_j^2 : s \ge 0 \}$, và theo @prop:hol-polar-product, $v_2^2 / v_1^2 = \cos 2\alpha + i \sin 2\alpha$. Trong @fig:hol-level-curves, tập $u = 0$ là cặp đường chéo, mà $z^2$ biến thành trục ảo, và tập $v = 0$ là cặp trục tọa độ, mà $z^2$ biến thành trục thực. Các tia trong ảnh gặp nhau dưới góc $\pi/2$, nên các đường thẳng tại $0$ gặp nhau dưới góc $\pi/4$. Phần 1 không áp dụng được, vì $f'(0) = 0$.
:::

::: solution exr:hol-looman
1. Nếu các đạo hàm riêng liên tục thì @thm:hol-cr-sufficient áp dụng được. Trong trường hợp tổng quát, bốn đạo hàm riêng không nhất thiết liên tục, và một hàm có các đạo hàm riêng không nhất thiết có đạo hàm toàn phần. Vì thế chứng minh không thể dùng @thm:hol-cauchy-riemann. Chứng minh của Looman và Menchoff dùng định lý phạm trù Baire.
2. Gọi $E$ là hàm của @ex:hol-exponential-cr. Khi đó $g(w) = E(-w)$, nên $g$ là hàm nguyên theo @prop:hol-rules. Ánh xạ $z \mapsto 1/z^4$ chỉnh hình trên $\mathbb{C} \setminus \{0\}$, và $f$ cũng vậy, theo quy tắc hàm hợp của @prop:hol-rules.
3. Với $t \neq 0$ thực, $t^4$ và $(it)^4$ đều là số thực $t^4$, nên $f(t) = f(it) = g(t^{-4}) = e^{-1/t^4}$. Vì $e^s \ge s$ với $s > 0$, ta có $0 < e^{-1/t^4} \le t^4$. Vậy các thương $f(t)/t$ và $f(it)/t$ dần tới $0$, và $u_x = v_x = u_y = v_y = 0$ tại $0$. Tại các điểm khác, @eq:hol-cauchy-riemann đúng theo phần 2 và @thm:hol-cauchy-riemann.
4. Với $z = t(1 + i)/\sqrt2$ ta có $z^2 = t^2 i$ và $z^4 = -t^4$. Vậy $f(z) = g(-t^{-4}) = e^{1/t^4}$, và nó dần tới $\infty$ khi $t \to 0$. Vậy $f$ không liên tục tại $0$, và theo @prop:hol-linear-approximation nó không khả vi phức tại đó.
:::

::: solution exr:hol-no-three
1. $|L_x y|^2 = |x|^2 |y|^2$ với mọi $y$ nghĩa là $\langle (L_x^{\mathsf T} L_x - |x|^2 I) y, y \rangle = 0$ với mọi $y$. Ma trận $L_x^{\mathsf T} L_x - |x|^2 I$ đối xứng, và một ma trận đối xứng $B$ với $\langle By, y \rangle = 0$ với mọi $y$ thì bằng $0$, nhờ $\langle B(y + y'), y + y' \rangle = 0$.
2. $L_{u + tv} = L_u + t L_v$ do tính song tuyến tính, và $|u + tv|^2 = 1 + t^2$. Phần 1 cho $L_u^{\mathsf T} L_u + t (L_u^{\mathsf T} L_v + L_v^{\mathsf T} L_u) + t^2 L_v^{\mathsf T} L_v = (1 + t^2) I$. Với $L_u^{\mathsf T} L_u = L_v^{\mathsf T} L_v = I$, còn lại $t(L_u^{\mathsf T} L_v + L_v^{\mathsf T} L_u) = 0$ với mọi $t$.
3. $A^{\mathsf T} = L_v^{\mathsf T} L_u = -A$ theo phần 2. Ma trận vuông $L_u$ thỏa $L_u^{\mathsf T} L_u = I$, nên nó trực giao và cũng có $L_u L_u^{\mathsf T} = I$. Khi đó $A^{\mathsf T} A = L_v^{\mathsf T} L_u L_u^{\mathsf T} L_v = L_v^{\mathsf T} L_v = I$. Vậy $A^2 = -A^{\mathsf T} A = -I$.
4. $(\det A)^2 = \det(-I) = (-1)^3 = -1$, điều này không thể xảy ra với số thực $\det A$. Trong $\mathbb{R}^2$ ta được $\det(-I) = 1$, và không có mâu thuẫn: với $u = 1$ và $v = i$, ma trận $A$ là phép quay một góc $\pi/2$, tức là phép nhân với $i$.
:::
