---
title: "Các tâm của tam giác"
source: content/S16-euclidean-geometry/12-coordinate-proofs/04-cop-centres.md
source_hash: "e588aae1"
translator: agent
reviewed_by: ""
---

Mục này chứng minh lại bằng tọa độ các kết quả chính của Chương 9, và dùng các tên gọi của chương đó: đường trung tuyến, trọng tâm, tâm đường tròn ngoại tiếp, đường cao, trực tâm và đường thẳng Euler. Các chứng minh chỉ dùng Chương 1 đến Chương 7 và các mục trước mục này. Bạn đọc đến đây từ Chương 7 chỉ cần @def:ctr-median, @def:ctr-centroid và @def:ctr-altitude, và sự kiện tâm đường tròn ngoại tiếp là điểm cách đều ba đỉnh (@thm:ctr-circumcentre).

## Trọng tâm là trung bình cộng của các đỉnh

::: theorem thm:cop-centroid (Trọng tâm bằng tọa độ)
Ba đường trung tuyến của tam giác $ABC$ cắt nhau tại điểm
$$ G = \left( \frac{x_A + x_B + x_C}{3},\ \frac{y_A + y_B + y_C}{3} \right) , $$ {#eq:cop-centroid}
và $G$ chia mỗi đường trung tuyến theo tỉ số $2 : 1$ kể từ đỉnh.
:::

::: proof
Gọi $D$ là trung điểm của $BC$, khi đó $D = \left( \frac{x_B + x_C}{2}, \frac{y_B + y_C}{2} \right)$ theo @cor:cop-midpoint. Theo công thức chia đoạn thẳng @eq:cop-section với $m = 2$ và $n = 1$, điểm của đường trung tuyến $AD$ chia nó theo tỉ số $2 : 1$ kể từ $A$ có hoành độ
$$ \frac{1 \cdot x_A + 2 \cdot \frac{x_B + x_C}{2}}{3} = \frac{x_A + x_B + x_C}{3} , $$
và tương tự có tung độ $\frac{y_A + y_B + y_C}{3}$. Vậy điểm này là $G$.

Công thức của $G$ không thay đổi khi ta đổi tên các đỉnh. Vì vậy cùng phép tính đó cho đường trung tuyến kẻ từ $B$ và cho đường trung tuyến kẻ từ $C$ cho cùng một điểm $G$. Do đó $G$ nằm trên cả ba đường trung tuyến và chia mỗi đường theo tỉ số $2 : 1$.
:::

Điều này chứng minh lại @thm:ctr-centroid. Chứng minh ở Chương 9 cần định lý đường trung bình và hai tam giác đồng dạng. Ở đây công việc chỉ là một lần dùng công thức chia đoạn thẳng và một nhận xét về tên gọi.

::: example ex:cop-centroid (Trọng tâm với các số cụ thể)
Tam giác có các đỉnh $(1, 2)$, $(7, 0)$ và $(4, 7)$ có trọng tâm $\left( \frac{1 + 7 + 4}{3}, \frac{2 + 0 + 7}{3} \right) = (4, 3)$.
:::

## Tâm đường tròn ngoại tiếp tam giác vuông

::: example ex:cop-right-circumcentre (Trung điểm của cạnh huyền)
Cho tam giác $ABC$ vuông tại $C$. Ta chứng minh lại @prop:ctr-right-triangle: trung điểm $M$ của cạnh huyền $AB$ cách đều $A$, $B$ và $C$.

Đặt $C$ tại gốc tọa độ, trục hoành dọc theo $CB$ và trục tung dọc theo $CA$. Điều này làm được vì $CA \perp CB$. Khi đó $C = (0, 0)$, $B = (2a, 0)$ và $A = (0, 2b)$, với $a, b > 0$. Một tam giác vuông chỉ cần hai chữ, vì góc vuông là một điều kiện. Trung điểm là $M = (a, b)$, và theo @eq:cop-distance
$$ MC^2 = a^2 + b^2 , \qquad MB^2 = (a - 2a)^2 + b^2 = a^2 + b^2 , \qquad MA^2 = a^2 + (b - 2b)^2 = a^2 + b^2 . $$
:::

## Trực tâm, tâm đường tròn ngoại tiếp và đường thẳng Euler

Với các chứng minh tiếp theo, ta đặt cạnh $BC$ trên trục hoành và đường cao kẻ từ $A$ trên trục tung. Khi đó
$$ A = (0, a) , \qquad B = (b, 0) , \qquad C = (c, 0) , $$
với $a \ne 0$ và $b \ne c$ (@fig:cop-centres). Đó là ba chữ, đúng như một tam giác tổng quát cần (@pit:cop-special-position). Các số $b$ và $c$ có thể mang dấu bất kỳ. Nếu $b$ và $c$ cùng dấu thì chân $(0, 0)$ của đường cao nằm ngoài cạnh $BC$, và góc tại $B$ hoặc tại $C$ là góc tù. Nếu $b = 0$ hoặc $c = 0$ thì tam giác vuông tại $B$ hoặc tại $C$.

::: figure fig:cop-centres {fig=s16-cop-centres width=0.85}
Cách đặt $A = (0, a)$, $B = (b, 0)$, $C = (c, 0)$ với tâm đường tròn ngoại tiếp $O$, trọng tâm $G$ và trực tâm $H$. (a) Một tam giác nhọn với $a = 4$, $b = -2$, $c = 5$. (b) Một tam giác có góc tù tại $B$, với $a = 3$, $b = 1$, $c = 5$; các điểm $H$ và $O$ nằm ngoài tam giác.
:::

::: theorem thm:cop-orthocentre (Trực tâm bằng tọa độ)
Với cách đặt ở trên, ba đường cao của tam giác $ABC$ cắt nhau tại điểm
$$ H = \left( 0,\ -\frac{bc}{a} \right) . $$
:::

::: proof
Đường cao kẻ từ $A$ là đường thẳng đi qua $A$ và vuông góc với $BC$. Đường thẳng $BC$ là trục hoành, nên đường cao này là trục tung, tức là đường thẳng $x = 0$.

Đường cao kẻ từ $B$ là đường thẳng đi qua $B$ và vuông góc với $AC$. Nếu $c \ne 0$, đường thẳng $AC$ có hệ số góc $\frac{0 - a}{c - 0} = -\frac{a}{c}$, và theo @thm:cop-perpendicular, đường cao có hệ số góc $\frac{c}{a}$. Phương trình của nó là
$$ y = \frac{c}{a}\,(x - b) . $$
Nếu $c = 0$, đường thẳng $AC$ là trục tung, và đường cao kẻ từ $B$ là trục hoành, tức là đường thẳng $y = 0$. Đây chính là phương trình trên với $c = 0$. Vậy trong mọi trường hợp, đường cao kẻ từ $B$ cắt đường thẳng $x = 0$ tại $y = -\frac{bc}{a}$.

Tương tự, khi đổi chỗ $b$ và $c$, đường cao kẻ từ $C$ là đường thẳng $y = \frac{b}{a}(x - c)$, và nó cắt $x = 0$ tại $y = -\frac{cb}{a}$. Đây là cùng một điểm. Vậy cả ba đường cao đều đi qua $H = \left( 0, -\frac{bc}{a} \right)$.
:::

::: theorem thm:cop-circumcentre (Tâm đường tròn ngoại tiếp bằng tọa độ)
Với cách đặt ở trên, điểm cách đều $A$, $B$ và $C$ là
$$ O = \left( \frac{b + c}{2},\ \frac{a^2 + bc}{2a} \right) . $$
:::

::: proof
Cho $O = (p, q)$ là một điểm với $OB = OC$. Theo @eq:cop-distance, $(p - b)^2 + q^2 = (p - c)^2 + q^2$, nên $-2bp + b^2 = -2cp + c^2$, tức là $2(c - b)\,p = c^2 - b^2$. Vì $b \ne c$ nên $p = \frac{b + c}{2}$.

Bây giờ thêm điều kiện $OA = OB$:
$$ p^2 + (q - a)^2 = (p - b)^2 + q^2 , $$
nên $-2aq + a^2 = -2bp + b^2 = -b(b + c) + b^2 = -bc$. Vì $a \ne 0$ nên $q = \frac{a^2 + bc}{2a}$. Vậy có đúng một điểm cách đều $A$, $B$ và $C$, và đó là $O$.
:::

::: theorem thm:cop-euler-line (Đường thẳng Euler bằng tọa độ)
Cho $O$, $G$ và $H$ là tâm đường tròn ngoại tiếp, trọng tâm và trực tâm của một tam giác. Nếu $H \ne O$ thì $G$ nằm giữa $H$ và $O$ trên một đường thẳng, và $GH = 2\,OG$. Nếu $H = O$ thì $G = H = O$.
:::

::: proof
Dùng cách đặt ở trên. Theo @eq:cop-centroid, $G = \left( \frac{b + c}{3}, \frac{a}{3} \right)$. Theo @thm:cop-orthocentre và @thm:cop-circumcentre,
$$ x_H + 2\,x_O = 0 + (b + c) , \qquad y_H + 2\,y_O = -\frac{bc}{a} + \frac{a^2 + bc}{a} = a . $$
Vậy
$$ x_G = \frac{x_H + 2\,x_O}{3} , \qquad y_G = \frac{y_H + 2\,y_O}{3} . $$
Nếu $H \ne O$ thì $G$ là điểm chia đoạn thẳng $HO$ theo tỉ số $2 : 1$ kể từ $H$ (@eq:cop-section với $m = 2$ và $n = 1$). Theo @prop:cop-section, $G$ nằm giữa $H$ và $O$ với $HG = \frac23 HO$ và $GO = \frac13 HO$, nên $GH = 2\,OG$. Nếu $H = O$, các công thức cho $G = H$.
:::

Đây lại là @thm:ctr-euler-line. Chứng minh ở Chương 9 dùng một cặp tam giác đồng dạng, và cần một lập luận riêng khi $O$ nằm trên một đường trung tuyến. Chứng minh ở trên không phải chia trường hợp: cùng các công thức đó đúng với tam giác nhọn, tam giác vuông và tam giác tù.

::: remark rem:cop-equilateral (Khi ba tâm trùng nhau)
Khi nào $H = O$? Ta cần $\frac{b + c}{2} = 0$, nên $c = -b$, và khi đó $\frac{b^2}{a} = \frac{a^2 - b^2}{2a}$, nên $a^2 = 3b^2$. Khi đó $AB^2 = AC^2 = a^2 + b^2 = 4b^2$ và $BC^2 = 4b^2$, nên tam giác là tam giác đều. Vậy $H = O$ chỉ xảy ra với tam giác đều, như Chương 9 đã nói.
:::

Tam giác ở phần mở đầu $A = (0, 6)$, $B = (-2, 0)$, $C = (3, 0)$ có $a = 6$, $b = -2$ và $c = 3$. Các công thức cho $H = (0, 1)$, $O = \left( \frac12, \frac{36 - 6}{12} \right) = \left( \frac12, \frac52 \right)$ và $G = \left( \frac13, 2 \right)$, đúng như ta đã tính bằng tay.

::: check chk:cop-centres
1. Tìm trọng tâm của tam giác có các đỉnh $(-2, 1)$, $(4, -3)$ và $(1, 8)$.
2. Với cách đặt của mục này, lấy $a = 2$, $b = -1$ và $c = 4$. Tìm $H$, $O$ và $G$, và kiểm tra rằng $G = \frac13 (H + 2O)$ theo từng tọa độ.
3. Trong chứng minh của @thm:cop-orthocentre, vì sao đường cao kẻ từ $A$ không cần đến hệ số góc?
:::
