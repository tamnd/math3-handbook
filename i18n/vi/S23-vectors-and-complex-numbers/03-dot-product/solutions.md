---
title: Lời giải
source: content/S23-vectors-and-complex-numbers/03-dot-product/solutions.md
source_hash: "3cd6e578"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dot-work
1. $8 - 18 = -10$ và $2 - 15 = -13$.
2. Biểu thức thứ nhất là một số: tích của hai số. Biểu thức thứ hai vô nghĩa: $\mathbf{v} \cdot \mathbf{w}$ là một số, và không thể cộng một số với vectơ $\mathbf{u}$.
3. $(6, 8) \cdot (3, 0) = 18$ J.
:::

::: answer chk:dot-rules
1. $\lVert \mathbf{u} + \mathbf{v} \rVert^2 = 4 + 6 + 25 = 35$ và $(\mathbf{u} + \mathbf{v}) \cdot (\mathbf{u} - \mathbf{v}) = 4 - 25 = -21$.
2. $2\,\mathbf{u} \cdot \mathbf{w} - \mathbf{v} \cdot \mathbf{w}$.
3. Ta cần $w_1 + w_2 = 5$, chẳng hạn $\mathbf{w} = (5, 0)$ hoặc $(2, 3)$.
:::

::: answer chk:dot-angle
1. $\cos\theta = -1/\sqrt{2}$, nên $\theta = 135^\circ$.
2. $3k - 12 = 0$, nên $k = 4$.
3. $5 - 6 = -1 < 0$, nên góc đó là góc tù.
4. $(5, 2)$.
:::

::: answer chk:dot-projection
1. $\mathbf{u} \cdot \mathbf{v} = 6$ và $\mathbf{v} \cdot \mathbf{v} = 2$, nên hình chiếu là $3(1, 1) = (3, 3)$.
2. $(5, 0)$ và $(0, -3)$.
3. Ngược hướng với $\mathbf{v}$: số đứng trước $\mathbf{v}$ trong @eq:dot-projection là số âm.
:::

## Bài tập

::: solution exr:dot-compute
(a) $8 - 3 = 5$. (b) $-5 + 5 = 0$. (c) $0 - 14 = -14$. (d) $9 + 16 = 25 = \lVert (3, 4) \rVert^2$.
:::

::: solution exr:dot-number-or-vector
(a) Một số: $3 - 2 = 1$.

(b) Một vectơ: $1 \cdot (2, 2) = (2, 2)$.

(c) Vô nghĩa: $\mathbf{v} \cdot \mathbf{w}$ là một số, và không thể nhân vô hướng $\mathbf{u}$ với một số.

(d) Vô nghĩa: không thể cộng số $\mathbf{u} \cdot \mathbf{v}$ với vectơ $\mathbf{w}$.

(e) Một số: $(4, 1) \cdot (2, 2) = 10$.

(f) Một vectơ: $\sqrt{5}\,(3, -1)$.

(g) Tích vô hướng cộng hai tích $3$ và $-2$ thành một số duy nhất là $1$; nó không phải là danh sách các tích.
:::

::: solution exr:dot-angles
(a) $\cos\theta = 1/\sqrt{2}$, nên $\theta = 45^\circ$.

(b) Tích vô hướng bằng $-1 + 3 = 2$ và cả hai độ dài đều bằng 2, nên $\cos\theta = \tfrac{1}{2}$ và $\theta = 60^\circ$.

(c) $(-4, 2) = -2(2, -1)$, nên hai vectơ ngược hướng và $\theta = 180^\circ$. Kiểm tra: $\cos\theta = -10/(\sqrt{5}\sqrt{20}) = -1$.
:::

::: solution exr:dot-perpendicular-k
(a) $2k - 12 = 0$, nên $k = 6$.

(b) $k^2 - 16 = 0$, nên $k = 4$ hoặc $k = -4$.
:::

::: solution exr:dot-projection-basic
Lên $(1, 0)$: $(5, 0)$. Lên $(0, 1)$: $(0, 1)$. Lên $(1, 1)$: $\tfrac{6}{2}(1, 1) = (3, 3)$.
:::

::: solution exr:dot-expand-rules
(a) $9 - 4 = 5$.

(b) $\lVert \mathbf{u} + \mathbf{v} \rVert^2 = 9 - 2 + 4 = 11$, nên $\lVert \mathbf{u} + \mathbf{v} \rVert = \sqrt{11}$.

(c) Quy tắc (b), cùng với quy tắc (a) cho thừa số bên trái, mở cả hai dấu ngoặc: $2\mathbf{u} \cdot \mathbf{u} + 2\mathbf{u} \cdot 3\mathbf{v} - \mathbf{v} \cdot \mathbf{u} - \mathbf{v} \cdot 3\mathbf{v}$. Quy tắc (c) đưa các số ra ngoài, và quy tắc (a) cho $\mathbf{v} \cdot \mathbf{u} = \mathbf{u} \cdot \mathbf{v}$. Vậy giá trị là $18 - 6 + 1 - 12 = 1$.
:::

::: solution exr:dot-triangle-angles
Tại $A$: $(4, 0) \cdot (1, 3) = 4$, nên $\cos A = 4/(4\sqrt{10})$ và $A \approx 71.6^\circ$. Tại $B$: $(-4, 0) \cdot (-3, 3) = 12$, nên $\cos B = 12/(4 \cdot 3\sqrt{2}) = 1/\sqrt{2}$ và $B = 45^\circ$. Tại $C$: $(-1, -3) \cdot (3, -3) = 6$, nên $\cos C = 6/(\sqrt{10} \cdot 3\sqrt{2}) = 1/\sqrt{5}$ và $C \approx 63.4^\circ$. Tổng là $71.6^\circ + 45^\circ + 63.4^\circ = 180^\circ$.
:::

::: solution exr:dot-rhombus
Hai đường chéo là $\mathbf{u} + \mathbf{v}$ và $\mathbf{u} - \mathbf{v}$. Theo @eq:dot-square-difference, $(\mathbf{u} + \mathbf{v}) \cdot (\mathbf{u} - \mathbf{v}) = \lVert \mathbf{u} \rVert^2 - \lVert \mathbf{v} \rVert^2 = 0$. Cả hai đường chéo đều khác $\mathbf{0}$, vì $\mathbf{u}$ và $\mathbf{v}$ không cùng phương. Vậy theo @cor:dot-perpendicular, chúng vuông góc với nhau.
:::

::: solution exr:dot-sled-work
$60 \cdot 40 \cos 25^\circ \approx 2175$ J. Theo thành phần, $\mathbf{F} \approx (54.38, 25.36)$ và $\mathbf{d} = (40, 0)$, nên $\mathbf{F} \cdot \mathbf{d} \approx 54.38 \cdot 40 \approx 2175$ J.
:::

::: solution exr:dot-unit-perpendicular
Ảnh của $(3, 4)$ qua các phép quay $90^\circ$ là $(-4, 3)$ và $(4, -3)$, cả hai đều có độ dài 5. Các vectơ đơn vị là $(-0.8, 0.6)$ và $(0.8, -0.6)$. Mỗi vectơ $(x, y)$ vuông góc với $(3, 4)$ thỏa mãn $3x + 4y = 0$, nên nó là một bội của $(-4, 3)$, và hai vectơ trên là các vectơ đơn vị duy nhất.
:::

::: solution exr:dot-split
$\mathbf{u} \cdot \mathbf{v} = 1 + 14 = 15$ và $\mathbf{v} \cdot \mathbf{v} = 5$, nên $\mathbf{p} = 3(1, 2) = (3, 6)$ và $\mathbf{q} = (1, 7) - (3, 6) = (-2, 1)$. Kiểm tra: $\mathbf{p} = 3\mathbf{v}$ cùng phương với $\mathbf{v}$, và $\mathbf{q} \cdot \mathbf{v} = -2 + 2 = 0$.
:::

::: solution exr:dot-same-product
(a) Chẳng hạn $\mathbf{v} = (4, 0)$ và $\mathbf{w} = (1, 3)$.

(b) Điều kiện là $x + y = 4$. Các mũi tên vẽ từ $O$ có điểm cuối trên đường thẳng $x + y = 4$, đường thẳng này vuông góc với $\mathbf{u}$ và đi qua $(2, 2)$.
:::

::: hint exr:dot-median-length
Đặt $\mathbf{u} = \overrightarrow{AB}$ và $\mathbf{v} = \overrightarrow{AC}$. Khi đó $\overrightarrow{AM} = \tfrac{1}{2}(\mathbf{u} + \mathbf{v})$ và $\overrightarrow{BC} = \mathbf{v} - \mathbf{u}$.
:::

::: solution exr:dot-median-length
Theo gợi ý, $4AM^2 = \lVert \mathbf{u} + \mathbf{v} \rVert^2$ và $a^2 = \lVert \mathbf{u} - \mathbf{v} \rVert^2$. Theo @ex:dot-diagonals, $\lVert \mathbf{u} + \mathbf{v} \rVert^2 = 2\lVert \mathbf{u} \rVert^2 + 2\lVert \mathbf{v} \rVert^2 - \lVert \mathbf{u} - \mathbf{v} \rVert^2 = 2c^2 + 2b^2 - a^2$. Chia cho 4. Với $a = 6$, $b = 5$, $c = 7$: $AM^2 = (50 + 98 - 36)/4 = 28$, nên $AM = 2\sqrt{7} \approx 5.29$.
:::

::: hint exr:dot-sum-of-squares
$\mathbf{u} \cdot \mathbf{v} = a + b$, $\lVert \mathbf{u} \rVert = \sqrt{a^2 + b^2}$ và $\lVert \mathbf{v} \rVert = \sqrt{2}$. Bình phương hai vế của bất đẳng thức.
:::

::: solution exr:dot-sum-of-squares
Theo @rem:dot-bound, $|a + b| \le \sqrt{a^2 + b^2}\,\sqrt{2}$. Cả hai vế đều không âm, nên ta được phép bình phương: $(a + b)^2 \le 2(a^2 + b^2)$. Dấu bằng xảy ra khi $\cos\theta = \pm 1$ hoặc $\mathbf{u} = \mathbf{0}$, tức là khi $(a, b)$ là một bội của $(1, 1)$: đúng khi $a = b$. Cũng có thể thấy trực tiếp: $2(a^2 + b^2) - (a + b)^2 = (a - b)^2 \ge 0$.
:::

::: hint exr:dot-bisector
Tính $\mathbf{w} \cdot \mathbf{u}$ và $\mathbf{w} \cdot \mathbf{v}$, rồi tính hai côsin bằng @eq:dot-angle. Sau khi chia cho độ dài của $\mathbf{u}$ và $\mathbf{v}$, hai côsin có cùng tử số.
:::

::: solution exr:dot-bisector
Đặt $a = \lVert \mathbf{u} \rVert$ và $b = \lVert \mathbf{v} \rVert$. Khi đó $\mathbf{w} \cdot \mathbf{u} = b a^2 + a\,\mathbf{u} \cdot \mathbf{v} = a(ab + \mathbf{u} \cdot \mathbf{v})$, và tương tự $\mathbf{w} \cdot \mathbf{v} = b(ab + \mathbf{u} \cdot \mathbf{v})$. Vectơ $\mathbf{w}$ khác $\mathbf{0}$, vì $\mathbf{u}$ và $\mathbf{v}$ không cùng phương. Vậy côsin của góc giữa $\mathbf{w}$ và $\mathbf{u}$ là $\frac{a(ab + \mathbf{u} \cdot \mathbf{v})}{\lVert \mathbf{w} \rVert\, a} = \frac{ab + \mathbf{u} \cdot \mathbf{v}}{\lVert \mathbf{w} \rVert}$. Côsin của góc giữa $\mathbf{w}$ và $\mathbf{v}$ cũng bằng số đó. Hai góc nằm giữa $0^\circ$ và $180^\circ$ có côsin bằng nhau thì bằng nhau.
:::

::: hint exr:dot-square-midpoints
Đặt $A = (0, 0)$, $B = (2, 0)$, $C = (2, 2)$ và $D = (0, 2)$. Một hình vuông có kích thước bất kỳ là hình vuông này được phóng to hoặc thu nhỏ, và phép phóng to, thu nhỏ không làm thay đổi góc.
:::

::: solution exr:dot-square-midpoints
Theo gợi ý, $M = (2, 1)$ và $N = (1, 2)$. Khi đó $\overrightarrow{AM} = (2, 1)$ và $\overrightarrow{BN} = (-1, 2)$, và $\overrightarrow{AM} \cdot \overrightarrow{BN} = -2 + 2 = 0$. Theo @cor:dot-perpendicular, hai đoạn thẳng vuông góc với nhau. Trong một hình vuông cạnh $s$, các vectơ này được nhân với $\tfrac{s}{2}$, và tích vô hướng vẫn bằng 0.
:::

::: hint exr:dot-triangle-inequality
Chứng minh rằng $\lVert \mathbf{u} + \mathbf{v} \rVert^2 \le (\lVert \mathbf{u} \rVert + \lVert \mathbf{v} \rVert)^2$, rồi lấy căn bậc hai.
:::

::: solution exr:dot-triangle-inequality
Theo @eq:dot-square-sum và @rem:dot-bound,
$$ \lVert \mathbf{u} + \mathbf{v} \rVert^2 = \lVert \mathbf{u} \rVert^2 + 2\,\mathbf{u} \cdot \mathbf{v} + \lVert \mathbf{v} \rVert^2 \le \lVert \mathbf{u} \rVert^2 + 2\lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert + \lVert \mathbf{v} \rVert^2 = (\lVert \mathbf{u} \rVert + \lVert \mathbf{v} \rVert)^2. $$
Cả hai vế đều là độ dài nên không âm, và ta được phép lấy căn bậc hai. @pit:sum-of-lengths đã nói rằng các độ dài không cộng với nhau. Bất đẳng thức này nói rằng độ dài của một tổng không bao giờ lớn hơn tổng các độ dài.
:::

::: hint exr:dot-altitudes
Gọi $H$ là giao điểm của hai đường cao từ $A$ và từ $B$, khi đó $(\mathbf{h} - \mathbf{a}) \cdot (\mathbf{b} - \mathbf{c}) = 0$ và $(\mathbf{h} - \mathbf{b}) \cdot (\mathbf{c} - \mathbf{a}) = 0$. Khai triển và kiểm tra rằng tổng $(\mathbf{h} - \mathbf{a}) \cdot (\mathbf{b} - \mathbf{c}) + (\mathbf{h} - \mathbf{b}) \cdot (\mathbf{c} - \mathbf{a}) + (\mathbf{h} - \mathbf{c}) \cdot (\mathbf{a} - \mathbf{b})$ bằng 0 với mọi vectơ. Giải thích vì sao hai đường cao đó cắt nhau.
:::
