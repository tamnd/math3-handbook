---
title: "Lời giải"
source: content/S16-euclidean-geometry/12-coordinate-proofs/solutions.md
source_hash: "284dd6b0"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cop-axes
1. $\left( \frac{-3 + 7}{2}, \frac{5 - 1}{2} \right) = (2, 2)$.
2. Theo @eq:cop-section với $m = 2$ và $n = 1$: $\left( \frac{0 + 2 \cdot 9}{3}, \frac{0 + 2 \cdot 6}{3} \right) = (6, 4)$.
3. Các chân đường vuông góc có được nhờ @thm:pll-perpendicular-exists. Chứng minh của @thm:cop-coordinates dùng tiên đề song song thông qua @cor:pll-perp-to-parallel: một đường thẳng vuông góc với trục tung thì cắt mọi đường thẳng đứng và vuông góc với chúng.
:::

::: answer chk:cop-lines
1. Hệ số góc là $\frac{-4 - 4}{3 - (-1)} = -2$, và đường thẳng là $y - 4 = -2(x + 1)$, hay $y = -2x + 2$.
2. Đường thẳng thứ hai là $y = -\frac32 x + \frac52$. Tích các hệ số góc là $\frac23 \cdot \left( -\frac32 \right) = -1$, nên hai đường thẳng vuông góc.
3. Nếu $m_1 = m_2$ thì hai đường thẳng song song hoặc trùng nhau, và chúng không nhất thiết cắt nhau. Chứng minh cần một điểm chung $P$.
:::

::: answer chk:cop-choosing
1. Khi đã chọn hệ trục, một hình chữ nhật được xác định bởi hai cạnh kề, nên nó cần 2 chữ, chẳng hạn $A = (0, 0)$, $B = (a, 0)$, $C = (a, c)$, $D = (0, c)$. Một hình vuông cần 1 chữ.
2. Cách đặt này chỉ có 2 chữ, và nó có một góc vuông tại $A$. Vậy bạn học sinh mới chứng minh điều đó cho hình chữ nhật.
3. Theo @eq:cop-median, $AD^2 = \frac{2 \cdot 16 + 2 \cdot 36 - 64}{4} = 10$, nên $AD = \sqrt{10} \approx 3.16$.
4. $p = 4$, $q = 1$, $u = 1$, $v = 3$, nên diện tích là $\frac12 |12 - 1| = \frac{11}{2}$.
:::

::: answer chk:cop-centres
1. $\left( \frac{-2 + 4 + 1}{3}, \frac{1 - 3 + 8}{3} \right) = (1, 2)$.
2. $H = \left( 0, -\frac{(-1) \cdot 4}{2} \right) = (0, 2)$, $O = \left( \frac32, \frac{4 - 4}{4} \right) = \left( \frac32, 0 \right)$ và $G = \left( 1, \frac23 \right)$. Khi đó $\frac13 (0 + 3) = 1$ và $\frac13 (2 + 0) = \frac23$. Ở đây $H = A$ và $O$ là trung điểm của $BC$: tam giác vuông tại $A$.
3. Đường thẳng $BC$ là trục hoành, nên đường thẳng đi qua $A$ vuông góc với nó là đường thẳng đứng đi qua $A$, tức là trục tung.
:::

::: answer chk:cop-circles
1. $(x + 4)^2 + (y - 1)^2 = 16 + 1 - 8 = 9$, nên tâm là $(-4, 1)$ và bán kính là 3.
2. Theo @eq:cop-tangent, $x - 3y = 10$.
3. Thế $y = 4 - x$: $x^2 + (4 - x)^2 = 4$ cho $x^2 - 4x + 6 = 0$, với biệt thức $16 - 24 < 0$. Vậy đường thẳng không cắt đường tròn.
:::

::: answer chk:cop-compare
1. Có nhiều câu trả lời. Chẳng hạn, định lý Varignon chứng minh bằng tọa độ tốt hơn, vì chứng minh chỉ dài hai dòng và bao quát mọi tứ giác. Định lý góc nội tiếp chứng minh tổng hợp tốt hơn, vì nó nói về góc.
2. Các công cụ của chương này chỉ kiểm tra được một góc có phải là góc vuông hay không, bằng hệ số góc. Chúng không so sánh được hai góc không vuông.
3. Chương 3. Chương này đã dùng nó trong chứng minh của @thm:cop-coordinates, thông qua @cor:pll-perp-to-parallel, và do đó trong mọi kết quả sau đó.
:::

## Bài tập

::: solution exr:cop-midpoints
(a) $(2, 1)$.

(b) $AB = \sqrt{8^2 + 4^2} = \sqrt{80} = 4\sqrt5 \approx 8.94$.

(c) $AP = \frac14 AB$, nên $t = \frac14$ trong @prop:cop-section: $P = (-2 + 2, 3 - 1) = (0, 2)$.
:::

::: solution exr:cop-slopes-classify
(a) Đường thẳng thứ hai là $y = 3x - \frac72$. Cả hai hệ số góc đều bằng 3, nên hai đường thẳng song song.

(b) Tích các hệ số góc là $-1$, nên chúng vuông góc.

(c) Các hệ số góc là $-\frac23$ và $\frac32$, có tích bằng $-1$, nên chúng vuông góc.

(d) Các hệ số góc là $2$ và $-2$, có tích bằng $-4$. Chúng không song song cũng không vuông góc.
:::

::: solution exr:cop-circle-centre
(a) $(x + 1)^2 + (y - 2)^2 = 9$.

(b) $x^2 + (y - 5)^2 = 25$: tâm là $(0, 5)$ và bán kính là 5.

(c) Đường tròn là $(x - 2)^2 + (y + 1)^2 = 9$. Với $(4, 1)$, vế trái bằng $4 + 4 = 8 < 9$, nên điểm này cách tâm một khoảng nhỏ hơn 3, và nó nằm trong đường tròn.
:::

::: solution exr:cop-right-check
Đặt $P = (1, 1)$, $Q = (5, 3)$ và $R = (3, 7)$. Khi đó $PQ^2 = 16 + 4 = 20$, $QR^2 = 4 + 16 = 20$ và $PR^2 = 4 + 36 = 40$. Vì $PQ^2 + QR^2 = PR^2$, @thm:pyt-converse cho một góc vuông tại $Q$. Bằng hệ số góc: $PQ$ có hệ số góc $\frac{2}{4} = \frac12$ và $QR$ có hệ số góc $\frac{4}{-2} = -2$, có tích bằng $-1$ (@thm:cop-perpendicular). Vì $PQ = QR$, tam giác này cũng cân.
:::

::: solution exr:cop-tangent-line
Theo @eq:cop-tangent, tiếp tuyến tại $(3, -4)$ là $3x - 4y = 25$, và tiếp tuyến tại $(-5, 0)$ là $-5x = 25$, tức là $x = -5$.
:::

::: solution exr:cop-centroid-numbers
(a) $(2, 3)$.

(b) $x_C = 3 \cdot 1 - 2 + 1 = 2$ và $y_C = 3 \cdot 2 - 5 - 1 = 0$, nên $C = (2, 0)$.
:::

::: solution exr:cop-parallelogram-fourth
Hai đường chéo $AC$ và $BD$ có cùng trung điểm, nên $x_D = x_A + x_C - x_B = 2$ và $y_D = y_A + y_C - y_B = 6$: $D = (2, 6)$. Kiểm tra: $AB$ và $DC$ có hệ số góc $\frac14$, còn $BC$ và $AD$ có hệ số góc 4.
:::

::: solution exr:cop-rhombus-diagonals
Với $A = (0, 0)$, $B = (a, 0)$, $D = (b, c)$ và $C = (a + b, c)$, điều kiện $AB = AD$ là $a^2 = b^2 + c^2$. Nếu $b = a$ hoặc $b = -a$ thì $c = 0$, điều này sai. Vậy $AC$ có hệ số góc $\frac{c}{a + b}$ và $BD$ có hệ số góc $\frac{c}{b - a}$. Tích của chúng là $\frac{c^2}{b^2 - a^2} = \frac{c^2}{-c^2} = -1$, nên $AC \perp BD$.
:::

::: solution exr:cop-rectangle-diagonals
Với cùng cách đặt, $AC^2 = (a + b)^2 + c^2$ và $BD^2 = (b - a)^2 + c^2$. Chúng bằng nhau khi $4ab = 0$, nên $b = 0$ vì $a > 0$. Khi đó $D = (0, c)$ và $C = (a, c)$. Các cạnh $AB$ và $DC$ nằm ngang, các cạnh $AD$ và $BC$ thẳng đứng, nên cả bốn góc đều vuông (@thm:cop-perpendicular), và $ABCD$ là hình chữ nhật. Điều này chứng minh lại @thm:pgm-rectangle-rhombus (a).
:::

::: solution exr:cop-parallelogram-law
Với cùng cách đặt, $AC^2 + BD^2 = (a + b)^2 + c^2 + (b - a)^2 + c^2 = 2a^2 + 2(b^2 + c^2) = 2\,AB^2 + 2\,AD^2$. Cách thứ hai: hai đường chéo cắt nhau tại trung điểm $M$ của mỗi đường, nên $AM$ là một đường trung tuyến của tam giác $ABD$, với $AM = \frac12 AC$ và $BM = \frac12 BD$. Theo @thm:cop-apollonius, $AB^2 + AD^2 = 2 \cdot \frac14 AC^2 + 2 \cdot \frac14 BD^2$. Nhân hai vế với 2.
:::

::: solution exr:cop-isosceles-medians
Trung điểm của $AC$ là $(b, h)$, nên bình phương đường trung tuyến kẻ từ $B$ là $(3b)^2 + h^2$. Trung điểm của $AB$ là $(-b, h)$, nên bình phương đường trung tuyến kẻ từ $C$ cũng là $(3b)^2 + h^2$. Cách đặt này được phép vì định lý chỉ nói về tam giác cân. Mọi tam giác cân đều đặt được theo cách này: đặt $BC$ trên trục hoành và gốc tọa độ tại trung điểm của $BC$. Khi đó $A$ nằm trên đường trung trực của $BC$ (@thm:iso-perp-bisector), tức là trục tung.
:::

::: solution exr:cop-perp-bisector-equation
Trung điểm là $(3, 3)$, và $AB$ có hệ số góc $\frac12$. Vậy đường trung trực có hệ số góc $-2$: $y - 3 = -2(x - 3)$, hay $2x + y = 9$. Cách thứ hai: $(x - 1)^2 + (y - 2)^2 = (x - 5)^2 + (y - 4)^2$ cho $-2x - 4y + 5 = -10x - 8y + 41$, nên $8x + 4y = 36$, hay $2x + y = 9$.
:::

::: solution exr:cop-centres-numbers
Ở đây $a = 4$, $b = -2$ và $c = 6$. Vậy $H = \left( 0, \frac{12}{4} \right) = (0, 3)$, $O = \left( 2, \frac{16 - 12}{8} \right) = \left( 2, \frac12 \right)$ và $G = \left( \frac43, \frac43 \right)$. Khi đó $OA^2 = 4 + \frac{49}{4}$, $OB^2 = 16 + \frac14$ và $OC^2 = 16 + \frac14$, đều bằng $\frac{65}{4}$. Ngoài ra $\frac13 (0 + 4) = \frac43$ và $\frac13 (3 + 1) = \frac43$.
:::

::: solution exr:cop-enlargement
(a) Một điểm $(X, Y)$ của ảnh là $(3x, 3y)$ với $y = 2x + 1$. Vậy $\frac{Y}{3} = 2 \cdot \frac{X}{3} + 1$, tức là $Y = 2X + 3$. Ảnh là đường thẳng $y = 2x + 3$, song song với đường thẳng ban đầu.

(b) Tương tự, $\left( \frac{X}{3} \right)^2 + \left( \frac{Y}{3} \right)^2 = 4$, nên ảnh là đường tròn $x^2 + y^2 = 36$, có bán kính 6.
:::

::: solution exr:cop-line-circle
(a) $x^2 + (2x - 5)^2 = 10$ cho $5x^2 - 20x + 15 = 0$, hay $x^2 - 4x + 3 = 0$. Vậy $x = 1$ hoặc $x = 3$, và các điểm chung là $(1, -3)$ và $(3, 1)$.

(b) $x^2 + (2x + k)^2 = 5$ cho $5x^2 + 4kx + k^2 - 5 = 0$. Biệt thức là $16k^2 - 20(k^2 - 5) = 100 - 4k^2$. Nó bằng 0 khi $k = 5$ hoặc $k = -5$. Kiểm tra: theo @exr:cop-distance-line, khoảng cách từ gốc tọa độ đến $2x - y = -k$ là $\frac{|k|}{\sqrt5} = \sqrt5$, đúng bằng bán kính.
:::

::: solution exr:cop-trapezoid-midsegment
Đặt $A = (0, 0)$, $B = (2a, 0)$, $D = (2c, 2h)$ và $C = (2b, 2h)$, với $a > 0$, $h \ne 0$ và $b > c$. Khi đó $DC$ nằm ngang, nên $DC \parallel AB$. Các trung điểm là $M = (c, h)$ và $N = (a + b, h)$. Vậy $MN$ nằm ngang và song song với $AB$, và $MN = a + b - c = \frac12 (2a + (2b - 2c)) = \frac12 (AB + DC)$. Cách đặt này có 4 chữ: 4 điểm cần $2 \cdot 4 - 3 = 5$ chữ, và điều kiện $AB \parallel DC$ bớt đi một chữ.
:::

::: solution exr:cop-shoelace
(a) $p = 5$, $q = 2$, $u = 2$, $v = 7$, nên diện tích là $\frac12 |35 - 4| = \frac{31}{2}$.

(b) Bốn số $x_i y_{i+1} - x_{i+1} y_i$ là $2 - 7 = -5$, $42 - 12 = 30$, $30 - 12 = 18$ và $2 - 5 = -3$. Tổng của chúng là 40, nên diện tích là 20.
:::

::: solution exr:cop-thales-converse
Đặt $P = (x, y)$. Khi đó $P \ne A$ và $P \ne B$. Nếu $PA$ thẳng đứng thì theo @thm:cop-perpendicular, $PB$ nằm ngang, nên $y = 0$ và $x = -r$, tức là $P = A$, điều này sai. Vậy $PA$ không thẳng đứng, và tương tự $PB$ cũng không thẳng đứng. Theo @thm:cop-perpendicular,
$$ \frac{y}{x + r} \cdot \frac{y}{x - r} = -1 , $$
nên $y^2 = r^2 - x^2$, và $x^2 + y^2 = r^2$.
:::

::: hint exr:cop-outside
(a) Dùng @eq:cop-distance để có $AP = t \cdot AB$, $BP = (t - 1) \cdot AB$, và do đó $AB + BP = AP$. Các điểm thỏa mãn phương trình của đường thẳng $AB$ ở @prop:cop-line. Sau đó dùng @def:prf-between. (b) $P = (1 + 3 \cdot 2, 1 + 3 \cdot 1) = (7, 4)$.
:::

::: hint exr:cop-varignon-line
Bước đi từ $P$ đến $Q$ bằng $\frac12$ bước đi từ $A$ đến $C$, và bước đi từ $Q$ đến $R$ bằng $\frac12$ bước đi từ $B$ đến $D$. Ba điểm $P$, $Q$, $R$ với $P \ne Q$ thẳng hàng khi và chỉ khi hai bước đi đều thẳng đứng hoặc có cùng hệ số góc (@prop:cop-line). Để có ví dụ, lấy $A = (0, 0)$, $B = (0, 1)$, $C = (1, 0)$ và $D = (1, 1)$: khi đó $P$, $Q$, $R$, $S$ đều nằm trên đường thẳng $y = \frac12$.
:::

::: hint exr:cop-distance-line
(a) Kiểm tra rằng $F$ thỏa mãn phương trình của $\ell$, và $OF \perp \ell$: nếu $p$ và $q$ khác 0, các hệ số góc là $\frac{q}{p}$ và $-\frac{p}{q}$. Khi đó $OF^2 = \frac{(p^2 + q^2) r^2}{(p^2 + q^2)^2}$. Theo @thm:iso-shortest, $OF$ là khoảng cách. (b) Trong hệ trục có gốc tọa độ tại $(x_0, y_0)$ và cùng các hướng, các tọa độ mới là $X = x - x_0$ và $Y = y - y_0$, và $\ell$ là $pX + qY = r - p x_0 - q y_0$. Với @ex:cop-foot, đường thẳng $2x - y = 1$ và điểm $(6, 1)$ cho $\frac{|12 - 1 - 1|}{\sqrt5} = 2\sqrt5$.
:::

::: hint exr:cop-line-points
$X_t$ nằm trên $\ell$ vì $tv = m \cdot tu$. Khi đó $P X_t^2 = t^2 (u^2 + v^2) = t^2$. Một điểm của $\ell$ có hoành độ $x$ là $X_t$ với $t = \frac{x - p}{u}$, và không ứng với số $t$ nào khác.
:::

::: hint exr:cop-euler-isosceles
$AB^2 = a^2 + b^2$ và $AC^2 = a^2 + c^2$, và $b^2 = c^2$ với $b \ne c$ có nghĩa là $c = -b$. Khi đó $x_O = x_G = x_H = 0$. Đường thẳng Euler là trục đối xứng của tam giác, tức là đường thẳng đi qua $A$ và trung điểm của $BC$.
:::

::: hint exr:cop-incentre
(a) Khoảng cách từ $(x, y)$ đến trục hoành là $|y|$, và đến trục tung là $|x|$. Cạnh thứ ba nằm trên đường thẳng $3x + 4y = 12$, nên $\frac{|7s - 12|}{5} = s$. Vì $I$ nằm trong tam giác nên $7s < 12$, và $s = 1$. (b) $a = 5$, $b = 3$, $c = 4$, và $\frac{5 \cdot (0, 0) + 3 \cdot (4, 0) + 4 \cdot (0, 3)}{12} = (1, 1)$. Tổng quát, theo công thức khoảng cách, $a$, $b$ và $c$ là các căn bậc hai, và tính toán với chúng rất dài.
:::

::: hint exr:cop-nine-point
(a) Lấy trung bình cộng các tọa độ của $O$ và $H$, với $y_H = -\frac{2bc}{2a}$. (b) Ba điểm là $D = \left( \frac{b + c}{2}, 0 \right)$, $(0, 0)$ và $\left( 0, \frac{a^2 - bc}{2a} \right)$. Với mỗi điểm, hiệu các tọa độ của nó với các tọa độ của $N$ là $\pm\frac{b + c}{4}$ và $\pm\frac{a^2 - bc}{4a}$. (c) Chứng minh rằng $R^2 - 4\,ND^2 = \frac{(c - b)^2 - (b + c)^2}{4} + \frac{(a^2 + bc)^2 - (a^2 - bc)^2}{4a^2} = -bc + bc = 0$. (d) Điểm $N$ và số $R$ không phụ thuộc vào hệ trục. Lần lượt đặt mỗi cạnh lên trục hoành.
:::
