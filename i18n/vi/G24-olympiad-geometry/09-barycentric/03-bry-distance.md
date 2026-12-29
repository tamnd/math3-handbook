---
title: "Khoảng cách và góc vuông"
source: content/G24-olympiad-geometry/09-barycentric/03-bry-distance.md
source_hash: "340f542a"
translator: agent
reviewed_by: ""
---

Nhiều bài toán yêu cầu tính một độ dài hoặc chứng minh một góc vuông. Trong tọa độ Descartes, ta tính độ dài bằng tích vô hướng. Ở đây các vectơ $B - A$ và $C - A$ đóng vai trò của hai trục, và các tích vô hướng của chúng là bình phương của hai cạnh và $S_A$.

::: theorem thm:bry-distance (Khoảng cách) {lean="none: G24 không viết Lean; Mathlib có công thức tổng quát, EuclideanGeometry.dist_affineCombination"}
Cho $\mathbf{d} = d_1 A + d_2 B + d_3 C$ là một vectơ dịch chuyển, với $d_1 + d_2 + d_3 = 0$. Khi đó
$$ \lvert \mathbf{d} \rvert^2 = -a^2 d_2 d_3 - b^2 d_3 d_1 - c^2 d_1 d_2 . $$
Với hai điểm $P$ và $Q$ viết bằng tọa độ chuẩn hóa, bình phương khoảng cách $\lvert PQ \rvert^2$ là giá trị này ứng với vectơ dịch chuyển $Q - P$.
:::

::: proof
Như trong @sec:bry-areas, đặt $\mathbf{u} = B - A$ và $\mathbf{v} = C - A$. Vì $d_1 = -d_2 - d_3$, ta có $\mathbf{d} = d_2 \mathbf{u} + d_3 \mathbf{v}$. Theo @prop:dot-rules và @prop:dot-self, với $\mathbf{u} \cdot \mathbf{v} = S_A$, ta có
$$ \lvert \mathbf{d} \rvert^2 = c^2 d_2^2 + b^2 d_3^2 + (b^2 + c^2 - a^2) d_2 d_3 . $$
Thay $d_1 = -d_2 - d_3$ vào vế phải của định lý. Vế phải trở thành $-a^2 d_2 d_3 + b^2 d_3 (d_2 + d_3) + c^2 d_2 (d_2 + d_3)$, và biểu thức này có cùng giá trị.
:::

Công thức đối xứng theo ba đỉnh, dù chứng minh không đối xứng. Với vectơ dịch chuyển $B - A = (-1, 1, 0)$, bình phương độ dài theo công thức là $c^2$, đúng như phải có.

::: proposition prop:bry-perpendicular (Góc vuông) {lean="none: G24 không viết Lean; Mathlib có dạng tổng quát, EuclideanGeometry.inner_weightedVSub"}
Với hai vectơ dịch chuyển $\mathbf{d}$ và $\mathbf{e}$,
$$ -2\, \mathbf{d} \cdot \mathbf{e} = a^2 (d_2 e_3 + d_3 e_2) + b^2 (d_3 e_1 + d_1 e_3) + c^2 (d_1 e_2 + d_2 e_1) . $$
Nếu $\mathbf{d}$ và $\mathbf{e}$ đều khác $\mathbf{0}$ thì chúng vuông góc với nhau khi và chỉ khi vế phải bằng $0$. Đường thẳng $px + qy + rz = 0$ có vectơ chỉ phương $(r - q, p - r, q - p)$, nên ta cũng kiểm tra được theo cách này xem hai đường thẳng có vuông góc không.
:::

::: proof
Theo @prop:dot-rules, $2\, \mathbf{d} \cdot \mathbf{e} = \lvert \mathbf{d} + \mathbf{e} \rvert^2 - \lvert \mathbf{d} \rvert^2 - \lvert \mathbf{e} \rvert^2$. Tổng $\mathbf{d} + \mathbf{e}$ là vectơ dịch chuyển có bộ ba $(d_1 + e_1, d_2 + e_2, d_3 + e_3)$. Áp dụng @thm:bry-distance cho ba số hạng. Trong số hạng $-a^2 (d_2 + e_2)(d_3 + e_3)$, các tích $d_2 d_3$ và $e_2 e_3$ triệt tiêu với các số hạng của $\lvert \mathbf{d} \rvert^2$ và $\lvert \mathbf{e} \rvert^2$, và còn lại $-a^2 (d_2 e_3 + e_2 d_3)$. Với các số hạng chứa $b^2$ và $c^2$ cũng vậy. Với các vectơ khác $\mathbf{0}$, @cor:dot-perpendicular nói rằng $\mathbf{d} \cdot \mathbf{e} = 0$ khi và chỉ khi góc giữa chúng là góc vuông.

Về vectơ chỉ phương, $(r - q, p - r, q - p)$ có tổng bằng $0$, và $p(r - q) + q(p - r) + r(q - p) = 0$. Vectơ này khác $\mathbf{0}$, vì $p$, $q$, $r$ không đồng thời bằng nhau. Vậy nó là một vectơ dịch chuyển dọc theo đường thẳng, như trong @sec:bry-lines.
:::

Ví dụ, ta tìm chân đường cao kẻ từ $A$. Nếu $S_A \ne 0$ thì đường cao đi qua điểm $H$ của @prop:bry-centres, và theo @eq:bry-foot, chân của nó là $(0 : S_C S_A : S_A S_B) = (0 : S_C : S_B)$. Ta kiểm tra phỏng đoán này cho mọi tam giác. Đặt $D = (0 : S_C : S_B)$, một điểm của $BC$ mà bộ ba có tổng bằng $a^2$. Vectơ dịch chuyển $a^2 (D - A)$ là $\mathbf{d} = (-a^2, S_C, S_B)$, và $C - B$ là $\mathbf{e} = (0, -1, 1)$. Vế phải của @prop:bry-perpendicular là
$$ a^2 (S_C - S_B) - b^2 a^2 + c^2 a^2 = a^2 \bigl( (b^2 - c^2) - b^2 + c^2 \bigr) = 0 . $$
Cả hai vectơ dịch chuyển đều khác $\mathbf{0}$, nên $AD \perp BC$. Theo @eq:bry-foot, $\overline{BD}/\overline{DC} = S_B/S_C$ khi $S_C \ne 0$.

::: check chk:bry-distance
1. Tìm $\lvert AM_a \rvert^2$, trong đó $M_a = (0, \tfrac12, \tfrac12)$ là trung điểm của $BC$.
2. Dùng @prop:bry-perpendicular để chỉ ra rằng đường trung tuyến kẻ từ $A$ vuông góc với $BC$ khi và chỉ khi $b = c$.
:::
