---
title: Lời giải
source: content/S23-vectors-and-complex-numbers/10-roots-of-unity/solutions.md
source_hash: "ffa7d377"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:uni-roots
1. $1$, $i$, $-1$, $-i$ và $\pm\frac{\sqrt{2}}{2} \pm \frac{\sqrt{2}}{2}\,i$ (cả bốn cách chọn dấu).
2. $\omega^{12} = \omega^{10}\,\omega^2 = \omega^2$, $\omega^{-1} = \omega^4$ và $\overline{\omega^2} = \omega^3$.
3. $(-i)^6 = ((-i)^2)^3 = (-1)^3 = -1$, nên $-i$ không phải là một căn bậc sáu của đơn vị. $(-i)^{12} = ((-i)^6)^2 = 1$, nên nó là một căn bậc mười hai của đơn vị.
:::

::: answer chk:uni-nth-roots
1. $-8$ có môđun $8$ và acgumen $\pi$. Các căn có môđun $2$ và các góc $\frac{\pi}{3}$, $\pi$, $\frac{5\pi}{3}$: đó là $1 + \sqrt{3}\,i$, $-2$ và $1 - \sqrt{3}\,i$.
2. $a^2 - b^2 = -5$, $2ab = 12$ và $a^2 + b^2 = 13$. Do đó $a^2 = 4$, và các căn là $2 + 3i$ và $-2 - 3i$.
3. Chẳng hạn $(1 + i)\,\omega^3 = -1 - i$, và $(1 + i)\,\omega = \frac{1 - \sqrt{3}}{2} + \frac{1 + \sqrt{3}}{2}\,i$, với $\omega = \frac{1}{2} + \frac{\sqrt{3}}{2}\,i$.
:::

::: answer chk:uni-sums
1. 100 số hạng tạo thành 25 nhóm bốn số hạng $i^{4j}(1 + i + i^2 + i^3)$, và mỗi nhóm bằng $0$ theo @thm:uni-sum-zero với $n = 4$. Tổng bằng $0$.
2. $\omega^k$ với $k = 1, 3, 5, 7$: $\pm\frac{\sqrt{2}}{2} \pm \frac{\sqrt{2}}{2}\,i$, với cả bốn cách chọn dấu.
3. $1 \cdot \omega \cdot \omega^2 = \omega^3 = 1$, và @prop:uni-product cho $(-1)^2 = 1$.
:::

::: answer chk:uni-polygons
1. $(1 + 2i)\,i^k$: $1 + 2i$, $-2 + i$, $-1 - 2i$, $2 - i$.
2. $2\omega = -1 + \sqrt{3}\,i$ và $\omega^2(1 + \sqrt{3}\,i) = 1 - \sqrt{3}\,i$. Tổng $0 + 2\omega + \omega^2(1 + \sqrt{3}\,i)$ bằng $0$, nên tam giác đó là tam giác đều.
3. $2i$, $2i\,\omega = -\sqrt{3} - i$ và $2i\,\omega^2 = \sqrt{3} - i$.
:::

## Bài tập

::: solution exr:uni-list
(a) $\pm 1$ và $\pm\frac{1}{2} \pm \frac{\sqrt{3}}{2}\,i$. (b) $\pm 1$, $\pm i$ và $\pm\frac{\sqrt{2}}{2} \pm \frac{\sqrt{2}}{2}\,i$. (c) $1$, $\frac{\sqrt{3}}{2} + \frac{1}{2}\,i$, $\frac{1}{2} + \frac{\sqrt{3}}{2}\,i$ và $i$, tại các góc $0^\circ$, $30^\circ$, $60^\circ$, $90^\circ$. Các hình vẽ là một lục giác đều, một bát giác đều và một phần tư của một đa giác đều 12 cạnh.
:::

::: solution exr:uni-powers
(a) $15 = 2 \cdot 7 + 1$, nên $\omega^{15} = \omega$. (b) $\omega^{-3} = \omega^{-3}\,\omega^7 = \omega^4$. (c) $50 = 7 \cdot 7 + 1$, nên $\omega^{50} = \omega$. (d) $\overline{\omega^5} = \omega^2$ theo @prop:uni-powers. (e) $\omega^4\,\omega^6 = \omega^{10} = \omega^3$.
:::

::: solution exr:uni-cube-roots
(a) $3$, $3\omega = -\frac{3}{2} + \frac{3\sqrt{3}}{2}\,i$ và $3\omega^2 = -\frac{3}{2} - \frac{3\sqrt{3}}{2}\,i$.

(b) $-i$ có môđun $1$ và góc $\frac{3\pi}{2}$. Các căn có các góc $\frac{\pi}{2}$, $\frac{7\pi}{6}$, $\frac{11\pi}{6}$: đó là $i$, $-\frac{\sqrt{3}}{2} - \frac{1}{2}\,i$ và $\frac{\sqrt{3}}{2} - \frac{1}{2}\,i$. Thử lại: $i^3 = -i$.

(c) $1 + i = \sqrt{2}\left(\cos\frac{\pi}{4} + i\sin\frac{\pi}{4}\right)$. Các căn là $2^{1/6}\left(\cos\theta + i\sin\theta\right)$ với $\theta = \frac{\pi}{12}$, $\frac{3\pi}{4}$, $\frac{17\pi}{12}$.
:::

::: solution exr:uni-square-roots
(a) $a^2 - b^2 = -3$, $2ab = -4$, $a^2 + b^2 = 5$. Do đó $a^2 = 1$, và các căn là $1 - 2i$ và $-1 + 2i$.

(b) $a^2 - b^2 = 8$, $2ab = -6$, $a^2 + b^2 = 10$. Do đó $a^2 = 9$, và các căn là $3 - i$ và $-3 + i$.

(c) $a^2 - b^2 = 0$, $2ab = 2$, $a^2 + b^2 = 2$. Do đó $a^2 = 1$, và các căn là $1 + i$ và $-1 - i$.
:::

::: solution exr:uni-is-root
Một căn của đơn vị có môđun bằng $1$, nên (d) và (f) không phải là căn của đơn vị: môđun của chúng là $\sqrt{2}$ và $\frac{\sqrt{2}}{2}$. Các số còn lại đều là căn của đơn vị: (a) $n = 2$; (b) $n = 4$; (c) góc bằng $\frac{\pi}{4}$, nên $n = 8$; (e) đây là $\omega$ với $n = 3$, nên $n = 3$.
:::

::: solution exr:uni-quadratic
(a) $D = (3 + i)^2 - 4(2 + 2i) = -2i$, và $(1 - i)^2 = -2i$. Do đó $z = \frac{3 + i \pm (1 - i)}{2}$, tức là $z = 2$ hoặc $z = 1 + i$. Thử lại: $4 - 2(3 + i) + 2 + 2i = 0$.

(b) $D = i^2 - 8 = -9$, và $(3i)^2 = -9$. Do đó $z = \frac{-i \pm 3i}{2}$, tức là $z = i$ hoặc $z = -2i$. Thử lại: $i^2 + i \cdot i + 2 = 0$.
:::

::: solution exr:uni-z6
Đặt $u = z^3$: $u^2 + 7u - 8 = (u - 1)(u + 8) = 0$, nên $z^3 = 1$ hoặc $z^3 = -8$. Trường hợp thứ nhất cho $1$ và $-\frac{1}{2} \pm \frac{\sqrt{3}}{2}\,i$. Trường hợp thứ hai cho $-2$ nhân với các số này: $-2$ và $1 \pm \sqrt{3}\,i$.
:::

::: solution exr:uni-sum-cos7
Lấy phần thực của @eq:uni-sum-zero với $n = 7$: $\sum_{k = 0}^{6} \cos\frac{2\pi k}{7} = 0$. Vì $\cos\frac{2\pi (7 - k)}{7} = \cos\left(2\pi - \frac{2\pi k}{7}\right) = \cos\frac{2\pi k}{7}$, các số hạng ứng với $k$ và $7 - k$ bằng nhau. Do đó $1 + 2\left(\cos\frac{2\pi}{7} + \cos\frac{4\pi}{7} + \cos\frac{6\pi}{7}\right) = 0$.
:::

::: solution exr:uni-power-sums
(a) $\omega^2$ là số $\omega$ ứng với $n = 3$, nên tổng là tổng các căn bậc ba của đơn vị, bằng $0$. (b) Tổng này bằng $\omega$ nhân với tổng (a), nên bằng $0$. (c) Theo @prop:uni-power-sums với $n = 6$ và $m = 3$, tổng bằng $0$; thật vậy, $\omega^3 = -1$ và các số hạng là $1, -1, 1, -1, 1, -1$. (d) $\omega^5 = \overline{\omega}$, nên tích bằng $|1 + \omega|^2 = \left(\frac{3}{2}\right)^2 + \left(\frac{\sqrt{3}}{2}\right)^2 = 3$.
:::

::: solution exr:uni-primitive-list
Theo @prop:uni-primitive, $k$ và $n$ không được có ước chung nào lớn hơn 1. Với $n = 6$: $k = 1, 5$, hai căn. Với $n = 8$: $k = 1, 3, 5, 7$, bốn căn. Với $n = 10$: $k = 1, 3, 7, 9$, bốn căn. Các căn nguyên thủy bậc sáu của đơn vị là $\frac{1}{2} \pm \frac{\sqrt{3}}{2}\,i$.
:::

::: solution exr:uni-hexagon
Theo @eq:uni-polygon với $c = 2 + i$, $v - c = 2$ và $\omega = \frac{1}{2} + \frac{\sqrt{3}}{2}\,i$, các đỉnh là $c + 2\omega^k$:
$$ 4 + i, \quad 3 + (1 + \sqrt{3})\,i, \quad 1 + (1 + \sqrt{3})\,i, \quad i, \quad 1 + (1 - \sqrt{3})\,i, \quad 3 + (1 - \sqrt{3})\,i. $$
:::

::: solution exr:uni-third-vertex
Ở đây $b - a = 3 + i$. Với tam giác nằm bên trái mũi tên đi từ $a$ đến $b$, $c = b + \omega(b - a)$ với $\omega = -\frac{1}{2} + \frac{\sqrt{3}}{2}\,i$:
$$ c = \frac{5 - \sqrt{3}}{2} + \frac{3 + 3\sqrt{3}}{2}\,i. $$
Với tam giác kia, $c' = b + \overline{\omega}(b - a) = \frac{5 + \sqrt{3}}{2} + \frac{3 - 3\sqrt{3}}{2}\,i$ (@pit:uni-orientation).
:::

::: solution exr:uni-z4-real
(a) $-4$ có môđun $4$ và acgumen $\pi$. Một căn bậc bốn của nó là $\sqrt{2}\left(\cos\frac{\pi}{4} + i\sin\frac{\pi}{4}\right) = 1 + i$. Nhân với $1, i, -1, -i$: các nghiệm là $1 + i$, $-1 + i$, $-1 - i$ và $1 - i$.

(b) $(z - 1 - i)(z - 1 + i) = (z - 1)^2 - i^2 = z^2 - 2z + 2$ và $(z + 1 - i)(z + 1 + i) = (z + 1)^2 + 1 = z^2 + 2z + 2$. Tích của chúng là $(z^2 + 2)^2 - (2z)^2 = z^4 + 4z^2 + 4 - 4z^2 = z^4 + 4$.
:::

::: hint exr:uni-cos-sum-alpha
Nhân @eq:uni-sum-zero với $\cos\alpha + i\sin\alpha$.
:::

::: solution exr:uni-cos-sum-alpha
Theo quy tắc nhân ở dạng lượng giác, $(\cos\alpha + i\sin\alpha)\,\omega^k = \cos\left(\alpha + \frac{2\pi k}{n}\right) + i\sin\left(\alpha + \frac{2\pi k}{n}\right)$. Tổng các số này với $k = 0, \dots, n - 1$ bằng $(\cos\alpha + i\sin\alpha)$ nhân với tổng trong @eq:uni-sum-zero, nên bằng $0$. Phần thực của nó là tổng các côsin, và phần ảo của nó là tổng các sin.
:::

::: hint exr:uni-golden
$1 - \omega^2 = (1 - \omega)(1 + \omega)$. Tính $|1 + \omega|^2 = (1 + \omega)(1 + \overline{\omega})$ bằng @eq:uni-cos72.
:::

::: solution exr:uni-golden
(a) $|1 - \omega^2| = |1 - \omega|\,|1 + \omega|$, nên tỉ số giữa đường chéo và cạnh là $|1 + \omega|$. Ta có
$$ |1 + \omega|^2 = 2 + \omega + \overline{\omega} = 2 + 2\cos 72^\circ = 2 + \frac{\sqrt{5} - 1}{2} = \frac{3 + \sqrt{5}}{2} = \left(\frac{1 + \sqrt{5}}{2}\right)^2. $$
Vậy $|1 + \omega| = \frac{1 + \sqrt{5}}{2}$.

(b) Theo công thức nhân đôi, $2 + 2\cos 72^\circ = 2 + 2(2\cos^2 36^\circ - 1) = 4\cos^2 36^\circ$. Do đó $|1 + \omega| = 2\cos 36^\circ$, và $\cos 36^\circ = \frac{1 + \sqrt{5}}{4}$.
:::

::: hint exr:uni-order-divides
Chia $n$ cho $d$ có dư: $n = qd + r$ với $0 \le r < d$. Chứng minh rằng $\zeta^r = 1$.
:::

::: solution exr:uni-order-divides
Theo gợi ý, $\zeta^r = \zeta^n\,(\zeta^d)^{-q} = 1 \cdot 1 = 1$. Vì $0 \le r < d$ và $d$ là số mũ nhỏ nhất $d \ge 1$ cho ra $1$, nên $r = 0$. Vậy $d$ chia hết $n$. Số $\zeta$ là một căn bậc $d$ của đơn vị, và không có lũy thừa nào nhỏ hơn $\zeta^m$ với $1 \le m < d$ bằng $1$, nên nó là một căn nguyên thủy bậc $d$ của đơn vị.

Với $n = 12$: $d = 1$ cho $1$; $d = 2$ cho $\omega^6 = -1$; $d = 3$ cho $\omega^4, \omega^8$; $d = 4$ cho $\omega^3, \omega^9$; $d = 6$ cho $\omega^2, \omega^{10}$; $d = 12$ cho $\omega, \omega^5, \omega^7, \omega^{11}$. Tổng cộng là $1 + 1 + 2 + 2 + 2 + 4 = 12$.
:::

::: hint exr:uni-circle-triangle
Với số phức, cũng như với vectơ, $|u + v|^2 + |u - v|^2 = 2|u|^2 + 2|v|^2$. Áp dụng đẳng thức này với $u = a$ và $v = b$.
:::

::: solution exr:uni-circle-triangle
Vì $a + b = -c$ nên $|a + b| = |c| = 1$. Theo đẳng thức trong gợi ý, $|a - b|^2 = 2 + 2 - 1 = 3$, nên $|a - b| = \sqrt{3}$. Tương tự, $|b - c| = |c - a| = \sqrt{3}$. Cả ba cạnh bằng nhau.
:::

::: hint exr:uni-sum-squares
Viết $|z - \omega^k|^2 = (z - \omega^k)(\overline{z} - \overline{\omega^k})$ và dùng $|z| = |\omega^k| = 1$.
:::

::: solution exr:uni-sum-squares
Theo gợi ý, $|z - \omega^k|^2 = 2 - z\,\overline{\omega^k} - \overline{z}\,\omega^k$. Cộng lại với $k = 0, \dots, n - 1$. Tổng các $\omega^k$ bằng $0$ theo @thm:uni-sum-zero, và tổng các số liên hợp của chúng cũng vậy. Kết quả là $2n$.
:::

::: hint exr:uni-binomial
Gọi $\omega$ là số trong @eq:uni-omega với $n = 3$. Khai triển $(1 + 1)^n + (1 + \omega)^n + (1 + \omega^2)^n$ bằng công thức nhị thức Newton, rồi dùng @prop:uni-power-sums. Sau đó chú ý rằng $1 + \omega = \cos\frac{\pi}{3} + i\sin\frac{\pi}{3}$.
:::

::: solution exr:uni-binomial
Theo công thức nhị thức Newton, tổng trong gợi ý bằng $\sum_{k} \binom{n}{k}(1 + \omega^k + \omega^{2k})$. Theo @prop:uni-power-sums, biểu thức trong ngoặc bằng $3$ khi 3 chia hết $k$ và bằng $0$ trong các trường hợp còn lại. Vậy tổng này bằng $3$ nhân với vế trái của bài tập. Ta có $1 + \omega = \frac{1}{2} + \frac{\sqrt{3}}{2}\,i = \cos\frac{\pi}{3} + i\sin\frac{\pi}{3}$, và $1 + \omega^2$ là số phức liên hợp của nó. Theo công thức De Moivre, $(1 + \omega)^n + (1 + \omega^2)^n = 2\cos\frac{n\pi}{3}$. Vậy tổng bằng $2^n + 2\cos\frac{n\pi}{3}$.
:::

::: hint exr:uni-napoleon
Giả sử $a$, $b$, $c$ theo thứ tự ngược chiều kim đồng hồ, và gọi $\omega$ là số trong @prop:uni-equilateral. Tam giác dựng trên cạnh $bc$ là $c$, $b$, $p$ theo thứ tự ngược chiều kim đồng hồ, nên $c + \omega b + \omega^2 p = 0$. Tìm $p$ và tâm $g_1 = \frac{b + c + p}{3}$. Làm tương tự với các cạnh còn lại, rồi kiểm tra $g_1 + \omega g_2 + \omega^2 g_3$.
:::

::: solution exr:uni-napoleon
Theo gợi ý, $p = -\omega c - \omega^2 b$ và $g_1 = \frac{1}{3}\left((1 - \omega^2)\,b + (1 - \omega)\,c\right)$. Tương tự, với các tam giác $a, c, q$ và $b, a, r$, các tâm là $g_2 = \frac{1}{3}\left((1 - \omega^2)\,c + (1 - \omega)\,a\right)$ và $g_3 = \frac{1}{3}\left((1 - \omega^2)\,a + (1 - \omega)\,b\right)$. Trong $3(g_1 + \omega g_2 + \omega^2 g_3)$, hệ số của $a$ là $\omega(1 - \omega) + \omega^2(1 - \omega^2) = \omega - \omega^4 = 0$. Hệ số của $b$ là $(1 - \omega^2) + \omega^2(1 - \omega) = 1 - \omega^3 = 0$, và hệ số của $c$ là $(1 - \omega) + \omega(1 - \omega^2) = 1 - \omega^3 = 0$. Do đó $g_1 + \omega g_2 + \omega^2 g_3 = 0$. Ba tâm không trùng nhau tại một điểm. Thật vậy, $g_1 + g_2 + g_3 = \frac{1}{3}(2 - \omega - \omega^2)(a + b + c) = a + b + c$, nên điểm chung đó sẽ phải là trọng tâm của tam giác $abc$, điểm này nằm trong tam giác, nhưng $g_1$ nằm ngoài tam giác. Nếu hai tâm trùng nhau thì đẳng thức trên buộc tâm thứ ba cũng trùng với chúng. Theo @prop:uni-equilateral, $g_1$, $g_2$, $g_3$ là một tam giác đều.
:::
