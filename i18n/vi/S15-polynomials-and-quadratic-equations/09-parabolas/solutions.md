---
title: "Lời giải"
source: content/S15-polynomials-and-quadratic-equations/09-parabolas/solutions.md
source_hash: "022fdb2a"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:par-basic
1. (a) Là hàm số bậc hai, với $a = -1$, $b = 0$, $c = 3$. (b) $(x + 1)^2 - x^2 = 2x + 1$, nên nó là hàm số bậc nhất, không phải hàm số bậc hai. (c) $x(2x - 5) = 2x^2 - 5x$: là hàm số bậc hai, với $a = 2$, $b = -5$, $c = 0$.
2. Các giá trị là $-8$, $-2$, $0$, $-2$, $-8$. Parabol quay xuống dưới, vì $a = -\frac{1}{2} < 0$.
3. $y = 3x^2$, rồi $y = -x^2$, rồi $y = \frac{1}{3}x^2$. Độ rộng chỉ phụ thuộc vào $\lvert a \rvert$.
4. Có, $2 \cdot (-5)^2 = 50$. Theo tính đối xứng, $(5, 50)$ cũng nằm trên đồ thị.
:::

::: answer chk:par-shifts
1. (a) Đỉnh $(5, 1)$, trục $x = 5$, quay lên trên. (b) Đỉnh $(-1, 0)$, trục $x = -1$, quay xuống dưới. (c) $y = -(x - 0)^2 + 4$: đỉnh $(0, 4)$, trục $x = 0$, quay xuống dưới.
2. $y = (x + 2)^2 - 3$.
3. $y = a(x + 1)^2 + 4$, và tại $x = 1$: $4a + 4 = 0$, nên $a = -1$. Phương trình là $y = -(x + 1)^2 + 4$.
4. $(x - 2)^2 = 9$ cho $x - 2 = \pm 3$, nên các giao điểm với trục $x$ là $(5, 0)$ và $(-1, 0)$.
:::

::: answer chk:par-general
1. (a) $x = -4$, $y = 16 - 32 + 10 = -6$: đỉnh $(-4, -6)$, trục $x = -4$. (b) $x = 1$, $y = -1 + 2 + 3 = 4$: đỉnh $(1, 4)$, trục $x = 1$. (c) $x = \frac{3}{2}$, $y = \frac{9}{2} - 9 = -\frac{9}{2}$: đỉnh $\left(\frac32, -\frac92\right)$, trục $x = \frac32$.
2. Giao điểm với trục $y$ là $(0, -8)$. Vì $x^2 - 2x - 8 = (x - 4)(x + 2)$, các giao điểm với trục $x$ là $(4, 0)$ và $(-2, 0)$.
3. $a = 2 > 0$ và $D = 16 - 40 = -24 < 0$. Đó là hình (c) của @fig:par-cases-up. Theo @prop:par-sign, mọi giá trị của nó đều dương. Đỉnh của nó là $(-1, 3)$.
4. $-\frac{b}{2} = 3$ cho $b = -6$. Độ cao của đỉnh là $9 - 18 + 7 = -2$.
:::

::: answer chk:par-sketching
1. $y = x^2 + 4x = x(x + 4)$: quay lên trên, đỉnh $(-2, -4)$, các giao điểm với các trục $(0, 0)$ và $(-4, 0)$. $y = -x^2 + 4$: quay xuống dưới, đỉnh $(0, 4)$, cũng là giao điểm với trục $y$, và các giao điểm với trục $x$ là $(-2, 0)$ và $(2, 0)$.
2. Trục là $x = 3$, nên ảnh đối xứng của $(0, 2)$ là $(6, 2)$.
3. Trục là $x = \frac{2 + 6}{2} = 4$. Độ cao là $-3 \cdot 2 \cdot (-2) = 12$, nên đỉnh là $(4, 12)$.
4. $x = \frac{1 + 9}{2} = 5$.
:::

::: answer chk:par-three-points
1. $c = 1$, $a + b = 1$, $a - b = 5$. Vậy $a = 3$, $b = -2$, và $y = 3x^2 - 2x + 1$.
2. Không. Ba điểm nằm trên đường thẳng $y = 2x + 1$, nên theo @prop:par-three-points, hàm số duy nhất đi qua chúng có $a = 0$.
3. $y = a(x - 2)^2 + 5$, và $4a + 5 = 1$ cho $a = -1$. Vậy $y = -(x - 2)^2 + 5 = -x^2 + 4x + 1$.
4. $h = -5(t - 1)^2 + 6.5$. Độ cao lớn nhất là 6.5 m, tại $t = 1$ s. Quả bóng chạm đất khi $(t - 1)^2 = 1.3$, tức là tại $t = 1 + \sqrt{1.3} \approx 2.14$ s.
:::

## Bài tập

::: solution exr:par-read
(a) Đỉnh $(-2, -1)$, trục $x = -2$, quay lên trên. (b) Đỉnh $(4, 0)$, trục $x = 4$, quay xuống dưới. (c) Đỉnh $(0, 5)$, trục $x = 0$, quay lên trên. (d) Đỉnh $(1, 3)$, trục $x = 1$, quay xuống dưới.
:::

::: solution exr:par-vertex
(a) $(3, -4)$, trục $x = 3$. (b) $(-2, 5)$, trục $x = -2$. (c) $(-2, -5)$, trục $x = -2$. (d) $x = \frac{3}{4}$, và $y = 2 \cdot \frac{9}{16} - \frac{9}{4} + 1 = -\frac{1}{8}$. Đỉnh là $\left(\frac34, -\frac18\right)$, và trục là $x = \frac34$.
:::

::: solution exr:par-intercepts
(a) $(0, 6)$; $(2, 0)$ và $(3, 0)$. (b) $(0, 8)$; $-x^2 + 2x + 8 = -(x - 4)(x + 2)$, nên $(-2, 0)$ và $(4, 0)$. (c) $(0, 3)$; $D = 4 - 12 = -8 < 0$, nên không có giao điểm với trục $x$. (d) $(0, 1)$; $4x^2 - 4x + 1 = (2x - 1)^2$, nên giao điểm duy nhất với trục $x$ là $\left(\frac12, 0\right)$.
:::

::: solution exr:par-sketch
(a) Quay lên trên, đỉnh $(2, -4)$, trục $x = 2$, các giao điểm với các trục $(0, 0)$ và $(4, 0)$. Điểm đối xứng của giao điểm với trục $y$ là $(4, 0)$, đã có trong các giao điểm, nên hãy thêm $(1, -3)$ và $(3, -3)$. (b) Quay xuống dưới, đỉnh $(1, 4)$, các giao điểm với các trục $(-1, 0)$, $(3, 0)$ và $(0, 3)$, điểm đối xứng $(2, 3)$. (c) Quay lên trên, đỉnh $(-1, 1)$, $D = -8$, nên không có giao điểm với trục $x$; giao điểm với trục $y$ là $(0, 3)$ và điểm đối xứng là $(-2, 3)$. (d) Quay xuống dưới, các nghiệm $-1$ và $5$, trục $x = 2$, đỉnh $(2, 9)$, giao điểm với trục $y$ là $(0, 5)$, điểm đối xứng $(4, 5)$.
:::

::: solution exr:par-picture
(a) $a > 0$, $D = -3$: quay lên trên, nằm ở phía trên trục $x$. (b) $a < 0$, $D = 25$: quay xuống dưới, hai giao điểm với trục $x$. (c) $a > 0$, $D = 0$: quay lên trên, đỉnh $\left(\frac13, 0\right)$ nằm trên trục $x$. (d) $a < 0$, $D = -3$: quay xuống dưới, nằm ở phía dưới trục $x$. (e) $a > 0$, $D = 4 + 2 = 6$: quay lên trên, hai giao điểm với trục $x$.
:::

::: solution exr:par-from-vertex
(a) $4a = 12$, nên $y = 3x^2$. (b) $4a - 1 = 7$, nên $y = 2(x - 3)^2 - 1$. (c) $4a + 4 = 0$, nên $y = -(x + 2)^2 + 4$. (d) $9a - 9 = 0$, nên $y = (x - 1)^2 - 9$. Giao điểm kia với trục $x$ là ảnh đối xứng của 4 qua trục $x = 1$, tức là $-2$.
:::

::: solution exr:par-error
Học sinh đã bỏ quên dấu trừ: đỉnh có $x = -\frac{b}{2a} = -\frac{8}{4} = -2$. Khi đó $y = 8 - 16 + 3 = -5$, và đỉnh là $(-2, -5)$. Kiểm tra: $2(x + 2)^2 - 5 = 2x^2 + 8x + 8 - 5 = 2x^2 + 8x + 3$.
:::

::: solution exr:par-from-roots
$y = a(x + 2)(x - 4)$, và tại $x = 0$: $-8a = -16$, nên $a = 2$. Do đó $y = 2(x + 2)(x - 4) = 2x^2 - 4x - 16$. Trục là $x = 1$, và đỉnh là $(1, 2 \cdot 3 \cdot (-3)) = (1, -18)$.
:::

::: solution exr:par-sign
(a) $x^2 - x - 6 = (x - 3)(x + 2)$. Parabol quay lên trên và gặp trục $x$ tại $-2$ và $3$. Nó nằm ở phía trên trục ở ngoài khoảng giữa hai nghiệm: $x < -2$ hoặc $x > 3$.

(b) $a = 2 > 0$ và $D = 9 - 40 = -31 < 0$. Theo @prop:par-sign, giá trị dương với mọi $x$.

(c) Ở đây $a = 1 > 0$. Nếu $D < 0$, mọi giá trị đều dương theo @prop:par-sign. Nếu $D \ge 0$, đa thức có một nghiệm, và giá trị của nó tại đó bằng 0. Vậy ta cần $D = k^2 - 16 < 0$, tức là $-4 < k < 4$.
:::

::: solution exr:par-three
(a) $a - b + c = 0$, $a + b + c = 4$, $4a + 2b + c = 3$. Hai phương trình đầu cho $b = 2$ và $a + c = 2$. Phương trình thứ ba cho $4a + c = -1$. Vậy $a = -1$, $c = 3$, và $y = -x^2 + 2x + 3$.

(b) $c = -2$, $a + b = 3$, $9a + 3b = 3$. Vậy $a = -1$, $b = 4$, và $y = -x^2 + 4x - 2$. Các điểm $(1, 1)$ và $(3, 1)$ có cùng độ cao, nên theo @prop:par-equal-values, trục là $x = 2$. Kiểm tra: $-\frac{b}{2a} = -\frac{4}{-2} = 2$.
:::

::: solution exr:par-move
Dạng đỉnh: $x^2 + 2x = (x + 1)^2 - 1$, với đỉnh $(-1, -1)$. Đỉnh mới là $(2, 0)$, nên $y = (x - 2)^2 = x^2 - 4x + 4$. Cách thứ hai: $y = (x - 3)^2 + 2(x - 3) + 1 = x^2 - 6x + 9 + 2x - 6 + 1 = x^2 - 4x + 4$.
:::

::: solution exr:par-bridge
(a) Các nghiệm là $0$ và $40$, nên $y = ax(x - 40)$. Đỉnh ở $x = 20$, nên $a \cdot 20 \cdot (-20) = 10$, và $a = -\frac{1}{40}$. Do đó $y = -\frac{1}{40}x(x - 40) = x - \frac{x^2}{40}$.

(b) $y(5) = 5 - \frac{25}{40} = 4.375$ m. Theo tính đối xứng, điều tương tự đúng tại $x = 35$.

(c) $x - \frac{x^2}{40} = 7.5$ cho $x^2 - 40x + 300 = 0$, nên $x = 10$ hoặc $x = 30$. Nhịp cầu cao từ 7.5 m trở lên khi $10 \le x \le 30$, trên một độ rộng 20 m.
:::

::: solution exr:par-ball
Đỉnh có $t = -\frac{14}{2 \cdot (-5)} = 1.4$ s, và $h = 2 + 19.6 - 9.8 = 11.8$ m. Quả bóng chạm đất khi $5t^2 - 14t - 2 = 0$. Công thức thu gọn cho $t = \frac{7 \pm \sqrt{49 + 10}}{5}$. Thời gian dương, nên $t = \frac{7 + \sqrt{59}}{5} \approx 2.94$ s.
:::

::: solution exr:par-galileo
(a) $y = 0.8 - 5 \cdot \frac{x^2}{4} = 0.8 - 1.25x^2$. Đây là một hàm số bậc hai của $x$, nên quỹ đạo là một phần của một parabol. Đỉnh của nó là $(0, 0.8)$, mép bàn. Quả bóng chỉ đi trên nửa có $x \ge 0$.

(b) $y = 0$ cho $x^2 = 0.64$, nên $x = 0.8$ m. Nghiệm âm không có ý nghĩa ở đây.
:::

::: hint exr:par-vertex-locus
(a) $-\frac{b}{2a} = m$, và độ cao là $m^2 - 2m^2 + 2m = -m^2 + 2m$. (b) Đỉnh $(X, Y)$ có $X = m$ và $Y = -m^2 + 2m$, nên $Y = -X^2 + 2X$. (c) Viết $y = x^2 + 2m(1 - x)$. Tại $x = 1$, giá trị bằng 1 với mọi $m$, nên mọi parabol đều đi qua $(1, 1)$.
:::

::: hint exr:par-increasing
Với dạng đỉnh $f(x) = a(x - h)^2 + k$:
$$ f(q) - f(p) = a\bigl((q - h)^2 - (p - h)^2\bigr) = a(q - p)\bigl((q - h) + (p - h)\bigr). $$
Ở đây $a > 0$, $q - p > 0$, $q - h > 0$ và $p - h \ge 0$, nên tích dương. Ở bên trái $h$: nếu $p < q \le h$, thì $f(p) > f(q)$, và $f$ nghịch biến.
:::

::: hint exr:par-same-a
Trừ hai phương trình: $(b - b')x + (c - c') = 0$. Nếu $b \ne b'$, phương trình này có một nghiệm $x = \frac{c' - c}{b - b'}$, và nó cho một điểm chung. Nếu $b = b'$, thì $c \ne c'$, vì hai parabol khác nhau, và phương trình $c - c' = 0$ không có nghiệm.
:::

::: hint exr:par-symmetric-points
$(-1, 4)$ và $(3, 4)$ có cùng độ cao, nên trục là $x = 1$. Viết $y = a(x - 1)^2 + k$. Khi đó $4a + k = 4$ và $a + k = 1$, nên $a = 1$, $k = 0$. Đỉnh là $(1, 0)$.
:::

::: hint exr:par-integer-values
(a) Theo @prop:par-three-points, $f(x) = f(0) + \bigl(f(1) - f(0)\bigr)x + Ax(x - 1)$ với một số $A$ nào đó. Tại $x = 2$: $f(2) = 2f(1) - f(0) + 2A$, nên $2A$ là một số nguyên. Với một số nguyên $n$, một trong hai số $n$ và $n - 1$ là số chẵn, nên $\frac{n(n - 1)}{2}$ là một số nguyên. Khi đó $An(n - 1) = 2A \cdot \frac{n(n - 1)}{2}$ là một số nguyên. (b) $f(x) = \frac{x(x - 1)}{2} = \frac12 x^2 - \frac12 x$.
:::

::: hint exr:par-focus
(a) Bình phương khoảng cách từ $(x, x^2)$ tới $F$ là $x^2 + \left(x^2 - \frac14\right)^2 = x^4 + \frac{x^2}{2} + \frac{1}{16} = \left(x^2 + \frac14\right)^2$. Khoảng cách tới $\ell$ là $x^2 + \frac14$. (b) Bình phương cả hai khoảng cách: $x^2 + \left(y - \frac14\right)^2 = \left(y + \frac14\right)^2$. Khai triển và giản ước: $x^2 = y$. (c) $F_a = \left(0, \frac{1}{4a}\right)$ và $\ell_a$: $y = -\frac{1}{4a}$. Phép tính tương tự cho $x^2 + \left(ax^2 - \frac{1}{4a}\right)^2 = \left(ax^2 + \frac{1}{4a}\right)^2$.
:::
