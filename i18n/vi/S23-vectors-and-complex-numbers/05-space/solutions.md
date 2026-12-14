---
title: Lời giải
source: content/S23-vectors-and-complex-numbers/05-space/solutions.md
source_hash: "3c7f97f1"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:three-axes
1. Hình hộp có các cạnh 2, 5 và 1 dọc theo trục $x$, trục $y$ và trục $z$. Đỉnh $(0, 5, 0)$ của nó nằm trên trục $y$.
2. $\sqrt{4 + 9 + 36} = 7$. Hiệu là $(2, 4, 4)$, nên khoảng cách là $\sqrt{4 + 16 + 16} = 6$.
3. Có. Với các tên thông thường, các trục mới lần lượt là trục $z$, trục $x$ và trục $y$ cũ, theo thứ tự đó. Đây là thứ tự cũ được hoán vị vòng quanh, nên quy tắc bàn tay cho cùng một kết quả.
:::

::: answer chk:dot-product-in-space
1. $2 - 4 + 3 = 1$. Số này khác 0, nên hai vectơ không vuông góc với nhau.
2. $3 + k - 2 = 0$, nên $k = -1$.
3. $\cos\theta = 1 / (\sqrt{2}\sqrt{2}) = \tfrac{1}{2}$, nên $\theta = 60^\circ$.
:::

::: answer chk:lines-in-space
1. Vectơ chỉ phương là $(3, 1, -1) - (1, 0, 2) = (2, 1, -3)$, nên $\mathbf{r} = (1, 0, 2) + t(2, 1, -3)$. Có: $t = 3$ cho $(7, 3, -7)$.
2. Song song và không trùng nhau. Hai vectơ chỉ phương cùng phương, vì $(-2, -4, -6) = -2(1, 2, 3)$. Điểm $(1, 0, 0)$ không nằm trên đường thẳng thứ nhất, vì $x = 1$ đòi hỏi $t = 1$, và khi đó $y = 2$.
3. Chẳng hạn cạnh từ $(1, 0, 1)$ đến $(1, 1, 1)$ và cạnh từ $(0, 0, 0)$ đến $(0, 0, 1)$. Cạnh thứ nhất có $x = 1$ và cạnh thứ hai có $x = 0$, nên chúng không cắt nhau. Hai vectơ chỉ phương $\mathbf{e}_2$ và $\mathbf{e}_3$ của chúng không cùng phương.
:::

::: answer chk:planes
1. $2(x - 1) + 0(y - 2) - (z - 3) = 0$, tức là $2x - z = -1$.
2. Tại $(8, 0, 0)$, $(0, 4, 0)$ và $(0, 0, 2)$.
3. $|0 - 9| / \sqrt{4 + 1 + 4} = 9/3 = 3$.
4. Không. Trên đường thẳng, $x - 2y + z = (1 + t) - 2t + t = 1$ với mọi $t$, và $1 \ne 5$. Đường thẳng song song với mặt phẳng, vì $(1, -2, 1) \cdot (1, 1, 1) = 0$.
:::

## Bài tập

::: solution exr:space-plot-points
Các đỉnh là $(0, 0, 0)$, $(3, 0, 0)$, $(0, 1, 0)$, $(0, 0, 2)$, $(3, 1, 0)$, $(3, 0, 2)$, $(0, 1, 2)$ và $(3, 1, 2)$. Mỗi tọa độ hoặc bằng 0, hoặc bằng tọa độ tương ứng của $P$. Các đỉnh nằm trên một trục là $O$, $(3, 0, 0)$, $(0, 1, 0)$ và $(0, 0, 2)$.
:::

::: solution exr:space-lengths
(a) $\sqrt{4 + 9 + 36} = 7$ và $\sqrt{1 + 16 + 64} = 9$.

(b) $\overrightarrow{AB} = (2, -3, 6)$, nên $AB = 7$.

(c) $\tfrac{1}{7}(2, 3, 6) = (\tfrac{2}{7}, \tfrac{3}{7}, \tfrac{6}{7})$.
:::

::: solution exr:space-dot
$\mathbf{u} \cdot \mathbf{v} = 2 + 2 - 4 = 0$, $\mathbf{u} \cdot \mathbf{w} = 2 - 4 + 2 = 0$ và $\mathbf{v} \cdot \mathbf{w} = 4 - 2 - 2 = 0$. Mỗi vectơ có độ dài $\sqrt{1 + 4 + 4} = 3$.
:::

::: solution exr:space-line-eq
$\overrightarrow{AB} = (2, 3, 2)$, nên $\mathbf{r} = (2, 0, -1) + t(2, 3, 2)$, tức là $x = 2 + 2t$, $y = 3t$ và $z = -1 + 2t$. Giá trị $t = 3$ cho $(8, 9, 5)$, nên điểm này nằm trên đường thẳng. Đường thẳng cắt mặt phẳng $z = 0$ khi $t = \tfrac{1}{2}$, tại $(3, \tfrac{3}{2}, 0)$.
:::

::: solution exr:space-plane-read
Một vectơ pháp tuyến là $(3, -1, 2)$. Với $(2, 2, 1)$: $6 - 2 + 2 = 6$. Mặt phẳng cắt các trục tại $(2, 0, 0)$, $(0, -6, 0)$ và $(0, 0, 3)$.
:::

::: solution exr:space-right-handed
(a) Hệ tọa độ thuận. Thứ tự $y$, $z$, $x$ là thứ tự $x$, $y$, $z$ được hoán vị vòng quanh, và quy tắc bàn tay cũng quay theo. Bạn có thể thử bằng bàn tay: khum các ngón tay từ trục $y$ cũ sang trục $z$ cũ, ngón cái sẽ chỉ dọc theo trục $x$ cũ.

(b) Hệ tọa độ nghịch. Đây là hệ của @fig:space-axes (b).

(c) Hệ tọa độ nghịch. Phép quay từ $\mathbf{e}_1$ sang $\mathbf{e}_2$ vẫn như cũ, nhưng ngón cái của bàn tay phải chỉ lên trên, còn trục $z$ mới chỉ xuống dưới.
:::

::: solution exr:space-face-diagonals
$\overrightarrow{VA} = (0, -1, -1)$ và $\overrightarrow{VB} = (-1, 0, -1)$. Tích vô hướng của chúng bằng 1, và mỗi vectơ có độ dài $\sqrt{2}$. Vậy $\cos\theta = \tfrac{1}{2}$ và $\theta = 60^\circ$. Không dùng vectơ: $VA$, $VB$ và $AB$ đều là đường chéo của các mặt, có độ dài $\sqrt{2}$. Vậy tam giác $AVB$ là tam giác đều, và mỗi góc của nó bằng $60^\circ$.
:::

::: solution exr:space-lines-classify
(a) Hai đường thẳng cắt nhau. Từ $1 + t = 2 + s$ và $2 = 3 - s$ ta được $s = 1$ và $t = 2$. Khi đó phương trình thứ ba $t = 2s$ cũng đúng. Giao điểm là $(3, 2, 2)$.

(b) Song song và không trùng nhau. $(-4, 2, -2) = -2(2, -1, 1)$, và $(0, 1, 0)$ không nằm trên đường thẳng thứ nhất: $x = 0$ đòi hỏi $t = -\tfrac{1}{2}$, và khi đó $y = \tfrac{1}{2}$.

(c) Chéo nhau. Hai vectơ chỉ phương $(1, 2, 0)$ và $(0, 1, 1)$ không cùng phương. Các phương trình $t = 1$, $2t = s$ và $1 = s$ cho $s = 2$ và $s = 1$, điều này không thể xảy ra. Vậy hai đường thẳng không cắt nhau.
:::

::: solution exr:space-distance-plane-compute
Theo @thm:space-distance-plane, khoảng cách là $|2 - 2 + 6 - 1| / 3 = 5/3$. Điểm gần nhất là $F = P - \tfrac{5}{9}(2, -1, 2) = (-\tfrac{1}{9}, \tfrac{23}{9}, \tfrac{17}{9})$. Kiểm tra: $-\tfrac{2}{9} - \tfrac{23}{9} + \tfrac{34}{9} = 1$.
:::

::: solution exr:space-line-plane-parallel
Trên $\ell$, $x + y + z = (1 + t) + 2 + (3 - t) = 6$ với mọi $t$. Vậy mọi điểm của $\ell$ nằm trên mặt phẳng $x + y + z = 6$, và không có điểm nào của $\ell$ nằm trên $x + y + z = 0$. Với mặt phẳng thứ ba, $(1 + t) + 4 + 3(3 - t) = 14 - 2t = 8$ cho $t = 3$, và giao điểm là $(4, 2, 0)$.
:::

::: solution exr:space-direction-cosines
(a) $\lVert \mathbf{v} \rVert = 3$, nên $\cos\alpha = \tfrac{1}{3}$, $\cos\beta = \tfrac{2}{3}$ và $\cos\gamma = \tfrac{2}{3}$. Các góc xấp xỉ $70.5^\circ$, $48.2^\circ$ và $48.2^\circ$.

(b) Với $\mathbf{v} = (x, y, z)$, $\cos\alpha = \mathbf{v} \cdot \mathbf{e}_1 / \lVert \mathbf{v} \rVert = x / \lVert \mathbf{v} \rVert$, và tương tự cho $y$ và $z$. Vậy tổng các bình phương là $(x^2 + y^2 + z^2) / \lVert \mathbf{v} \rVert^2 = 1$.
:::

::: solution exr:space-sphere
$(x - 1)^2 + (y + 2)^2 + (z - 2)^2 = 9$. Với gốc tọa độ, $1 + 4 + 4 = 9$. Trên trục $z$, $x = y = 0$, nên $(z - 2)^2 = 4$ và $z = 0$ hoặc $z = 4$. Các giao điểm là $(0, 0, 0)$ và $(0, 0, 4)$.
:::

::: solution exr:space-shadow
(a) $\operatorname{proj}_{\mathbf{e}_3} \mathbf{v} = (\mathbf{v} \cdot \mathbf{e}_3)\mathbf{e}_3 = (0, 0, z)$, vì $\mathbf{e}_3 \cdot \mathbf{e}_3 = 1$. Vậy $\mathbf{v} - \operatorname{proj}_{\mathbf{e}_3} \mathbf{v} = (x, y, 0) = \mathbf{s}$, và $\mathbf{s} \cdot \mathbf{e}_3 = 0$.

(b) Với $\mathbf{n} = (1, 1, 1)$: $\operatorname{proj}_{\mathbf{n}} \mathbf{v} = \tfrac{6}{3}(1, 1, 1) = (2, 2, 2)$, nên bóng là $(-1, 0, 1)$. Nó nằm trong mặt phẳng, vì $-1 + 0 + 1 = 0$.
:::

::: solution exr:space-reflect-plane
Đường thẳng đi qua $P$ theo vectơ pháp tuyến $(2, -1, -2)$ là $\mathbf{r} = (1, 1, 3) + t(2, -1, -2)$. Nó cắt mặt phẳng khi $2(1 + 2t) - (1 - t) - 2(3 - 2t) = -5 + 9t = 4$, tức là $t = 1$, tại trung điểm $(3, 0, 1)$. Ảnh qua phép đối xứng ứng với $t = 2$: $P' = (5, -1, -1)$.
:::

::: hint exr:space-cube-diagonals-angle
Dùng hình lập phương đơn vị. Hai đường chéo đi qua tâm của nó có phương $(1, 1, 1)$ và $(-1, 1, 1)$.
:::

::: solution exr:space-cube-diagonals-angle
Bốn đường chéo có phương $(1, 1, 1)$, $(-1, 1, 1)$, $(1, -1, 1)$ và $(1, 1, -1)$. Mỗi vectơ có độ dài $\sqrt{3}$. Tích vô hướng của hai vectơ khác nhau bằng $1 + 1 - 1 = 1$ hoặc $-1$, vì chúng khác nhau ở dấu của đúng một hoặc hai thành phần. Vậy góc giữa hai đường thẳng có $\cos\theta = \tfrac{1}{3}$, và $\theta \approx 70.5^\circ$. Khi tích vô hướng bằng $-1$, góc giữa hai vectơ là $180^\circ - 70.5^\circ$, và góc giữa hai đường thẳng vẫn là $70.5^\circ$.
:::

::: hint exr:space-plane-normal
$\overrightarrow{AB} = (1, 1, 0)$ và $\overrightarrow{AC} = (0, 2, 2)$. Viết $\mathbf{n} = (a, b, c)$, và chọn $a = 1$.
:::

::: solution exr:space-plane-normal
Các phương trình là $a + b = 0$ và $2b + 2c = 0$. Với $a = 1$ ta được $b = -1$ và $c = 1$, nên $\mathbf{n} = (1, -1, 1)$. Khi đó $c = \mathbf{n} \cdot \mathbf{a} = 1 + 1 = 2$, và mặt phẳng là $x - y + z = 2$. Kiểm tra: $A$ cho $1 - 0 + 1 = 2$, $B$ cho $2 - 1 + 1 = 2$, và $C$ cho $1 - 2 + 3 = 2$.
:::

::: hint exr:space-line-foot
Như trong @prop:line-foot, $F = \mathbf{a} + t_0\mathbf{d}$ với $t_0 = \overrightarrow{AP} \cdot \mathbf{d} / (\mathbf{d} \cdot \mathbf{d})$. Với phần thứ hai, dùng @pit:space-many-perpendicular.
:::

::: solution exr:space-line-foot
$\overrightarrow{AP} = (4, 0, 1)$ và $\mathbf{d} = (1, 1, 2)$, nên $t_0 = 6/6 = 1$ và $F = (2, 2, 2)$. Kiểm tra: $\overrightarrow{FP} = (3, -1, -1)$ và $\overrightarrow{FP} \cdot \mathbf{d} = 3 - 1 - 2 = 0$. Khoảng cách là $\lVert \overrightarrow{FP} \rVert = \sqrt{11}$. Công thức của @thm:distance-point-line dùng phương pháp tuyến duy nhất của một đường thẳng trong mặt phẳng. Trong không gian, một đường thẳng có nhiều phương vuông góc với nó, nên không có một vectơ pháp tuyến duy nhất. Chân đường vuông góc $F$ chỉ dùng vectơ chỉ phương $\mathbf{d}$ và tích vô hướng, và cách này cũng dùng được trong không gian.
:::

::: hint exr:space-two-planes-angle
Hai vectơ pháp tuyến là $(1, 1, 0)$ và $(0, 1, 1)$. Một vectơ chỉ phương của giao tuyến nằm trong cả hai mặt phẳng.
:::

::: solution exr:space-two-planes-angle
$\cos\theta = 1 / (\sqrt{2}\sqrt{2}) = \tfrac{1}{2}$, nên $\theta = 60^\circ$. Giao tuyến nằm trong mặt phẳng thứ nhất, nên vectơ chỉ phương $\mathbf{d}$ của nó vuông góc với vectơ pháp tuyến thứ nhất, theo @prop:space-plane-equation. Tương tự, $\mathbf{d}$ vuông góc với vectơ pháp tuyến thứ hai. Giải $d_1 + d_2 = 0$ và $d_2 + d_3 = 0$ với $d_1 = 1$: $\mathbf{d} = (1, -1, 1)$. Kiểm tra: điểm $(3, 0, 5)$ nằm trên cả hai mặt phẳng, và điểm $(3, 0, 5) + t(1, -1, 1)$ cũng vậy với mọi $t$.
:::

::: hint exr:space-skew-distance
Viết $\overrightarrow{PQ} = (1 - s, t - s, -s)$ và cho các tích vô hướng của nó với $(1, 1, 1)$ và với $(0, 1, 0)$ bằng 0. Để chứng minh khoảng cách là ngắn nhất, viết một vectơ $\overrightarrow{P'Q'}$ bất kỳ dưới dạng $\overrightarrow{P'P} + \overrightarrow{PQ} + \overrightarrow{QQ'}$ và dùng định lý Pythagoras.
:::
