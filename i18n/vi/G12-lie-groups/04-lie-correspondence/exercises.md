---
title: "Bài tập"
source: content/G12-lie-groups/04-lie-correspondence/exercises.md
source_hash: "e2264ce0"
translator: agent
reviewed_by: ""
---

::: exercise exr:lcor-so3-groups {level=1}
Tìm mọi nhóm Lie liên thông có đại số Lie đẳng cấu với $\mathfrak{so}(3)$, sai khác một đẳng cấu.
:::

::: exercise exr:lcor-spin4-kernel {level=1}
Trong phần 2 của @thm:lcor-low-rank, tìm mọi cặp $(p, q)$ cho ánh xạ $x \mapsto -x$, và mọi cặp cho $x \mapsto \bar pxp$ với một $p$ cố định. Những cặp nào giữ quaternion $1$ cố định?
:::

::: exercise exr:lcor-abelian-groups {level=1}
Tìm nhóm Lie đơn liên có đại số $\mathbb{R}^n$. Rồi tìm mọi nhóm Lie giao hoán liên thông có số chiều $n$ sai khác một đẳng cấu, với @cor:lcor-equivalence và @lem:gexp-discrete.
:::

::: exercise exr:lcor-not-product {level=1}
Tìm một nhóm con Lie đóng liên thông $K$ của $SU(2) \times SU(2)$ không phải là $H_1 \times H_2$ với các nhóm con $H_1, H_2$ của $SU(2)$. Tìm đại số Lie của nó.
:::

::: exercise exr:lcor-so3-su2 {level=2}
Chứng minh rằng mỗi đồng cấu giữa các nhóm Lie $SO(3) \to SU(2)$ là tầm thường.
:::

::: exercise exr:lcor-heisenberg-groups {level=2}
Tìm mọi nhóm Lie liên thông có đại số Lie của nhóm Heisenberg, sai khác một đẳng cấu.
:::

::: exercise exr:lcor-derivation {level=2}
Cho $x, y, z$ là cơ sở của đại số $\mathfrak{n}_3$ của $\mathrm{Heis}$ với $[x, y] = z$, và cho $D$ là phép suy dẫn với $Dx = x$, $Dy = -y$, $Dz = 0$. Tìm các tự đẳng cấu $\alpha_t$ của $\mathrm{Heis}$ với $d(\alpha_t)_e = e^{tD}$ trong các tọa độ của @eq:gliea-heisenberg. Rồi tìm tâm của $\mathrm{Heis} \rtimes \mathbb{R}$.
:::

::: exercise exr:lcor-light-cone {level=2}
Cho $SL(2, \mathbb{C})$ tác động lên các ma trận của @eq:lcor-hermitian.

1. Chứng minh rằng các ma trận với $\det X = 0$ và $\operatorname{tr} X > 0$ là các ma trận $vv^*$ với $v \in \mathbb{C}^2$, $v \ne 0$. Khi nào thì $vv^* = ww^*$?
2. Mô tả tác động của $A$ lên các đường thẳng ánh sáng $\mathbb{R}X$ với $\det X = 0$, $X \ne 0$, bằng số $\zeta = v_1/v_2 \in \mathbb{C} \cup \{\infty\}$.
3. Chứng minh lại rằng hạt nhân của $SL(2, \mathbb{C}) \to SO(1, 3)_0$ là $\{I, -I\}$.
:::

::: exercise exr:lcor-wedge {level=2}
Trên $\Lambda^2\mathbb{C}^4$, cho $\omega \wedge \eta = B(\omega, \eta) \, e_1 \wedge e_2 \wedge e_3 \wedge e_4$.

1. Chứng minh rằng $B$ đối xứng và không suy biến, và $SL(4, \mathbb{C})$ giữ nguyên nó.
2. Chứng minh rằng $SL(4, \mathbb{R})$ có một đồng cấu với hạt nhân $\{I, -I\}$ lên $SO(3, 3)_0$.
:::

::: exercise exr:lcor-un-characters {level=2}
Cho $n \ge 1$. Tìm mọi đồng cấu giữa các đại số Lie $\mathfrak{u}(n) \to \mathfrak{u}(1) = i\mathbb{R}$. Với chúng, hãy chứng minh, không dùng nhóm phủ phổ dụng, rằng một ánh xạ như vậy tích phân được thành $U(n) \to U(1)$ đúng khi nó tích phân được trên vòng $t \mapsto \operatorname{diag}(e^{2\pi it}, 1, \dots, 1)$. Bạn nhận được những đồng cấu nào?
:::

::: exercise exr:lcor-su2-gl2r {level=2}
Chứng minh rằng mỗi đồng cấu liên tục $SU(2) \to GL(2, \mathbb{R})$ là tầm thường.
:::

::: exercise exr:lcor-center-sl2 {level=3}
Cho $p \colon \widetilde G \to SL(2, \mathbb{R})$ là phép phủ phổ dụng. Chứng minh rằng tâm của $\widetilde G$ là một nhóm cyclic vô hạn và nó chứa $\ker p$ với chỉ số $2$.
:::

::: exercise exr:lcor-automorphisms {level=3}
Cho $G$ là một nhóm Lie đơn liên. Chứng minh rằng $\operatorname{Aut}(G)$ có cấu trúc của một nhóm Lie có đại số Lie $\operatorname{Der}(\mathfrak{g})$ mà với nó $(f, g) \mapsto f(g)$ trơn.
:::

::: exercise exr:lcor-ideal-closed {level=3}
Cho $G$ là một nhóm Lie đơn liên và $\mathfrak{n}$ là một iđêan của $\mathfrak{g}$. Chứng minh rằng nhóm con Lie liên thông có đại số $\mathfrak{n}$ đóng và chuẩn tắc. Chỉ ra bằng một ví dụ rằng điều này có thể sai nếu $G$ chỉ liên thông.
:::

::: exercise exr:lcor-heisenberg-not-matrix {level=4 source=birkhoff1936}
Cho $\Gamma$ là một nhóm con rời rạc không tầm thường của tâm của $\mathrm{Heis}$. Chứng minh rằng với mọi $n$, nhóm $\mathrm{Heis}/\Gamma$ không đẳng cấu với một nhóm con nào của $GL(n, \mathbb{C})$, mặc dù $\mathrm{Heis}$ là một nhóm các ma trận.
:::

::: exercise exr:lcor-solvable-subgroups {level=4 source=witte2001}
Cho $G$ là một nhóm Lie đơn liên có đại số giải được. Chứng minh rằng mỗi nhóm con Lie liên thông của $G$ đóng và đơn liên.
:::

::: exercise exr:lcor-ten-paths {level=2 compute=true}
Cho $D = \operatorname{diag}(3, \frac13)$ và $\gamma_j(t) = R(2\pi jt) \, D R(-2\pi j^2t)D^{-1}$ với $0 \le t \le 1$. Tính các số vòng quấn của $\gamma_1, \dots, \gamma_{10}$ bằng @alg:lcor-winding. Giải thích kết quả. Thuật toán cho gì với $\gamma_{10}$ với $100$ bước bằng nhau, và vì sao?
:::

::: exercise exr:lcor-lean-kernel {level=2 lean=true}
Chứng minh trong Lean: một quaternion đơn vị $q$ thỏa mãn $qx\bar q = x$ với mọi quaternion $x$ thì bằng $1$ hoặc $-1$.

```lean
import Mathlib.Algebra.Quaternion
import Mathlib.Basic.Real.Basic

open Quaternion

theorem kernel_conj (q : ℍ[ℝ]) (hq : normSq q = 1)
    (h : ∀ x : ℍ[ℝ], q * x * star q = x) : q = 1 ∨ q = -1 := by
  sorry
```
:::

::: lean exr:lcor-lean-kernel
:::
