---
title: Lời giải
source: content/S23-vectors-and-complex-numbers/07-complex-plane/solutions.md
source_hash: "81a1e2d2"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:plane-points
1. Điểm $2 - 3i$ nằm sang phải 2 đơn vị và xuống dưới 3 đơn vị, còn $-1 + i$ nằm sang trái 1 đơn vị và lên trên 1 đơn vị. Số $-4$ nằm trên trục thực và $3i$ nằm trên trục ảo.
2. $z + w = 1 + 4i$, $w - z = -3 + 2i$ và $3z = 6 + 3i$.
3. Đỉnh thứ tư là $(1 + 2i) + (3 + i) = 4 + 3i$.
:::

::: answer chk:plane-modulus
1. $10$, $7$, $5$ và $\sqrt{13}$.
2. $|3 - 4i|^3 = 125$, và $\frac{|1 + i|}{|1 - i|} = \frac{\sqrt{2}}{\sqrt{2}} = 1$.
3. $|(2 - i) - (-1 + 3i)| = |3 - 4i| = 5$.
4. Có. $(2 - i)(-1 + 2i) = -2 + 4i + i - 2i^2 = 5i$ là số thuần ảo. Tích vô hướng $2 \cdot (-1) + 1 \cdot 2 = 0$ cũng cho cùng kết luận.
:::

::: answer chk:plane-circles
1. Tâm $3 - i$ và bán kính 4. Phương trình thứ hai là $2|z - 2| = 6$, tức là $|z - 2| = 3$: tâm 2 và bán kính 3.
2. $|(1 + 2i) - (4 + 6i)| = |-3 - 4i| = 5$, nên điểm này nằm trên đường tròn.
3. Các điểm cách đều $-i$ và $i$: đó là đường trung trực của đoạn thẳng nối $-i$ và $i$, tức là trục thực.
:::

::: answer chk:plane-reflections
1. $\overline{z} = -2 - 5i$, $-z = 2 - 5i$, $iz = -2i + 5i^2 = -5 - 2i$, và ảnh đối xứng qua trục ảo là $-\overline{z} = 2 + 5i$.
2. Các đỉnh được biến thành $0$, $i$, $-1 + i$ và $-1$. Ảnh là hình vuông đã quay một góc $90^\circ$ quanh 0.
3. $2 + i(5 - 2) = 2 + 3i$.
:::

## Bài tập

::: solution exr:plane-draw
$z = 1 + 3i$, $\overline{z} = 1 - 3i$, $-z = -1 - 3i$, $iz = -3 + i$, $2z = 2 + 6i$ và $z - 4 = -3 + 3i$.
:::

::: solution exr:plane-modulus-compute
(a) $\sqrt{144 + 25} = 13$. (b) $6$. (c) $\sqrt{3 + 1} = 2$. (d) $\sqrt{\frac{9}{25} + \frac{16}{25}} = 1$. (e) $|2 - i|\,|2 + i| = \sqrt{5}\sqrt{5} = 5$; quả thật tích bằng $5$.
:::

::: solution exr:plane-distance-compute
(a) $|3 + 4i| = 5$. (b) $|5 - 12i| = 13$. (c) $|2i| = 2$.
:::

::: solution exr:plane-sum-draw
$z + w = 5 + i$ và $z - w = -1 + 3i$. Mũi tên của $z - w$ đi từ điểm $w$ đến điểm $z$.
:::

::: solution exr:plane-circle-read
(a) Tâm $4i$, bán kính 3. (b) Tâm $-2 - 5i$, bán kính 1. (c) $3|z - 2| = 9$, nên tâm 2 và bán kính 3. (d) $z - 1 + i = z - (1 - i)$, nên tâm $1 - i$ và bán kính $\sqrt{2}$. Đường tròn này đi qua 0.
:::

::: solution exr:plane-reflect
Qua trục thực: $\overline{z} = 4 + 3i$. Qua trục ảo: $-\overline{z} = -4 - 3i$. Phép quay: $iz = 4i - 3i^2 = 3 + 4i$.
:::

::: solution exr:plane-fourth-corner
Đặt $A = 1$, $B = 3 + 2i$ và $C = -1 + 3i$. Đỉnh thứ tư đối diện với một trong ba điểm, và nó bằng tổng của hai đỉnh kề trừ đi đỉnh đối diện. Đối diện với $C$: $A + B - C = 5 - i$. Đối diện với $B$: $A + C - B = -3 + i$. Đối diện với $A$: $B + C - A = 1 + 5i$.
:::

::: solution exr:plane-modulus-rules
(a) $5^5 = 3125$. (b) $(\sqrt{2})^{10} = 32$. (c) $\frac{(\sqrt{5})^3}{(\sqrt{5})^2} = \sqrt{5}$. (d) $|1 + i\sqrt{3}| = 2$ và $|1 - i| = \sqrt{2}$, nên $|z| = \frac{2^4}{(\sqrt{2})^6} = \frac{16}{8} = 2$.
:::

::: solution exr:plane-regions-draw
(a) Phần bên trong đường tròn tâm $-2i$ bán kính 2; biên vẽ nét đứt. (b) Hình vành khăn nằm giữa hai đường tròn tâm 1 bán kính 2 và 3; đường tròn trong vẽ nét đứt và đường tròn ngoài vẽ nét liền. (c) Nửa bên phải của hình tròn $|z| \le 2$, biên vẽ nét liền, kể cả đoạn thẳng nối $-2i$ và $2i$. (d) Dải nằm ngang giữa hai đường thẳng $y = -1$ và $y = 1$, biên vẽ nét đứt.
:::

::: solution exr:plane-bisector
Với $z = x + yi$: $(x + 1)^2 + y^2 = x^2 + (y - 3)^2$, nên $2x + 1 = -6y + 9$, và $x + 3y = 4$. Đây là đường trung trực của đoạn thẳng nối $-1$ và $3i$. Kiểm tra: trung điểm $-\frac{1}{2} + \frac{3}{2}i$ thỏa mãn $-\frac{1}{2} + \frac{9}{2} = 4$.
:::

::: solution exr:plane-lattice
Ta cần $a^2 + b^2 = 25$ với hai số nguyên. Các số chính phương không vượt quá 25 là $0, 1, 4, 9, 16, 25$, và các cặp có tổng bằng 25 là $0 + 25$ và $9 + 16$. Vậy $z$ là một trong các số $\pm 5$, $\pm 5i$, $\pm 3 \pm 4i$ và $\pm 4 \pm 3i$: có 12 số.
:::

::: solution exr:plane-sqrt-modulus
Với $15 + 8i$: $x^2 - y^2 = 15$ và $x^2 + y^2 = |15 + 8i| = 17$, nên $x^2 = 16$ và $y^2 = 1$. Vì $2xy = 8 > 0$ nên các căn là $\pm(4 + i)$. Kiểm tra: $(4 + i)^2 = 16 + 8i - 1 = 15 + 8i$.

Với $-3 - 4i$: $x^2 - y^2 = -3$ và $x^2 + y^2 = 5$, nên $x^2 = 1$ và $y^2 = 4$. Vì $2xy = -4 < 0$ nên các căn là $\pm(1 - 2i)$. Kiểm tra: $(1 - 2i)^2 = 1 - 4i - 4 = -3 - 4i$.
:::

::: solution exr:plane-perpendicular
(a) $\overline{z}w = (3 - 2i)(-2 + 3i) = -6 + 9i + 4i - 6i^2 = 13i$ là số thuần ảo: vuông góc. (b) $\overline{z}w = (1 + 2i)(-3 + 6i) = -3 + 6i - 6i + 12i^2 = -15$ là số thực: cùng phương. Quả thật $w = -3z$. (c) $\overline{z}w = (2 - i)(1 + 3i) = 2 + 6i - i - 3i^2 = 5 + 5i$: không thuộc trường hợp nào.
:::

::: solution exr:plane-apollonius
Với $z = x + yi$: $(x - 4)^2 + y^2 = 9(x^2 + y^2)$, nên $8x^2 + 8x + 8y^2 = 16$ và $x^2 + x + y^2 = 2$. Thêm bớt để được bình phương đầy đủ: $\left(x + \frac{1}{2}\right)^2 + y^2 = \frac{9}{4}$. Tập hợp cần tìm là đường tròn tâm $-\frac{1}{2}$ bán kính $\frac{3}{2}$. Kiểm tra: $z = 1$ cho $|1 - 4| = 3 = 3|1|$, và $z = -2$ cho $|-6| = 6 = 3|-2|$.
:::

::: hint exr:plane-diagonals
Viết $|z + w|^2$ và $|z - w|^2$ như trong chứng minh của @thm:plane-triangle.
:::

::: solution exr:plane-diagonals
(a) Như trong chứng minh của @thm:plane-triangle,
$$ |z + w|^2 = |z|^2 + |w|^2 + 2\operatorname{Re}(\overline{z}w), \qquad |z - w|^2 = |z|^2 + |w|^2 - 2\operatorname{Re}(\overline{z}w). $$
Cộng hai đẳng thức này.

(b) Hình bình hành có các đỉnh $0$, $z$, $w$ và $z + w$ có hai cạnh dài $|z|$, hai cạnh dài $|w|$, và hai đường chéo dài $|z + w|$ và $|z - w|$. Vậy tổng bình phương hai đường chéo bằng tổng bình phương bốn cạnh.
:::

::: hint exr:plane-reverse-triangle
Viết $z = (z - w) + w$ và dùng @thm:plane-triangle. Sau đó đổi vai trò của $z$ và $w$.
:::

::: solution exr:plane-reverse-triangle
Theo @thm:plane-triangle, $|z| = |(z - w) + w| \le |z - w| + |w|$, nên $|z| - |w| \le |z - w|$. Đổi vai trò của $z$ và $w$: $|w| - |z| \le |w - z| = |z - w|$. Số $\big||z| - |w|\big|$ bằng một trong hai số $|z| - |w|$ và $|w| - |z|$, nên nó không vượt quá $|z - w|$.

Trong tam giác có các đỉnh $0$, $z$ và $w$, độ dài các cạnh là $|z|$, $|w|$ và $|z - w|$. Bất đẳng thức nói rằng mỗi cạnh dài ít nhất bằng hiệu của hai cạnh còn lại.
:::

::: hint exr:plane-apollonius-general
Bình phương hai vế, nhóm các số hạng, rồi chia cho $1 - k^2 \ne 0$. Đặt $m = \frac{k^2}{k^2 - 1}$ và thêm bớt để được bình phương đầy đủ.
:::

::: solution exr:plane-apollonius-general
(a) Với $z = x + yi$: $x^2 + y^2 = k^2\left((x - 1)^2 + y^2\right)$, nên $(1 - k^2)(x^2 + y^2) + 2k^2 x - k^2 = 0$. Chia cho $1 - k^2$ và dùng $m = \frac{k^2}{k^2 - 1}$:
$$ x^2 + y^2 - 2mx + m = 0, \qquad \text{nên} \qquad (x - m)^2 + y^2 = m^2 - m. $$
Ở đây $m^2 - m = m(m - 1) = \frac{k^2}{(k^2 - 1)^2} > 0$. Vậy tập hợp cần tìm là đường tròn tâm $\frac{k^2}{k^2 - 1}$ bán kính $\frac{k}{|k^2 - 1|}$. Với $k = 2$: tâm $\frac{4}{3}$ và bán kính $\frac{2}{3}$. Đường tròn này cắt trục thực tại $2$ và $\frac{2}{3}$, và quả thật $|2| = 2|2 - 1|$ và $\frac{2}{3} = 2 \cdot \frac{1}{3}$.

(b) Với $k = 1$, các điểm cách đều 0 và 1. Chúng tạo thành đường trung trực, tức là đường thẳng $\operatorname{Re} z = \frac{1}{2}$.
:::

::: hint exr:plane-unit-circle
Với (a), dùng $|z|^2 = z\overline{z}$. Với (b), một số $w$ thỏa mãn $\overline{w} = -w$ có phần thực $\frac{w + \overline{w}}{2} = 0$. Với (c), mũi tên từ $1$ đến $z$ và mũi tên từ $-1$ đến $z$ là các vectơ của $z - 1$ và $z + 1$.
:::

::: solution exr:plane-unit-circle
(a) Nếu $|z| = 1$ thì $z\overline{z} = 1$ và $z \ne 0$, nên $\overline{z} = \frac{1}{z}$. Nếu $\overline{z} = \frac{1}{z}$ thì $|z|^2 = z\overline{z} = 1$, nên $|z| = 1$.

(b) Đặt $w = \frac{z + 1}{z - 1}$. Theo (a),
$$ \overline{w} = \frac{\overline{z} + 1}{\overline{z} - 1} = \frac{\frac{1}{z} + 1}{\frac{1}{z} - 1} = \frac{1 + z}{1 - z} = -w. $$
Vậy $\operatorname{Re} w = \frac{w + \overline{w}}{2} = 0$. Ngoài ra $w \ne 0$ vì $z \ne -1$. Vậy $w$ là số thuần ảo.

(c) Đặt $u = z - 1$ và $v = z + 1$. Khi đó $\overline{u}v = |u|^2 \frac{v}{u} = |u|^2 w$ là số thuần ảo. Theo @rem:plane-dot, mũi tên từ $1$ đến $z$ và mũi tên từ $-1$ đến $z$ vuông góc với nhau. Vậy tam giác có các đỉnh $-1$, $1$ và $z$ vuông tại $z$. Đây chính là góc nội tiếp chắn nửa đường tròn (@thm:dot-thales): đoạn thẳng nối $-1$ và $1$ là một đường kính của đường tròn $|z| = 1$.
:::

::: hint exr:plane-square-turn
Với (a), quay mũi tên từ đỉnh thứ nhất đến đỉnh thứ hai một góc $90^\circ$ theo mỗi chiều, như trong @ex:plane-square. Với (b), so sánh mỗi cạnh của tứ giác với cạnh tiếp theo.
:::

::: solution exr:plane-square-turn
(a) Đặt $A = 2 + i$ và $B = 5 + 3i$, khi đó $B - A = 3 + 2i$. Quay ngược chiều kim đồng hồ: $i(3 + 2i) = -2 + 3i$, cho các đỉnh $B + (-2 + 3i) = 3 + 6i$ và $A + (-2 + 3i) = 4i$. Quay cùng chiều kim đồng hồ: $-i(3 + 2i) = 2 - 3i$, cho các đỉnh $7$ và $4 - 2i$.

(b) Mũi tên của cạnh thứ nhất, từ $z$ đến $iz$, là $iz - z$. Mũi tên của cạnh thứ hai là $-z - iz = i(iz - z)$, tức là mũi tên thứ nhất quay một góc $90^\circ$. Tương tự, $-iz + z = i(-z - iz)$ và $z + iz = i(z - iz)$, nên mỗi cạnh là cạnh đứng trước nó quay một góc $90^\circ$. Vậy bốn cạnh có độ dài bằng nhau và mỗi góc đều là góc vuông, nên tứ giác là hình vuông.

(c) Với $z = a + bi$, $i\overline{z} = i(a - bi) = b + ai$. Điểm $(a, b)$ được biến thành $(b, a)$, và phép đổi chỗ hai tọa độ chính là phép đối xứng qua đường thẳng $y = x$.
:::

::: hint exr:plane-equilateral
Chứng minh rằng $|z_1 - z_2|^2 = 2 - 2\operatorname{Re}(\overline{z_1}z_2)$. Sau đó dùng $|z_1 + z_2| = |-z_3| = 1$ để tìm $\operatorname{Re}(\overline{z_1}z_2)$. Kết quả là mỗi cạnh đều dài $\sqrt{3}$.
:::
