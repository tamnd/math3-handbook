---
title: Một điểm và một hướng
source: content/S23-vectors-and-complex-numbers/04-lines/01-vector-equation.md
source_hash: "0ca4a0ab"
translator: agent
reviewed_by: ""
---

Lúc 12:00, con tàu ở @fig:line-opening ở điểm $A$ có các thành phần 1 và 1. Cứ mỗi 10 phút, tàu dịch chuyển theo vectơ $\mathbf{d}$ có các thành phần 2 và 1. Sau hai bước, tàu ở $A$ cộng $2\mathbf{d}$, và sau hai bước rưỡi, lúc 12:25, tàu ở $A$ cộng $2.5\,\mathbf{d}$. Trước 12 giờ trưa, tàu ở $A$ cộng một bội âm của $\mathbf{d}$. Tất cả các vị trí này, ứng với mọi số thực bước, tạo thành một đường thẳng. Trong mục này, ta mô tả đường thẳng theo cách đó: bằng một điểm và một hướng.

## Phương trình vectơ của đường thẳng

Như ở Chương 2, ta cố định một điểm $O$ làm gốc tọa độ, và mỗi điểm $P$ có [[position-vector|vectơ vị trí]] $\mathbf{p} = \overrightarrow{OP}$. Ta đặt tên vectơ vị trí bằng chữ thường in đậm của điểm: $\mathbf{a}$ cho $A$, $\mathbf{b}$ cho $B$. Trong bài, ta viết vectơ có các thành phần 2 và 1 là $(2, 1)$, như ở Chương 2.

::: definition def:line-vector-equation (Phương trình vectơ của đường thẳng)
Cho $A$ là một điểm có vectơ vị trí $\mathbf{a}$, và $\mathbf{d}$ là một vectơ khác vectơ không. Đường thẳng đi qua $A$ theo hướng $\mathbf{d}$ là tập hợp các điểm có vectơ vị trí
$$ \mathbf{r} = \mathbf{a} + t\mathbf{d}, \qquad t \text{ là một số thực}. $$ {#eq:line-vector}
Đây là một phương trình vectơ của đường thẳng. Vectơ $\mathbf{d}$ là một **vectơ chỉ phương** của đường thẳng, và số $t$ là [tham số]{.idx sub="của đường thẳng"}.
:::

::: lean def:line-vector-equation
:::

Tập hợp này là một [[line>|đường thẳng]] theo nghĩa hình học. Gọi $B$ là điểm sao cho $\overrightarrow{AB} = \mathbf{d}$. Theo @prop:collinear-points, điểm $P$ nằm trên đường thẳng $AB$ khi và chỉ khi $\overrightarrow{AP} = t\mathbf{d}$ với một số $t$ nào đó. Theo @eq:difference, $\overrightarrow{AP} = \mathbf{p} - \mathbf{a}$. Vậy $P$ nằm trên đường thẳng $AB$ khi và chỉ khi $\mathbf{p} = \mathbf{a} + t\mathbf{d}$. Mỗi điểm của đường thẳng ứng với đúng một giá trị của $t$, vì số trong @prop:collinear-points là duy nhất.

@fig:line-vector-form dựng đường thẳng qua ba bước. Đầu tiên là một điểm và một hướng. Sau đó mỗi giá trị của $t$ cho một điểm, và tất cả các giá trị cùng nhau cho cả [đường thẳng]{.idx sub="phương trình vectơ của"}.

::: figure fig:line-vector-form {fig=s23-line-vector-form width=0.95}
Đường thẳng đi qua $A$ theo hướng $\mathbf{d}$. (a) Một điểm $A$ và một vectơ chỉ phương $\mathbf{d}$. (b) Giá trị $t = 2$ cho điểm có vectơ vị trí $\mathbf{a} + 2\mathbf{d}$. (c) Mọi giá trị thực của $t$ cho mọi điểm của đường thẳng.
:::

Viết $\mathbf{a} = (a_1, a_2)$, $\mathbf{d} = (d_1, d_2)$ và $\mathbf{r} = (x, y)$ theo thành phần. Khi đó @eq:line-vector nói rằng $(x, y) = (a_1 + t d_1, \; a_2 + t d_2)$, tức là hai phương trình giữa các số:
$$ x = a_1 + t d_1, \qquad y = a_2 + t d_2. $$ {#eq:line-parametric}
Đây là các **phương trình tham số** của đường thẳng. Mỗi giá trị của $t$ cho một điểm $(x, y)$ của đường thẳng.

::: example ex:line-ship
Đo $t$ theo số bước 10 phút kể từ 12:00. Khi đó tàu ở $\mathbf{r} = (1, 1) + t(2, 1)$, nên các phương trình tham số của nó là $x = 1 + 2t$ và $y = 1 + t$. Lúc 12:25 ta có $t = 2.5$, và tàu ở $(6, 3.5)$.

Tàu có đi qua điểm $(13, 6)$ không? Từ $x = 13$ ta có $1 + 2t = 13$, nên $t = 6$. Khi đó $y = 1 + 6 = 7$, không phải $6$. Vậy điểm $(13, 6)$ không nằm trên đường đi của tàu.

Để tìm phương trình quen thuộc của đường đi, ta khử $t$. Phương trình thứ hai cho $t = y - 1$, rồi phương trình thứ nhất cho $x = 1 + 2(y - 1)$, nên $x - 2y = -1$, hay $y = \tfrac{1}{2}x + \tfrac{1}{2}$. Hệ số góc $\tfrac{1}{2}$ bằng $d_2 / d_1$.
:::

Bước cuối của @ex:line-ship đúng cho mọi đường thẳng có $d_1 \ne 0$: hệ số góc của nó là $d_2 / d_1$. Ngược lại, đường thẳng $y = mx + k$ đi qua $(0, k)$ theo hướng $(1, m)$, nên nó có phương trình vectơ $\mathbf{r} = (0, k) + t(1, m)$. Một đường thẳng đứng, chẳng hạn $x = 3$, không có phương trình dạng $y = mx + k$. Nhưng nó có phương trình vectơ $\mathbf{r} = (3, 0) + t(0, 1)$ mà không gặp khó khăn gì. Đây là một lý do để dùng dạng vectơ.

## Đường thẳng đi qua hai điểm

Hai điểm phân biệt xác định một đường thẳng. Vectơ đi từ điểm này đến điểm kia là một vectơ chỉ phương.

::: proposition prop:line-two-points (Đường thẳng đi qua hai điểm)
Cho $A$ và $B$ là hai điểm phân biệt có vectơ vị trí $\mathbf{a}$ và $\mathbf{b}$. Đường thẳng $AB$ có phương trình vectơ
$$ \mathbf{r} = \mathbf{a} + t(\mathbf{b} - \mathbf{a}). $$ {#eq:line-two-points}
Giá trị $t = 0$ cho $A$, giá trị $t = 1$ cho $B$, và các giá trị $0 \le t \le 1$ cho các điểm của đoạn thẳng $AB$. Giá trị $t = \tfrac{1}{2}$ cho trung điểm của $AB$.
:::

::: proof
Theo @eq:difference, $\mathbf{b} - \mathbf{a} = \overrightarrow{AB}$, và vectơ này khác $\mathbf{0}$ vì $A \ne B$. Vậy @eq:line-two-points là đường thẳng đi qua $A$ theo hướng $\overrightarrow{AB}$, tức là đường thẳng $AB$. Với $t = 0$ ta được $\mathbf{a}$, và với $t = 1$ ta được $\mathbf{a} + \mathbf{b} - \mathbf{a} = \mathbf{b}$. Với một điểm $P$ của đường thẳng, $\overrightarrow{AP} = t\overrightarrow{AB}$. Khi $0 \le t \le 1$, mũi tên này hướng từ $A$ về phía $B$ và có độ dài $t \cdot AB \le AB$, nên $P$ nằm trên đoạn thẳng $AB$. Ngược lại, mỗi điểm của đoạn thẳng nằm cách $A$ một khoảng $t \cdot AB$ về phía $B$, với một số $t$ nào đó từ 0 đến 1. Với $t = \tfrac{1}{2}$ ta được $\mathbf{a} + \tfrac{1}{2}(\mathbf{b} - \mathbf{a}) = \tfrac{1}{2}(\mathbf{a} + \mathbf{b})$, chính là trung điểm theo @prop:midpoint-vector.
:::

::: lean prop:line-two-points
:::

@fig:line-two-points đánh dấu một vài giá trị của tham số. Các giá trị $t$ lớn hơn 1 cho các điểm nằm sau $B$, còn các giá trị âm cho các điểm nằm ở phía bên kia của $A$. Vì $\mathbf{a} + t(\mathbf{b} - \mathbf{a}) = (1 - t)\mathbf{a} + t\mathbf{b}$, bạn cũng có thể viết đường thẳng là $\mathbf{r} = (1 - t)\mathbf{a} + t\mathbf{b}$.

::: figure fig:line-two-points {fig=s23-line-two-points width=0.6}
Đường thẳng đi qua $A = (2, 1.5)$ và $B = (5, 3.5)$, viết dưới dạng $\mathbf{r} = \mathbf{a} + t(\mathbf{b} - \mathbf{a})$. Đoạn thẳng $AB$, vẽ đậm, ứng với $0 \le t \le 1$, và trung điểm $M$ của nó ứng với $t = \tfrac{1}{2}$.
:::

## Một đường thẳng, nhiều phương trình

Một đường thẳng có nhiều điểm và nhiều vectơ chỉ phương, nên nó có nhiều phương trình vectơ. Mệnh đề sau cho biết khi nào hai phương trình vectơ mô tả cùng một đường thẳng.

::: proposition prop:line-same-line (Hai phương trình của một đường thẳng)
Các phương trình $\mathbf{r} = \mathbf{a} + t\mathbf{d}$ và $\mathbf{r} = \mathbf{b} + s\mathbf{e}$ mô tả cùng một đường thẳng khi và chỉ khi $\mathbf{e}$ cùng phương với $\mathbf{d}$ và điểm $B$ nằm trên đường thẳng thứ nhất.
:::

::: proof
Giả sử hai đường thẳng trùng nhau. Khi đó $B$ nằm trên đường thẳng thứ nhất, và điểm có vectơ vị trí $\mathbf{b} + \mathbf{e}$ cũng vậy. Do đó $\mathbf{b} = \mathbf{a} + t_0\mathbf{d}$ và $\mathbf{b} + \mathbf{e} = \mathbf{a} + t_1\mathbf{d}$ với hai số $t_0$ và $t_1$. Trừ vế theo vế: $\mathbf{e} = (t_1 - t_0)\mathbf{d}$. Vì $\mathbf{e} \ne \mathbf{0}$, hai vectơ cùng phương.

Ngược lại, giả sử $\mathbf{e} = k\mathbf{d}$ với $k \ne 0$, và $\mathbf{b} = \mathbf{a} + t_0\mathbf{d}$. Mỗi điểm của đường thẳng thứ hai có $\mathbf{b} + s\mathbf{e} = \mathbf{a} + (t_0 + sk)\mathbf{d}$, nên nó nằm trên đường thẳng thứ nhất. Mỗi điểm $\mathbf{a} + t\mathbf{d}$ của đường thẳng thứ nhất bằng $\mathbf{b} + s\mathbf{e}$ với $s = (t - t_0)/k$, nên nó nằm trên đường thẳng thứ hai.
:::

::: lean prop:line-same-line
:::

::: pitfall pit:line-many-equations (Một đường thẳng có nhiều phương trình vectơ)
Các phương trình $\mathbf{r} = (0, 1) + t(2, 1)$ và $\mathbf{r} = (4, 3) + s(-4, -2)$ trông khác nhau, nhưng chúng mô tả cùng một đường thẳng (@fig:line-same-line). Ở đây $(-4, -2) = -2(2, 1)$, và $(4, 3) = (0, 1) + 2(2, 1)$. Đừng kết luận bằng cách so sánh các số trong hai phương trình; hãy dùng @prop:line-same-line. Các tham số cũng khác nhau: $s = 1$ cho điểm $(0, 1)$, điểm này ứng với $t = 0$ trong phương trình thứ nhất.
:::

::: figure fig:line-same-line {fig=s23-line-same-line width=0.95}
Một đường thẳng với hai phương trình vectơ. (a) Đi qua $A$ theo hướng $\mathbf{d}$, có đánh dấu $t = -1, 0, 1, 2, 3$. (b) Đi qua $B$ theo hướng $\mathbf{e} = -2\mathbf{d}$, có đánh dấu $s = -\tfrac{1}{2}, 0, \tfrac{1}{2}, 1$. Điểm ứng với $s = 1$ là $A$.
:::

::: pitfall pit:line-parameter-not-distance (Tham số không phải là khoảng cách)
Tham số $t$ đếm số bước $\mathbf{d}$, không đếm đơn vị độ dài. Điểm $\mathbf{a} + t\mathbf{d}$ cách $A$ một khoảng $|t| \, \lVert \mathbf{d} \rVert$. Trong @ex:line-ship, $\lVert \mathbf{d} \rVert = \sqrt{2^2 + 1^2} = \sqrt{5}$. Vậy từ 12:00 đến 12:30 tàu đi được $3\sqrt{5} \approx 6.7$ km, không phải 3 km. Nếu bạn muốn $t$ đo độ dài, hãy dùng một vectơ chỉ phương có độ dài 1, tức là một [[unit-vector>|vectơ đơn vị]].
:::

::: check chk:vector-equation
1. Viết một phương trình vectơ của đường thẳng đi qua $(1, -2)$ theo hướng $(3, 5)$. Điểm nào ứng với $t = -1$?
2. Viết phương trình tham số của đường thẳng đi qua $(0, 4)$ và $(2, 0)$. Giá trị nào của $t$ cho điểm $(1, 2)$?
3. Các phương trình $\mathbf{r} = (1, 1) + t(1, -1)$ và $\mathbf{r} = (3, -1) + s(-2, 2)$ có mô tả cùng một đường thẳng không?
4. Con tàu ở @ex:line-ship đi được bao xa từ 12:00 đến 12:20?
:::
