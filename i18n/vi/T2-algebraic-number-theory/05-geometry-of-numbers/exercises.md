---
title: "Bài tập"
source: content/T2-algebraic-number-theory/05-geometry-of-numbers/exercises.md
source_hash: "c139cff2"
translator: agent
reviewed_by: ""
---

::: exercise exr:geon-covolume {level=1}
Tìm đối thể tích của dàn có cơ sở $(4, 1)$, $(1, 3)$. $(5, 4)$, $(-3, 2)$ có phải cũng là một cơ sở của nó không?
:::

::: exercise exr:geon-rotated-square {level=1}
Một hình vuông cạnh $3$ có tâm tại $0$. Chứng tỏ rằng nó chứa một điểm của $\mathbb{Z}^2$ khác $0$, với mọi phép quay của hình vuông.
:::

::: exercise exr:geon-163 {level=1}
Tính $M_K$ với $K = \mathbb{Q}(\sqrt{-163})$. Mọi iđêan $\mathfrak{a}$ chứa $\alpha \neq 0$ với $\operatorname{N}(\alpha) = k\operatorname{N}\mathfrak{a}$ với một số nguyên nhỏ $k$. Bạn được chặn nào cho $k$ từ @thm:geon-small-element, và chặn nào từ chứng minh của @prop:idfn-class-bound?
:::

::: exercise exr:geon-congruence {level=1}
Chứng tỏ rằng các điểm $(x, y) \in \mathbb{Z}^2$ với $x \equiv 3y \pmod 7$ là một dàn con có chỉ số $7$, và tìm một cơ sở.
:::

::: exercise exr:geon-bases {level=2}
Chứng minh @prop:geon-bases.
:::

::: exercise exr:geon-index {level=2}
Chứng minh @prop:geon-index. Dùng @prop:fab-index-det.
:::

::: exercise exr:geon-compact {level=2}
Chứng minh @cor:geon-compact từ @thm:geon-minkowski, không dùng phần 2 của @lem:geon-blichfeldt.
:::

::: exercise exr:geon-x2-2y2 {level=2}
Cho $p$ là một số nguyên tố với $p \equiv 1$ hoặc $3 \pmod 8$. Dùng một hình elip để chứng tỏ rằng $p = x^2 + 2y^2$ có một nghiệm nguyên.
:::

::: exercise exr:geon-real-quadratic {level=2}
Cho $K$ là một trường bậc hai thực. Suy ra $d_K \geq 5$ từ @thm:geon-ramified-prime và @thm:nrmd-stickelberger.
:::

::: exercise exr:geon-short-plane {level=2}
Chứng tỏ rằng mọi dàn $\Lambda$ trong $\mathbb{R}^2$ chứa một vectơ $v \neq 0$ với $\lvert v \rvert \leq \sqrt{4\operatorname{covol}(\Lambda)/\pi}$. So sánh hằng số này với hằng số trong A7, @lem:dede-short-vector.
:::

::: exercise exr:geon-linear-forms {level=3}
Chứng minh @prop:geon-linear-forms.
:::

::: exercise exr:geon-volume {level=3}
Hoàn thành chứng minh phần 1 của @lem:geon-volume. Tính các vật $B_{1,0}(t)$ và $B_{0,1}(t)$, rồi tính hai tích phân của bước quy nạp.
:::

::: exercise exr:geon-circle {level=3}
Cho $\Lambda$ là một dàn trong $\mathbb{R}^2$, và cho $N(R)$ là số các điểm của nó trong đĩa $\lvert x \rvert \leq R$. Chứng tỏ rằng có một hằng số $c$ với $\lvert N(R) - \pi R^2/\operatorname{covol}(\Lambda) \rvert \leq cR$ với mọi $R \geq 1$.
:::

::: exercise exr:geon-growth {level=3}
Cho $c$ là một số với $1 < c < \frac{e\sqrt\pi}{2} = 2.40\ldots$. Chứng tỏ rằng $\sqrt{\lvert d_K \rvert} > c^n$ với mọi trường số $K$ bậc $n$, nếu $n$ đủ lớn. Với các trường hoàn toàn thực thì những số $c$ nào là có thể?
:::

::: exercise exr:geon-good-basis {level=3}
Chứng tỏ rằng mọi dàn $\Lambda$ trong $\mathbb{R}^2$ có một cơ sở $v, w$ với $\lvert v \rvert\lvert w \rvert \leq \frac{2}{\sqrt3}\operatorname{covol}(\Lambda)$.
:::

::: exercise exr:geon-dense {level=4 source=gauss1831a}
Mọi vectơ khác không của một dàn có độ dài ít nhất là $1$. Đối thể tích nhỏ nhất có thể trong $\mathbb{R}^2$ là bao nhiêu? Còn trong $\mathbb{R}^3$? Với $\mathbb{R}^3$, chọn một cơ sở $a, b, c$ gồm các vectơ ngắn, và so sánh định thức của các tích trong của nó với $\lvert a \rvert^2\lvert b \rvert^2\lvert c \rvert^2$.
:::

::: exercise exr:geon-thousand {level=2 compute=true}
Có $1000$ iđêan của $\mathbb{Z}[\sqrt{-5}]$ có chuẩn nhiều nhất là $720$. Dùng @alg:geon-short để tìm thương nhỏ nhất $\operatorname{N}(\alpha)/\operatorname{N}\mathfrak{a}$ cho mỗi iđêan đó. Mỗi giá trị xuất hiện bao nhiêu lần, và điều đó có nghĩa gì?
:::

::: exercise exr:geon-lean {level=2 lean=true}
Chứng minh trong Lean rằng một tập lồi đối xứng có diện tích lớn hơn $4$ trong mặt phẳng chứa một điểm của $\mathbb{Z}^2$ khác $0$. Dùng dạng của định lý Minkowski trong Mathlib, `exists_ne_zero_mem_lattice_of_measure_mul_two_pow_lt_measure`.

```lean
import Mathlib.MeasureTheory.Group.GeometryOfNumbers
import Mathlib.MeasureTheory.Measure.Lebesgue.EqHaar
import Mathlib.Algebra.Module.ZLattice.Basic

open MeasureTheory in
example (C : Set (Fin 2 → ℝ))
    (hsym : ∀ x ∈ C, -x ∈ C) (hconv : Convex ℝ C)
    (hvol : 4 < volume C) :
    ∃ a : Fin 2 → ℤ, a ≠ 0 ∧ (fun i => (a i : ℝ)) ∈ C := by
  sorry
```
:::
