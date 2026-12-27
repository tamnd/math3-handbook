---
title: Exercises
---

::: exercise exr:hofr-square {level=1}
Let $Q$ be an open square of area $3$ in the plane of $(q_1, p_1)$. Find $c(Q \times \mathbb{R}^{2n-2})$ for each capacity $c$.
:::

::: exercise exr:hofr-bounded {level=1}
Show that each bounded set $A \subseteq \mathbb{R}^{2n}$ has a finite capacity. Give an unbounded open set with a finite capacity.
:::

::: exercise exr:hofr-volume-root {level=1}
Let $n \ge 2$. Show that $A \mapsto (n!\operatorname{vol}(A))^{1/n}$ is monotone and conformal, but not a capacity.
:::

::: exercise exr:hofr-ech-five {level=1}
Use @eq:hofr-ech with $k = 5$ to show that $E(1, 5)$ does not embed into $E(2.3, 2.3)$.
:::

::: exercise exr:hofr-symp-invariance {level=1}
Let $\psi$ be a symplectomorphism of $\mathbb{R}^{2n}$. Show that $e(\psi(A)) = e(A)$ for each $A \subseteq \mathbb{R}^{2n}$.
:::

::: exercise exr:hofr-twist {level=2}
Let $\varphi(z) = z\,e^{i\log|z|}$ for $z \ne 0$ and $\varphi(0) = 0$ on $\mathbb{R}^2 = \mathbb{C}$. Show that $\varphi$ is a symplectic homeomorphism, and that it is not differentiable at $0$.
:::

::: exercise exr:hofr-slab {level=2}
Show that $w_G(\{ |q_1| < 1 \}) = \infty$, although the slab lies between two parallel hyperplanes at the distance $2$.
:::

::: exercise exr:hofr-commutator {level=2}
Let $\varphi, \psi \in \operatorname{Ham}(M)$. Show $\lVert \varphi\psi\varphi^{-1}\psi^{-1} \rVert \le 2\min(\lVert \varphi \rVert, \lVert \psi \rVert)$.
:::

::: exercise exr:hofr-polydisc-energy {level=2}
Show $\frac12\min_j a_j \le e(P(a)) \le \min_j a_j$ for the polydisc $P(a) = P(a_1, \dots, a_n)$.
:::

::: exercise exr:hofr-thirteen {level=2}
Find the terms $N_{20}(1, \frac{13}{2})$ and $N_{20}(1, 1)$, and deduce $s(\frac{13}{2}) \ge \frac{13}{5}$.
:::

::: exercise exr:hofr-hz-surface-levels {level=2}
Let $F(q, p) = q^2 + 4p^2$ on $\mathbb{R}^2$. Find the period of the orbits on each level $F = t > 0$, and check @thm:hofr-dense-orbits for $F - 1$ with $e = \frac12$.
:::

::: exercise exr:hofr-volume-limit {level=3}
Let $\varphi_k$ be diffeomorphisms of $\mathbb{R}^m$ with $\det d\varphi_k = 1$ that converge uniformly on compact sets to a diffeomorphism $\varphi$. Show $\det d\varphi = \pm1$. Compare the volumes of $B$ and of $\varphi(B)$ for small balls $B$, and use the argument of @lem:hofr-cover for one of the two inequalities.
:::

::: exercise exr:hofr-compute {level=3 compute=true}
Compute the lower bound of @eq:hofr-ech with $K = 4000$ for $a = m/100$, $m = 100, \dots, 900$. Find the $a$ where it equals $\sqrt a$, and the $a$ where it is below $\sqrt a$. Compare with @thm:hofr-staircase.
:::

::: exercise exr:hofr-lean {level=2 lean=true}
Prove the two facts in Lean. The first says that a capacity is determined between a ball and a cylinder of the same capacity. The second is the monotone property of a supremum such as $w_G$.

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
