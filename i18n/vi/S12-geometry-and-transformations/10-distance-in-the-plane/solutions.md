---
title: Lời giải
source: content/S12-geometry-and-transformations/10-distance-in-the-plane/solutions.md
source_hash: "98976418"
translator: agent
reviewed_by: ""
---

::: answer chk:dist-two-points
1. Các hiệu là 8 và 15, nên khoảng cách là $\sqrt{64 + 225} = \sqrt{289} = 17$.
2. Các hiệu là $2 - (-3) = 5$ và $-8 - 4 = -12$, nên khoảng cách là $\sqrt{25 + 144} = 13$.
3. $\sqrt{36 + 64} = \sqrt{100} = 10$, và $\sqrt{4 + 9} = \sqrt{13}$.
4. Bạn ấy đã cộng hai cạnh góc vuông, $2 + 2 = 4$. Khoảng cách là $\sqrt{2^2 + 2^2} = \sqrt{8} \approx 2.83$. Nó ngắn hơn đường đi dọc theo hai cạnh góc vuông.
:::

::: answer chk:dist-midpoint
1. $\left(\frac{-4 + 10}{2}, \frac{7 - 1}{2}\right) = (3, 3)$.
2. $\left(\frac{0.5 + 2}{2}, \frac{3 - 3}{2}\right) = (1.25, 0)$.
3. $Q = (2 \cdot 0 - 3, \ 2 \cdot 0 + 7) = (-3, 7)$. Điểm $Q$ là ảnh đối xứng của $P$ qua gốc tọa độ.
:::

::: answer chk:dist-circles
1. $(x + 1)^2 + (y - 3)^2 = 25$.
2. Tâm là $(4, 0)$ và bán kính là $\sqrt{7}$.
3. $1^2 + (1 + 2)^2 = 1 + 9 = 10$. Số này lớn hơn 9, nên điểm nằm ngoài đường tròn.
:::

::: answer chk:dist-shapes
1. Bình phương các cạnh là $4^2 + 1^2 = 17$, $(-1)^2 + 4^2 = 17$ và $3^2 + 5^2 = 34$. Vì $17 + 17 = 34$, có một góc vuông tại $(4, 1)$, đối diện với cạnh dài nhất.
2. Các cạnh là $6$, $\sqrt{3^2 + 4^2} = 5$ và $\sqrt{(-3)^2 + 4^2} = 5$. Hai cạnh bằng nhau, nên tam giác là tam giác cân.
3. Hai đường chéo $PR$ và $QS$ có cùng trung điểm. Trung điểm của $QS$ là $(3, 3.5)$, nên $R = (2 \cdot 3 - 1, \ 2 \cdot 3.5 - 1) = (5, 6)$.
:::

::: answer chk:dist-space
1. $\sqrt{4 + 36 + 81} = \sqrt{121} = 11$ cm.
2. $4\sqrt{3}$ cm, khoảng 6.93 cm.
3. $\sqrt{4 + 100 + 121} = \sqrt{225} = 15$.
:::

::: solution exr:dist-find
1. $\sqrt{9 + 16} = 5$.
2. $\sqrt{64 + 225} = \sqrt{289} = 17$.
3. Hai điểm nằm trên cùng một đường thẳng đứng: khoảng cách là $|9 - (-2)| = 11$.
4. $\sqrt{9 + 4} = \sqrt{13}$.
:::

::: solution exr:dist-mid
1. $(5, 3)$.
2. $(0.5, -1)$.
3. $(-4, -5)$.
:::

::: solution exr:dist-origin-points
$\sqrt{81 + 144} = \sqrt{225} = 15$, rồi $\sqrt{1 + 4} = \sqrt{5}$, và $\sqrt{0.36 + 0.64} = \sqrt{1} = 1$.
:::

::: solution exr:dist-circle-eq
1. $x^2 + y^2 = 36$.
2. $(x - 3)^2 + (y + 2)^2 = 16$.
3. Tâm là $(-1, 6)$ và bán kính là 7.
4. Tâm là $(0, 3)$ và bán kính là $\sqrt{2}$.
:::

::: solution exr:dist-box-diag
1. $\sqrt{36 + 36 + 49} = \sqrt{121} = 11$ cm.
2. $\sqrt{1 + 4 + 4} = \sqrt{9} = 3$ m.
3. $\sqrt{100 + 100 + 25} = \sqrt{225} = 15$ dm.
:::

::: solution exr:dist-error
Bạn ấy đã viết $9 - 3$ thay vì $9 - (-3)$. Các hiệu là $12$ và $-5$, nên khoảng cách là $\sqrt{144 + 25} = \sqrt{169} = 13$.
:::

::: solution exr:dist-on-circle
So sánh mỗi bình phương khoảng cách đến $(-2, 3)$ với $13^2 = 169$.

- $(3, 15)$: $25 + 144 = 169$, nằm trên đường tròn.
- $(10, -2)$: $144 + 25 = 169$, nằm trên đường tròn.
- $(4, 10)$: $36 + 49 = 85$, nằm trong.
- $(9, 13)$: $121 + 100 = 221$, nằm ngoài.
- $(-2, -10)$: $0 + 169 = 169$, nằm trên đường tròn.
:::

::: solution exr:dist-triangle-kind
1. $AB^2 = 36 + 4 = 40$, $BC^2 = 4 + 16 = 20$ và $AC^2 = 16 + 36 = 52$.
2. Cạnh dài nhất là $AC$. Vì $52 < 40 + 20 = 60$, góc tại $B$ là góc nhọn theo @thm:pyth-angle-test. Hai góc còn lại đối diện với các cạnh ngắn hơn, nên chúng cũng là góc nhọn. Tam giác là tam giác nhọn.
3. $\sqrt{40} + \sqrt{20} + \sqrt{52} \approx 6.32 + 4.47 + 7.21 = 18.0$.
:::

::: solution exr:dist-unknown
Các bình phương cho $3^2 + (5 - k)^2 = 25$, nên $(5 - k)^2 = 16$. Khi đó $5 - k = 4$ hoặc $5 - k = -4$, và $k = 1$ hoặc $k = 9$. Các điểm cách $(4, 5)$ một khoảng 5 tạo thành một đường tròn bán kính 5. Đường thẳng đứng $x = 1$ cắt đường tròn này tại hai điểm, $(1, 1)$ và $(1, 9)$.
:::

::: solution exr:dist-other-end
1. $B = (2 \cdot 2 - 6, \ 2 \cdot 3 + 1) = (-2, 7)$.
2. $B = (1.5, -4)$.
:::

::: solution exr:dist-rhombus
1. $AB^2 = 16 + 9 = 25$, $BC^2 = 25 + 0 = 25$, $CD^2 = 16 + 9 = 25$ và $DA^2 = 25$. Cả bốn cạnh đều bằng 5.
2. $AC = \sqrt{81 + 9} = \sqrt{90} \approx 9.49$ và $BD = \sqrt{1 + 9} = \sqrt{10} \approx 3.16$. Cả hai đường chéo có trung điểm $(4.5, 1.5)$.
:::

::: solution exr:dist-three-points
Viết $P(x, y)$. Từ $PO^2 = PA^2$, ta được $x^2 + y^2 = (x - 8)^2 + y^2$, nên $16x = 64$ và $x = 4$. Từ $PO^2 = PB^2$, ta được $x^2 + y^2 = x^2 + (y - 6)^2$, nên $12y = 36$ và $y = 3$. Vậy $P = (4, 3)$ và $PO = 5$. Đường tròn là $(x - 4)^2 + (y - 3)^2 = 25$. Điểm $P$ là trung điểm của $AB$, và $AB = 10$ là một đường kính.
:::

::: solution exr:dist-on-a-line
1. $AB = \sqrt{4 + 16} = \sqrt{20} = 2\sqrt{5}$, $BC = \sqrt{9 + 36} = \sqrt{45} = 3\sqrt{5}$ và $AC = \sqrt{25 + 100} = \sqrt{125} = 5\sqrt{5}$, theo @thm:sqr-product.
2. $2\sqrt{5} + 3\sqrt{5} = 5\sqrt{5}$. Nếu $B$ không nằm trên đường thẳng $AC$, thì $ABC$ là một tam giác, và @thm:ruc-triangle-inequality sẽ cho $AC < AB + BC$. Vậy $B$ nằm trên đường thẳng $AC$.
:::

::: solution exr:dist-space-points
1. Các hiệu là 2, 3 và 6, nên khoảng cách là $\sqrt{4 + 9 + 36} = 7$.
2. $\sqrt{40^2 + 30^2 + 120^2} = \sqrt{1600 + 900 + 14\,400} = \sqrt{16\,900} = 130$ m.
:::

::: hint exr:dist-ant
Đường đi qua mặt trên và mặt trước trở thành một đoạn thẳng khi bạn trải hai mặt này thành một hình chữ nhật 6 cm nhân $3 + 2 = 5$ cm.
:::

::: solution exr:dist-ant
1. Đường chéo của hình hộp là $\sqrt{36 + 9 + 4} = \sqrt{49} = 7$ cm. Nó đi qua bên trong hộp, còn con kiến ở trên mặt ngoài.
2. Ba hình chữ nhật trải ra là 6 nhân $3 + 2$, 3 nhân $6 + 2$ và 2 nhân $6 + 3$. Các đường chéo của chúng là $\sqrt{36 + 25} = \sqrt{61} \approx 7.81$, $\sqrt{9 + 64} = \sqrt{73} \approx 8.54$ và $\sqrt{4 + 81} = \sqrt{85} \approx 9.22$. Đường đi ngắn nhất là $\sqrt{61} \approx 7.81$ cm. Nó dài hơn đường chéo của hình hộp, đúng như phải thế.
:::

::: hint exr:dist-mid-segment
Hãy tìm hiệu các tọa độ từ $M$ đến $N$, như trong chứng minh của @thm:dist-midpoint.
:::

::: solution exr:dist-mid-segment
Theo @thm:dist-midpoint, $M = \left(\frac{x_1 + x_2}{2}, \frac{y_1 + y_2}{2}\right)$ và $N = \left(\frac{x_1 + x_3}{2}, \frac{y_1 + y_3}{2}\right)$. Từ $M$ đến $N$, các tọa độ thay đổi một lượng $\frac{x_3 - x_2}{2}$ và $\frac{y_3 - y_2}{2}$. Đây là một nửa các lượng thay đổi từ $B$ đến $C$. Vậy theo @thm:dist-formula,
$$
MN = \frac{1}{2}\sqrt{(x_3 - x_2)^2 + (y_3 - y_2)^2} = \frac{1}{2} BC .
$$
Kiểm tra: $M = (4, 1)$ và $N = (1, 3)$, nên $MN = \sqrt{9 + 4} = \sqrt{13}$. Ngoài ra $BC = \sqrt{36 + 16} = \sqrt{52} = 2\sqrt{13}$.
:::

::: hint exr:dist-whole-points
Cả $x^2$ và $y^2$ đều là các số chính phương không lớn hơn 50. Hãy liệt kê các số chính phương 0, 1, 4, 9, 16, 25, 36 và 49, và tìm các cặp có tổng bằng 50.
:::

::: solution exr:dist-whole-points
Vì $x^2 \le 50$, số $x$ nằm giữa $-7$ và $7$. Với $x^2 = 0, 1, 4, 9, 16, 25, 36, 49$, phần còn lại $50 - x^2$ là $50, 49, 46, 41, 34, 25, 14, 1$. Chỉ có 49, 25 và 1 là số chính phương. Vậy $x^2$ là 1, 25 hoặc 49, và $y^2$ là 49, 25 hoặc 1. Các điểm là $(\pm 1, \pm 7)$, $(\pm 5, \pm 5)$ và $(\pm 7, \pm 1)$, với mọi cách chọn dấu. Có $4 + 4 + 4 = 12$ điểm.
:::
