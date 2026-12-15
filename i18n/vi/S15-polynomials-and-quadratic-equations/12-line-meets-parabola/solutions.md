---
title: "Lời giải"
source: content/S15-polynomials-and-quadratic-equations/12-line-meets-parabola/solutions.md
source_hash: "bbbced75"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:sys-substitution
1. $x^2 - 2x = x + 4$ cho $x^2 - 3x - 4 = 0$, nên $x = 4$ hoặc $x = -1$. Khi đó $y = x + 4$ cho các nghiệm $(4, 8)$ và $(-1, 3)$. Kiểm tra: $16 - 8 = 8$ và $1 + 2 = 3$.
2. $y = 3 - x$ cho $x^2 + (3 - x)^2 = 29$, tức là $x^2 - 3x - 10 = 0$. Vậy $x = 5$ hoặc $x = -2$, và các nghiệm là $(5, -2)$ và $(-2, 5)$.
3. $y = 2x + 1$ cho $x(2x + 1) = 3$, tức là $2x^2 + x - 3 = 0$. Vậy $x = 1$ hoặc $x = -\frac32$, và các nghiệm là $(1, 3)$ và $\left(-\frac32, -2\right)$.
4. Học sinh đã tính $y$ từ phương trình đường tròn. Với $y = x + 1$, nghiệm 3 chỉ cho $(3, 4)$ và nghiệm $-4$ chỉ cho $(-4, -3)$. Các cặp $(3, -4)$ và $(-4, 3)$ không nằm trên đường thẳng.
:::

::: answer chk:sys-how-many
1. (a) $x^2 - 4x + 4 = 0$, $D = 0$: một điểm, $(2, 2)$. (b) $x^2 - 5x + 6 = 0$, $D = 1 > 0$: hai điểm, $(2, 2)$ và $(3, 4)$. (c) $x^2 - 2x + 2 = 0$, $D = -4 < 0$: không có điểm chung.
2. $x^2 - 6x + 11 - n = 0$ có $D' = 9 - 11 + n = n - 2$. Vậy có hai điểm khi $n > 2$.
3. $x^2 + 2x + 1 = (x + 1)^2 = 0$ có nghiệm kép $-1$. Điểm chung là $(-1, 2)$.
4. Không. Phương trình kết hợp là phương trình bậc hai, và nó có nhiều nhất hai nghiệm (@prop:zp-at-most-two).
:::

::: answer chk:sys-tangent
1. Ở đây $t = -2$, nên tiếp tuyến là $y = -4x - 4$.
2. $x^2 - 4x + 3 = 0$ có $D = 4 > 0$: đường thẳng $y = 4x - 3$ cắt parabol tại hai điểm, nên nó không phải là một tiếp tuyến. $x^2 - 4x + 4 = (x - 2)^2$: đường thẳng $y = 4x - 4$ là tiếp tuyến tại $(2, 4)$.
3. $f(1) = 1$, và hệ số góc là $2 \cdot 2 \cdot 1 - 1 = 3$. Tiếp tuyến là $y = 1 + 3(x - 1) = 3x - 2$.
4. $-8 = 2t - t^2$ cho $t^2 - 2t - 8 = 0$, nên $t = 4$ hoặc $t = -2$. Các tiếp tuyến là $y = 8x - 16$ và $y = -4x - 4$.
:::

::: answer chk:sys-symmetric
1. (a) và (c) là đối xứng. (b) không đối xứng, vì $x - y$ đổi thành $y - x$.
2. $16 - 2P = 10$ cho $P = 3$, và $t^2 - 4t + 3 = 0$ cho 1 và 3. Các nghiệm là $(1, 3)$ và $(3, 1)$.
3. $x^2 y + x y^2 = PS = 3P = 6$, nên $P = 2$. Khi đó $t^2 - 3t + 2 = 0$ cho 1 và 2. Các nghiệm là $(1, 2)$ và $(2, 1)$.
4. $9 - 2P = 5$ cho $P = 2$. Các điểm chung là $(1, 2)$ và $(2, 1)$.
:::

::: answer chk:sys-two-parabolas
1. $x^2 - 3 = 2x^2 - 7$ cho $x^2 = 4$. Các điểm chung là $(2, 1)$ và $(-2, 1)$.
2. $x^2 + 4x = x^2 + 2x + 6$ cho $2x = 6$, nên $x = 3$. Điểm chung là $(3, 21)$.
3. $x^2 + 1 = x^2 - 1$ cho $1 = -1$, điều này sai với mọi $x$.
4. $x^2 = -x^2 + n$ cho $2x^2 = n$. Có hai điểm chung khi và chỉ khi $n > 0$.
:::

## Bài tập

::: solution exr:sys-solve
(a) $x^2 - 2x - 3 = 0$: $(3, 9)$ và $(-1, 1)$. (b) $x^2 - 2x - 3 = 0$: $(3, 6)$ và $(-1, -2)$. (c) $y = x - 2$ và $x^2 - 2x - 8 = 0$: $(4, 2)$ và $(-2, -4)$. (d) $y = x - 5$ và $2x^2 - 10x + 12 = 0$: $(2, -3)$ và $(3, -2)$.
:::

::: solution exr:sys-how-many
(a) $x^2 + 2x + 1 = 0$: một điểm, $(-1, 2)$. (b) $x^2 + 2x + 2 = 0$ có $D = -4$: không có điểm chung. (c) $x^2 + x - 2 = 0$: hai điểm, $(1, 6)$ và $(-2, 3)$. (d) Một đường thẳng thẳng đứng: một điểm, $(7, 66)$.
:::

::: solution exr:sys-tangent-check
(a) $x^2 - 4x + 4 = (x - 2)^2$: một tiếp tuyến tại $(2, 4)$. (b) $x^2 + 6x + 9 = (x + 3)^2$: một tiếp tuyến tại $(-3, 9)$. (c) $x^2 - 2x + 2 = 0$ có $D = -4$: không có điểm chung, nên không phải là tiếp tuyến. (d) Một điểm chung, $(1, 1)$, nhưng đường thẳng thẳng đứng, nên nó không phải là một tiếp tuyến.
:::

::: solution exr:sys-tangent-at
(a) $y = 6x - 9$ (b) $y = -x - \frac14$ (c) $y = 0$.
:::

::: solution exr:sys-symmetric-basic
(a) $t^2 - 9t + 20 = 0$: $(4, 5)$ và $(5, 4)$. (b) $t^2 - t - 6 = 0$: $(3, -2)$ và $(-2, 3)$. (c) $S^2 = 4 < 20 = 4P$: không có nghiệm.
:::

::: solution exr:sys-two-parabolas
(a) $2x^2 = 8$: $(2, 3)$ và $(-2, 3)$. (b) $3x = 6$: một điểm, $(2, 6)$.
:::

::: solution exr:sys-n
Phương trình kết hợp là $x^2 - 2x - n = 0$, với $D' = 1 + n$. Có hai điểm khi $n > -1$, một điểm khi $n = -1$, và không có điểm chung khi $n < -1$. Với $n = -1$ phương trình là $(x - 1)^2 = 0$, và điểm chung là $(1, 1)$.
:::

::: solution exr:sys-k-origin
Phương trình kết hợp là $x^2 - (1 + k)x + 4 = 0$, với $D = (1 + k)^2 - 16$. Vậy $D = 0$ khi $1 + k = 4$ hoặc $1 + k = -4$, tức là $k = 3$ hoặc $k = -5$. Với $k = 3$: $(x - 2)^2 = 0$, và tiếp điểm là $(2, 6)$. Với $k = -5$: $(x + 2)^2 = 0$, và tiếp điểm là $(-2, 10)$.
:::

::: solution exr:sys-tangent-general
(a) $f(2) = 0$ và hệ số góc là $2 \cdot 2 - 2 = 2$: $y = 2x - 4$. Kiểm tra: $x^2 - 2x - (2x - 4) = (x - 2)^2$. (b) $f(3) = 0$ và hệ số góc là $-2 \cdot 3 + 2 = -4$: $y = -4x + 12$. Kiểm tra: $-x^2 + 2x + 3 - (-4x + 12) = -(x - 3)^2$.
:::

::: solution exr:sys-tangent-point
Tiếp tuyến $y = 2tx - t^2$ đi qua $(1, -3)$ khi $-3 = 2t - t^2$, tức là $t^2 - 2t - 3 = 0$. Vậy $t = 3$ hoặc $t = -1$. Các tiếp tuyến là $y = 6x - 9$, với tiếp điểm $(3, 9)$, và $y = -2x - 1$, với tiếp điểm $(-1, 1)$.
:::

::: solution exr:sys-rectangle
(a) $x + y = 7$ và $x^2 + y^2 = 25$. Vậy $49 - 2P = 25$, $P = 12$, và các cạnh là 3 cm và 4 cm. (b) $xy = 12$ và $x^2 + y^2 = 25$. Vậy $S^2 = 25 + 24 = 49$ và $S = 7$, vì các cạnh là số dương. Các cạnh lại là 3 cm và 4 cm. (c) $x + y = 7$ và $x^2 + y^2 = 16$ cho $P = \frac{33}{2}$. Nhưng $S^2 - 4P = 49 - 66 < 0$, nên không có hình chữ nhật như vậy.
:::

::: solution exr:sys-circle-line
$x^2 + (2x - 5)^2 = 10$ cho $5x^2 - 20x + 15 = 0$, tức là $x^2 - 4x + 3 = 0$. Vậy $x = 1$ hoặc $x = 3$, và các điểm là $(1, -3)$ và $(3, 1)$. Kiểm tra: $1 + 9 = 10$ và $9 + 1 = 10$.
:::

::: solution exr:sys-word
Gọi các cạnh là $x$ m và $y$ m. Khi đó $xy = 60$ và $x^2 + y^2 = 169$. Vậy $S^2 = 169 + 120 = 289$ và $S = 17$. Các cạnh là các nghiệm của $t^2 - 17t + 60 = 0$: khu vườn dài 12 m và rộng 5 m.
:::

::: solution exr:sys-ball
(a) $2 + x - 0.1x^2 = 0.5x + 1$ cho $x^2 - 5x - 10 = 0$, nên $x = \frac{5 \pm \sqrt{65}}{2}$. Chỉ nghiệm dương nằm trên mặt dốc: $x = \frac{5 + \sqrt{65}}{2} \approx 6.53$. Độ cao là $0.5x + 1 = \frac{9 + \sqrt{65}}{4} \approx 4.27$ m. (b) Độ cao so với mặt dốc là $1 + 0.5x - 0.1x^2 = -0.1(x - 2.5)^2 + 1.625$. Độ cao lớn nhất là 1.625 m, tại $x = 2.5$.
:::

::: hint exr:sys-symmetric-hard
Theo $S$ và $P$ hệ là $S + P = 11$, $SP = 30$. Vậy $S$ và $P$ là 5 và 6 theo một thứ tự nào đó. Với $S = 5$, $P = 6$ ta được 2 và 3. Với $S = 6$, $P = 5$ ta được 1 và 5. Các nghiệm là $(2, 3)$, $(3, 2)$, $(1, 5)$ và $(5, 1)$.
:::

::: hint exr:sys-circle-tangent
Ở đây $P = \frac{S^2 - 25}{2}$. Có một điểm chung khi $S^2 = 4P$, tức là $S^2 = 2S^2 - 50$, hay $S^2 = 50$. Vậy $S = 5\sqrt2$ hoặc $S = -5\sqrt2$. Nghiệm kép là $\frac{S}{2}$, nên điểm chung là $\left(\frac{S}{2}, \frac{S}{2}\right)$. Bán kính tới điểm này có hệ số góc 1, và đường thẳng có hệ số góc $-1$. Tích của chúng là $-1$.
:::

::: hint exr:sys-tangent-perpendicular
(a) Giải $2tx - t^2 = 2ux - u^2$: phương trình là $2(t - u)x = (t - u)(t + u)$. Chia cho $t - u \ne 0$. Khi đó $y = 2t \cdot \frac{t + u}{2} - t^2 = tu$. (b) Các hệ số góc là $2t$ và $2u$. Hai tiếp tuyến vuông góc khi $4tu = -1$, tức là $tu = -\frac14$. Theo (a), đây là tung độ của giao điểm.
:::

::: hint exr:sys-two-points-line
Cả $r$ và $s$ đều là nghiệm của $x^2 = mx + n$, tức là của $x^2 - mx - n = 0$. Phương trình này có nhiều nhất hai nghiệm, nên các nghiệm của nó đúng là $r$ và $s$. Hệ thức Vi-ét cho $r + s = m$ và $rs = -n$. Với $r = -1$ và $s = 2$: $m = 1$ và $n = 2$, đường thẳng $y = x + 2$.
:::

::: hint exr:sys-parabola-through
Điểm $(2, 4)$ nằm trên parabol: $4a + 2b = 4$. Tiếp tuyến tại $x = 2$ có hệ số góc $4a + b$ theo @prop:sys-tangent-general, và đường thẳng $y = 4$ có hệ số góc 0. Vậy $b = -4a$ và $4a - 8a = 4$. Điều này cho $a = -1$ và $b = 4$. Kiểm tra: $-x^2 + 4x - 4 = -(x - 2)^2$.
:::

::: hint exr:sys-archimedes
(a) Các tiếp tuyến là $y = 2rx - r^2$ và $y = 2sx - s^2$. Giải như trong @exr:sys-tangent-perpendicular. (b) Dây cung có hệ số góc $\frac{s^2 - r^2}{s - r} = r + s$, và tiếp tuyến tại $M$ có hệ số góc $2 \cdot \frac{r + s}{2} = r + s$. (c) Tiếp tuyến tại $x = r$ là $y = (2ar + b)x + c - ar^2$. Dây cung có hệ số góc $\frac{f(s) - f(r)}{s - r} = a(r + s) + b$. (d) $R = (-1, 1)$, $M = (0, 0)$ và $Q = (1, 1)$. Tam giác có đáy 2 và chiều cao 1, nên diện tích của nó là 1. Diện tích giữa dây cung và parabol là $\frac43$.
:::
