---
title: Điểm và vectơ vị trí
source: content/S23-vectors-and-complex-numbers/02-coordinates/02-position-vectors.md
source_hash: "d407ba0f"
translator: agent
reviewed_by: ""
---

Một điểm có vị trí, còn một vectơ thì không (@pit:vector-has-no-place). Tuy vậy, gốc tọa độ $O$ cho ta một cách ghép cặp chúng. Mỗi điểm $A$ có đúng một vectơ dời $O$ đến $A$, đó là vectơ $\overrightarrow{OA}$, và mỗi vectơ dời $O$ đến đúng một điểm.

::: definition def:coord-position-vector (Vectơ vị trí)
Cho $O$ là gốc tọa độ. **Vectơ vị trí** của một điểm $A$ là vectơ $\overrightarrow{OA}$. Ta đặt tên nó bằng chữ thường in đậm ứng với tên điểm: $\mathbf{a} = \overrightarrow{OA}$, $\mathbf{b} = \overrightarrow{OB}$, và cứ thế.
:::

::: lean def:coord-position-vector
:::

Mệnh đề sau giải thích vì sao điểm và vectơ dùng chung các cặp số.

::: proposition prop:coord-position (Các thành phần của vectơ vị trí)
Nếu điểm $A$ có tọa độ $(a_1, a_2)$ thì vectơ vị trí của nó là $\mathbf{a} = (a_1, a_2)$.
:::

::: proof
Gọi $A_1$ là điểm $(a_1, 0)$ trên trục $x$. Dịch chuyển từ $O$ đến $A_1$ là $a_1$ đơn vị dọc theo trục $x$, nên $\overrightarrow{OA_1} = a_1\mathbf{e}_1$. Dịch chuyển từ $A_1$ đến $A$ là $a_2$ đơn vị theo hướng của trục $y$, nên $\overrightarrow{A_1A} = a_2\mathbf{e}_2$. Theo quy tắc ba điểm, $\mathbf{a} = \overrightarrow{OA_1} + \overrightarrow{A_1A} = a_1\mathbf{e}_1 + a_2\mathbf{e}_2$.
:::

::: lean prop:coord-position
:::

Bây giờ ta có thể tìm vectơ nối hai điểm bất kỳ.

::: theorem thm:coord-arrow (Điểm cuối trừ điểm đầu)
Cho $A$ và $B$ là hai điểm có vectơ vị trí $\mathbf{a}$ và $\mathbf{b}$. Khi đó
$$ \overrightarrow{AB} = \mathbf{b} - \mathbf{a}. $$ {#eq:coord-arrow}
Theo tọa độ: nếu $A = (a_1, a_2)$ và $B = (b_1, b_2)$ thì $\overrightarrow{AB} = (b_1 - a_1, b_2 - a_2)$.
:::

::: proof
Theo quy tắc ba điểm, $\overrightarrow{OA} + \overrightarrow{AB} = \overrightarrow{OB}$, tức là $\mathbf{a} + \overrightarrow{AB} = \mathbf{b}$. Cộng $-\mathbf{a}$ vào cả hai vế. Dạng tọa độ suy ra từ @prop:coord-position và @prop:coord-rules.
:::

::: lean thm:coord-arrow
:::

Đây là quy tắc “điểm cuối trừ điểm đầu”, hay [cuối trừ đầu]{.idx}. Nó chính là @eq:difference của Chương 1 với $O$ làm điểm chung. @fig:coord-position minh họa quy tắc này.

::: figure fig:coord-position {fig=s23-coord-position width=0.6}
Các điểm $A = (1, 3)$ và $B = (5, 4)$ cùng các vectơ vị trí $\mathbf{a}$ và $\mathbf{b}$ của chúng. Mũi tên từ $A$ đến $B$ là $\mathbf{b} - \mathbf{a} = (4, 1)$, vì $\mathbf{a} + (\mathbf{b} - \mathbf{a}) = \mathbf{b}$.
:::

::: example ex:coord-fourth-vertex
Các điểm $A = (1, 1)$, $B = (5, 2)$ và $C = (6, 5)$ là ba đỉnh của một hình bình hành $ABCD$. Tìm $D$.

Trong hình bình hành $ABCD$, hai cạnh $AB$ và $DC$ bằng nhau và cùng hướng, nên $\overrightarrow{DC} = \overrightarrow{AB}$. Theo @eq:coord-arrow, $\mathbf{c} - \mathbf{d} = \mathbf{b} - \mathbf{a}$, nên
$$ \mathbf{d} = \mathbf{a} + \mathbf{c} - \mathbf{b} = (1 + 6 - 5, \ 1 + 5 - 2) = (2, 4). $$
Thử lại: $\overrightarrow{AD} = (1, 3)$ và $\overrightarrow{BC} = (1, 3)$, đúng như một hình bình hành đòi hỏi.
:::

## Một điểm và một vectơ có cùng các số

Cặp số $(3, 1)$ có thể chỉ điểm có tọa độ 3 và 1. Nó cũng có thể chỉ vectơ $3\mathbf{e}_1 + \mathbf{e}_2$. Đây là hai đối tượng khác nhau. Vectơ $(3, 1)$ có một mũi tên xuất phát từ mỗi điểm của mặt phẳng, và chỉ một trong các mũi tên đó bắt đầu tại $O$ và kết thúc tại điểm $(3, 1)$ (@fig:coord-same-vector).

::: figure fig:coord-same-vector {fig=s23-coord-same-vector width=0.65}
Bốn mũi tên của cùng một vectơ $(3, 1)$. Chỉ mũi tên xuất phát từ $O$ kết thúc tại điểm $(3, 1)$; đó là vectơ vị trí của điểm này. Mũi tên xuất phát từ $(1, 2)$ kết thúc tại $(4, 3)$.
:::

::: pitfall pit:coord-point-or-vector (Một điểm và một vectơ có thể có cùng các số)
Vectơ $(3, 1)$ không “nằm tại” điểm $(3, 1)$. Nếu $A = (1, 2)$ và $\overrightarrow{AB} = (3, 1)$ thì $B$ là điểm $(4, 3)$, không phải điểm $(3, 1)$. Để chuyển từ một điểm sang một vectơ, hãy dùng vectơ vị trí. Để tìm điểm cuối của một mũi tên, hãy cộng vectơ của nó với vectơ vị trí của điểm đầu: $\mathbf{b} = \mathbf{a} + \overrightarrow{AB}$.
:::

Như vậy, ta có thể cộng một vectơ với một điểm, bằng cách cộng vectơ đó với vectơ vị trí của điểm, và ta có thể trừ hai điểm, theo @eq:coord-arrow. Cộng hai điểm thì không có nghĩa: kết quả phụ thuộc vào chỗ ta đặt $O$. Tổng $\mathbf{a} + \mathbf{b}$ của hai vectơ vị trí là một vectơ, nhưng điểm mà nó cho thay đổi khi ta dời gốc tọa độ.

::: pitfall pit:coord-head-tail (Thứ tự trong quy tắc cuối trừ đầu)
$\overrightarrow{AB} = \mathbf{b} - \mathbf{a}$, điểm cuối trừ điểm đầu. Thứ tự $\mathbf{a} - \mathbf{b}$ cho $\overrightarrow{BA}$, tức là vectơ đối. Hãy thử bằng một hình vẽ nhỏ: từ $A = (0, 0)$ đến $B = (2, 0)$, vectơ phải chỉ sang phải, và $(2, 0) - (0, 0) = (2, 0)$ đúng là như vậy.
:::

## Hai vectơ cùng phương theo thành phần

Ở Chương 1, hai vectơ cùng phương khi vectơ này là bội của vectơ kia (@def:parallel-vectors). Với thành phần, ta có một phép thử không cần đoán hệ số bội.

::: proposition prop:coord-parallel (Phép thử hai vectơ cùng phương)
Cho $\mathbf{u} = (u_1, u_2)$ và $\mathbf{v} = (v_1, v_2)$ là hai vectơ khác $\mathbf{0}$. Khi đó $\mathbf{u}$ và $\mathbf{v}$ cùng phương khi và chỉ khi
$$ u_1 v_2 - u_2 v_1 = 0. $$ {#eq:coord-parallel}
:::

::: proof
Nếu $\mathbf{v} = t\mathbf{u}$ thì $v_1 = t u_1$ và $v_2 = t u_2$, nên $u_1 v_2 - u_2 v_1 = t u_1 u_2 - t u_2 u_1 = 0$.

Bây giờ giả sử $u_1 v_2 = u_2 v_1$. Vì $\mathbf{u} \ne \mathbf{0}$ nên một trong hai số $u_1$ và $u_2$ khác 0. Giả sử $u_1 \ne 0$, và đặt $t = v_1 / u_1$. Khi đó $v_1 = t u_1$, và $v_2 = u_2 v_1 / u_1 = t u_2$. Vậy $\mathbf{v} = t\mathbf{u}$. Trường hợp $u_2 \ne 0$ làm tương tự, với vai trò của hai thành phần đổi cho nhau.
:::

::: lean prop:coord-parallel
:::

Số $u_1 v_2 - u_2 v_1$ sẽ xuất hiện lại trong A1 Đại số tuyến tính dưới tên định thức của hai vectơ. @exr:coord-area cho thấy số này đo một diện tích.

::: example ex:coord-collinear
Các điểm $A = (-1, 2)$, $B = (2, 3)$ và $C = (8, 5)$ có thẳng hàng không?

Theo @prop:collinear-points của Chương 1, ta kiểm tra xem $\overrightarrow{AB}$ và $\overrightarrow{AC}$ có cùng phương không. Ta có $\overrightarrow{AB} = (3, 1)$ và $\overrightarrow{AC} = (9, 3)$, và $3 \cdot 3 - 1 \cdot 9 = 0$. Vậy ba điểm thẳng hàng. Thật ra $\overrightarrow{AC} = 3\overrightarrow{AB}$.
:::

::: check chk:coord-position
1. Tìm $\overrightarrow{PQ}$ với $P = (2, -1)$ và $Q = (-3, 4)$.
2. Mũi tên của $(2, 5)$ bắt đầu tại $(1, -1)$. Nó kết thúc ở đâu?
3. Hai vectơ $(4, -6)$ và $(-6, 9)$ có cùng phương không?
:::
