---
title: "Bài tập"
source: content/F14-monoidal-categories/10-tannaka-finite-groups/exercises.md
source_hash: "0a21f91b"
translator: agent
reviewed_by: ""
---

::: exercise exr:tnfg-cyclic-three {level=1}
Mô tả $\operatorname{End}(\omega)$ đối với $\mathbb{Z}/3$ trên $\mathbb{C}$ bằng các bộ ba số. Phần tử nào của $\mathbb{C}[\mathbb{Z}/3]$ ứng với $(1, 0, 0)$? Những bộ ba nào là các tự đẳng cấu tensor?
:::

::: exercise exr:tnfg-klein {level=1}
Tìm tất cả các tự đẳng cấu tensor đối với $\mathbb{Z}/2 \times \mathbb{Z}/2$ trên $\mathbb{C}$ bằng phương pháp của @sec:tnfg-opening.
:::

::: exercise exr:tnfg-trivial {level=1}
Cho $f \colon H \to G$ là đồng cấu tầm thường. Mô tả $f^*$. Với những $G$ nào thì $f^*$ là đầy đủ, và với những $H$ nào thì mỗi $W$ là một thương của một $f^* V$ nào đó?
:::

::: exercise exr:tnfg-modular {level=2}
Cho $K$ có đặc số $p$, cho $G = \mathbb{Z}/p$ với phần tử sinh $g$, và đặt $x = g - 1$.

1. Chỉ ra rằng $K[G] = K[x]/(x^p)$ và $\Delta(x) = x \otimes 1 + 1 \otimes x + x \otimes x$.
2. Với $p = 2$, giải $\Delta(a) = a \otimes a$, $\varepsilon(a) = 1$ với $a = \alpha + \beta x$.
:::

::: exercise exr:tnfg-not-natural {level=2}
Cho $K = \mathbb{C}$ và $\theta_V(v) = \dim(V) \, v$. Chỉ ra rằng họ này thỏa mãn @eq:tnfg-tensor nhưng không thỏa mãn @eq:tnfg-natural.
:::

::: exercise exr:tnfg-center {level=2}
Tìm các tự đồng cấu tự nhiên của hàm tử đồng nhất của $\operatorname{Rep}_K(G)$. Chỉ ra rằng các tự đồng cấu monoidal trong số đó là các phần tử của tâm của $G$.
:::

::: exercise exr:tnfg-minus-one {level=2}
Đại số $\omega_{-1}(K^{\mathbb{Z}/2})$ là gì với $K = \mathbb{Q}$ và với $K = \mathbb{C}$? Trong trường hợp nào thì $\omega_{-1} \cong \omega$?
:::

::: exercise exr:tnfg-abelianization {level=2}
Cho $K = \mathbb{C}$. Chỉ ra rằng các lớp đẳng cấu của các đường thẳng trong $\operatorname{Rep}_K(G)$ lập thành một nhóm hữu hạn với $\otimes$, và nhóm này xác định $G/[G, G]$ sai khác một đẳng cấu. Bạn được gì với $S_3$?
:::

::: exercise exr:tnfg-count {level=2}
Có bao nhiêu hàm tử monoidal mạnh $F \colon \operatorname{Rep}_K(S_3) \to \operatorname{Rep}_K(\mathbb{Z}/2)$ thỏa mãn $\omega_H \circ F = \omega_G$ như các hàm tử monoidal? Sai khác một đẳng cấu monoidal, có bao nhiêu hàm tử như thế?
:::

::: exercise exr:tnfg-alpha-p {level=2}
Chỉ ra rằng $1$ là phần tử kiểu nhóm duy nhất của đại số Hopf $K[y]/(y^p)$ trong phần 1 của @ex:tnfg-not-group.
:::

::: exercise exr:tnfg-infinite {level=2}
Cho $K$ là một trường đóng đại số. Một biểu diễn $V$ của $\mathbb{Z}$ là một không gian cùng với một ánh xạ khả nghịch $T$, và $V$ là tổng của các không gian $V_\lambda$ mà trên đó $T - \lambda$ là lũy linh. Cho $\theta_V$ là $\lambda$ trên $V_\lambda$. Chỉ ra rằng $\theta$ là một tự đẳng cấu tensor của hàm tử quên và không phải là tác động của một số nguyên nào.
:::

::: exercise exr:tnfg-determines {level=2}
Cho $K$ là một trường đóng đại số, và cho $F \colon \operatorname{Rep}_K(G) \to \operatorname{Rep}_K(H)$ là một tương đương bện $K$-tuyến tính đối với các phép đổi chỗ. Chỉ ra rằng $G \cong H$.
:::

::: exercise exr:tnfg-lean {level=2 lean=true}
Điền vào các chỗ trống bằng `MonoidAlgebra.isGroupLikeElem_iff_mem_range_of` và định lý Tannaka trong Mathlib, `TannakaDuality.FiniteGroup.equiv`.

```lean
import Mathlib.RepresentationTheory.Tannaka
import Mathlib.RingTheory.Bialgebra.MonoidAlgebra

open CategoryTheory TannakaDuality
universe u

example {K G : Type*} [Field K] [Group G] (a : MonoidAlgebra K G)
    (h : IsGroupLikeElem K a) : ∃ g, MonoidAlgebra.of K G g = a := by
  sorry

noncomputable example {K G H : Type u} [Field K]
    [Group G] [Finite G] [Group H] [Finite H]
    (e : Aut (FiniteGroup.forget K G) ≃* Aut (FiniteGroup.forget K H)) :
    G ≃* H :=
  sorry
```
:::

::: exercise exr:tnfg-subcategories {level=3}
Cho $N$ và $N'$ là các nhóm con chuẩn tắc của $G$. Nhóm con chuẩn tắc nào ứng với $\mathcal{D}_N \cap \mathcal{D}_{N'}$, và nhóm con chuẩn tắc nào ứng với phạm trù nhỏ nhất, như trong @prop:tnfg-normal, chứa $\mathcal{D}_N$ và $\mathcal{D}_{N'}$?
:::

::: exercise exr:tnfg-faithful {level=3}
Cho $V$ là một biểu diễn của $G$ mà trên đó chỉ có $1$ tác động như ánh xạ đồng nhất. Chỉ ra rằng mỗi biểu diễn bất khả quy của $G$ đẳng cấu với một biểu diễn con của $V^{\otimes n}$ với một $n \geq 0$ nào đó.
:::

::: exercise exr:tnfg-g-sets {level=3}
Cho $K$ là một trường đóng đại số. Với một tập hữu hạn $X$ có tác động của $G$, các hàm $K^X$ với $(gf)(x) = f(g^{-1} x)$ là một đại số giao hoán trong $\operatorname{Rep}_K(G)$. Những đại số giao hoán $B$ nào trong $\operatorname{Rep}_K(G)$ xuất hiện theo cách này? Các đồng cấu giữa những đại số như thế là gì?
:::

::: exercise exr:tnfg-sweedler {level=3}
Cho $K$ có đặc số khác 2, và cho $H$ là đại số Sweedler (@ex:hpfm-sweedler). Tìm các hạng tử trực tiếp không phân tích được của môđun trái $H$. Sau đó chỉ ra rằng $\operatorname{Aut}^{\otimes}(\omega)$ đối với $\mathsf{mod}_H$ có hai phần tử. Vì sao không có tương đương monoidal $\mathsf{mod}_H \to \operatorname{Rep}_K(G)$ nào tương thích với các hàm tử quên?
:::

::: exercise exr:tnfg-all-fibre {level=3}
Cho $K$ có đặc số khác 2. Chỉ ra rằng mỗi hàm tử thớ $\omega'$ trên $\operatorname{Rep}_K(\mathbb{Z}/2)$ đẳng cấu với một $\omega_d$ nào đó. Hãy bắt đầu với một vectơ $l \neq 0$ trong $\omega'(L)$.
:::

::: exercise exr:tnfg-quaternions {level=3}
Cho $K$ có đặc số khác 2, và $G = \mathbb{Z}/2 \times \mathbb{Z}/2$. Mỗi $V$ là tổng của các phần $V_{ij}$ mà trên đó $(1, 0)$ tác động bởi $(-1)^i$ và $(0, 1)$ tác động bởi $(-1)^j$. Cho $\omega'$ là hàm tử quên với $\varphi(v \otimes w) = (-1)^{jk} v \otimes w$ khi $v \in V_{ij}$ và $w \in W_{kl}$. Chỉ ra rằng $\omega'$ là một hàm tử thớ, rằng $\omega'(K^G)$ là một đại số ma trận, và rằng $\omega' \not\cong \omega$.
:::

::: exercise exr:tnfg-cyclic-fibre {level=4 source=delignemilne1982}
Giả sử $K$ chứa một căn nguyên thủy bậc $n$ của đơn vị. Chỉ ra rằng các lớp đẳng cấu của các hàm tử thớ trên $\operatorname{Rep}_K(\mathbb{Z}/n)$ tương ứng với các phần tử của $K^\times / (K^\times)^n$. Đại số $\omega'(K^{\mathbb{Z}/n})$ là gì?
:::

## Cùng trao đổi

- Hãy dạy lại: dùng @fig:tnfg-evaluate để giải thích vì sao một vectơ của một biểu diễn quyết định cả họ.
- Một người bạn nói: bảng đặc trưng của $G$ là tất cả những gì ta có thể biết về $G$ từ các biểu diễn của nó. Bạn trả lời thế nào?
- Dự án: dùng gói `tannaka` cho $D_4$ và $Q_8$ trên $\mathbb{F}_5$. Chương trình thấy được sự khác nhau như thế nào?
