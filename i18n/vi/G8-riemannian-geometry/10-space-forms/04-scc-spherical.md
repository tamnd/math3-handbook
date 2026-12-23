---
title: "Các dạng không gian cầu"
source: content/G8-riemannian-geometry/10-space-forms/04-scc-spherical.md
source_hash: "3cd6c146"
translator: agent
reviewed_by: ""
---

Một **dạng không gian cầu** là một dạng không gian có độ cong $1$. Theo @thm:scc-killing-hopf, nó là $S^n/\Gamma$ với một nhóm hữu hạn $\Gamma \subset O(n+1)$ tác động tự do lên $S^n$. Ngược lại, một tác động tự do của một nhóm hữu hạn là một tác động phủ (@lem:covr-finite-free). Một ma trận $g$ có một điểm bất động trên mặt cầu khi và chỉ khi nó có trị riêng $1$. Vậy ta tìm các nhóm hữu hạn gồm các ma trận trực giao mà trong đó không $g \ne 1$ nào có trị riêng $1$. Phép chiếu có $|\Gamma|$ lá, nên $\mathrm{vol}(S^n/\Gamma) = \mathrm{vol}(S^n)/|\Gamma|$.

::: theorem thm:scc-even (Số chiều chẵn)
Nếu $n$ chẵn, thì các dạng không gian cầu có số chiều $n$ là $S^n$ và $\mathbb{R}P^n$.
:::

::: proof
Cho $A \in SO(n+1)$. Vì $A A^{T} = 1$ và $n + 1$ lẻ,
$$ \det(A - 1) = \det A \cdot \det(1 - A^{T}) = \det(1 - A) = (-1)^{n+1}\det(A - 1) = -\det(A - 1) . $$
Vậy $\det(A - 1) = 0$, và $A$ có trị riêng $1$. Do đó $1$ là phần tử duy nhất của $\Gamma$ nằm trong $SO(n+1)$. Với $g \in \Gamma$ ta có $\det g^2 = 1$, nên $g^2 = 1$. Khi đó $g$ chéo hóa được với các trị riêng $\pm 1$. Với $g \ne 1$, trị riêng $1$ không được phép, nên $g = -1$. Vậy $\Gamma$ là $\{1\}$ hoặc $\{1, -1\}$.
:::

Điều này phù hợp với định lý Synge (@cor:svar-even). Định lý đó chỉ cần $K > 0$ và cho nhóm, nhưng không cho mêtric. Khi số chiều lẻ thì có nhiều nhóm. Hai tính chất sau đây thu hẹp phạm vi của chúng.

::: theorem thm:scc-cyclic (Các nhóm con abel)
Cho $\Gamma \subset O(n+1)$ là một nhóm hữu hạn tác động tự do lên $S^n$, $n \ge 1$. Khi đó mỗi nhóm con abel của $\Gamma$ là cyclic. Nếu $\Gamma$ có một phần tử cấp $2$, thì phần tử đó là $-1$, và không có phần tử nào khác như vậy.
:::

::: proof
Cho $H \subseteq \Gamma$ là nhóm con abel. Các ma trận của $H$ giao hoán với nhau, và mỗi ma trận là unita trên $\mathbb{C}^{n+1}$. Vậy chúng có một vectơ riêng chung $v \in \mathbb{C}^{n+1}$, $v \ne 0$, với $hv = \chi(h)v$. Ở đây $\chi \colon H \to \mathbb{C}^*$ là một đồng cấu. Cho $\chi(h) = 1$. Khi đó $hv = v$, và vì $h$ là ma trận thực, nó cố định $\operatorname{Re} v$ và $\operatorname{Im} v$. Một trong hai vectơ này khác $0$, nên $h$ có trị riêng $1$ và $h = 1$. Do đó $\chi$ là đơn ánh, và $H$ đẳng cấu với một nhóm con hữu hạn của $\mathbb{C}^*$. Nếu nhóm con đó có $m$ phần tử, thì chúng là $m$ nghiệm của $z^m = 1$, và đó là một nhóm cyclic.

Một phần tử $g$ cấp $2$ có các trị riêng $\pm 1$, và $1$ không được phép. Vậy $g = -1$.
:::

::: example ex:scc-excluded (Các nhóm không thể xuất hiện)
Nhóm $\mathbb{Z}/3 \times \mathbb{Z}/3$ là abel và không cyclic. Vậy nó không tác động tự do bằng các phép đẳng cự lên mặt cầu nào, với bất kỳ số chiều nào. Mọi nhóm con abel của nhóm đối xứng $S_3$ đều cyclic. Nhưng nhóm này có ba phần tử cấp $2$, nên nó cũng không thể xuất hiện. Nhóm $Q_8 = \{\pm 1, \pm i, \pm j, \pm k\}$ gồm các quaternion đơn vị qua được cả hai phép thử, và nó tác động tự do lên $S^3$ bằng phép nhân.
:::

::: check chk:scc-spherical
1. Những đa tạp nào với $K = 1$ và số chiều $4$ là đầy đủ và định hướng được?
2. Phép quay của $\mathbb{R}^4$ một góc $90°$ trong mặt phẳng của $x_1$, $x_2$ và một góc $180°$ trong mặt phẳng của $x_3$, $x_4$ không có trị riêng $1$. Nhóm mà nó sinh ra có tác động tự do lên $S^3$ không?
3. Một nhóm cấp $4$ có ba phần tử cấp $2$ có thể là nhóm cơ bản của một dạng không gian cầu không?
:::
