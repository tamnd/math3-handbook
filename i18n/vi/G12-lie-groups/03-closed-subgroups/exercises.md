---
title: "Bài tập"
source: content/G12-lie-groups/03-closed-subgroups/exercises.md
source_hash: "4568de0a"
translator: agent
reviewed_by: ""
---

::: exercise exr:gsub-slopes {level=1}
Tìm bao đóng trong $T^2 = \mathbb{R}^2/\mathbb{Z}^2$ của các đường thẳng qua $(0, 0)$ có hệ số góc $1/2$ và có hệ số góc $\pi$. Đường nào là một đường tròn, và độ dài của nó là bao nhiêu?
:::

::: exercise exr:gsub-stiefel-dimensions {level=1}
Tìm số chiều của $V_2(\mathbb{R}^4)$ và $V_2(\mathbb{C}^3)$, một lần từ @eq:gsub-stiefel và một lần bằng cách đếm các phương trình $A^*A = I$.
:::

::: exercise exr:gsub-su3-so3 {level=1}
Chứng minh rằng $SU(3)/SO(3)$ là một đa tạp compact có số chiều $5$. Không gian tiếp xúc của nó tại điểm gốc là gì?
:::

::: exercise exr:gsub-stabilizers-so3 {level=1}
Cho $SO(3)$ tác động lên $\mathbb{R}^3$. Tìm nhóm con ổn định của vectơ $e_3$ và nhóm con ổn định của đường thẳng $\mathbb{R}e_3$. Hai thương là những đa tạp nào?
:::

::: exercise exr:gsub-hausdorff {level=2}
Cho $H$ là một nhóm con bất kỳ của một nhóm Lie $G$. Chứng minh rằng $G/H$ với tôpô thương là một không gian Hausdorff khi và chỉ khi $H$ đóng.
:::

::: exercise exr:gsub-connected-quotient {level=2}
Cho $H$ là một nhóm con đóng của $G$. Chứng minh rằng $G$ liên thông nếu $H$ và $G/H$ liên thông. Điều ngược lại có đúng không?
:::

::: exercise exr:gsub-complex-structures {level=2}
Một cấu trúc phức trên $\mathbb{R}^4$ là một ánh xạ tuyến tính $J$ với $J^2 = -I$. Ta đòi hỏi $J$ trực giao. Với mỗi $J$ như vậy có một cơ sở $v, Jv, w, Jw$ của $\mathbb{R}^4$, và nó xác định một hướng. Chứng minh rằng không gian các $J$ có hướng của $\mathbb{R}^4$ vi phôi với $S^2$. Không gian mọi $J$ trực giao là gì? Gợi ý: xét $J \mapsto Je_1$.
:::

::: exercise exr:gsub-opq-compact {level=2}
Chứng minh rằng $O(p) \times O(q)$ là một nhóm con compact tối đại của $O(p, q)$, không dùng @thm:gsub-polar. Gợi ý: một nhóm con compact $L \supseteq O(p) \times O(q)$ chứa $A$ thì cũng chứa ma trận $R = \operatorname{diag}(-I_p, I_q)$, và do đó chứa $B = RA^{-1}RA$. Tìm các trị riêng của $B$.
:::

::: exercise exr:gsub-gl-pi1 {level=2}
Tìm nhóm cơ bản của thành phần đơn vị của $GL(n, \mathbb{R})$ với mỗi $n \ge 1$.
:::

::: exercise exr:gsub-frames {level=2}
Cho $T^1S^2$ là tập các cặp $(p, v)$ với $p \in S^2$ và $v$ là một vectơ tiếp xúc đơn vị tại $p$. Chứng minh rằng nó là một đa tạp vi phôi với $SO(3)$, và ánh xạ $(p, v) \mapsto p$ không có nghịch đảo phải liên tục nào. Điều này nói gì về các trường vectơ trên $S^2$?
:::

::: exercise exr:gsub-so12 {level=2}
Tìm các quỹ đạo của $SO(1, 2)$ trên $\mathbb{R}^{1,2}$, với dạng $x_0^2 - x_1^2 - x_2^2$, và nhóm con ổn định của một điểm trong mỗi quỹ đạo. So sánh với các quỹ đạo của thành phần đơn vị.
:::

::: exercise exr:gsub-sp-u {level=3}
Chứng minh rằng $U(n)$, xem như một nhóm các ma trận thực $2n \times 2n$, là một nhóm con compact tối đại của $Sp(2n, \mathbb{R})$. Suy ra rằng $Sp(2n, \mathbb{R})$ liên thông, và $\pi_1(Sp(2n, \mathbb{R})) \cong \mathbb{Z}$. Tìm $\dim \mathfrak{p}$.
:::

::: exercise exr:gsub-lagrangian {level=3}
Một không gian con Lagrange của $\mathbb{R}^{2n} = \mathbb{C}^n$ là một không gian con thực $L$ có số chiều $n$ với $\operatorname{Im}(v^*w) = 0$ với mọi $v, w \in L$. Chứng minh rằng tập $\Lambda(n)$ các không gian con này là $U(n)/O(n)$, và nhóm cơ bản của nó là $\mathbb{Z}$. Gợi ý: $SU(n)/SO(n)$ đơn liên, và $\det^2$ xác định trên $\Lambda(n)$.
:::

::: exercise exr:gsub-transitive-subgroup {level=3}
Cho $H$ và $L$ là các nhóm con đóng của một nhóm compact $G$, sao cho $L$ gặp mỗi lớp kề $gH$. Chứng minh rằng $L/(L \cap H)$ vi phôi với $G/H$. Cho ba ví dụ mà trong đó $G/H$ là một mặt cầu và $L \ne G$.
:::

::: exercise exr:gsub-sphere-groups {level=4 source=montgomerysamelson1943}
Những nhóm nào trong các nhóm $SO(n)$, $SU(n)$ và $Sp(n)$ tác động bắc cầu lên những mặt cầu nào?

1. Cho chúng tác động bằng các ma trận lên $\mathbb{R}^n$, $\mathbb{C}^n$ và $\mathbb{H}^n$. Với những $n \ge 1$ nào thì tác động lên mặt cầu đơn vị là bắc cầu, và các nhóm con ổn định là gì?
2. Tìm một tác động bắc cầu của $Sp(2)$ lên $S^4$, và nhóm con ổn định của nó. Gợi ý: với một vectơ đơn vị $v \in \mathbb{H}^2$, xét ma trận $2vv^* - I$.
3. Cho một nhóm Lie compact liên thông $G$ tác động bắc cầu lên $S^m$ với $m \ge 3$, và cho $H$ là một nhóm con ổn định. Chứng minh rằng $H$ liên thông và $\pi_1(H) \cong \pi_1(G)$. Suy ra rằng một xuyến không tác động bắc cầu lên một mặt cầu như vậy.
:::

::: exercise exr:gsub-arcwise {level=4 source=yamabe1950}
Cho $H$ là một nhóm con của một nhóm Lie $G$ sao cho mỗi $h \in H$ là $c(1)$ với một đường cong trơn $c \colon [0, 1] \to G$ có $c(0) = e$ và có giá trị trong $H$. Chứng minh rằng $H$ là một nhóm con Lie liên thông của $G$. Gợi ý: cho $\mathfrak{h}$ là tập các vectơ $c'(0)$ của mọi đường cong như vậy. Chứng minh rằng nó là một đại số con, và dùng @prop:lgp-subalgebra.
:::

::: exercise exr:gsub-cubic-orbits {level=2 compute=true}
$SL(3, \mathbb{R})$ tác động lên các dạng bậc ba theo $x, y, z$, một không gian có số chiều $10$. Tính số chiều các quỹ đạo của mười dạng này: $0$, $x^3$, $x^2y$, $x^3 + y^3$, $xyz$, $x(x^2 + yz)$, $y(x^2 - yz)$, $y^2z - x^3 - x^2z$, $y^2z - x^3$ và $x^3 + y^3 + z^3$. Số chiều lớn nhất mà bạn tìm thấy là bao nhiêu, và vì sao nó không thể lớn hơn?
:::

::: exercise exr:gsub-lean {level=1 lean=true}
Chứng minh trong Lean rằng một nhóm con mở của một nhóm tôpô thì đóng.

```lean
import Mathlib.Topology.Algebra.Group.Basic

example {G : Type*} [Group G] [TopologicalSpace G] [IsTopologicalGroup G]
    (H : Subgroup G) (h : IsOpen (H : Set G)) : IsClosed (H : Set G) := by
  sorry
```
:::

::: lean exr:gsub-lean
:::
