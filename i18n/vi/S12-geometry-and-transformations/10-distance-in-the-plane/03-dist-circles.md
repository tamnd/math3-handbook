---
title: Phương trình đường tròn
source: content/S12-geometry-and-transformations/10-distance-in-the-plane/03-dist-circles.md
source_hash: "14acf6ec"
translator: agent
reviewed_by: ""
---

Một [[circle|đường tròn]] là tập hợp tất cả các điểm cách một điểm cố định một khoảng cho trước. Điểm cố định là [[centre-of-circle|tâm]], và khoảng cách là [[radius|bán kính]]. Với công thức khoảng cách, câu này trở thành một phương trình theo $x$ và $y$.

## Từ khoảng cách đến phương trình

Lấy tâm $C(a, b)$ và bán kính $r$. Một điểm $P(x, y)$ nằm trên đường tròn khi $CP = r$. @fig:dist-circle vẽ tam giác vuông có các cạnh góc vuông $x - a$ và $y - b$ và cạnh huyền $r$.

::: figure fig:dist-circle {fig=s12-dist-circle width=0.45}
Đường tròn có tâm $C(a, b)$ và bán kính $r$. Điểm $P(x, y)$ trên đường tròn tạo thành một tam giác vuông có các cạnh góc vuông $x - a$ và $y - b$ và cạnh huyền $r$.
:::

::: theorem thm:dist-circle (Phương trình đường tròn)
Điểm $P(x, y)$ nằm trên đường tròn có tâm $C(a, b)$ và bán kính $r$ khi và chỉ khi
$$
(x - a)^2 + (y - b)^2 = r^2 .
$$
:::

::: proof
Theo @thm:dist-formula, $CP^2 = (x - a)^2 + (y - b)^2$. Nếu $P$ nằm trên đường tròn thì $CP = r$, nên $CP^2 = r^2$, và phương trình đúng. Bây giờ giả sử phương trình đúng. Khi đó $CP^2 = r^2$, và $r^2$ khác 0, nên $P$ không phải là $C$. Các độ dài $CP$ và $r$ là các số dương có cùng bình phương, nên $CP = r$ theo @thm:sqr-one-root. Vậy $P$ nằm trên đường tròn.
:::

Phương trình trong @thm:dist-circle là **phương trình đường tròn**. Các điểm của đường tròn đúng là các điểm có tọa độ làm cho phương trình đúng. Khi tâm là gốc tọa độ, $a = b = 0$, và phương trình là $x^2 + y^2 = r^2$. Chẳng hạn, $x^2 + y^2 = 13$ là đường tròn có tâm $O$ và bán kính $\sqrt{13}$, theo @prop:dist-origin.

::: example ex:dist-circle-read (Đọc phương trình)
Tìm tâm và bán kính của đường tròn $(x - 2)^2 + (y + 1)^2 = 9$. Điểm $(2, 2)$ có nằm trên đường tròn không? Tìm thêm ba điểm của đường tròn.

Lời giải. Viết $y + 1$ thành $y - (-1)$. Khi đó phương trình có dạng của @thm:dist-circle với $a = 2$, $b = -1$ và $r^2 = 9$. Vậy tâm là $(2, -1)$ và bán kính là 3. Với điểm $(2, 2)$, vế trái là $(2 - 2)^2 + (2 + 1)^2 = 0 + 9 = 9$. Vậy $(2, 2)$ nằm trên đường tròn. Nó ở trên tâm 3 đơn vị. Các điểm ở dưới, bên trái và bên phải tâm 3 đơn vị cũng nằm trên đường tròn: $(2, -4)$, $(-1, -1)$ và $(5, -1)$, như trong @fig:dist-circle-example.
:::

::: figure fig:dist-circle-example {fig=s12-dist-circle-example width=0.45}
Đường tròn $(x - 2)^2 + (y + 1)^2 = 9$ có tâm $(2, -1)$ và bán kính 3. Bốn điểm ở trên, dưới, bên trái và bên phải tâm 3 đơn vị nằm trên nó.
:::

::: pitfall pit:dist-circle-signs (Dấu và bình phương trong phương trình)
Trong $(x + 3)^2 + (y - 4)^2 = 16$, tâm không phải là $(3, -4)$. Viết $x + 3 = x - (-3)$: tâm là $(-3, 4)$. Bán kính cũng không phải là 16. Vế phải là bình phương của bán kính, nên bán kính là $\sqrt{16} = 4$.
:::

Một đường tròn có thể đi qua những điểm không nằm thẳng phía trên hay ngang hàng với tâm của nó. @fig:dist-lattice vẽ đường tròn $x^2 + y^2 = 25$. Nó đi qua điểm $(3, 4)$, vì $9 + 16 = 25$. Các ảnh đối xứng $(\pm 3, \pm 4)$ và $(\pm 4, \pm 3)$ cũng nằm trên nó, và $(\pm 5, 0)$ và $(0, \pm 5)$ cũng vậy. Đó là 12 điểm có tọa độ nguyên.

::: figure fig:dist-lattice {fig=s12-dist-lattice width=0.45}
Đường tròn $x^2 + y^2 = 25$ và 12 điểm có tọa độ nguyên của nó. Điểm $(3, 4)$ đến từ bộ ba 3, 4, 5.
:::

## Bên trong, trên hay bên ngoài

Một điểm $P$ nằm bên trong đường tròn khi $CP < r$, và nằm bên ngoài khi $CP > r$. Với các số dương, số lớn hơn có bình phương lớn hơn (@prop:sqr-root-order). Vậy bạn có thể so sánh các bình phương và bỏ qua các căn.

::: proposition prop:dist-inside (Bên trong, trên hay bên ngoài)
Cho $P(x, y)$ là một điểm, và so sánh $(x - a)^2 + (y - b)^2$ với $r^2$. Nếu nó nhỏ hơn thì $P$ nằm bên trong đường tròn có tâm $(a, b)$ và bán kính $r$. Nếu nó bằng thì $P$ nằm trên đường tròn. Nếu nó lớn hơn thì $P$ nằm bên ngoài.
:::

::: example ex:dist-mast (Một cột phát sóng điện thoại)
Trên một bản đồ có lưới ô vuông 1 km, một cột phát sóng điện thoại ở $M(2, -1)$. Nó phủ sóng mọi nơi cách nó không quá 10 km. Những làng nào trong các làng $A(8, 7)$, $B(-5, 4)$ và $D(10, -8)$ có sóng?

Lời giải. So sánh mỗi bình phương khoảng cách với $10^2 = 100$.

- Với $A$: $(8 - 2)^2 + (7 + 1)^2 = 36 + 64 = 100$. Làng nằm trên mép của đường tròn, cách đúng 10 km.
- Với $B$: $(-5 - 2)^2 + (4 + 1)^2 = 49 + 25 = 74$. Số này nhỏ hơn 100, nên $B$ nằm bên trong và có sóng.
- Với $D$: $(10 - 2)^2 + (-8 + 1)^2 = 64 + 49 = 113$. Số này lớn hơn 100, nên $D$ nằm bên ngoài và không có sóng.

@fig:dist-mast vẽ ba làng. Không cần đến căn nào.
:::

::: figure fig:dist-mast {fig=s12-dist-mast width=0.5}
Đường tròn có tâm $M(2, -1)$ và bán kính 10. Làng $A$ nằm trên đường tròn, $B$ nằm bên trong và $D$ nằm bên ngoài.
:::

::: check chk:dist-circles
1. Viết phương trình của đường tròn có tâm $(-1, 3)$ và bán kính 5.
2. Tìm tâm và bán kính của đường tròn $(x - 4)^2 + y^2 = 7$.
3. Điểm $(1, 1)$ nằm bên trong, trên hay bên ngoài đường tròn $x^2 + (y + 2)^2 = 9$?
:::
