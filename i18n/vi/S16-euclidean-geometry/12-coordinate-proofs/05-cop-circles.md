---
title: "Đường tròn và tiếp tuyến"
source: content/S16-euclidean-geometry/12-coordinate-proofs/05-cop-circles.md
source_hash: "f35559fb"
translator: agent
reviewed_by: ""
---

Đường tròn là tập hợp các điểm cách tâm của nó một khoảng không đổi. Công thức khoảng cách biến điều này thành một phương trình. Mục này dùng các từ tiếp tuyến, cát tuyến và phương tích của một điểm ở Chương 8. Bạn đọc đến đây từ Chương 7 chỉ cần @def:cir-tangent và @def:cir-power.

::: definition def:cop-circle-equation (Phương trình đường tròn)
Cho một đường tròn có tâm $C = (a, b)$ và bán kính $r > 0$. **Phương trình đường tròn** có tâm và bán kính này là
$$ (x - a)^2 + (y - b)^2 = r^2 . $$ {#eq:cop-circle}
:::

Một điểm $P = (x, y)$ nằm trên đường tròn khi $CP = r$. Các số $CP$ và $r$ không âm, nên điều này đúng khi và chỉ khi $CP^2 = r^2$, và theo @eq:cop-distance, đó chính là @eq:cop-circle. Vậy các điểm của đường tròn chính là các điểm có tọa độ thỏa mãn phương trình. Khi tâm là gốc tọa độ, phương trình là $x^2 + y^2 = r^2$.

## Từ phương trình tìm tâm

Nếu khai triển @eq:cop-circle, ta được một phương trình có dạng
$$ x^2 + y^2 + dx + ey + f = 0 . $$
Để làm ngược lại, ta dùng phương pháp hoàn thành bình phương với $x$ và với $y$, như ở S15.

::: example ex:cop-circle-square (Tìm tâm và bán kính)
Xét $x^2 + y^2 - 6x + 4y - 12 = 0$. Hoàn thành các bình phương:
$$ (x^2 - 6x + 9) + (y^2 + 4y + 4) = 12 + 9 + 4 , \qquad (x - 3)^2 + (y + 2)^2 = 25 . $$
Vậy các điểm tạo thành đường tròn có tâm $(3, -2)$ và bán kính 5.

Không phải phương trình nào có dạng này cũng cho một đường tròn. Phương trình $x^2 + y^2 + 2x + 5 = 0$ trở thành $(x + 1)^2 + y^2 = -4$. Vế trái không bao giờ âm, nên không có điểm nào thỏa mãn. Tương tự, $(x + 1)^2 + y^2 = 0$ chỉ có một điểm $(-1, 0)$.
:::

## Đường thẳng và đường tròn

Để tìm các điểm chung của một đường thẳng và một đường tròn, ta thế phương trình đường thẳng vào phương trình đường tròn. Ta được một phương trình bậc hai một ẩn.

::: example ex:cop-line-circle (Các điểm chung của một đường thẳng và một đường tròn)
Tìm các điểm chung của đường tròn $x^2 + y^2 = 25$ và đường thẳng $y = x + 1$.

Thế $y = x + 1$ vào phương trình đường tròn: $x^2 + (x + 1)^2 = 25$, nên $2x^2 + 2x - 24 = 0$, hay $x^2 + x - 12 = 0$. Phương trình này là $(x - 3)(x + 4) = 0$, nên $x = 3$ hoặc $x = -4$. Các điểm chung là $(3, 4)$ và $(-4, -3)$, và đường thẳng là một cát tuyến.
:::

Một phương trình bậc hai có hai, một hoặc không có nghiệm thực, tùy theo biệt thức của nó dương, bằng 0 hay âm. Mỗi nghiệm cho một điểm chung. Vậy một đường thẳng cắt một đường tròn tại hai điểm, tại một điểm hoặc không cắt. Chương 8 đã tìm ra cùng ba trường hợp này từ khoảng cách $d$ từ tâm đến đường thẳng (@prop:cir-line-distance). Trong tọa độ, trường hợp tiếp tuyến là trường hợp biệt thức bằng 0. @exr:cop-line-circle dùng điều này để tìm các tiếp tuyến trong một họ đường thẳng.

Hai đường tròn dẫn đến cùng một công việc. Xét các đường tròn $x^2 + y^2 = 25$ và $(x - 6)^2 + y^2 = 25$. Nếu trừ phương trình thứ hai khỏi phương trình thứ nhất, các bình phương $x^2$ và $y^2$ triệt tiêu, và còn lại $12x - 36 = 0$. Vậy mỗi điểm chung nằm trên đường thẳng $x = 3$, và khi đó $y^2 = 16$: hai đường tròn cắt nhau tại $(3, 4)$ và $(3, -4)$. Tổng quát, hiệu của hai phương trình đường tròn có tâm khác nhau là phương trình của một đường thẳng, nên các điểm chung của hai đường tròn là các điểm chung của một đường tròn và một đường thẳng. Chúng đến từ một phương trình bậc hai, và tọa độ của chúng chỉ cần nhiều nhất là các căn bậc hai. Chương 11 dùng điều này khi phác thảo các độ dài mà thước thẳng và compa dựng được.

## Tiếp tuyến tại một điểm

::: proposition prop:cop-tangent (Tiếp tuyến tại một điểm của đường tròn)
Cho $P = (p, q)$ là một điểm của đường tròn $x^2 + y^2 = r^2$. Tiếp tuyến của đường tròn tại $P$ là đường thẳng
$$ px + qy = r^2 . $$ {#eq:cop-tangent}
:::

::: proof
Các số $p$ và $q$ không đồng thời bằng 0, vì $p^2 + q^2 = r^2 > 0$. Vậy @eq:cop-tangent là phương trình của một đường thẳng $\ell$ (@sec:cop-lines). Điểm $P$ nằm trên $\ell$, vì $p \cdot p + q \cdot q = r^2$.

Cho $Q = (x, y)$ là một điểm bất kỳ của $\ell$, và gọi $O$ là gốc tọa độ. Theo @eq:cop-distance,
$$ PQ^2 = (x - p)^2 + (y - q)^2 = (x^2 + y^2) - 2(px + qy) + (p^2 + q^2) = OQ^2 - 2r^2 + r^2 = OQ^2 - r^2 . $$
Vậy $OQ^2 = r^2 + PQ^2$, như ở @fig:cop-circle (a). Nếu $Q \ne P$ thì $OQ > r$, và $Q$ không nằm trên đường tròn. Vậy $\ell$ chỉ cắt đường tròn tại $P$, và $\ell$ là một tiếp tuyến tại $P$ (@def:cir-tangent). Theo @thm:cir-tangent-radius (b), mỗi tiếp tuyến tại $P$ đều vuông góc với $OP$, và chỉ có một đường thẳng đi qua $P$ vuông góc với $OP$ (@thm:prf-perpendicular-unique). Vậy $\ell$ là tiếp tuyến tại $P$.
:::

::: figure fig:cop-circle {fig=s16-cop-circle width=0.8}
(a) Đường tròn $x^2 + y^2 = 4$ và tiếp tuyến tại $P$. Với mỗi điểm $Q$ của tiếp tuyến, $OQ^2 = r^2 + PQ^2$, nên $Q$ nằm ngoài đường tròn khi $Q \ne P$. (b) Một điểm $P$ của đường tròn đường kính $AB$: hệ số góc của $PA$ và $PB$ có tích bằng $-1$.
:::

Chứng minh này chính là định lý Pythagore trong tam giác $OPQ$, được tìm ra bằng đại số. Nếu $p \ne 0$ và $q \ne 0$, đường thẳng $OP$ có hệ số góc $\frac{q}{p}$, và tiếp tuyến có hệ số góc $-\frac{p}{q}$. Tích của chúng bằng $-1$, đúng như @thm:cop-perpendicular nói.

::: example ex:cop-tangent (Tiếp tuyến với các số cụ thể)
Điểm $(3, 4)$ nằm trên đường tròn $x^2 + y^2 = 25$. Tiếp tuyến tại đó là $3x + 4y = 25$. Với một đường tròn có tâm $(a, b)$ không phải là gốc tọa độ, hãy dời gốc tọa độ đến tâm: tiếp tuyến tại điểm $(p, q)$ của @eq:cop-circle là $(p - a)(x - a) + (q - b)(y - b) = r^2$.
:::

## Góc nội tiếp chắn nửa đường tròn

::: example ex:cop-thales (Góc nội tiếp chắn nửa đường tròn, chứng minh bằng hệ số góc)
Ta chứng minh lại @cor:cir-semicircle (a). Đặt tâm đường tròn tại gốc tọa độ và đường kính $AB$ trên trục hoành: $A = (-r, 0)$ và $B = (r, 0)$. Cho $P = (x, y)$ là một điểm của đường tròn khác $A$ và $B$. Khi đó $y \ne 0$, nên $x^2 = r^2 - y^2 < r^2$, và $x \ne \pm r$. Các đường thẳng $PA$ và $PB$ có hệ số góc $\frac{y}{x + r}$ và $\frac{y}{x - r}$, và
$$ \frac{y}{x + r} \cdot \frac{y}{x - r} = \frac{y^2}{x^2 - r^2} = \frac{y^2}{-y^2} = -1 . $$
Theo @thm:cop-perpendicular, $PA \perp PB$, nên $\angle APB = 90^\circ$. Mệnh đề đảo, phần (b), là @exr:cop-thales-converse.
:::

## Phương tích của một điểm

::: remark rem:cop-power (Phương tích của một điểm là tích các nghiệm)
Chương 8 đã chứng minh rằng $PA \cdot PB = |OP^2 - r^2|$ với mỗi đường thẳng đi qua $P$ cắt đường tròn tại $A$ và $B$ (@prop:cir-power). Tọa độ cho một chứng minh thứ hai. Đặt tâm tại gốc tọa độ, cho $P = (p, q)$, và viết $f = p^2 + q^2 - r^2$ cho phương tích của $P$. Một đường thẳng đi qua $P$ là tập hợp các điểm
$$ X_t = (p + t u,\ q + t v) $$
với mọi số $t$, trong đó $u^2 + v^2 = 1$, và $P X_t = |t|$ (@exr:cop-line-points). Điểm $X_t$ nằm trên đường tròn khi
$$ (p + tu)^2 + (q + tv)^2 = r^2 , \qquad \text{tức là} \qquad t^2 + 2(pu + qv)\,t + f = 0 . $$
Nếu đường thẳng cắt đường tròn tại $A = X_{t_1}$ và $B = X_{t_2}$ thì $t_1$ và $t_2$ là các nghiệm của phương trình này, và tích của chúng bằng $f$ (S15, Chương 11). Vậy $PA \cdot PB = |t_1| \cdot |t_2| = |f|$, và tích này như nhau với mọi đường thẳng đi qua $P$. Với một tiếp tuyến kẻ từ $P$, hai nghiệm trùng nhau thành một nghiệm $t_0$, và $PT^2 = t_0^2 = f$.
:::

::: check chk:cop-circles
1. Tìm tâm và bán kính của đường tròn $x^2 + y^2 + 8x - 2y + 8 = 0$.
2. Tìm tiếp tuyến của đường tròn $x^2 + y^2 = 10$ tại điểm $(1, -3)$.
3. Đường thẳng $x + y = 4$ có cắt đường tròn $x^2 + y^2 = 4$ không?
:::
