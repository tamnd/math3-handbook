---
title: Exercises
---

::: exercise exr:tubn-circle-tube {level=1}
Let $S$ be a circle of radius $r > 0$ in a plane $P \subset \mathbb{R}^3$, and let $E(z, v) = z + v$ for normal vectors $v$ of $S$.

1. Consider $S$ as a submanifold of $P$. For which $c > 0$ is $E$ injective on the normal vectors of length less than $c$? Describe the image for the largest $c$.
2. Do the same for $S$ as a submanifold of $\mathbb{R}^3$.
3. Which points of $P$ and of $\mathbb{R}^3$ are in no such tube of $S$?
:::

::: exercise exr:tubn-pullback-normal {level=1}
Let $f \colon M \to N$ be a smooth map of manifolds without boundary, let $Z \subseteq N$ be a submanifold, let $f \pitchfork Z$, and let $S = f^{-1}(Z)$ be not empty.

1. Show that the normal bundle $\nu_S$ is isomorphic to the pullback of $\nu_Z$ under $f|_S \colon S \to Z$.
2. Deduce that the level set of a regular value has a trivial normal bundle.
3. Let $C \subset S^2$ be a closed curve that is given on $S^2$ by one equation $g = 0$, with $\operatorname{grad} g$ not normal to $S^2$ along $C$. Show that $\nu_C$ is trivial. Why does this hold for each closed curve in $S^2$?
:::

::: exercise exr:tubn-klein-annulus {level=1}
Let $K$ be the Klein bottle of @ex:tubn-klein-curves, and let $A \subset K$ be the image of the line $x = 0$. Let $C \subset K$ be a closed curve that is transverse to $A$. Show that the strip of $C$ is an annulus exactly if $C$ and $A$ have an even number of common points. Check the four curves of the example.
:::

::: exercise exr:tubn-move-point {level=1}
Let $p, q \in \mathbb{R}^n$ be different points, and let $B$ be an open ball that contains both.

1. Write down a vector field whose flow is an ambient isotopy $\Phi$ with support in $B$ and $\Phi_1(p) = q$.
2. Let $\lambda \colon \mathbb{R}^n \to [0, 1]$ be smooth with compact support, $\lambda(p) = 1$ and $|\operatorname{grad} \lambda| \cdot |q - p| \leq c$ with a constant $c < 1$. Show that $\Phi_t(y) = y + h(t)\lambda(y)(q - p)$ is an ambient isotopy from $p$ to $q$. Here $h$ is a step function.
3. Show that a function $\lambda$ as in part 2 with support in the ball $B$ of radius $R$ around $p$ exists if $|q - p| < R$.
:::

::: exercise exr:tubn-double-mobius {level=2}
Let $X$ be the closed Möbius band, the quotient of $\mathbb{R} \times [-1, 1]$ by $(x, v) \mapsto (x + 1, -v)$.

1. Show that the double of $X$ is diffeomorphic to the Klein bottle $K$ of @ex:tubn-klein-curves. Which curves of $K$ are the two cores, and which curve is the seam?
2. Which surface is the double of the Möbius band without an open disc?
:::

::: exercise exr:tubn-double-bounds {level=2}
Let $X$ be a compact manifold with boundary.

1. Let $\kappa$ be a collar of $\partial X$. Show that there is a smooth function $b \colon X \to [0, \infty)$ that is $0$ exactly on $\partial X$ and with $b(\kappa(y, s)) = s$ for small $s$.
2. Let $X' = \{ (x, s) \in X \times \mathbb{R} : s^2 \leq b(x) \}$. Show that $X'$ is a compact manifold whose boundary is the set $s^2 = b(x)$. There are no corners.
3. Show that the boundary of $X'$ is diffeomorphic to the double $D(X)$. So each double of a compact manifold is the boundary of a compact manifold.
4. Deduce that $S^n$, the torus and the Klein bottle are boundaries.
:::

::: exercise exr:tubn-hopf-boundary {level=3}
Let $X$ be a compact manifold with boundary, of dimension $n \geq 1$, and let $V$ be a continuous vector field on $X$ that points outward at each point of $\partial X$ and has finitely many zeros. The theorem of Poincaré and Hopf says
$$ \sum_{V(p) = \mathbf{0}} \operatorname{ind}_p(V) = \chi(X) . $$ {#eq:tubn-hopf-boundary}

1. Show that $\chi(D(X)) = 2\chi(X) - \chi(\partial X)$ for the double.
2. Prove @eq:tubn-hopf-boundary for even $n$. Use $V$ on one copy of $X$ and $-V$ on the other one, and @thm:oint-poincare-hopf.
3. Prove it for odd $n$ with the manifold $X'$ of @exr:tubn-double-bounds and the field $(V(x), cs)$ for a large $c$.
4. Check the theorem for $D^n$. What is the sum if $V$ points inward?
:::

::: exercise exr:tubn-euler-sum {level=2}
Let $M$ and $N$ be compact connected manifolds without boundary of dimension $n \geq 2$, orientable or not.

1. Show that $\chi(M \# N) = \chi(M) + \chi(N) - \chi(S^n)$.
2. Compute $\chi$ for the connected sum of $k$ copies of $\mathbb{R}P^2$, and for the sum of $k$ copies of $\mathbb{C}P^2$.
3. Show that for each integer $m$ there is a compact connected 4-manifold without boundary with $\chi = m$.
:::

::: exercise exr:tubn-collar-field {level=2}
Prove part 1 of @thm:tubn-collar for a manifold $X$ with compact boundary in a second way.

1. Construct with a partition of unity a smooth field $V$ on $X$ that points inward at each point of $\partial X$.
2. Show that there is an $\varepsilon > 0$ such that for each $y \in \partial X$ there is an integral curve $\theta_s(y)$, $0 \leq s < \varepsilon$, of $V$ in $X$ that starts at $y$, and that $\theta$ is smooth.
3. Show that $\kappa(y, s) = \theta_{\varepsilon' s}(y)$ is a collar for small $\varepsilon'$.
:::

::: exercise exr:tubn-proper-diffeo {level=2}
1. Show that a proper submersion $p \colon \mathbb{R}^n \to \mathbb{R}^n$ is a diffeomorphism.
2. Show that there is no proper submersion $\mathbb{R}^n \to \mathbb{R}^m$ with $n > m \geq 1$. Hint: a fibre $F$ is contractible in $\mathbb{R}^n$. Move this contraction into a set $p^{-1}(Q) \cong F \times Q$.
3. Find a submersion $\mathbb{R}^2 \to \mathbb{R}^2$ that is not injective.
:::

::: exercise exr:tubn-two-discs {level=2}
1. Show that each diffeomorphism $\varphi$ of $S^1$ is isotopic to the identity or to the reflection $w \mapsto \bar{w}$, through diffeomorphisms.
2. Let $\Sigma$ be the result of gluing two copies of $D^2$ by a diffeomorphism of $S^1$. Show that $\Sigma$ is diffeomorphic to $S^2$.
3. Show that each diffeomorphism of $S^1$ extends to a diffeomorphism of $D^2$.
:::

::: exercise exr:tubn-one-form {level=3}
Let $M$ be a compact connected manifold without boundary, and let $\alpha$ be a closed $1$-form on $M$ without zeros. Suppose that $\int_\gamma \alpha$ is an integer for each closed curve $\gamma$ in $M$.

1. Show that there is a fibration $f \colon M \to \mathbb{R}/\mathbb{Z}$ with $f^*(dt) = \alpha$.
2. The integrals form a group $d\mathbb{Z}$ with $d \geq 1$. Show that the fibres of $f$ have exactly $d$ components.
3. Find $f$, $d$ and the fibres for $\alpha = 2\,dx + 4\,dy$ on the torus $\mathbb{R}^2/\mathbb{Z}^2$.
:::

::: exercise exr:tubn-homology-spheres {level=3}
A *homology sphere* here is a compact connected oriented $n$-manifold without boundary that has the homology groups of $S^n$. Let $M$ and $N$ be compact connected oriented $n$-manifolds without boundary, $n \geq 3$.

1. Show that $M \# N$ is a homology sphere exactly if $M$ and $N$ are homology spheres.
2. Show that $\pi_1(M \# N)$ is the free product of $\pi_1(M)$ and $\pi_1(N)$.
3. Suppose that there is a homology 3-sphere $P$ whose group $G$ is finite and not trivial. (Poincaré found one with $120$ elements.) Show that there are infinitely many homology 3-spheres, no two of them homeomorphic. Hint: count homomorphisms to $G$.
:::

::: exercise exr:tubn-mapping-tori {level=3}
Let $f$ be a diffeomorphism of a manifold $M$ without boundary. Its *mapping torus* $T_f$ is the quotient of $M \times \mathbb{R}$ by the maps $(x, s) \mapsto (f^{k}(x), s - k)$, $k \in \mathbb{Z}$.

1. Show that $T_f$ is a manifold, and that $(x, s) \mapsto s$ gives a fibre bundle $T_f \to \mathbb{R}/\mathbb{Z}$ with fibres diffeomorphic to $M$.
2. Let $f$ and $g$ be isotopic through diffeomorphisms of $M$. Show that $T_f$ and $T_g$ are diffeomorphic.
3. Which surfaces are the mapping tori of the diffeomorphisms of $S^1$?
4. Let $M$ be compact, and let $p \colon E \to \mathbb{R}/\mathbb{Z}$ be a proper submersion with a fibre diffeomorphic to $M$. Show that $E$ is a mapping torus of $M$.
:::

::: exercise exr:tubn-rn-isotopic {level=3}
1. Show that each diffeomorphism $f$ of $\mathbb{R}^n$, $n \geq 1$, that preserves the orientation is isotopic to the identity through diffeomorphisms.
2. Show that for the translation $f(x) = x + \mathbf{e}_1$ no such isotopy has compact support, but that for each ball $B$ there is an ambient isotopy with compact support that agrees with $f$ on $B$.
3. Prove part 2 for each $f$ as in part 1: for each ball $B$ there is an ambient isotopy $\Phi$ with compact support and $\Phi_1 = f$ on $B$.
:::

::: exercise exr:tubn-tischler {level=4 source=tischler1970}
Let $M$ be a compact connected manifold without boundary. Show that the following statements are equivalent.

1. There is a submersion from $M$ to the circle, so $M$ is a fibre bundle over the circle.
2. There is a closed $1$-form without zeros on $M$.

Hint: a closed form without zeros stays without zeros after a small change. Change it such that its integrals over closed curves become rational, and use @exr:tubn-one-form.
:::

::: exercise exr:tubn-reach-curves {level=2 compute=true}
Take $2000$ points at equal steps of the parameter $t \in [0, 2\pi]$ on each of ten curves. They are the ellipses with the half axes $(1, 1)$, $(2, 1)$, $(3, 1)$ and $(3, 2)$, the plane curves $r = 1 + a \cos(kt)$ in polar coordinates with $(a, k) = (0.1, 3), (0.3, 2), (0.2, 5)$, and the torus knots
$$ \bigl( (2 + \cos qt) \cos pt, \ (2 + \cos qt) \sin pt, \ \sin qt \bigr) , \qquad (p, q) = (2, 3), (2, 5), (3, 5) . $$ {#eq:tubn-knots}

1. Compute the output of @alg:tubn-reach and the number $1/\kappa$ for each curve. For which curves does a bottleneck decide?
2. Compute by hand the curvature of $r = 1 + a \cos(kt)$ at $t = 0$ and at $t = \pi/k$. Why are these parameters critical points of the curvature? Compare the larger value with the program for the three pairs $(a, k)$.
3. Repeat the ellipse $(2, 1)$ with $20$ and $200$ points. How does the error depend on the number of points?
:::

::: exercise exr:tubn-lean-flow {level=3 lean=true}
Let $E$ be a normed space over $\mathbb{R}$, and let $V_t$ be a time dependent field on $E$ that is Lipschitz with one constant $K$ for all $t$. Suppose that for each time $a$ and each point $x$ a solution $t \mapsto \Phi(a, t, x)$ of $y' = V_t(y)$ with $\Phi(a, a, x) = x$ is given for all times. Prove in Lean that $x \mapsto \Phi(0, t, x)$ is bijective for each $t$. The uniqueness theorem in Mathlib is `ODE_solution_unique_univ`.

```lean
import Mathlib.Analysis.ODE.ExistUnique

open scoped NNReal

example {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] {K : ℝ≥0}
    {V : ℝ → E → E} (hV : ∀ t, LipschitzWith K (V t)) {Φ : ℝ → ℝ → E → E}
    (start : ∀ a x, Φ a a x = x)
    (flow : ∀ a x t, HasDerivAt (fun s => Φ a s x) (V t (Φ a t x)) t) (t : ℝ) :
    Function.Bijective (Φ 0 t) := by
  sorry
```
:::

## Talk about it

- Take a strip of paper round a closed curve that you draw on a mug, once round the body and once through the handle. Which strips do you get, and is there a closed curve on the mug with a Möbius band? Where can you find one in your room?
- A knot in a rope can be pulled tight until it looks like a dot. Why is this no isotopy to a straight rope? What does the microscope of @fig:tubn-microscope show?
- Two people cut a disc out of a globe, one near the north pole and one across the equator, and one disc has the shape of a star. How would you explain to them that the rests are "the same"? What exactly is the same, and what is not?
- A square can be made round. Does this mean that corners do not matter? Name one property of the square that the smooth structure forgets, and one that it keeps.

*Project.* Write a program that moves a closed curve in the plane by @alg:tubn-flow and draws how a square grid is carried along, for a curve and a motion of your choice. Then let the curve pass through itself in the middle of the motion. What happens to the field, and what happens to the grid? Compare it with the hypotheses of @thm:tubn-isotopy-extension.
