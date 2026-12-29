---
title: "Hai đường tròn"
source: content/G24-olympiad-geometry/06-homothety-spiral/02-hmt-two-circles.md
source_hash: "b36fbf38"
translator: agent
reviewed_by: ""
---

Hai đường tròn bất kỳ luôn có cùng hình dạng. Vậy hẳn phải có một phép vị tự biến đường tròn này thành đường tròn kia, và ta hỏi tâm của nó nằm ở đâu. Trong mục này, $\omega_1$ và $\omega_2$ là hai đường tròn có tâm $O_1$, $O_2$ và bán kính $r_1$, $r_2$, và $d = \lvert O_1 O_2 \rvert$.

## Hai tâm vị tự

Theo @prop:hmt-image (c), phép vị tự có tâm $O$ và tỉ số $k$ biến $\omega_1$ thành đường tròn có tâm $O + k(O_1 - O)$ và bán kính $\lvert k \rvert r_1$. Đường tròn này là $\omega_2$ khi và chỉ khi $\lvert k \rvert = r_2 / r_1$ và $O + k(O_1 - O) = O_2$. Vậy có hai khả năng cho $k$, một dương và một âm.

::: definition def:hmt-centre-similitude (Tâm vị tự của hai đường tròn) {lean="none: G24 không viết Lean; Mathlib không có tâm vị tự của hai đường tròn"}
Cho $\omega_1$ và $\omega_2$ là hai đường tròn khác nhau. Tâm của một phép vị tự có tỉ số dương biến $\omega_1$ thành $\omega_2$ được gọi là một **tâm vị tự ngoài** của hai đường tròn. Tâm của một phép vị tự như thế nhưng có tỉ số âm được gọi là một **tâm vị tự trong**. Chúng được gọi chung là các **tâm vị tự** của $\omega_1$ và $\omega_2$.
:::

Phép vị tự có cùng tâm và tỉ số $1/k$ biến $\omega_2$ trở lại thành $\omega_1$, và $1/k$ cùng dấu với $k$. Vậy định nghĩa không phụ thuộc vào thứ tự của hai đường tròn.

::: proposition prop:hmt-two-circles (Các tâm vị tự) {lean="none: G24 không viết Lean; chứng minh giải một phương trình bậc nhất"}
Cho $\omega_1$ và $\omega_2$ là hai đường tròn khác nhau.

(a) Chúng có đúng một tâm vị tự trong
$$ I = \frac{r_2\,O_1 + r_1\,O_2}{r_1 + r_2} , $$
và phép vị tự tương ứng có tỉ số $-r_2/r_1$.

(b) Nếu $r_1 \ne r_2$ thì chúng có đúng một tâm vị tự ngoài
$$ E = \frac{r_1\,O_2 - r_2\,O_1}{r_1 - r_2} , $$
và phép vị tự tương ứng có tỉ số $r_2/r_1$. Nếu $r_1 = r_2$ thì chúng không có tâm vị tự ngoài.

(c) Nếu $O_1 \ne O_2$ thì $I$ nằm trên đường thẳng $O_1 O_2$, và khi $r_1 \ne r_2$, điểm $E$ cũng nằm trên đường thẳng này. Ta có
$$ \frac{\overline{O_1 I}}{\overline{I O_2}} = \frac{r_1}{r_2} , \qquad \frac{\overline{O_1 E}}{\overline{E O_2}} = -\frac{r_1}{r_2} . $$
Nếu $O_1 = O_2$ thì $r_1 \ne r_2$ và $I = E = O_1$.
:::

::: proof
(a), (b) Điều kiện đối với $O$ là $(1 - k)\,O = O_2 - k O_1$. Với $k = -r_2/r_1$ và với $k = r_2/r_1 \ne 1$, phương trình này có đúng một nghiệm; nhân với $r_1$, ta được $I$ và $E$. Nếu $r_1 = r_2$ và $k = 1$ thì điều kiện trở thành $O_1 = O_2$. Khi đó hai đường tròn trùng nhau, và trường hợp này đã bị loại.

(c) Dùng cái thước $x$ với $X = O_1 + x(X)\,u$ trên đường thẳng $O_1 O_2$, trong đó $u = (O_2 - O_1)/d$ (@def:rax-directed-length). Các công thức cho $I - O_1 = r_1 d\,u/(r_1 + r_2)$, $O_2 - I = r_2 d\,u/(r_1 + r_2)$, $E - O_1 = r_1 d\,u/(r_1 - r_2)$ và $O_2 - E = -r_2 d\,u/(r_1 - r_2)$. Nếu $O_1 = O_2$ thì cả hai công thức đều cho $O_1$.
:::

Vậy $I$ chia trong đoạn thẳng $O_1 O_2$ theo tỉ số $r_1 : r_2$, và $E$ chia ngoài đoạn thẳng này theo cùng tỉ số đó.

## Tiếp tuyến chung

Một đường thẳng $t$ được gọi là một *tiếp tuyến chung* của $\omega_1$ và $\omega_2$ khi nó tiếp xúc với cả hai đường tròn. Khoảng cách từ $O_i$ đến $t$ là $r_i > 0$ (@prop:cir-line-distance), nên không tâm nào nằm trên $t$.

::: proposition prop:hmt-common-tangents (Tiếp tuyến chung và các tâm vị tự) {lean="none: G24 không viết Lean; chứng minh dùng khoảng cách đại số đến một đường thẳng"}
Cho $\omega_1$ và $\omega_2$ có tâm khác nhau.

(a) Mọi tiếp tuyến chung có $O_1$ và $O_2$ nằm khác phía đối với nó đều đi qua $I$.

(b) Mọi tiếp tuyến chung có $O_1$ và $O_2$ nằm cùng phía đối với nó đều đi qua $E$ nếu $r_1 \ne r_2$, và đều song song với $O_1 O_2$ nếu $r_1 = r_2$.

(c) Mọi đường thẳng đi qua $I$ và tiếp xúc với $\omega_1$ cũng tiếp xúc với $\omega_2$. Với $E$ cũng vậy khi $r_1 \ne r_2$.
:::

::: proof
Ta viết đường thẳng $t$ dưới dạng tập hợp các điểm có $g(X) = 0$, trong đó $g(X) = n \cdot X - c$ và $n$ là một vectơ đơn vị vuông góc với $t$. Khi đó $\lvert g(X) \rvert$ là khoảng cách từ $X$ đến $t$, và dấu của $g(X)$ cho biết $X$ nằm ở phía nào của $t$. Với các hệ số $a$, $b$ có $a + b = 1$, ta có $g(aX + bY) = a\,g(X) + b\,g(Y)$.

(a) Ở đây $g(O_1) = \varepsilon r_1$ và $g(O_2) = -\varepsilon r_2$ với $\varepsilon = \pm 1$. Các hệ số của $I$ cho $g(I) = \varepsilon (r_2 r_1 - r_1 r_2)/(r_1 + r_2) = 0$.

(b) Ở đây $g(O_1) = \varepsilon r_1$ và $g(O_2) = \varepsilon r_2$. Nếu $r_1 \ne r_2$ thì các hệ số của $E$ cho $g(E) = 0$. Nếu $r_1 = r_2$ thì $n \cdot (O_2 - O_1) = 0$, nên $t$ song song với $O_1 O_2$.

(c) Gọi $h$ là phép vị tự trong @prop:hmt-two-circles có tâm $I$ hoặc $E$. Một đường thẳng $t$ đi qua tâm này và tiếp xúc với $\omega_1$ có đúng một điểm chung $P$ với $\omega_1$. Theo @prop:hmt-image (b), $h$ biến $t$ thành $t$, nên $t$ cắt $\omega_2 = h(\omega_1)$ tại đúng một điểm là $h(P)$.
:::

@fig:hmt-two-circles cho thấy hai đường tròn có bốn tiếp tuyến chung.

::: figure fig:hmt-two-circles {fig=g24-hmt-two-circles width=0.8}
Hai đường tròn không có điểm chung. Hai tiếp tuyến chung ngoài cắt nhau tại tâm vị tự ngoài $E$, và hai tiếp tuyến chung trong cắt nhau tại tâm vị tự trong $I$. Cả hai tâm vị tự nằm trên đường thẳng $O_1 O_2$.
:::

## Hai đường tròn tiếp xúc nhau

Theo Chương 3, hai đường tròn *tiếp xúc* với nhau khi chúng có đúng một điểm chung.

::: proposition prop:hmt-tangent-circles (Hai đường tròn tiếp xúc nhau) {lean="none: G24 không viết Lean; chứng minh là một phép tính trên đường nối tâm"}
Cho $\omega_1$ và $\omega_2$ có tâm khác nhau và tiếp xúc với nhau tại $T$. Khi đó hoặc $d = r_1 + r_2$ và $T = I$, hoặc $d = \lvert r_1 - r_2 \rvert$ và $T = E$.
:::

::: proof
Theo @thm:rax-radical-axis (c), $T$ nằm trên đường thẳng $O_1 O_2$. Đặt $u = (O_2 - O_1)/d$. Khi đó $T = O_1 + s u$ với $\lvert s \rvert = r_1$, và $\lvert s - d \rvert = \lvert TO_2 \rvert = r_2$. Nếu $s = r_1$ và $d - r_1 = r_2$ thì $T = O_1 + r_1 (O_2 - O_1)/(r_1 + r_2) = I$. Nếu $s = r_1$ và $r_1 - d = r_2$, hoặc nếu $s = -r_1$ và $r_1 + d = r_2$, thì $d = \lvert r_1 - r_2 \rvert$, và trong cả hai trường hợp $T = O_1 + r_1 (O_2 - O_1)/(r_1 - r_2) = E$.
:::

Trong trường hợp thứ nhất, hai đường tròn *tiếp xúc ngoài* với nhau. Trong trường hợp thứ hai, đường tròn nhỏ hơn *tiếp xúc trong* với đường tròn lớn hơn. Vậy tiếp điểm là một tâm vị tự, và một phép vị tự có tâm $T$ biến đường tròn này thành đường tròn kia. Điều này trả lời câu hỏi mở đầu.

::: proposition prop:hmt-arc-midpoint (Dây cung tiếp xúc với một đường tròn tiếp xúc trong) {lean="none: G24 không viết Lean; chứng minh dùng một phép vị tự"}
Cho đường tròn $\omega$ tiếp xúc trong với đường tròn $\Gamma$ tại $T$, và cho dây cung $AB$ của $\Gamma$ tiếp xúc với $\omega$ tại $P$. Khi đó đường thẳng $TP$ cắt lại $\Gamma$ tại điểm chính giữa $M$ của cung $AB$ không chứa $T$. Vậy $\lvert MA \rvert = \lvert MB \rvert$, và $M$ và $T$ nằm khác phía đối với $AB$.
:::

::: proof
Gọi $O$ là tâm của $\Gamma$, và gọi $R$ và $r < R$ lần lượt là bán kính của $\Gamma$ và $\omega$. Nếu $T$ nằm trên đường thẳng $AB$ thì $T$ là $A$ hoặc $B$ (@cor:cir-line-twice), nên nó là một điểm chung của $\omega$ và $AB$, và $T = P$. Khi đó $AB$ là tiếp tuyến chung tại $T$ (@thm:rax-radical-axis (c)), mà tiếp tuyến này chỉ cắt $\Gamma$ tại $T$. Vậy $T$ không nằm trên $AB$, và $P \ne T$.

Theo @prop:hmt-tangent-circles, $T$ là tâm vị tự ngoài của $\omega$ và $\Gamma$, nên phép vị tự $h$ có tâm $T$ và tỉ số $k = R/r > 1$ biến $\omega$ thành $\Gamma$. Điểm $h(P) \ne T$ nằm trên $\Gamma$ và trên đường thẳng $TP$, nên $h(P) = M$. Đường thẳng $AB$ chỉ cắt $\omega$ tại $P$, nên ảnh $m$ của nó chỉ cắt $\Gamma$ tại $M$: đó là tiếp tuyến tại $M$. Theo @prop:hmt-image (b), $m$ song song với $AB$, vì một tiếp tuyến không thể chứa một dây cung. Vậy $OM \perp AB$ (@thm:cir-tangent-radius), và đường thẳng $OM$ là đường trung trực của $AB$ (@thm:cir-chord-perp). Do đó $\lvert MA \rvert = \lvert MB \rvert$.

Gọi $g$ là khoảng cách đại số đến $AB$, như trong chứng minh của @prop:hmt-common-tangents. Khi đó $g(P) = 0$ và $M = (1 - k)T + kP$, nên $g(M) = (1 - k)\,g(T)$. Vì $k > 1$ và $g(T) \ne 0$ nên hai điểm $M$ và $T$ nằm khác phía đối với $AB$. Đây là điểm của $\Gamma$ mà Chương 2 gọi là điểm chính giữa của cung $AB$ không chứa $T$ (@thm:cyq-arc-midpoint).
:::

## Ba đường tròn

::: theorem thm:hmt-monge (Định lý Monge) {lean="none: G24 không viết Lean; chứng minh dùng định lý Menelaus"}
Cho $\omega_1$, $\omega_2$, $\omega_3$ là ba đường tròn, và gọi $E_{ij}$ và $I_{ij}$ lần lượt là tâm vị tự ngoài và tâm vị tự trong của $\omega_i$ và $\omega_j$.

(a) Nếu ba bán kính đôi một khác nhau thì $E_{12}$, $E_{23}$ và $E_{31}$ cùng nằm trên một đường thẳng.

(b) Nếu $\omega_1 \ne \omega_2$, $\omega_2 \ne \omega_3$ và $r_1 \ne r_3$ thì $I_{12}$, $I_{23}$ và $E_{31}$ cùng nằm trên một đường thẳng.
:::

::: proof
Trước hết, xét trường hợp ba tâm là ba đỉnh của một tam giác. Theo @prop:hmt-two-circles (c), mỗi điểm trong ba điểm đang xét nằm trên một đường thẳng chứa cạnh, và nó không phải là một đỉnh: $E_{12} - O_1 = r_1 (O_2 - O_1)/(r_1 - r_2) \ne 0$, và tương tự với các điểm khác. Trong (a), tích của ba tỉ số là
$$ \Big(-\frac{r_1}{r_2}\Big)\Big(-\frac{r_2}{r_3}\Big)\Big(-\frac{r_3}{r_1}\Big) = -1 . $$
Trong (b), tích này là $(r_1/r_2)(r_2/r_3)(-r_3/r_1) = -1$. Trong cả hai trường hợp, @thm:cev-menelaus (a) áp dụng cho tam giác $O_1 O_2 O_3$ cho thấy ba điểm thẳng hàng.

Bây giờ xét trường hợp ba tâm nằm trên một đường thẳng $m$. Mỗi điểm trong ba điểm đều có dạng $aO_i + bO_j$ với $a + b = 1$, nên nó nằm trên $m$ theo @lem:dan-direction (a). Nếu cả ba tâm trùng nhau thì ba điểm đều là tâm chung này.
:::

Trong (b), hai tâm vị tự trong và một tâm vị tự ngoài nằm trên một đường thẳng. @fig:hmt-monge minh họa (a), và @exr:hmt-monge-again cho một chứng minh bằng @prop:hmt-composition.

::: figure fig:hmt-monge {fig=g24-hmt-monge width=0.75}
Ba đường tròn có bán kính đôi một khác nhau. Với mỗi cặp đường tròn, hai tiếp tuyến chung ngoài cắt nhau tại tâm vị tự ngoài. Ba tâm vị tự ngoài nằm trên một đường thẳng, vẽ nét đứt.
:::

::: check chk:hmt-two-circles
1. Tìm $E$ và $I$ của hai đường tròn có tâm $(0, 0)$, $(6, 0)$ và bán kính $1$, $2$.
2. Hai đường tròn với $d = 5$, $r_1 = 4$, $r_2 = 2$ có tiếp tuyến chung nào đi qua $I$ không? Có tiếp tuyến chung nào đi qua $E$ không?
3. Hai đường tròn tiếp xúc ngoài với nhau. Giải thích vì sao tiếp tuyến chung tại tiếp điểm đi qua $I$.
:::
