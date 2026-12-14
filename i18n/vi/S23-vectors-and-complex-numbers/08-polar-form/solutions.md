---
title: Lời giải
source: content/S23-vectors-and-complex-numbers/08-polar-form/solutions.md
source_hash: "6887c737"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:polar-argument
1. $\arg(3i) = \pi/2$, $\arg(-5) = \pi$ và $\arg(1 - i) = -\pi/4$.
2. Ở đây $a < 0$ và $b > 0$, nên $\arg z = \arctan(-\sqrt{3}) + \pi = -\pi/3 + \pi = 2\pi/3$.
3. Không. Số $-\pi$ là một acgumen của $-2$, nhưng nó không thuộc $(-\pi, \pi]$. Acgumen chính là $\arg(-2) = \pi$.
4. Chẳng hạn $\pi/2$, $5\pi/2$ và $-3\pi/2$.
:::

::: answer chk:polar-form
1. $1 + i = \sqrt{2}\left(\cos\frac{\pi}{4} + i\sin\frac{\pi}{4}\right)$, $-3 = 3(\cos\pi + i\sin\pi)$ và $-2i = 2\left(\cos\left(-\frac{\pi}{2}\right) + i\sin\left(-\frac{\pi}{2}\right)\right)$.
2. $6\left(\frac{1}{2} + \frac{\sqrt{3}}{2}\,i\right) = 3 + 3\sqrt{3}\,i$.
3. Không, vì có dấu trừ. Dạng lượng giác của nó là $3\left(\cos\left(-\frac{\pi}{4}\right) + i\sin\left(-\frac{\pi}{4}\right)\right)$.
4. $\overline{z} = 2\left(\cos\left(-\frac{\pi}{5}\right) + i\sin\left(-\frac{\pi}{5}\right)\right)$ và $-z = 2\left(\cos\frac{6\pi}{5} + i\sin\frac{6\pi}{5}\right)$. Với acgumen chính, $-z = 2\left(\cos\left(-\frac{4\pi}{5}\right) + i\sin\left(-\frac{4\pi}{5}\right)\right)$.
:::

::: answer chk:polar-product
1. $6\left(\cos\frac{\pi}{2} + i\sin\frac{\pi}{2}\right) = 6i$.
2. $|3 + 4i| \cdot |5 - 12i| = 5 \cdot 13 = 65$.
3. Phép nhân với $-2$ là phép quay nửa vòng quanh $0$ và phép co giãn với hệ số $2$. Phép nhân với $3i$ là phép quay một phần tư vòng ngược chiều kim đồng hồ và phép co giãn với hệ số $3$.
4. $\arg z + \arg w = -\pi/2 - \pi/2 = -\pi$. Nhưng $zw = (-i)^2 = -1$, nên $\arg(zw) = \pi$. Hai góc này cách nhau $2\pi$.
:::

::: answer chk:polar-rotations
1. $3\left(\cos\frac{\pi}{3} + i\sin\frac{\pi}{3}\right) = \frac{3}{2} + \frac{3\sqrt{3}}{2}\,i$.
2. Phép quay nửa vòng quanh $1$ biến $z$ thành $2 \cdot 1 - z = 2 - (2 + i) = -i$.
3. Với $a = 0$ và $b = 2$: $b + i(b - a) = 2 + 2i$ và $a + i(b - a) = 2i$.
:::

## Bài tập

::: solution exr:polar-args-basic
(a) $0$. (b) $-\pi/2$. (c) Góc phần tư thứ hai: $\arctan(-1) + \pi = 3\pi/4$. (d) Góc phần tư thứ tư, $a > 0$: $\arctan(-1/\sqrt{3}) = -\pi/6$. (e) Góc phần tư thứ ba: $\arctan\sqrt{3} - \pi = \pi/3 - \pi = -2\pi/3$.
:::

::: solution exr:polar-to-cartesian
(a) $\sqrt{2} + \sqrt{2}\,i$. (b) $-3$. (c) $4\left(\frac{\sqrt{3}}{2} - \frac{1}{2}\,i\right) = 2\sqrt{3} - 2i$. (d) $-\frac{1}{2} + \frac{\sqrt{3}}{2}\,i$.
:::

::: solution exr:polar-to-polar
(a) $5\left(\cos\frac{\pi}{2} + i\sin\frac{\pi}{2}\right)$. (b) $2(\cos\pi + i\sin\pi)$. (c) $\sqrt{2}\left(\cos\left(-\frac{\pi}{4}\right) + i\sin\left(-\frac{\pi}{4}\right)\right)$. (d) $2\left(\cos\frac{2\pi}{3} + i\sin\frac{2\pi}{3}\right)$.

(e) Môđun là $\sqrt{27 + 9} = 6$. Số này nằm trong góc phần tư thứ ba, nên acgumen là $\arctan\frac{1}{\sqrt{3}} - \pi = \frac{\pi}{6} - \pi = -\frac{5\pi}{6}$. Vậy $-3\sqrt{3} - 3i = 6\left(\cos\left(-\frac{5\pi}{6}\right) + i\sin\left(-\frac{5\pi}{6}\right)\right)$.
:::

::: solution exr:polar-multiply-basic
$zw = 8\left(\cos\frac{\pi}{3} + i\sin\frac{\pi}{3}\right) = 4 + 4\sqrt{3}\,i$, vì $\frac{\pi}{12} + \frac{\pi}{4} = \frac{\pi}{3}$. Và $w/z = 2\left(\cos\frac{\pi}{6} + i\sin\frac{\pi}{6}\right) = \sqrt{3} + i$, vì $\frac{\pi}{4} - \frac{\pi}{12} = \frac{\pi}{6}$.
:::

::: solution exr:polar-times-i-basic
$iz = -5 + 2i$, một phép quay một phần tư vòng ngược chiều kim đồng hồ. $-z = -2 - 5i$, một phép quay nửa vòng. $-iz = 5 - 2i$, một phép quay một phần tư vòng cùng chiều kim đồng hồ. Bốn điểm này là bốn đỉnh của một hình vuông có tâm $0$.
:::

::: solution exr:polar-arg-traps
(a) Trong cuốn sách này, $\arg(-i) = -\pi/2$ và $\arg(-1 - i) = -3\pi/4$. Với miền $[0, 2\pi)$, các giá trị là $3\pi/2$ và $5\pi/4$.

(b) Số $-2 - 2\sqrt{3}\,i$ nằm trong góc phần tư thứ ba, nhưng $\arctan\sqrt{3} = \pi/3$ là một góc trong góc phần tư thứ nhất. Arctang cho hướng của số đối $2 + 2\sqrt{3}\,i$. Theo @eq:polar-arg-formula, giá trị đúng là $\pi/3 - \pi = -2\pi/3$.

(c) Theo @ex:polar-convert, $\arg z = 5\pi/6$, nên $\arg z + \arg w = 5\pi/3$. Tích là $zw = 3 - 2\sqrt{3}\,i + i^2 = 2 - 2\sqrt{3}\,i$. Nó nằm trong góc phần tư thứ tư, và $\arg(zw) = \arctan(-\sqrt{3}) = -\pi/3$. Hai góc này cách nhau $5\pi/3 - (-\pi/3) = 2\pi$.

(d) Với các số thực âm. Khi đó $\overline{z} = z$ và $\arg \overline{z} = \pi$, nhưng $-\arg z = -\pi$. Với mọi $z \ne 0$ khác, $-\arg z$ là một acgumen của $\overline{z}$ theo @eq:polar-conjugate, và nó thuộc $(-\pi, \pi)$.
:::

::: solution exr:polar-not-polar
(a) Một phép quay nửa vòng bỏ đi dấu trừ: $3\left(\cos\frac{6\pi}{5} + i\sin\frac{6\pi}{5}\right)$. Với acgumen chính $\frac{6\pi}{5} - 2\pi = -\frac{4\pi}{5}$, số này là $3\left(\cos\left(-\frac{4\pi}{5}\right) + i\sin\left(-\frac{4\pi}{5}\right)\right)$.

(b) $2\left(\cos\left(-\frac{\pi}{7}\right) + i\sin\left(-\frac{\pi}{7}\right)\right)$.

(c) $\sin\frac{\pi}{3} = \cos\frac{\pi}{6}$ và $\cos\frac{\pi}{3} = \sin\frac{\pi}{6}$, nên số này là $4\left(\cos\frac{\pi}{6} + i\sin\frac{\pi}{6}\right)$.
:::

::: solution exr:polar-exact-cos
Nhân ra: $(\sqrt{3} + i)(1 + i) = \sqrt{3} + \sqrt{3}\,i + i - 1 = (\sqrt{3} - 1) + (\sqrt{3} + 1)i$. Ở dạng lượng giác, $\sqrt{3} + i = 2\left(\cos\frac{\pi}{6} + i\sin\frac{\pi}{6}\right)$ và $1 + i = \sqrt{2}\left(\cos\frac{\pi}{4} + i\sin\frac{\pi}{4}\right)$, nên tích là $2\sqrt{2}\left(\cos\frac{5\pi}{12} + i\sin\frac{5\pi}{12}\right)$. So sánh phần thực với phần thực và phần ảo với phần ảo:
$$ \cos\frac{5\pi}{12} = \frac{\sqrt{3} - 1}{2\sqrt{2}} = \frac{\sqrt{6} - \sqrt{2}}{4}, \qquad \sin\frac{5\pi}{12} = \frac{\sqrt{3} + 1}{2\sqrt{2}} = \frac{\sqrt{6} + \sqrt{2}}{4}. $$
:::

::: solution exr:polar-modulus-product
Môđun của một tích bằng tích các môđun, và môđun của một thương bằng thương các môđun. Với $|1 + 2i| = \sqrt{5}$, $|3 - 4i| = 5$ và $|2 - i| = \sqrt{5}$, kết quả là $\dfrac{(\sqrt{5})^3 \cdot 5}{(\sqrt{5})^2} = 5\sqrt{5}$.
:::

::: solution exr:polar-rotate-point
Ở đây $z - c = 3 - i$, có môđun $\sqrt{10}$.

(a) $i(3 - i) = 1 + 3i$, nên $z' = 2 + 5i$.

(b) $-(3 - i) = -3 + i$, nên $z' = -2 + 3i$.

(c) $\left(\frac{1}{2} + \frac{\sqrt{3}}{2}\,i\right)(3 - i) = \frac{3 + \sqrt{3}}{2} + \frac{3\sqrt{3} - 1}{2}\,i$, nên $z' = \frac{5 + \sqrt{3}}{2} + \frac{3 + 3\sqrt{3}}{2}\,i$.

Trong mỗi trường hợp, $z' - c$ bằng $z - c$ nhân với một số có môđun $1$, nên $|z' - c| = \sqrt{10}$.
:::

::: solution exr:polar-square
Ở đây $b - a = 3 + i$ và $i(b - a) = -1 + 3i$. Hình vuông nằm bên trái mũi tên từ $a$ đến $b$ có hai đỉnh $b + i(b - a) = 3 + 5i$ và $a + i(b - a) = 4i$. Hình vuông nằm bên phải có hai đỉnh $b - i(b - a) = 5 - i$ và $a - i(b - a) = 2 - 2i$.
:::

::: solution exr:polar-region
(a) Tia đi từ $0$ theo góc $\pi/3$, bỏ đi điểm $0$. Tia đối có acgumen chính $\pi/3 - \pi = -2\pi/3$, nên nó không thuộc tập hợp này.

(b) Một phần của một hình vành khăn: các điểm nằm giữa hai đường tròn tâm $0$ bán kính $1$ và $2$, và nằm giữa hai tia theo các góc $\pi/4$ và $3\pi/4$, kể cả biên.

(c) Các điểm có $\pi/2 < \arg z \le \pi$: góc phần tư thứ hai bỏ đi trục ảo, cùng với phần âm của trục thực.
:::

::: hint exr:polar-arg-sum-rule
Một số có phần thực dương thì có acgumen chính thuộc $(-\pi/2, \pi/2)$.
:::

::: solution exr:polar-arg-sum-rule
Cả $\arg z$ và $\arg w$ đều thuộc $(-\pi/2, \pi/2)$, nên tổng của chúng thuộc $(-\pi, \pi)$. Theo @cor:polar-mod-arg, tổng này là một acgumen của $zw$. Acgumen chính là acgumen duy nhất thuộc $(-\pi, \pi]$, nên $\arg(zw) = \arg z + \arg w$.

Để có ví dụ, lấy $z = 1 + i$ và $w = -\sqrt{3} + i$, với $\arg z = \pi/4$ và $\arg w = 5\pi/6$. Tổng là $13\pi/12 > \pi$. Tích là $zw = (-1 - \sqrt{3}) + (1 - \sqrt{3})i$, nằm trong góc phần tư thứ ba, và $\arg(zw) = 13\pi/12 - 2\pi = -11\pi/12$.
:::

::: hint exr:polar-two-rotations
Viết cả hai phép quay bằng @eq:polar-rotate-about, rồi thay kết quả của phép quay thứ nhất vào phép quay thứ hai. Phép quay nửa vòng quanh $c$ biến $z$ thành $2c - z$.
:::

::: solution exr:polar-two-rotations
(a) Phép quay thứ nhất biến $z$ thành $iz$. Phép quay thứ hai biến $p$ thành $1 + i(p - 1)$. Kết hợp lại, $z$ được biến thành $1 + i(iz - 1) = 1 - z - i = -z + (1 - i)$.

(b) Phép quay nửa vòng quanh $c$ biến $z$ thành $2c - z$. Đây chính là phép biến đổi ở câu (a) khi $2c = 1 - i$, tức là $c = \frac{1}{2} - \frac{1}{2}\,i$. Các góc quay cộng lại thành $\pi/2 + \pi/2 = \pi$, giống như với hai phép quay quanh $0$, nhưng tâm quay thay đổi.
:::

::: hint exr:polar-equilateral-test
Tam giác là tam giác đều khi và chỉ khi $w = uz$ hoặc $w = \overline{u}z$, với $u = \cos\frac{\pi}{3} + i\sin\frac{\pi}{3}$. Chứng minh rằng $u$ và $\overline{u}$ là hai nghiệm của $t^2 - t + 1 = 0$, rồi đặt $t = w/z$.
:::

::: solution exr:polar-equilateral-test
Trước hết, tam giác $0$, $z$, $w$ là tam giác đều khi và chỉ khi $w = uz$ hoặc $w = \overline{u}z$. Nếu $w = uz$ thì $|w| = |z|$, và $|w - z| = |u - 1|\,|z| = |z|$, vì $u - 1 = -\frac{1}{2} + \frac{\sqrt{3}}{2}\,i$ có môđun $1$. Trường hợp $w = \overline{u}z$ cũng như vậy. Ngược lại, trong một tam giác đều, góc tại $0$ bằng $\pi/3$ và $|w| = |z|$, nên $w$ là ảnh của $z$ qua phép quay quanh $0$ một góc $\pi/3$ hoặc $-\pi/3$.

Tiếp theo, $u + \overline{u} = 2\cos\frac{\pi}{3} = 1$ và $u\overline{u} = |u|^2 = 1$. Vậy $(t - u)(t - \overline{u}) = t^2 - t + 1$, và các nghiệm của $t^2 - t + 1 = 0$ đúng là $u$ và $\overline{u}$. Đặt $t = w/z$ rồi nhân với $z^2 \ne 0$: $w = uz$ hoặc $w = \overline{u}z$ khi và chỉ khi $w^2 - zw + z^2 = 0$.
:::

::: hint exr:polar-cosine-rule
Dùng $|p|^2 = p\,\overline{p}$, và $q + \overline{q} = 2\operatorname{Re} q$ với $q = z\overline{w}$.
:::

::: solution exr:polar-cosine-rule
Ta có $|z + w|^2 = (z + w)(\overline{z} + \overline{w}) = z\overline{z} + w\overline{w} + z\overline{w} + \overline{z}w$. Ở đây $z\overline{z} = r^2$ và $w\overline{w} = s^2$. Số $\overline{z}w$ là số phức liên hợp của $z\overline{w}$, nên tổng của hai số hạng cuối là $2\operatorname{Re}(z\overline{w})$. Theo @eq:polar-conjugate và @thm:polar-product, $z\overline{w} = rs\big(\cos(\alpha - \beta) + i\sin(\alpha - \beta)\big)$, nên $\operatorname{Re}(z\overline{w}) = rs\cos(\alpha - \beta)$.

Đây là đẳng thức $\lVert \mathbf{u} + \mathbf{v} \rVert^2 = \lVert \mathbf{u} \rVert^2 + \lVert \mathbf{v} \rVert^2 + 2\,\mathbf{u} \cdot \mathbf{v}$ cùng với @thm:dot-cosine của Chương 3, vì $\alpha - \beta$ là một góc giữa các mũi tên của $z$ và $w$.
:::

::: hint exr:polar-arctan-sum
Vì $\operatorname{Re}(2 + i) > 0$ nên $\arg(2 + i) = \arctan\frac{1}{2}$. Sau đó dùng @exr:polar-arg-sum-rule.
:::

::: solution exr:polar-arctan-sum
$(2 + i)(3 + i) = 6 + 2i + 3i + i^2 = 5 + 5i$, nên $\arg\big((2 + i)(3 + i)\big) = \pi/4$. Cả hai thừa số đều có phần thực dương, với $\arg(2 + i) = \arctan\frac{1}{2}$ và $\arg(3 + i) = \arctan\frac{1}{3}$. Theo @exr:polar-arg-sum-rule, $\arctan\frac{1}{2} + \arctan\frac{1}{3} = \arg(5 + 5i) = \frac{\pi}{4}$.
:::

::: hint exr:polar-napoleon
Cho các đỉnh $a$, $b$, $c$ đi theo chiều ngược chiều kim đồng hồ, và đặt $v = \cos\left(-\frac{\pi}{3}\right) + i\sin\left(-\frac{\pi}{3}\right)$. Tam giác đều dựng ra phía ngoài trên cạnh $ab$ có đỉnh thứ ba là $a + v(b - a)$, và tâm của nó là trung bình cộng của ba đỉnh. Tính ba tâm, rồi kiểm tra điều kiện của @exr:polar-equilateral-test cho hai cạnh của tam giác tạo bởi ba tâm đó. Các đẳng thức $v^2 = v - 1$ và $v^3 = -1$ sẽ có ích.
:::
