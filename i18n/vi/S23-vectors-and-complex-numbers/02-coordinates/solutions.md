---
title: Lời giải
source: content/S23-vectors-and-complex-numbers/02-coordinates/solutions.md
source_hash: "c072bbc1"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:coord-components
1. $(4 - 1, 2 - 5) = (3, -3)$: 3 bước sang phải và 3 bước xuống dưới.
2. $\mathbf{u} + 2\mathbf{v} = (3 - 2, -2 + 10) = (1, 8)$ và $3\mathbf{u} - \mathbf{v} = (9 + 1, -6 - 5) = (10, -11)$.
3. $x + 1 = 3$ và $4 = 2y$, nên $x = 2$ và $y = 2$.
:::

::: answer chk:coord-position
1. $\overrightarrow{PQ} = (-3 - 2, 4 - (-1)) = (-5, 5)$.
2. Tại $(1 + 2, -1 + 5) = (3, 4)$.
3. Có: $4 \cdot 9 - (-6)(-6) = 36 - 36 = 0$. Thật ra $(-6, 9) = -\tfrac{3}{2}(4, -6)$.
:::

::: answer chk:coord-length
1. $\sqrt{25 + 144} = 13$, và $\sqrt{3^2 + 4^2} = 5$.
2. $\left(\tfrac{1}{\sqrt{2}}, -\tfrac{1}{\sqrt{2}}\right)$.
3. $6(\cos 60^\circ, \sin 60^\circ) = (3, 3\sqrt{3})$.
:::

::: answer chk:coord-dividing
1. $(1, 2)$.
2. $\mathbf{p} = \tfrac{1}{4}\mathbf{a} + \tfrac{3}{4}\mathbf{b} = (6, 0)$.
3. $\left(1, 3\right)$, vì $\tfrac{1 + 5 - 3}{3} = 1$ và $\tfrac{2 - 1 + 8}{3} = 3$.
4. $t = \tfrac{1}{2}$.
:::

## Bài tập

::: solution exr:coord-triangle-arrows
(a) $\overrightarrow{AB} = (3, 4)$, $\overrightarrow{BC} = (-6, -2)$ và $\overrightarrow{CA} = (3, -2)$.

(b) Tổng là $(3 - 6 + 3, 4 - 2 - 2) = (0, 0)$. Quy tắc ba điểm dự đoán điều này: $\overrightarrow{AB} + \overrightarrow{BC} = \overrightarrow{AC}$, và $\overrightarrow{AC} + \overrightarrow{CA} = \overrightarrow{AA} = \mathbf{0}$.
:::

::: solution exr:coord-compute
(a) $(1 + 3 + 2, -2 + 0 - 5) = (6, -7)$.

(b) $(3 - 6, -6 - 0) = (-3, -6)$.

(c) $\tfrac{1}{2}(1, 5) = (0.5, 2.5)$.

(d) $2\mathbf{u} - 2\mathbf{w} + 2\mathbf{w} = 2\mathbf{u} = (2, -4)$. Các quy tắc của Chương 1 giúp ta đỡ phải tính.
:::

::: solution exr:coord-point-or-vector
(a) Điểm cuối có vectơ vị trí $(4, 1) + (2, -3) = (6, -2)$.

(b) Sam đã dùng mũi tên của $\mathbf{v}$ bắt đầu tại $O$, nhưng mũi tên trong đề bài bắt đầu tại $P$.

(c) Điểm $(2, -3)$. Mũi tên của nó từ $O$ và mũi tên từ $P$ đến $(6, -2)$ song song, dài bằng nhau và cùng hướng.
:::

::: solution exr:coord-lengths
(a) $\sqrt{36 + 64} = 10$, $\sqrt{4 + 4} = 2\sqrt{2}$, $\sqrt{25 + 144} = 13$ và $7$.

(b) Vectơ nối hai điểm là $(4, -3)$, nên khoảng cách là 5. Vectơ thứ hai là $(0, 8)$, và khoảng cách là 8.
:::

::: solution exr:coord-unit-vectors
(a) $\lVert (-8, 6) \rVert = 10$, nên vectơ đơn vị là $(-0.8, 0.6)$. $\lVert (2, 2) \rVert = 2\sqrt{2}$, nên vectơ đơn vị là $\left(\tfrac{1}{\sqrt{2}}, \tfrac{1}{\sqrt{2}}\right)$.

(b) $\lVert (3, -4) \rVert = 5$, nên vectơ cần tìm là $\tfrac{15}{5}(3, -4) = (9, -12)$.
:::

::: solution exr:coord-solve-combination
Ta cần $2a - b = 4$ và $a + 3b = 9$. Phương trình thứ nhất cho $b = 2a - 4$. Khi đó $a + 6a - 12 = 9$, nên $a = 3$ và $b = 2$. Thử lại: $3(2, 1) + 2(-1, 3) = (6 - 2, 3 + 6) = (4, 9)$.
:::

::: solution exr:coord-no-combination
(a) $\mathbf{v} = -2\mathbf{u}$.

(b) Các phương trình là $a - 2b = 1$ và $2a - 4b = 0$. Vế trái của phương trình thứ hai gấp đôi vế trái của phương trình thứ nhất, nên nó phải bằng 2, không phải 0. Không có số nào thỏa mãn cả hai phương trình.

(c) Mỗi tổ hợp là $a\mathbf{u} + b\mathbf{v} = (a - 2b)\mathbf{u}$, một bội của $\mathbf{u}$. Đó là các vectơ có mũi tên xuất phát từ $O$ kết thúc trên đường thẳng qua $O$ và $(1, 2)$.
:::

::: solution exr:coord-three-parallelograms
Đỉnh thứ tư $D$ đối diện với một trong ba điểm đã cho. Đối diện $B$: $\mathbf{d} = \mathbf{a} + \mathbf{c} - \mathbf{b} = (-1, 2)$. Đối diện $C$: $\mathbf{d} = \mathbf{a} + \mathbf{b} - \mathbf{c} = (3, -2)$. Đối diện $A$: $\mathbf{d} = \mathbf{b} + \mathbf{c} - \mathbf{a} = (5, 4)$. Ba điểm đã cho tạo thành một tam giác, và các cạnh của nó là các đường trung bình của tam giác tạo bởi ba đáp số.
:::

::: solution exr:coord-collinear-k
Với $A = (1, 2)$, ta có $\overrightarrow{AB} = (2, k - 2)$ và $\overrightarrow{AC} = (6, 9)$. Theo @eq:coord-parallel, $2 \cdot 9 - (k - 2) \cdot 6 = 0$, nên $k - 2 = 3$ và $k = 5$.
:::

::: solution exr:coord-ratio
(a) $\mathbf{p} = \tfrac{3\mathbf{a} + 2\mathbf{b}}{5} = \left(\tfrac{-3 + 18}{5}, \tfrac{12 - 2}{5}\right) = (3, 2)$.

(b) $\mathbf{q} = \tfrac{2\mathbf{a} + 3\mathbf{b}}{5} = \left(\tfrac{-2 + 27}{5}, \tfrac{8 - 3}{5}\right) = (5, 1)$.

(c) Cả hai trung điểm đều là $(4, 1.5)$. Tổng quát, $\mathbf{p} + \mathbf{q} = \tfrac{5\mathbf{a} + 5\mathbf{b}}{5} = \mathbf{a} + \mathbf{b}$, nên hai trung điểm $\tfrac{1}{2}(\mathbf{p} + \mathbf{q})$ và $\tfrac{1}{2}(\mathbf{a} + \mathbf{b})$ bằng nhau.
:::

::: solution exr:coord-isosceles
$\overrightarrow{AB} = (4, 2)$, $\overrightarrow{AC} = (1, 3)$ và $\overrightarrow{CB} = (3, -1)$. Vậy $AB = \sqrt{20}$, $AC = \sqrt{10}$ và $CB = \sqrt{10}$. Tam giác cân với $AC = CB$. Ngoài ra $AC^2 + CB^2 = 20 = AB^2$, nên theo định lý Pythagoras đảo, góc vuông ở $C$.
:::

::: solution exr:coord-balance
$\mathbf{F}_3 = -(\mathbf{F}_1 + \mathbf{F}_2) = -(-2, 6) = (2, -6)$. Độ lớn của nó là $\sqrt{4 + 36} = 2\sqrt{10} \approx 6.3$ N.
:::

::: hint exr:coord-midpoint-triangle
Viết $\mathbf{d}$, $\mathbf{e}$ và $\mathbf{f}$ bằng công thức trung điểm, rồi cộng chúng lại.
:::

::: solution exr:coord-midpoint-triangle
Ta có $\mathbf{d} = \tfrac{1}{2}(\mathbf{b} + \mathbf{c})$, $\mathbf{e} = \tfrac{1}{2}(\mathbf{c} + \mathbf{a})$ và $\mathbf{f} = \tfrac{1}{2}(\mathbf{a} + \mathbf{b})$. Vậy $\mathbf{d} + \mathbf{e} + \mathbf{f} = \mathbf{a} + \mathbf{b} + \mathbf{c}$. Chia cho 3: hai trọng tâm $\tfrac{1}{3}(\mathbf{d} + \mathbf{e} + \mathbf{f})$ và $\tfrac{1}{3}(\mathbf{a} + \mathbf{b} + \mathbf{c})$ bằng nhau.
:::

::: hint exr:coord-equidistant
Viết $PA^2 = PB^2$ bằng @eq:coord-distance. Các bình phương $x^2$ và $y^2$ triệt tiêu nhau.
:::

::: solution exr:coord-equidistant
(a) Với $P = (0, y)$: $4 + (y - 1)^2 = 36 + (y - 5)^2$. Khai triển: $y^2 - 2y + 5 = y^2 - 10y + 61$, nên $8y = 56$ và $y = 7$. Điểm cần tìm là $(0, 7)$.

(b) $PA = PB$ tương đương với $PA^2 = PB^2$, tức là $(x - 2)^2 + (y - 1)^2 = (x - 6)^2 + (y - 5)^2$. Khai triển và giản ước $x^2$ và $y^2$: $-4x + 4 - 2y + 1 = -12x + 36 - 10y + 25$. Vậy $8x + 8y = 56$, tức là $x + y = 7$. Mỗi bước đều đọc ngược lại được, nên hai điều kiện tương đương.

(c) Trung điểm là $(4, 3)$, và $4 + 3 = 7$. Nó phải thỏa mãn phương trình vì nó cách đều $A$ và $B$.
:::

::: hint exr:coord-area
Hình chữ nhật có diện tích $a_1 b_2$. Trừ đi ba tam giác vuông trong @fig:coord-area.
:::

::: solution exr:coord-area
Ba tam giác vuông có các cạnh góc vuông lần lượt là $a_1$ và $a_2$, $b_1$ và $b_2$, $a_1 - b_1$ và $b_2 - a_2$. Vậy diện tích của $OAB$ là
$$ a_1 b_2 - \tfrac{1}{2}a_1 a_2 - \tfrac{1}{2}b_1 b_2 - \tfrac{1}{2}(a_1 - b_1)(b_2 - a_2). $$
Tích cuối cùng bằng $a_1 b_2 - a_1 a_2 - b_1 b_2 + a_2 b_1$. Sau khi thay vào, các số hạng $a_1 a_2$ và $b_1 b_2$ triệt tiêu, và diện tích bằng $\tfrac{1}{2}a_1 b_2 - \tfrac{1}{2}a_2 b_1$.
:::

::: hint exr:coord-parallelogram-cut
Đặt $A$ tại gốc tọa độ và viết $\mathbf{b}$ và $\mathbf{d}$ cho các vectơ vị trí của $B$ và $D$. Khi đó $\mathbf{c} = \mathbf{b} + \mathbf{d}$. Viết các điểm của $AM$ dưới dạng $s\mathbf{m}$ và các điểm của $BD$ dưới dạng $(1 - u)\mathbf{b} + u\mathbf{d}$, rồi dùng @thm:two-directions.
:::

::: solution exr:coord-parallelogram-cut
Với $A$ tại gốc tọa độ, $\mathbf{m} = \tfrac{1}{2}(\mathbf{c} + \mathbf{d}) = \tfrac{1}{2}\mathbf{b} + \mathbf{d}$. Điểm $P$ nằm trên cả hai đoạn thẳng, nên $s(\tfrac{1}{2}\mathbf{b} + \mathbf{d}) = (1 - u)\mathbf{b} + u\mathbf{d}$ với các số $s$ và $u$ nào đó. Hai vectơ $\mathbf{b}$ và $\mathbf{d}$ không cùng phương, nên theo @thm:two-directions ta được so sánh các hệ số: $\tfrac{s}{2} = 1 - u$ và $s = u$. Vậy $\tfrac{u}{2} = 1 - u$ và $u = \tfrac{2}{3}$. Theo @prop:coord-segment, $BP = \tfrac{2}{3} BD$, nên $BP : PD = 2 : 1$.
:::

::: hint exr:coord-plane-wind
Phương vị $060^\circ$ là hướng lệch $30^\circ$ về phía trên so với hướng đông, nên hãy dùng @eq:coord-polar với $\theta = 30^\circ$. Cuối cùng, đổi góc so với hướng đông trở lại thành phương vị.
:::

::: solution exr:coord-plane-wind
(a) So với không khí: $500(\cos 30^\circ, \sin 30^\circ) \approx (433.0, 250)$. Gió: $(80, 0)$.

(b) So với mặt đất, vận tốc xấp xỉ $(513.0, 250)$. Tốc độ là $\sqrt{513.0^2 + 250^2} \approx 571$ km/h. Góc so với hướng đông thỏa mãn $\tan\theta = 250 / 513.0$, nên $\theta \approx 26^\circ$, và phương vị là $90^\circ - 26^\circ = 064^\circ$.
:::

::: hint exr:coord-stewart
Lấy $A$ làm gốc tọa độ, và gọi $\mathbf{p} = (p_1, p_2)$ và $\mathbf{q} = (q_1, q_2)$ là các vectơ vị trí của $B$ và $C$, nên $\lVert \mathbf{p} \rVert = c$ và $\lVert \mathbf{q} \rVert = b$. Theo @eq:coord-section, $D$ có vectơ vị trí $\frac{n\mathbf{p} + m\mathbf{q}}{a}$. Tính $d^2$ theo tọa độ. Số hạng chéo $p_1 q_1 + p_2 q_2$ cũng xuất hiện trong $a^2 = (q_1 - p_1)^2 + (q_2 - p_2)^2$, nên bạn có thể thay nó. Với đường trung tuyến, $m = n = 3$, và đáp số là $2\sqrt{7}$.
:::
