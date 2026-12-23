---
title: Phép nghịch đảo qua đường tròn
source: content/G2-classical-geometry/11-disc-half-plane/01-pdh-inversion.md
source_hash: "6737915e"
translator: agent
reviewed_by: ""
---

Phép phản xạ qua một đường thẳng giữ cố định đường thẳng đó và đổi chỗ hai phía của nó. Phép nghịch đảo làm điều tương tự với một đường tròn: nó giữ cố định đường tròn và đổi chỗ phần trong với phần ngoài.

::: definition def:pdh-inversion (Phép nghịch đảo qua đường tròn)
Cho $C$ là một đường tròn có tâm $O$ và bán kính $r$. **Phép nghịch đảo qua đường tròn** $C$ biến mỗi điểm $P \ne O$ thành điểm $P'$ trên tia từ $O$ qua $P$ với
$$OP \cdot OP' = r^2.$$
Ta viết $\iota_C$, hoặc $\iota_{a,r}$ khi $C$ có tâm $a$ và bán kính $r$.
:::

::: lean def:pdh-inversion
:::

Một điểm của $C$ được giữ cố định, một điểm bên trong $C$ đi ra bên ngoài, và một điểm gần $O$ đi ra rất xa. Vì cũng có $OP' \cdot OP = r^2$, nên $\iota_C(P') = P$, vậy $\iota_C \circ \iota_C$ là ánh xạ đồng nhất. Tâm không có ảnh. Ta thêm một điểm $\infty$ vào mặt phẳng và đặt $\iota_C(O) = \infty$ và $\iota_C(\infty) = O$. Khi đó $\iota_C$ là một song ánh của $\mathbb{C} \cup \{ \infty \}$.

## Công thức

Trong mặt phẳng phức, tia từ $a$ qua $z$ gồm các điểm $a + t(z - a)$ với $t > 0$.

::: proposition prop:pdh-inversion-complex (Phép nghịch đảo dưới dạng phức)
Phép nghịch đảo qua đường tròn có tâm $a$ và bán kính $r$ là
$$\iota_{a,r}(z) = a + \frac{r^2}{\overline{z} - \overline{a}}.$$
:::

::: proof
Ảnh là $a + t(z - a)$ với $t > 0$ và $t |z - a|^2 = r^2$. Vậy $t = r^2 / |z - a|^2$. Theo @prop:cx-conj-rules, $|z - a|^2 = (z - a)(\overline{z} - \overline{a})$, nên $t(z - a) = r^2 / (\overline{z} - \overline{a})$.
:::

::: lean prop:pdh-inversion-complex
:::

Với đường tròn đơn vị, công thức là $\iota_{0,1}(z) = 1 / \overline{z}$. Ánh xạ $s(z) = a + rz$ là một phép đồng dạng (@prop:ipl-complex-form), và
$$\iota_{a,r} = s \circ \iota_{0,1} \circ s^{-1},$$
vì $s(1 / \overline{w})$ với $w = (z - a)/r$ bằng $a + r^2 / (\overline{z} - \overline{a})$.

## Đường tròn và đường thẳng trong một họ

Một đường thẳng qua $O$ biến thành chính nó qua $\iota_C$. Một đường thẳng không đi qua $O$ biến thành một đường tròn, như @fig:pdh-inversion cho thấy. Để xử lý đường thẳng và đường tròn cùng nhau, ta cho chúng một phương trình chung.

::: definition def:pdh-generalized-circle (Đường tròn suy rộng)
Một **đường tròn suy rộng** là tập các điểm $z$ của mặt phẳng với
$$A |z|^2 + \overline{B} z + B \overline{z} + C = 0,$$
trong đó $A$ và $C$ là số thực, $B$ là số phức và $|B|^2 > AC$. Ta thêm điểm $\infty$ khi $A = 0$.
:::

::: lean def:pdh-generalized-circle
:::

Bộ ba $(A, B, C)$ được tập hợp xác định, sai khác một thừa số thực khác $0$. Nếu $A \ne 0$, chia cho $A$. Với $|z + B/A|^2 = |z|^2 + (\overline{B} z + B \overline{z})/A + |B|^2/A^2$, phương trình trở thành
$$\Big| z + \frac{B}{A} \Big|^2 = \frac{|B|^2 - AC}{A^2},$$
tức là đường tròn có tâm $-B/A$ và bán kính $\sqrt{|B|^2 - AC} / |A|$. Nếu $A = 0$, thì $B \ne 0$ và phương trình là $2 \operatorname{Re}(\overline{B} z) + C = 0$, một đường thẳng có pháp vectơ $B$. Ngược lại, đường tròn $|z - c| = r$ là bộ ba $(1, -c, |c|^2 - r^2)$ (@prop:plane-circle), và mỗi đường thẳng có một bộ ba với $A = 0$. Các đường tròn qua $0$ là các bộ ba với $C = 0$.

::: theorem thm:pdh-inversion-circles (Phép nghịch đảo biến đường tròn thành đường tròn) {lean="none: Mathlib có ảnh của một mặt cầu đi qua tâm của phép nghịch đảo, nhưng không có ảnh của mỗi đường tròn suy rộng"}
Một phép nghịch đảo biến mỗi đường tròn suy rộng lên một đường tròn suy rộng. Với đường tròn đơn vị, ảnh của bộ ba $(A, B, C)$ là bộ ba $(C, B, A)$.
:::

::: proof
Đặt $\iota = \iota_{0,1}$, và đặt $w = \iota(z) = 1 / \overline{z}$, nên $z = 1 / \overline{w}$. Thay vào phương trình và nhân với $|w|^2 = w \overline{w}$:
$$\frac{A}{|w|^2} + \frac{\overline{B}}{\overline{w}} + \frac{B}{w} + C = 0 \iff A + \overline{B} w + B \overline{w} + C |w|^2 = 0.$$
Vậy $w$ nằm trên bộ ba $(C, B, A)$, và $|B|^2 > CA$ vẫn đúng. Các điểm $0$ và $\infty$ cũng khớp: $0$ nằm trên $(A, B, C)$ khi và chỉ khi $C = 0$, và khi đó $\infty$ nằm trên ảnh, vì ảnh có phần tử đầu tiên bằng $0$. Với một đường tròn khác, dùng $\iota_{a,r} = s \circ \iota \circ s^{-1}$. Một phép đồng dạng biến đường thẳng thành đường thẳng và đường tròn thành đường tròn.
:::

Vậy một đường tròn qua tâm $O$ biến thành một đường thẳng không đi qua $O$, một đường tròn không đi qua $O$ biến thành một đường tròn không đi qua $O$, và các đường thẳng qua $O$ được giữ cố định như các tập hợp.

::: figure fig:pdh-inversion {fig=g2-pdh-inversion width=0.62}
Phép nghịch đảo qua đường tròn đơn vị. Điểm $P$ và ảnh $P'$ của nó nằm trên một tia từ $O$ với $OP \cdot OP' = 1$. Đường thẳng $\operatorname{Re} z = 1/2$ biến thành đường tròn $|z - 1| = 1$ qua $O$, và đường tròn nhỏ quanh $1.6 i$ biến thành một đường tròn ở bên trong.
:::

::: example ex:pdh-inversion-line (Một đường thẳng trở thành một đường tròn)
Đường thẳng $\operatorname{Re} z = 1/2$ là $z + \overline{z} - 1 = 0$, tức là bộ ba $(0, 1, -1)$. Phép nghịch đảo qua đường tròn đơn vị cho $(-1, 1, 0)$, tức là $-|z|^2 + z + \overline{z} = 0$, hay $|z - 1|^2 = 1$. Các điểm $1/2$ và $1/2 \pm i/2$ của đường thẳng biến thành $2$ và $1 \pm i$, các điểm này nằm trên đường tròn đó.
:::

Phép phản xạ qua một đường thẳng có một công thức cùng dạng. Với đường thẳng $\overline{B} z + B \overline{z} + C = 0$, phép phản xạ dời $z$ dọc theo pháp vectơ $B$ một đoạn bằng hai lần khoảng cách từ nó tới đường thẳng, và một phép tính ngắn cho $z \mapsto -(B \overline{z} + C) / \overline{B}$. Với một đường tròn, @prop:pdh-inversion-complex với bộ ba $(1, -a, |a|^2 - r^2)$ cho $-(B \overline{z} + C)/(\overline{z} + \overline{B})$. Cả hai là trường hợp riêng của một công thức: ánh xạ
$$z \mapsto -\frac{B \overline{z} + C}{A \overline{z} + \overline{B}}$$
là phép nghịch đảo qua bộ ba $(A, B, C)$ khi $A \ne 0$, và là phép phản xạ qua nó khi $A = 0$. Từ nay ta gọi phép phản xạ qua một đường thẳng là phép nghịch đảo qua đường thẳng đó.

## Góc

::: theorem thm:pdh-inversion-angles (Phép nghịch đảo giữ các góc) {lean="none: Mathlib có đạo hàm của phép nghịch đảo, nhưng không có sự kiện rằng nó giữ các góc"}
Nếu hai đường cong gặp nhau tại một điểm $P \ne O$ theo góc $\theta$, thì ảnh của chúng qua một phép nghịch đảo gặp nhau tại $\iota(P)$ theo góc $\theta$. Phép nghịch đảo đảo ngược hướng.
:::

::: proof
Nhờ phép đồng dạng $s$, chỉ cần xét đường tròn đơn vị. Trong tọa độ thực, $\iota(x) = x / |x|^2$. Các đạo hàm riêng của nó là
$$\frac{\partial}{\partial x_j} \frac{x_i}{|x|^2} = \frac{\delta_{ij}}{|x|^2} - \frac{2 x_i x_j}{|x|^4},$$
nên đạo hàm tại $x$ là ma trận $|x|^{-2} (I - 2 u u^{\mathsf{T}})$ với $u = x / |x|$. Ma trận $I - 2 u u^{\mathsf{T}}$ là phép phản xạ qua đường thẳng qua $0$ vuông góc với $u$. Nó giữ góc giữa hai vectơ tiếp xúc và có định thức $-1$, và thừa số $|x|^{-2} > 0$ không làm thay đổi điều nào trong hai điều đó.
:::

Chứng minh cũng cho thấy phép nghịch đảo kéo giãn bao nhiêu. Gần $x$, nó nhân các độ dài ngắn với $|x|^{-2}$, và với $\iota_{a,r}$ thì nhân với $r^2 / |z - a|^2$. Ta dùng điều này trong @sec:pdh-metric.

## Hai đường tròn trực giao

::: definition def:pdh-orthogonal-circles (Hai đường tròn trực giao)
Hai đường tròn gặp nhau tại một điểm $P$ là **hai đường tròn trực giao** nếu các tiếp tuyến của chúng tại $P$ vuông góc với nhau. Một đường thẳng và một đường tròn trực giao nếu đường thẳng đi qua tâm của đường tròn.
:::

::: lean def:pdh-orthogonal-circles
:::

::: lemma lem:pdh-power-of-point (Hai đường tròn trực giao và phương tích của một điểm) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho các đường tròn $C_1$ và $C_2$ có tâm $O_1$, $O_2$ và bán kính $r_1$, $r_2$. Các điều sau tương đương.

1. $C_1$ và $C_2$ trực giao.
2. $O_1 O_2^2 = r_1^2 + r_2^2$.
3. Phương tích của $O_1$ đối với $C_2$ bằng $r_1^2$.

Với các bộ ba $(A_1, B_1, C_1)$ và $(A_2, B_2, C_2)$ của hai đường tròn suy rộng, chúng trực giao khi và chỉ khi $2 \operatorname{Re}(B_1 \overline{B_2}) = A_1 C_2 + A_2 C_1$.
:::

::: proof
Giả sử $C_1$ và $C_2$ gặp nhau tại $P$. Tiếp tuyến của $C_2$ tại $P$ vuông góc với $O_2 P$ (@thm:cir-tangent-radius). Vậy các tiếp tuyến vuông góc khi và chỉ khi $O_2 P$ nằm dọc theo tiếp tuyến của $C_1$, tức là khi $O_1 P \perp O_2 P$. Theo định lý Pythagore và định lý đảo của nó, điều này là phần 2. Nếu phần 2 đúng, thì $|r_1 - r_2| < O_1 O_2 < r_1 + r_2$, nên hai đường tròn quả thật gặp nhau. Phần 3 là phần 2 với phương tích của @def:cir-power, $O_1 O_2^2 - r_2^2$. Với các bộ ba có $A_1 = A_2 = 1$, các tâm là $-B_1$ và $-B_2$, và phần 2 trở thành $|B_1 - B_2|^2 = |B_1|^2 - C_1 + |B_2|^2 - C_2$, tức là $2 \operatorname{Re}(B_1 \overline{B_2}) = C_1 + C_2$. Trường hợp một đường thẳng, với $A_1 = 0$, nói rằng đường thẳng đi qua tâm $-B_2$.
:::

Đường tròn đơn vị là bộ ba $(1, 0, -1)$. Một đường tròn suy rộng $(A, B, C)$ trực giao với nó khi và chỉ khi $0 = -A + C$, tức là khi $A = C$. Đây là các đường tròn của định lý tiếp theo, được vẽ trong @fig:pdh-orthogonal.

::: theorem thm:pdh-orthogonal-fixed (Các đường tròn trực giao được giữ cố định) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $C$ là một đường tròn có tâm $O$.

1. Phép nghịch đảo $\iota_C$ biến mỗi đường tròn trực giao với $C$ lên chính nó.
2. Nếu $P \ne O$ không nằm trên $C$, thì mỗi đường tròn qua $P$ và $\iota_C(P)$ trực giao với $C$.
:::

::: proof
1. Cho $D$ trực giao với $C$. Theo @lem:pdh-power-of-point, phương tích của $O$ đối với $D$ bằng $r^2 > 0$, nên $O$ nằm ngoài $D$. Cho $P$ nằm trên $D$. Đường thẳng $OP$ gặp $D$ tại $P$ và tại một điểm thứ hai $Q$, với $Q = P$ khi đường thẳng tiếp xúc. Theo @prop:cir-power, $OP \cdot OQ = r^2$. Vì $O$ nằm ngoài $D$, $Q$ nằm trên tia từ $O$ qua $P$. Vậy $Q = \iota_C(P)$, và $\iota_C$ biến $D$ vào $D$. Vì $\iota_C$ là ánh xạ ngược của chính nó, nó biến $D$ lên $D$.
2. Cho $D$ đi qua $P$ và $P' = \iota_C(P)$. Các điểm $P$ và $P'$ nằm trên một tia từ $O$, nên $O$ nằm ngoài $D$, và theo @prop:cir-power phương tích của $O$ là $OP \cdot OP' = r^2$. Vậy $D$ trực giao với $C$ theo @lem:pdh-power-of-point.
:::

::: figure fig:pdh-orthogonal {fig=g2-pdh-orthogonal width=0.6}
Ba đường tròn trực giao với đường tròn đơn vị $C$. Tại một giao điểm, các bán kính của hai đường tròn vuông góc với nhau, nên $O_1 O^2 = 1 + r_1^2$. Đường tròn qua $P$ và $P' = \iota_C(P)$ là một trong số chúng, và $\iota_C$ biến mỗi đường tròn đó lên chính nó.
:::

::: check chk:pdh-inversion
1. Tìm ảnh của $2 + 2i$ qua phép nghịch đảo qua đường tròn đơn vị.
2. Tìm ảnh của đường tròn $|z - 2| = 1$ qua phép nghịch đảo qua đường tròn đơn vị.
3. Hai đường tròn $|z| = 1$ và $|z - 2| = \sqrt{3}$ có trực giao không?
:::
