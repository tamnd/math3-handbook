---
title: "Bài tập"
source: content/G12-lie-groups/08-maximal-tori/exercises.md
source_hash: "97ecfdd7"
translator: agent
reviewed_by: ""
---

::: exercise exr:mtor-so4 {level=1}
Hãy nêu một xuyến tối đại $T$ của $SO(4)$, và với mỗi phần tử của nhóm Weyl của nó, hãy nêu một ma trận trong $N(T)$.
:::

::: exercise exr:mtor-seven-cycle {level=1}
Một ma trận hoán vị của $\mathbb{R}^7$ chuyển các tọa độ theo một chu trình có độ dài $7$. Tìm các góc của nó.
:::

::: exercise exr:mtor-diag-i {level=1}
Chứng minh rằng $A = \operatorname{diag}(i, -i)$ và $A^{-1}$ liên hợp với nhau trong $SU(2)$, và tìm $g$ với $gAg^{-1} = A^{-1}$.
:::

::: exercise exr:mtor-product-rank {level=1}
Tìm hạng của $U(3) \times Sp(2) \times SO(7)$ và cấp của nhóm Weyl của nó.
:::

::: exercise exr:mtor-independent {level=2}
Cho $t = \exp(2\pi i\sum_j x_jH_j)$ như trong @thm:mtor-kronecker, với $1, x_1, \dots, x_r$ độc lập trên $\mathbb{Q}$. Chứng minh rằng $\frac1N\sum_{n=1}^N f(t^n) \to \int_T f$ với mỗi $f$ liên tục trên $T$. Bắt đầu với $f = e^\lambda$. Từ đó suy ra một lần nữa rằng $t$ là một phần tử sinh tôpô.
:::

::: exercise exr:mtor-powers {level=2}
Cho $G$ là một nhóm Lie compact liên thông và $k \ge 1$. Chứng minh rằng mỗi $x \in G$ là $y^k$ với một $y \in G$ nào đó. Chứng minh rằng $\operatorname{diag}(-2, -\frac12)$ không có căn bậc hai trong $SL(2, \mathbb{R})$.
:::

::: exercise exr:mtor-abelian-so3 {level=2}
Tìm mọi nhóm con abel tối đại của $SO(3)$. Chúng không nhất thiết liên thông.
:::

::: exercise exr:mtor-weyl-even {level=2}
Nhúng $SO(2n)$ vào $SO(2n + 1)$ thành nhóm giữ cố định vectơ cơ sở cuối cùng. Tìm nhóm Weyl của $SO(2n)$ từ nhóm Weyl của $SO(2n + 1)$, không dùng các nghiệm.
:::

::: exercise exr:mtor-trivial-weyl {level=2}
Cho $G$ là một nhóm Lie compact với một xuyến tối đại $T$ sao cho $N(T) = T$. Ta không giả sử rằng $G$ liên thông. Chứng minh rằng $G = T$.
:::

::: exercise exr:mtor-fixed-points {level=2}
Nhóm $T$ tác động trên $G/T$ bởi $s \cdot gT = sgT$. Chứng minh rằng các điểm bất động là các lớp kề $nT$ với $n \in N(T)$. Đó là những điểm nào với $SU(2)/T = S^2$?
:::

::: exercise exr:mtor-order-two {level=2}
Tìm các lớp liên hợp của các phần tử cấp $2$ trong $SU(4)$ và trong $SO(5)$.
:::

::: exercise exr:mtor-full-rank {level=2}
Cho $H$ là một nhóm con đóng liên thông của một nhóm Lie compact liên thông $G$, và cho $H$ và $G$ có cùng hạng. Chứng minh rằng $Z(G) \subseteq H$. Hãy nêu một ví dụ trong đó nhóm con có hạng nhỏ hơn và điều này sai.
:::

::: exercise exr:mtor-hunt {level=3}
Cho $\mathfrak{t}$ và $\mathfrak{t}'$ là các đại số con abel tối đại của đại số Lie của một nhóm Lie compact $G$.

1. Chứng minh rằng một $H_0 \in \mathfrak{t}$ nào đó chỉ giao hoán với các phần tử của $\mathfrak{t}$.
2. Cho $X \in \mathfrak{g}$, và cho $X'$ là một điểm của quỹ đạo $\operatorname{Ad}(G)X$ gần $H_0$ nhất. Chứng minh rằng $X' \in \mathfrak{t}$.
3. Từ đó suy ra rằng $\operatorname{Ad}(g)\mathfrak{t}' = \mathfrak{t}$ với một $g \in G$ nào đó. Đây là một chứng minh thứ hai của phần 2 của @thm:mtor-conjugacy.
:::

::: exercise exr:mtor-generator-fixed {level=3}
Cho $G$ compact và liên thông, và cho $f_x(gT) = xgT$ với $x \in G$.

1. Chứng minh rằng một phần tử sinh tôpô $t$ của $T$ có đúng $|W|$ điểm bất động trên $G/T$, và tại mỗi điểm đó $1 - df_t$ khả nghịch với định thức dương.
2. $f_x$ có bao nhiêu điểm bất động với một $x$ chính quy, và với một $x$ kỳ dị?
:::

::: exercise exr:mtor-commutator {level=4 source=goto1949}
Cho $G$ là một nhóm Lie compact liên thông có tâm hữu hạn. Cho $w = s_{\alpha_1} \cdots s_{\alpha_\ell}$ là tích của các phép phản xạ của một cơ sở nghiệm. Chứng minh rằng $w$ không giữ cố định vectơ nào của $i\mathfrak{t}$ ngoài $0$. Từ đó suy ra rằng mỗi phần tử của $G$ là một hoán tử $aba^{-1}b^{-1}$.
:::

::: exercise exr:mtor-maximal-rank {level=4 source=boreldesiebenthal1949}
Với $G = SU(n)$ và với $G = Sp(2)$, tìm các nhóm con đóng liên thông có cùng hạng với $G$, sai khác phép liên hợp.
:::

::: exercise exr:mtor-random-angles {level=2 compute=true}
Tính các góc $\pi \ge \theta_1 \ge \theta_2 \ge 0$ của $10{,}000$ phần tử ngẫu nhiên của $SO(5)$, và vẽ chúng thành các điểm của tam giác $T/W$. Gần những cạnh nào có ít điểm? Giải thích điều này bằng @prop:mtor-singular-codimension.
:::

::: exercise exr:mtor-lean {level=2 lean=true}
Cho $P$ là một nhóm con Sylow abel của một nhóm hữu hạn $G$, và cho $s, t \in P$ liên hợp với nhau trong $G$. Chứng minh rằng $t = nsn^{-1}$ với một $n$ chuẩn hóa $P$. So sánh với @prop:mtor-conjugate-in-t. Chứng minh điều này trong Lean.

```lean
import Mathlib.GroupTheory.Transfer

example {G : Type*} [Group G] [Finite G] {p : ℕ} [Fact p.Prime] (P : Sylow p G)
    (hP : ∀ a ∈ P, ∀ b ∈ P, a * b = b * a) (s t g : G) (hs : s ∈ P) (ht : t ∈ P)
    (h : t = g * s * g⁻¹) :
    ∃ n ∈ Subgroup.normalizer (P : Set G), t = n * s * n⁻¹ := by
  sorry
```
:::

::: lean exr:mtor-lean
:::
