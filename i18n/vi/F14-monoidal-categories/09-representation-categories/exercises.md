---
title: "Bài tập"
source: content/F14-monoidal-categories/09-representation-categories/exercises.md
source_hash: "da7ea0bf"
translator: agent
reviewed_by: ""
---

::: exercise exr:rphf-fourth-power {level=1}
Viết $V^4$ thành một tổng trong $R(S_3)$, dùng @eq:rphf-s3. So sánh các số chiều.
:::

::: exercise exr:rphf-function-integrals {level=1}
Cho $G$ là một nhóm hữu hạn và $\lambda(h) = \sum_{g \in G} h(g)$ với $h \in K^G$. Kiểm tra @eq:rphf-haar cho $h = \delta_a$ với phép đối nhân $\Delta(\delta_a) = \sum_b \delta_b \otimes \delta_{b^{-1} a}$. Với những trường nào thì $\lambda(1) = 0$?
:::

::: exercise exr:rphf-laurent {level=1}
Cho $C = K[x, x^{-1}]$ với $\Delta(x) = x \otimes x$. Một đối môđun trên $C$ là gì? Liệt kê các đối môđun có số chiều 2, sai khác một đẳng cấu, và tìm $V \otimes V$ và $V^*$ cho một trong các đối môđun đó.
:::

::: exercise exr:rphf-cyclic-ring {level=1}
Tìm vành $R(\mathbb{Z}/3)$. Viết ra ma trận $N_i$ cho một biểu diễn bất khả quy không tầm thường, và tìm các vectơ riêng của ma trận này bằng @prop:rphf-character-ring.
:::

::: exercise exr:rphf-sweedler-dual {level=2}
Cho $P$ là môđun của @ex:rphf-sweedler-modules và $K_-$ là đường thẳng của @chk:rphf-modules. Trong đại số Sweedler, ta có $S(g) = g$ và $S(x) = gx$.

1. Tính tác động của $g$ và $x$ lên cơ sở đối ngẫu $e^0, e^1$ của $P^*$.
2. Chỉ ra rằng $P^* \not\cong P$ và $P^* \cong P \otimes K_-$.
3. Tìm một đẳng cấu $P \to P^{**}$. Ánh xạ thông thường $v \mapsto \hat{v}$ có phải là một đẳng cấu như thế không?
:::

::: exercise exr:rphf-fusion-d4 {level=2}
Cho $V$ là biểu diễn bất khả quy có số chiều 2 của $D_4$. Tìm các bội trong $V^n$ với mỗi $n \ge 1$.
:::

::: exercise exr:rphf-subcomodule {level=2}
Cho $V$ là một đối môđun phải trên $C$, và cho $f \colon V \to K$ là một ánh xạ tuyến tính.

1. Chỉ ra rằng $\varphi_f(v) = \sum f(v_0) v_1$ là một ánh xạ đối môđun từ $V$ đến đối môđun chính quy $C$, và rằng $\varepsilon \circ \varphi_f = f$.
2. Cho $\dim V = n$. Chỉ ra rằng $V$ đẳng cấu với một đối môđun con của $C^n$. Nếu $V \neq 0$ không có đối môđun con nào ngoài 0 và $V$, hãy chỉ ra rằng $V$ đẳng cấu với một đối môđun con của $C$.
:::

::: exercise exr:rphf-tensor-coefficients {level=2}
Cho $A$ là một song đại số, và cho $C(V) \subseteq A$ là không gian con sinh bởi các hệ số của một đối môđun hữu hạn chiều $V$. Chỉ ra rằng $C(V)$ không phụ thuộc vào cơ sở, rằng $C(V \oplus W) = C(V) + C(W)$, và rằng $C(V \otimes W)$ là không gian con sinh bởi tất cả các tích $ab$ với $a \in C(V)$ và $b \in C(W)$.
:::

::: exercise exr:rphf-modular {level=2}
Cho $K$ có đặc số $p > 0$, cho $g$ là một phần tử sinh của $\mathbb{Z}/p$, và cho $t = \sum_{k = 0}^{p - 1} g^k \in K[\mathbb{Z}/p]$.

1. Chỉ ra rằng $\varepsilon(t) = 0$, $t^2 = 0$ và $t = (g - 1)^{p - 1}$.
2. Chỉ ra rằng mỗi môđun con khác 0 của môđun chính quy chứa $t$. Vậy đường thẳng của $t$ không có phần bù.
:::

::: exercise exr:rphf-z2-matrices {level=2}
Giả sử đặc số của $K$ khác 2. Trong $K[\mathbb{Z}/2]$, đặt $p_0 = \frac{1}{2} (1 + g)$ và $p_1 = \frac{1}{2} (1 - g)$. Viết $R = \sum_{i, j} r_{ij} \, p_i \otimes p_j$ và chỉ ra rằng có đúng hai R-ma trận phổ dụng.
:::

::: exercise exr:rphf-sweedler-r {level=3}
Cho $H$ là đại số Sweedler trên một trường có đặc số khác 2. Cho $R_0 \in H \otimes H$ là phần tử @eq:rphf-super, và cho $u = x \otimes gx$. Với $b \in K$, đặt $R_b = R_0 (1 \otimes 1 + b u)$.

1. Chỉ ra rằng $(1 \otimes x) R_0 = R_0 (g \otimes x)$ và $(x \otimes 1) R_0 = R_0 (x \otimes g)$.
2. Kiểm tra @eq:rphf-r-intertwiner cho $R_b$ và $a = g$, $a = x$. Vì sao như thế là đủ?
3. Kiểm tra @eq:rphf-r-hexagons, và chỉ ra rằng $(R_b)_{21} R_b = 1$.
:::

::: exercise exr:rphf-taft {level=3}
Cho $H = H_{n, q}$ là đại số Taft (@def:hpfm-taft) với $n \geq 2$.

1. Tìm một tích phân trái, và kết luận rằng $H$ không nửa đơn.
2. Chứng minh lại kết luận này mà không dùng tích phân: chỉ ra rằng $x$ tác động bởi 0 lên mỗi môđun đơn.
:::

::: exercise exr:rphf-faithful {level=3}
Cho $V$ là một biểu diễn của một nhóm hữu hạn $G$ trên một không gian vectơ phức hữu hạn chiều, sao cho chỉ có $1 \in G$ tác động như ánh xạ đồng nhất. Giả sử đặc trưng $\chi$ của biểu diễn này nhận $m$ giá trị khác nhau. Chỉ ra rằng mỗi biểu diễn bất khả quy của $G$ xuất hiện trong $V^{\otimes n}$ với một $n$ nào đó thỏa mãn $0 \leq n < m$.
:::

::: exercise exr:rphf-sub-hopf {level=4}
Cho $G$ là một nhóm hữu hạn, $K$ là một trường, và $A \subseteq K^G$ là một đại số con với $1 \in A$ và $\Delta(A) \subseteq A \otimes A$. Chỉ ra rằng $A$ là không gian các hàm trên một nhóm thương của $G$. Vậy $\dim A$ chia hết $|G|$.
:::

::: exercise exr:rphf-lean {level=2 lean=true}
Định nghĩa trong Lean tác động @eq:rphf-tensor-action của một song đại số $A$ lên $V \otimes W$ như một đồng cấu đại số. Mathlib có $\Delta$ với tên `Bialgebra.comulAlgHom`, tác động lên một môđun với tên `Algebra.lsmul`, và $f \otimes g$ với tên `Module.endTensorEndAlgHom`. Sau đó hãy chỉ ra một phần tử kiểu nhóm tác động như thế nào.

```lean
import Mathlib.RingTheory.Bialgebra.Basic
import Mathlib.RingTheory.Coalgebra.GroupLike
import Mathlib.RingTheory.TensorProduct.Maps
import Mathlib.Algebra.Algebra.Bilinear
open scoped TensorProduct

variable (K A V W : Type*) [Field K] [Ring A] [Bialgebra K A]
  [AddCommGroup V] [Module K V] [Module A V] [IsScalarTower K A V]
  [AddCommGroup W] [Module K W] [Module A W] [IsScalarTower K A W]

noncomputable def tensorAction : A →ₐ[K] Module.End K (V ⊗[K] W) :=
  sorry

example (g : A) (hg : IsGroupLikeElem K g) (v : V) (w : W) :
    tensorAction K A V W g (v ⊗ₜ w) = (g • v) ⊗ₜ (g • w) := by
  sorry
```
:::

## Cùng trao đổi

- Hãy dạy lại: dùng các bình phương trong @fig:rphf-d4-q8 để giải thích vì sao một bảng có thể thuộc về hai nhóm, và phép đổi chỗ cho biết thêm điều gì.
- Một đại số nhóm và một đại số các hàm là đối ngẫu của nhau. Với mỗi phần của một đại số Hopf, hãy nói phần đó làm gì đối với các môđun và làm gì đối với các đối môđun.
- Dự án: mở rộng gói `fusion` bằng bảng đặc trưng của $S_4$. Những biểu diễn bất khả quy nào xuất hiện trong $V^{\otimes 2}$ và $V^{\otimes 3}$ đối với biểu diễn $V$ có số chiều 3 bằng các phép quay của một hình lập phương?
