---
title: "Bài tập"
source: content/G12-lie-groups/10-compact-classification/exercises.md
source_hash: "c1d735fd"
translator: agent
reviewed_by: ""
---

::: exercise exr:ccls-su6 {level=1}
Liệt kê các nhóm Lie liên thông có đại số Lie $\mathfrak{su}(6)$, cùng với tâm và nhóm cơ bản của chúng.
:::

::: exercise exr:ccls-so3-u1 {level=1}
Vẽ $X_*(T)$ và các đối nghiệm của $SO(3) \times U(1)$, và tìm $\pi_1$.
:::

::: exercise exr:ccls-spin-centers {level=1}
Tìm tâm của $\mathrm{Spin}(5)$, $\mathrm{Spin}(6)$ và $\mathrm{Spin}(7)$.
:::

::: exercise exr:ccls-octonion-product {level=1}
Tính $(1 + e_1)(e_2 + e_4)$ bằng @fig:ccls-fano, và kiểm tra chuẩn.
:::

::: exercise exr:ccls-u3-dual {level=2}
Viết dữ liệu nghiệm của $U(3)$, và chứng minh rằng nó đẳng cấu với đối ngẫu của nó. Kiểm tra @prop:ccls-dual-invariants với nhóm này.
:::

::: exercise exr:ccls-psu3-dual {level=2}
Chứng minh rằng các dữ liệu nghiệm của $SU(3)$ và $PSU(3) = SU(3)/Z(SU(3))$ đối ngẫu với nhau.
:::

::: exercise exr:ccls-small {level=2}
Tìm mọi nhóm Lie compact liên thông có số chiều nhiều nhất là $6$, và mọi nhóm đơn như vậy có số chiều nhiều nhất là $8$.
:::

::: exercise exr:ccls-su2-cubed {level=2}
Tìm, sai khác một đẳng cấu, các thương của $SU(2)^3$ theo một nhóm con mà một phần tử nằm trong tâm sinh ra.
:::

::: exercise exr:ccls-outer-sun {level=2}
Cho $n \ge 3$. Chứng minh rằng $\operatorname{Aut}(SU(n))/\operatorname{Inn}(SU(n))$ có cấp $2$, và phép liên hợp phức không phải là một tự đẳng cấu trong. Điều gì thay đổi với $n = 2$?
:::

::: exercise exr:ccls-not-a-group {level=2}
Chứng minh rằng tập các số octonion đơn vị đóng đối với phép nhân và chứa nghịch đảo của mỗi phần tử, nhưng không phải là một nhóm. Chứng minh rằng không có nhóm Lie nào đồng phôi với $S^7$.
:::

::: exercise exr:ccls-spin7-s7 {level=2}
Với $u \in S^6$, cho $L_u$ là ánh xạ $x \mapsto ux$ trên $\mathbb{O}$. Cho $H$ là nhóm mà các tích $L_uL_v$ sinh ra. Chứng minh:

1. Ta có $L_uL_wL_u^{-1} = -L_{r_uw}$, trong đó $r_u$ là phép phản xạ của $\mathbb{R}^7$ với $r_uu = -u$. Một ánh xạ trong $O(8)$ giao hoán với mọi $L_w$ thì bằng $\pm1$.
2. Ta có $H \cong \mathrm{Spin}(7)$, và nhóm con của $H$ giữ cố định $1$ là $G_2$. Vậy $\mathrm{Spin}(7)/G_2$ vi phôi với $S^7$.
:::

::: exercise exr:ccls-trivial-center {level=2}
Chứng minh rằng một nhóm Lie compact liên thông có tâm $\{e\}$ là một tích của các nhóm Lie compact đơn.
:::

::: exercise exr:ccls-weights {level=3}
Cho $G$ compact, liên thông và nửa đơn. Chứng minh rằng $G$ đơn liên khi và chỉ khi mỗi trọng trội trong $P$ là trọng cao nhất của một biểu diễn bất khả quy của $G$.
:::

::: exercise exr:ccls-aut-group {level=3}
Cho $G$ compact, liên thông và nửa đơn. Chứng minh rằng $\operatorname{Aut}(G)$ là một nhóm Lie compact có hữu hạn thành phần liên thông, và thành phần đơn vị của nó là $G/Z(G)$. Điều này có đúng với một xuyến không?
:::

::: exercise exr:ccls-commuting {level=4 source=borel1961}
Cho $G$ compact và đơn liên, và cho $x, y \in G$ giao hoán với nhau. Chứng minh rằng $Z_G(x)$ liên thông, và có một xuyến tối đại chứa cả $x$ và $y$. Điều này có đúng trong $SO(3)$ không?
:::

::: exercise exr:ccls-triality {level=4 source=baez2002}
Chứng minh rằng $\mathrm{Spin}(8)$ có một tự đẳng cấu cấp $3$ mà các điểm bất động của nó tạo thành một nhóm đẳng cấu với $G_2$.
:::

::: exercise exr:ccls-lattices {level=2 compute=true}
Tính $\pi_1$ và tâm với mỗi dàn nằm giữa $\mathbb{Z}\Phi$ và $P$, với các kiểu $A_5$, $D_4$ và $D_5$.
:::

::: exercise exr:ccls-lean {level=2 lean=true}
Chứng minh rằng chuẩn của các quaternion có tính nhân. Từ đó suy ra rằng tích của hai tổng của bốn bình phương các số nguyên cũng là một tổng như vậy. Chứng minh phát biểu thứ nhất trong Lean.

```lean
import Mathlib.Algebra.Quaternion
import Mathlib.Basic.Real.Basic

open Quaternion

example (a b : ℍ[ℝ]) : normSq (a * b) = normSq a * normSq b := by
  sorry
```
:::

::: lean exr:ccls-lean
:::
