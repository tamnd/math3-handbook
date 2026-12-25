---
title: "Bài tập"
source: content/G12-lie-groups/01-lie-groups-and-algebras/exercises.md
source_hash: "fccb7ab1"
translator: agent
reviewed_by: ""
---

::: exercise exr:gliea-dims {level=1}
Tìm số chiều của $U(2)$, $SU(4)$, $Sp(3)$ và $SO(7)$. Hai trong số đó bằng nhau. Hai nhóm này có thể đẳng cấu với nhau không?
:::

::: exercise exr:gliea-plane-motions {level=1}
Chứng minh rằng nhóm $E(2)$ gồm mọi phép đẳng cự của mặt phẳng có hai thành phần, và mô tả cả hai.
:::

::: exercise exr:gliea-affine {level=1}
Trong nhóm các ánh xạ $x \mapsto ax + b$ với $a > 0$, tính $\exp(xv_1 + yv_2)$. Sau đó kiểm tra $\operatorname{Ad}(\exp X) = e^{\operatorname{ad} X}$ trong cơ sở $v_1, v_2$.
:::

::: exercise exr:gliea-centers {level=1}
Tìm tâm của $U(n)$ và của $SO(4)$. Với $SU(n)$, xem @ex:gliea-center-sun.
:::

::: exercise exr:gliea-gl-components {level=2}
1. Chứng minh rằng $GL(n, \mathbb{C})$ liên thông. Gợi ý: với $A \in GL(n, \mathbb{C})$, hàm $z \mapsto \det(I + z(A - I))$ có bao nhiêu không điểm?
2. Chứng minh rằng $GL(n, \mathbb{R})$ có hai thành phần.
:::

::: exercise exr:gliea-un-quotient {level=2}
Cho $F \colon SU(n) \times U(1) \to U(n)$, $F(A, z) = zA$.

1. Chứng minh rằng $F$ là một đồng cấu toàn ánh có hạt nhân là nhóm cyclic cấp $n$.
2. Chứng minh rằng các đa tạp $SU(n) \times U(1)$ và $U(n)$ vi phôi với nhau.
3. Chứng minh rằng các nhóm không đẳng cấu với nhau khi $n \ge 2$.
:::

::: exercise exr:gliea-o2-normal {level=2}
Tìm vô hạn nhóm con chuẩn tắc rời rạc của $O(2)$ không nằm trong tâm.
:::

::: exercise exr:gliea-sp-intersection {level=2}
Xem $M(n, \mathbb{H})$ như một tập con của $M(2n, \mathbb{C})$, như trong @prop:gliea-quaternionic. Chứng minh rằng $Sp(n) = U(2n) \cap Sp(2n, \mathbb{C})$.
:::

::: exercise exr:gliea-heisenberg {level=2}
Tính tâm và biểu diễn phụ hợp của $\mathrm{Heis}$ từ @eq:gliea-heisenberg. Kiểm tra @eq:gliea-ad, và kiểm tra rằng $\ker \operatorname{Ad}$ là tâm.
:::

::: exercise exr:gliea-ker-ad {level=2}
Chứng minh rằng $\ker \operatorname{Ad} = SO(2)$ với $G = O(2)$, và tâm là $\{I, -I\}$. Bước nào trong chứng minh của @cor:gliea-center bị hỏng?
:::

::: exercise exr:gliea-dim-two {level=2}
Theo @prop:lalg-dim-two, có hai đại số Lie thực có số chiều 2, sai khác một đẳng cấu. Tìm một nhóm Lie liên thông cho mỗi đại số. Với một trong hai đại số, tìm hai nhóm không đẳng cấu với nhau.
:::

::: exercise exr:gliea-aut-heisenberg {level=3}
Cho $x, y, z$ là cơ sở của đại số Lie $\mathfrak{n}_3$ của $\mathrm{Heis}$ với $[x, y] = z$. Tìm mọi tự đẳng cấu của nó, viết thành ma trận. Chứng minh rằng chúng tạo thành một nhóm Lie có số chiều 6 với hai thành phần.
:::

::: exercise exr:gliea-momentum {level=3}
Cho $G = \mathbb{R}^{1,3} \rtimes O(1, 3)$ với đại số Lie $\mathfrak{g}$, và cho $\ell$ là một hàm tuyến tính trên $\mathfrak{g}$. Nhóm tác động bởi $g \cdot \ell = \ell \circ \operatorname{Ad}(g^{-1})$. Đặt $p_i = \ell(P_i)$. Chứng minh rằng $p_0^2 - p_1^2 - p_2^2 - p_3^2$ như nhau với $\ell$ và $g \cdot \ell$.
:::

::: exercise exr:gliea-sl2-real-forms {level=3}
Cho $\mathfrak{g}$ là một dạng thực của $\mathfrak{sl}(2, \mathbb{C})$. Chứng minh rằng $\mathfrak{g}$ đẳng cấu với $\mathfrak{sl}(2, \mathbb{R})$ hoặc với $\mathfrak{su}(2)$. Gợi ý: nếu $\kappa(X, X) > 0$ với một $X \in \mathfrak{g}$ nào đó, hãy tìm các trị riêng của $\operatorname{ad} X$.
:::

::: exercise exr:gliea-schur-commuting {level=4 source=schur1905b}
Cho $\mathcal{A}$ là một không gian gồm các ma trận phức $n \times n$ giao hoán với nhau. Chứng minh rằng $\dim \mathcal{A} \le \lfloor n^2/4 \rfloor + 1$, và tìm một đại số có số chiều này. Gợi ý: đưa mọi ma trận về dạng tam giác trên. Sau đó dùng quy nạp với khối bỏ đi hàng đầu và cột đầu, và với khối bỏ đi hàng cuối và cột cuối.
:::

::: exercise exr:gliea-bianchi {level=4 source=bianchi1898}
Cho $\mathfrak{g}$ là một đại số Lie thực có số chiều 3, với đại số dẫn xuất $\mathfrak{g}' = [\mathfrak{g}, \mathfrak{g}]$. Phân loại $\mathfrak{g}$ sai khác một đẳng cấu theo số chiều của $\mathfrak{g}'$. Chứng minh rằng với số chiều 2, đại số được cho bởi một ma trận thực khả nghịch $2 \times 2$, sai khác phép liên hợp và một thừa số $c \ne 0$. Chứng minh rằng với số chiều 3 có hai đại số.
:::

::: exercise exr:gliea-cubic {level=2 compute=true}
Một dạng bậc ba $f$ trên $\mathbb{R}^3$ có nhóm $\{ A \in GL(3, \mathbb{R}) : f(Av) = f(v) \text{ với mọi } v \}$. Viết một chương trình tìm số chiều của đại số Lie của nó bằng một không gian null. Hãy thử $xyz$, $x^3 + y^3 + z^3$, và các dạng có hệ số nguyên ngẫu nhiên.
:::

::: exercise exr:gliea-lean {level=2 lean=true}
Chứng minh bằng Lean rằng phép liên hợp với một ma trận khả nghịch bảo toàn hoán tử của các ma trận.

```lean
import Mathlib.LinearAlgebra.Matrix.NonsingularInverse
import Mathlib.Algebra.Lie.OfAssociative
import Mathlib.Basic.Real.Basic

example {n : Type*} [Fintype n] [DecidableEq n] (g : (Matrix n n ℝ)ˣ)
    (X Y : Matrix n n ℝ) :
    (g : Matrix n n ℝ) * ⁅X, Y⁆ * (↑g⁻¹ : Matrix n n ℝ) =
      ⁅(g : Matrix n n ℝ) * X * (↑g⁻¹ : Matrix n n ℝ),
        (g : Matrix n n ℝ) * Y * (↑g⁻¹ : Matrix n n ℝ)⁆ := by
  sorry
```
:::

::: lean exr:gliea-lean
:::
