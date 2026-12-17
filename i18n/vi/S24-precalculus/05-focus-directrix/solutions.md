---
title: "Lời giải"
source: content/S24-precalculus/05-focus-directrix/solutions.md
source_hash: "9a897c66"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:fdx-parabola
1. Với $x^2 = 20y$, $4f = 20$ và $f = 5$: tiêu điểm là $(0, 5)$ và đường chuẩn là $y = -5$. Với $y^2 = 6x$, $f = \frac{3}{2}$: tiêu điểm là $\left(\frac{3}{2}, 0\right)$ và đường chuẩn là $x = -\frac{3}{2}$.
2. Đỉnh là $(0, 0)$ và tiêu điểm thấp hơn nó 2 đơn vị, nên $f = -2$ và parabol là $x^2 = -8y$.
3. Hoàn thành bình phương: $y = -(x - 1)^2 + 1$, nên $h = k = 1$ và $a = -1$, với $\frac{1}{4a} = -\frac{1}{4}$. Tiêu điểm là $\left(1, \frac{3}{4}\right)$ và đường chuẩn là $y = \frac{5}{4}$.
4. Tiêu điểm là $(0, 1)$, và khoảng cách là $\sqrt{36 + 64} = 10$. Đường chuẩn là $y = -1$, cách một khoảng $9 + 1 = 10$.
:::

::: answer chk:fdx-reflection
1. Theo $f = \frac{w^2}{16h}$, $f = \frac{1.44}{3.2} = 0.45$ m tính từ đáy.
2. Ở đây $F = (0, 1)$ và $D = (2, -1)$, với trung điểm $M = (1, 0)$. Đường thẳng qua $M$ và $(2, 1)$ có hệ số góc 1, nên nó là $y = x - 1$. Khi đó $x^2 = 4x - 4$ cho $(x - 2)^2 = 0$, nên $x = 2$ là điểm chung duy nhất.
3. Ở đây $c = 4$, nên mọi tiếng vọng đều đi qua tiêu điểm còn lại $(4, 0)$.
4. Nó chạm vào đỉnh theo phương vuông góc và đi thẳng ngược lại dọc theo trục, qua tiêu điểm.
:::

::: answer chk:fdx-eccentricity
1. $x^2 + y^2 = (x + 1)^2$ cho $y^2 = 2x + 1$, một parabol có đỉnh $\left(-\frac{1}{2}, 0\right)$.
2. $4x^2 + 4y^2 = (x + 4)^2$ cho $3x^2 - 8x + 4y^2 = 16$, và hoàn thành bình phương, $3\left(x - \frac{4}{3}\right)^2 + 4y^2 = \frac{64}{3}$. Vậy tâm là $\left(\frac{4}{3}, 0\right)$, với $a = \frac{8}{3}$ và $c = \frac{4}{3}$. Tiêu điểm còn lại là $\left(\frac{8}{3}, 0\right)$.
3. Ở đây $e = 3 > 1$, nên nó là một đường hypebol.
4. Chúng đồng dạng: theo chứng minh của @prop:fdx-same-shape, đường thứ hai là phép phóng to của đường thứ nhất với tỉ số $\frac{5}{2}$.
:::

::: answer chk:fdx-ellipse-hyperbola
1. Ở đây $a = 10$, $b = 6$ và $c = 8$, nên $e = 0.8$ và các đường chuẩn là $x = \pm 12.5$.
2. Ở đây $a = 3$, $b = 4$ và $c = 5$, nên $e = \frac{5}{3}$ và các đường chuẩn là $x = \pm\frac{9}{5}$.
3. Ở đây $c = ae = 6$ và $b = \sqrt{100 - 36} = 8$. Các tiêu điểm là $(\pm 6, 0)$ và các đường chuẩn là $x = \pm\frac{50}{3}$.
4. Không, trong cả hai trường hợp. Trên đường elip, $|x| \leq a < \frac{a}{e}$. Trên đường hypebol, $|x| \geq a > \frac{a}{e}$.
:::

::: answer chk:fdx-orbits
1. Gần nhất $57.9 \times 0.794 \approx 46.0$ triệu km, xa nhất $57.9 \times 1.206 \approx 69.8$ triệu km.
2. Ở đây $a = 13$ và $b = 5$, nên $c = 12$. Họ đứng trên trục dài, cách tâm 12 m, tức là cách các bức tường ở hai đầu 1 m.
3. Không. Một parabol không phải là một đường cong khép kín, nên sao chổi đi qua Mặt Trời một lần rồi đi mất vĩnh viễn.
:::

## Bài tập

::: solution exr:fdx-focus-read
(a) $x^2 = 12y$, nên $f = 3$: tiêu điểm là $(0, 3)$, đường chuẩn là $y = -3$, và các điểm ngang tầm tiêu điểm là $(\pm 6, 3)$. (b) $4f = -8$, nên $f = -2$: tiêu điểm là $(-2, 0)$ và đường chuẩn là $x = 2$; parabol mở sang trái, đi qua $(-2, \pm 4)$. (c) $f = \frac{1}{2}$: tiêu điểm là $\left(0, \frac{1}{2}\right)$, đường chuẩn là $y = -\frac{1}{2}$, và các điểm là $\left(\pm 1, \frac{1}{2}\right)$.
:::

::: solution exr:fdx-from-data
(a) $f = 3$, nên $x^2 = 12y$. (b) Đỉnh nằm chính giữa $(2, 1)$ và đường thẳng, tại $(2, -1)$, và $f = 2$. Vậy $(x - 2)^2 = 8(y + 1)$. Tính trực tiếp: $(x - 2)^2 + (y - 1)^2 = (y + 3)^2$ cho $(x - 2)^2 = 8y + 8$.
:::

::: solution exr:fdx-vertex-form
$y = (x - 2)^2 + 3$, nên đỉnh là $(2, 3)$ và $a = 1$, với $\frac{1}{4a} = \frac{1}{4}$. Tiêu điểm là $\left(2, \frac{13}{4}\right)$ và đường chuẩn là $y = \frac{11}{4}$.
:::

::: solution exr:fdx-ecc-read
(a) $a = 13$, $b = 12$ và $c = 5$, nên $e = \frac{5}{13}$, các tiêu điểm là $(\pm 5, 0)$ và các đường chuẩn là $x = \pm\frac{169}{5}$. (b) $a = 3$, $b = 4$ và $c = 5$, nên $e = \frac{5}{3}$, các tiêu điểm là $(\pm 5, 0)$ và các đường chuẩn là $x = \pm\frac{9}{5}$.
:::

::: solution exr:fdx-name-e
Theo @thm:fdx-eccentricity, đó là một đường elip với $e = \frac{1}{3}$, một parabol với $e = 1$ và một đường hypebol với $e = 3$. Với $e = 1$, $x^2 + y^2 = (x + 2)^2$ cho $y^2 = 4x + 4 = 4(x + 1)$, với đỉnh $(-1, 0)$ và $f = 1$.
:::

::: solution exr:fdx-tangent-slope
Ở đây $F = (0, 2)$ và $D = (4, -2)$, với trung điểm $M = (2, 0)$. Đường thẳng qua $M$ và $(4, 2)$ có hệ số góc 1, nên nó là $y = x - 2$. Khi đó $x^2 = 8x - 16$ cho $(x - 4)^2 = 0$: một điểm chung.
:::

::: solution exr:fdx-headlamp
Vành nằm tại $(10, 6)$ trên $x^2 = 4fy$, nên $100 = 24f$ và $f = \frac{25}{6} \approx 4.17$ cm tính từ đáy.
:::

::: solution exr:fdx-focal-chord
Tiêu điểm là $(f, 0)$ và dây cung là đường thẳng $x = f$. Khi đó $y^2 = 4f^2$ và $y = \pm 2f$, nên độ dài là $4f$. Với $y^2 = 12x$, $f = 3$: vẽ đỉnh $(0, 0)$ và các điểm $(3, \pm 6)$.
:::

::: solution exr:fdx-ellipse-from-data
Ở đây $c = 3$ và $\frac{a}{e} = \frac{a^2}{c} = 12$, nên $a^2 = 36$ và $b^2 = 36 - 9 = 27$. Đường elip là $\frac{x^2}{36} + \frac{y^2}{27} = 1$, với $e = \frac{3}{6} = \frac{1}{2}$.
:::

::: solution exr:fdx-hyperbola-from-data
Từ $\frac{a}{e} = \frac{1}{2}$ và $e = 2$, ta có $a = 1$ và $c = ae = 2$, nên $b^2 = 4 - 1 = 3$. Đường hypebol là $x^2 - \frac{y^2}{3} = 1$.
:::

::: solution exr:fdx-e-two
$x^2 + y^2 = 4(x + 3)^2$ cho $3x^2 + 24x + 36 - y^2 = 0$. Hoàn thành bình phương, $3(x + 4)^2 - y^2 = 12$, hay $\frac{(x + 4)^2}{4} - \frac{y^2}{12} = 1$. Tâm là $(-4, 0)$, với $a = 2$ và $c = \sqrt{4 + 12} = 4$, nên các tiêu điểm là $(0, 0)$ và $(-8, 0)$, và $\frac{c}{a} = 2 = e$.
:::

::: solution exr:fdx-mars
Gần nhất $227.9 \times 0.9066 \approx 206.6$ triệu km, xa nhất $227.9 \times 1.0934 \approx 249.2$ triệu km. Tỉ số là $\frac{b}{a} = \sqrt{1 - 0.0934^2} \approx 0.996$, nên quỹ đạo tròn với sai lệch dưới nửa phần trăm.
:::

::: solution exr:fdx-gallery
Ở đây $a = 10$ và $b = 8$, nên $c = 6$. Họ đứng trên trục dài, cách tâm 6 m, tức là cách các bức tường ở hai đầu 4 m. Mỗi tiếng vọng đi quãng đường $2a = 20$ m.
:::

::: hint exr:fdx-isosceles
Tìm chỗ đường thẳng qua $M = \left(\frac{x_0}{2}, 0\right)$ và $P$ cắt trục $y$. Sau đó so sánh $FT$ với $PD$.
:::

::: solution exr:fdx-isosceles
Tiếp tuyến đi qua $M = \left(\frac{x_0}{2}, 0\right)$ với hệ số góc $\frac{2y_0}{x_0}$, nên nó là $y = \frac{2y_0}{x_0}\left(x - \frac{x_0}{2}\right)$, và tại $x = 0$ nó cho $y = -y_0$. Vậy $T = (0, -y_0)$, và $FT = f + y_0$. Ngoài ra $FP = PD = y_0 + f$, nên tam giác $FPT$ cân, và các góc của nó tại $P$ và $T$ bằng nhau. Đường thẳng đứng qua $P$ song song với trục $TF$, nên góc giữa tiếp tuyến phía trên $P$ và đường thẳng này bằng góc $FTP$, vì chúng là hai góc đồng vị. Đó chính là góc $FPT$, giữa $PF$ và tiếp tuyến phía dưới $P$. Vậy tia đi xuống đến $P$ và tia $PF$ tạo các góc bằng nhau với tiếp tuyến.
:::

::: hint exr:fdx-semi-latus
Với cách thứ hai, đầu mút $(c, \ell)$ của dây cung nằm ngay phía trên $F_2$, nên khoảng cách từ nó đến đường chuẩn là $\frac{a}{e} - c$.
:::

::: solution exr:fdx-semi-latus
Từ phương trình: tại $x = c$, $y^2 = b^2\left(1 - \frac{c^2}{a^2}\right) = \frac{b^4}{a^2}$, nên $\ell = \frac{b^2}{a}$. Từ đường chuẩn: điểm $(c, \ell)$ cách $F_2$ một khoảng $\ell$ và cách đường chuẩn một khoảng $\frac{a}{e} - c$. Vậy $\ell = e\left(\frac{a}{e} - c\right) = a - ec = a - \frac{c^2}{a} = \frac{a^2 - c^2}{a} = \frac{b^2}{a}$.
:::

::: hint exr:fdx-comet
Theo @prop:fdx-perihelion, $a(1 - e) = 0.5$ và $a(1 + e) = 31.5$. Cộng hai phương trình.
:::

::: solution exr:fdx-comet
Cộng lại, $2a = 32$, nên $a = 16$, và $ae = 31.5 - 16 = 15.5$, nên $e = 0.96875$. Khi đó $b = \sqrt{256 - 15.5^2} = \sqrt{15.75} \approx 3.97$ au. Chu kỳ là $16^{3/2} = 64$ năm.
:::

::: hint exr:fdx-hyperbola-reflect
Chép lại chứng minh của @prop:fdx-ellipse-reflection. Lấy đối xứng $F_2$ qua $m$, và dùng $PF_1 - PF_2 = 2a$ trên nhánh bên phải.
:::

::: solution exr:fdx-hyperbola-reflect
Gọi $F_2'$ là ảnh đối xứng của $F_2$ qua $m$. Vì $m$ là phân giác của góc $F_1PF_2$, phép đối xứng biến tia $PF_2$ thành tia $PF_1$, nên $F_2'$ nằm trên tia $PF_1$ với $PF_2' = PF_2$. Trên nhánh bên phải, $PF_1 - PF_2 = 2a > 0$, nên $F_2'$ nằm giữa $P$ và $F_1$, và $F_1F_2' = PF_1 - PF_2 = 2a$. Cho $Q \neq P$ nằm trên $m$. Khi đó $QF_2 = QF_2'$. Đường thẳng $F_1F_2'$ là đường thẳng $PF_1$, đường này chỉ gặp $m$ tại $P$, nên $Q$, $F_1$ và $F_2'$ tạo thành một tam giác. Theo bất đẳng thức tam giác, $|QF_1 - QF_2'| < F_1F_2'$, tức là $|QF_1 - QF_2| < 2a$, và $Q$ không nằm trên đường hypebol.
:::

::: hint exr:fdx-two-tangents
Tiếp tuyến tại $(2ft, ft^2)$ có hệ số góc $t$, nên nó là $y = tx - ft^2$. Các đầu mút $t_1$ và $t_2$ của một dây cung đi qua $F = (0, f)$ thỏa mãn $t_1t_2 = -1$.
:::

::: solution exr:fdx-two-tangents
Theo @lem:fdx-bisector-tangent, tiếp tuyến tại $(2ft, ft^2)$ có hệ số góc $\frac{2ft}{2f} = t$, nên nó là $y = tx - ft^2$. Hệ số góc từ $F$ đến điểm này là $\frac{ft^2 - f}{2ft} = \frac{1}{2}\left(t - \frac{1}{t}\right)$. Hai đầu mút nằm trên cùng một đường thẳng qua $F$, nên $t_1 - \frac{1}{t_1} = t_2 - \frac{1}{t_2}$, tức là $(t_1 - t_2)\left(1 + \frac{1}{t_1t_2}\right) = 0$. Vì $t_1 \neq t_2$, ta có $t_1t_2 = -1$, nên hai tiếp tuyến vuông góc với nhau. Chúng gặp nhau tại chỗ $t_1x - ft_1^2 = t_2x - ft_2^2$, tức là tại $x = f(t_1 + t_2)$ và $y = ft_1t_2 = -f$, điểm này nằm trên đường chuẩn.
:::
