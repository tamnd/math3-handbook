---
title: "Bài tập"
source: content/G16-symplectic-geometry/11-capacities-hofer/exercises.md
source_hash: "b5a0c096"
translator: agent
reviewed_by: ""
---

::: exercise exr:hofr-square {level=1}
Cho $Q$ là một hình vuông mở có diện tích $3$ trong mặt phẳng của $(q_1, p_1)$. Tìm $c(Q \times \mathbb{R}^{2n-2})$ với mỗi dung lượng $c$.
:::

::: exercise exr:hofr-bounded {level=1}
Chứng tỏ rằng mỗi tập bị chặn $A \subseteq \mathbb{R}^{2n}$ có dung lượng hữu hạn. Hãy nêu một tập mở không bị chặn có dung lượng hữu hạn.
:::

::: exercise exr:hofr-volume-root {level=1}
Cho $n \ge 2$. Chứng tỏ rằng $A \mapsto (n!\operatorname{vol}(A))^{1/n}$ đơn điệu và bảo giác, nhưng không phải là một dung lượng.
:::

::: exercise exr:hofr-ech-five {level=1}
Dùng @eq:hofr-ech với $k = 5$ để chứng tỏ rằng $E(1, 5)$ không nhúng được vào $E(2.3, 2.3)$.
:::

::: exercise exr:hofr-symp-invariance {level=1}
Cho $\psi$ là một vi phôi symplectic của $\mathbb{R}^{2n}$. Chứng tỏ rằng $e(\psi(A)) = e(A)$ với mỗi $A \subseteq \mathbb{R}^{2n}$.
:::

::: exercise exr:hofr-twist {level=2}
Cho $\varphi(z) = z\,e^{i\log|z|}$ với $z \ne 0$ và $\varphi(0) = 0$ trên $\mathbb{R}^2 = \mathbb{C}$. Chứng tỏ rằng $\varphi$ là một phép đồng phôi symplectic, và nó không khả vi tại $0$.
:::

::: exercise exr:hofr-slab {level=2}
Chứng tỏ rằng $w_G(\{ |q_1| < 1 \}) = \infty$, mặc dù dải này nằm giữa hai siêu phẳng song song cách nhau $2$.
:::

::: exercise exr:hofr-commutator {level=2}
Cho $\varphi, \psi \in \operatorname{Ham}(M)$. Chứng tỏ rằng $\lVert \varphi\psi\varphi^{-1}\psi^{-1} \rVert \le 2\min(\lVert \varphi \rVert, \lVert \psi \rVert)$.
:::

::: exercise exr:hofr-polydisc-energy {level=2}
Chứng tỏ rằng $\frac12\min_j a_j \le e(P(a)) \le \min_j a_j$ với đa đĩa $P(a) = P(a_1, \dots, a_n)$.
:::

::: exercise exr:hofr-thirteen {level=2}
Tìm các số hạng $N_{20}(1, \frac{13}{2})$ và $N_{20}(1, 1)$, rồi suy ra $s(\frac{13}{2}) \ge \frac{13}{5}$.
:::

::: exercise exr:hofr-hz-surface-levels {level=2}
Cho $F(q, p) = q^2 + 4p^2$ trên $\mathbb{R}^2$. Tìm chu kỳ của các quỹ đạo trên mỗi mức $F = t > 0$, và kiểm tra @thm:hofr-dense-orbits cho $F - 1$ với $e = \frac12$.
:::

::: exercise exr:hofr-volume-limit {level=3}
Cho $\varphi_k$ là các vi phôi của $\mathbb{R}^m$ với $\det d\varphi_k = 1$, hội tụ đều trên các tập compact đến một vi phôi $\varphi$. Chứng tỏ rằng $\det d\varphi = \pm1$. Hãy so sánh thể tích của $B$ và của $\varphi(B)$ với các hình cầu nhỏ $B$, và dùng lập luận của @lem:hofr-cover cho một trong hai bất đẳng thức.
:::

::: exercise exr:hofr-compute {level=3 compute=true}
Tính cận dưới của @eq:hofr-ech với $K = 4000$ cho $a = m/100$, $m = 100, \dots, 900$. Tìm các $a$ mà tại đó nó bằng $\sqrt a$, và các $a$ mà tại đó nó nhỏ hơn $\sqrt a$. So sánh với @thm:hofr-staircase.
:::

::: exercise exr:hofr-lean {level=2 lean=true}
Chứng minh hai sự kiện sau trong Lean. Sự kiện thứ nhất nói rằng một dung lượng được xác định khi tập nằm giữa một hình cầu và một hình trụ có cùng dung lượng. Sự kiện thứ hai là tính đơn điệu của một cận trên đúng, chẳng hạn $w_G$.

```lean
example {X : Type*} (c : Set X → ENNReal) (hc : Monotone c) {B E Z : Set X}
    (hBE : B ⊆ E) (hEZ : E ⊆ Z) (hB : c B = ENNReal.ofReal Real.pi)
    (hZ : c Z = ENNReal.ofReal Real.pi) :
    c E = ENNReal.ofReal Real.pi := by
  sorry

example {X : Type*} (S : Set (Set X)) (m : Set X → ENNReal) :
    Monotone (fun A : Set X => ⨆ B ∈ S, ⨆ (_ : B ⊆ A), m B) := by
  sorry
```
:::
