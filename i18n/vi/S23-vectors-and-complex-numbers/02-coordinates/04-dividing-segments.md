---
title: Chia một đoạn thẳng theo một tỉ số
source: content/S23-vectors-and-complex-numbers/02-coordinates/04-dividing-segments.md
source_hash: "40df0321"
translator: agent
reviewed_by: ""
---

Một bản đồ vẽ con đường thẳng từ thị trấn $A = (2, 1)$ đến thị trấn $B = (11, 7)$. Một trạm dừng chân nằm ở một phần ba quãng đường từ $A$ đến $B$. Trạm ở đâu? Ở Chương 1, ta đã tìm trung điểm của một đoạn thẳng bằng vectơ (@prop:midpoint-vector). Cũng ý tưởng đó giúp ta tìm mọi điểm của đoạn thẳng.

## Các điểm của một đường thẳng

Cho $P$ là một điểm của đường thẳng $AB$. Theo @prop:collinear-points, $\overrightarrow{AP} = t\,\overrightarrow{AB}$ với một số $t$ nào đó. Viết theo vectơ vị trí, $\mathbf{p} - \mathbf{a} = t(\mathbf{b} - \mathbf{a})$, do đó
$$ \mathbf{p} = \mathbf{a} + t(\mathbf{b} - \mathbf{a}) = (1 - t)\,\mathbf{a} + t\,\mathbf{b}. $$ {#eq:coord-point-on-line}

::: proposition prop:coord-segment (Các điểm của một đoạn thẳng)
Cho $A \ne B$ là hai điểm có vectơ vị trí $\mathbf{a}$ và $\mathbf{b}$. Các điểm của đường thẳng $AB$ là các điểm có vectơ vị trí $(1 - t)\mathbf{a} + t\mathbf{b}$, mỗi số $t$ cho một điểm. Điểm đó nằm trên đoạn thẳng $AB$ khi và chỉ khi $0 \le t \le 1$, và khi đó $AP = t \cdot AB$.
:::

::: proof
Câu thứ nhất chính là @eq:coord-point-on-line, đọc theo cả hai chiều. Với câu thứ hai: khi $t \ge 0$, vectơ $\overrightarrow{AP} = t\overrightarrow{AB}$ chỉ từ $A$ về phía $B$, và theo @eq:length-of-multiple thì $AP = |t| \cdot AB$. Vậy $P$ nằm giữa $A$ và $B$ khi và chỉ khi $t \ge 0$ và $t \cdot AB \le AB$, tức là $0 \le t \le 1$.
:::

::: lean prop:coord-segment
:::

Số $t$ giống như một chiếc đồng hồ. Tại $t = 0$ điểm ở $A$, tại $t = 1$ điểm ở $B$, và tại $t = \tfrac{1}{2}$ điểm ở trung điểm. Khi $t > 1$ điểm đã vượt qua $B$, còn khi $t < 0$ điểm nằm ở phía bên kia của $A$ (@fig:coord-tline). Chương 4 dùng ý tưởng này để mô tả cả đường thẳng.

::: figure fig:coord-tline {fig=s23-coord-tline width=0.75}
Các điểm $(1 - t)\mathbf{a} + t\mathbf{b}$ của đường thẳng $AB$ với $t = -\tfrac{1}{2}, 0, \tfrac{1}{2}, 1, \tfrac{3}{2}$. Các điểm của đoạn thẳng $AB$ ứng với $0 \le t \le 1$.
:::

Với trạm dừng chân ở đầu mục, $t = \tfrac{1}{3}$, và
$$ \mathbf{p} = \tfrac{2}{3}(2, 1) + \tfrac{1}{3}(11, 7) = \left(\tfrac{4 + 11}{3}, \ \tfrac{2 + 7}{3}\right) = (5, 3). $$

## Công thức chia đoạn thẳng

Một điểm $P$ của đoạn thẳng $AB$ [chia đoạn thẳng theo tỉ số]{.idx} $m : n$ khi $AP : PB = m : n$, trong đó $m$ và $n$ là các số dương. Khi đó $AP$ bằng $\frac{m}{m + n}$ của cả đoạn thẳng.

::: theorem thm:coord-section (Công thức chia đoạn thẳng)
Cho $P$ chia đoạn thẳng $AB$ theo tỉ số $m : n$. Khi đó
$$ \mathbf{p} = \frac{n\,\mathbf{a} + m\,\mathbf{b}}{m + n}. $$ {#eq:coord-section}
:::

::: proof
Vì $AP : PB = m : n$ và $AP + PB = AB$ nên $AP = \frac{m}{m + n} AB$. Vậy @prop:coord-segment cho $t = \frac{m}{m + n}$, và $1 - t = \frac{n}{m + n}$. Thay các giá trị này vào $(1 - t)\mathbf{a} + t\mathbf{b}$.
:::

::: lean thm:coord-section
:::

Hãy nhìn các trọng số trong @eq:coord-section. Điểm $\mathbf{a}$ nhận trọng số $n$, là trọng số thuộc về phần xa $PB$. Vậy điểm $P$ gần đầu mút có trọng số lớn hơn. @fig:coord-ratio vẽ trường hợp $m : n = 2 : 1$.

::: figure fig:coord-ratio {fig=s23-coord-ratio width=0.7}
Điểm $P$ với $AP : PB = 2 : 1$, cho $A = (1, 1)$ và $B = (7, 4)$. Đoạn thẳng được chia thành ba phần bằng nhau, và $P$ nằm ở cuối phần thứ hai: $\mathbf{p} = \tfrac{1}{3}\mathbf{a} + \tfrac{2}{3}\mathbf{b} = (5, 3)$.
:::

::: pitfall pit:coord-ratio-order (Các trọng số đổi chỗ cho nhau)
Với $AP : PB = 2 : 1$, điểm cần tìm là $\frac{1}{3}\mathbf{a} + \frac{2}{3}\mathbf{b}$, gần $B$. Công thức $\frac{2\mathbf{a} + \mathbf{b}}{3}$ cho điểm gần $A$, với $AP : PB = 1 : 2$. Hãy kiểm tra đáp số bằng các độ dài: ở đây $AP$ là phần lớn hơn, nên $P$ phải ở xa $A$ và gần $B$.
:::

## Trọng tâm theo tọa độ

Ở Chương 1, @thm:medians-meet đã chứng tỏ rằng ba đường trung tuyến của một tam giác gặp nhau tại điểm $G$ với
$$ \mathbf{g} = \tfrac{1}{3}(\mathbf{a} + \mathbf{b} + \mathbf{c}). $$
Theo tọa độ, [trọng tâm]{.idx} là trung bình cộng của ba đỉnh, tính theo từng tọa độ.

::: example ex:coord-centroid
Cho $A = (0, 0)$, $B = (6, 1)$ và $C = (3, 5)$. Khi đó $G = \left(\frac{0 + 6 + 3}{3}, \frac{0 + 1 + 5}{3}\right) = (3, 2)$.

Hãy kiểm tra trên một đường trung tuyến. Trung điểm của $BC$ là $M = (4.5, 3)$. Theo @eq:coord-section, điểm của đường trung tuyến $AM$ với $AG : GM = 2 : 1$ là
$$ \tfrac{1}{3}(0, 0) + \tfrac{2}{3}(4.5, 3) = (3, 2). $$
@fig:coord-centroid vẽ ba đường trung tuyến.
:::

::: figure fig:coord-centroid {fig=s23-coord-centroid width=0.6}
Tam giác với $A = (0, 0)$, $B = (6, 1)$ và $C = (3, 5)$, ba đường trung tuyến của nó, và trọng tâm $G = (3, 2)$, là trung bình cộng của các đỉnh.
:::

::: example ex:coord-diagonals
Chứng minh bằng tọa độ rằng hai đường chéo của một hình bình hành cắt nhau tại trung điểm của mỗi đường.

Cho $ABCD$ là một hình bình hành. Khi đó $\overrightarrow{AB} = \overrightarrow{DC}$, nên $\mathbf{b} - \mathbf{a} = \mathbf{c} - \mathbf{d}$, và $\mathbf{a} + \mathbf{c} = \mathbf{b} + \mathbf{d}$. Chia cho 2: $\tfrac{1}{2}(\mathbf{a} + \mathbf{c}) = \tfrac{1}{2}(\mathbf{b} + \mathbf{d})$. Vế trái là trung điểm của $AC$, vế phải là trung điểm của $BD$. Vậy hai đường chéo có cùng trung điểm.
:::

Chứng minh trong @ex:coord-diagonals không hề dùng đến giá trị của các tọa độ. Nó làm việc với vectơ vị trí, và đúng cho mọi hình bình hành. Đây là cách làm quen thuộc: viết các dữ kiện thành phương trình giữa các vectơ vị trí, tính toán, rồi đọc kết quả thành một tính chất hình học.

::: check chk:coord-dividing
1. Tìm trung điểm của đoạn thẳng từ $(-2, 5)$ đến $(4, -1)$.
2. Tìm điểm $P$ của đoạn thẳng từ $A = (0, 3)$ đến $B = (8, -1)$ sao cho $AP : PB = 3 : 1$.
3. Tìm trọng tâm của tam giác có các đỉnh $(1, 2)$, $(5, -1)$ và $(-3, 8)$.
4. Với $t$ nào thì điểm $(1 - t)\mathbf{a} + t\mathbf{b}$ là trung điểm của $AB$?
:::
