---
title: Exercises
---

::: exercise exr:cobd-three-two {level=1}
Draw a connected compact oriented surface that is an oriented cobordism from three circles to two circles. What is its Euler characteristic? Which numbers are the Euler characteristics of all connected oriented cobordisms from three circles to two circles?
:::

::: exercise exr:cobd-zero {level=1}
Let $M$ be four points with the signs $+, +, +, -$, and let $M'$ be two points with the signs $+, +$.

(a) Find $[M]$ and $[M']$ in $\Omega_0 = \mathbb{Z}$.

(b) An oriented cobordism $W$ from $M$ to $M'$ without closed components is a union of intervals. How many of them have both ends in $M$, how many go from $M$ to $M'$, and how many have both ends in $M'$?

(c) Do the same for $M' = M$. Now there are two answers.
:::

::: exercise exr:cobd-sphere-two {level=1}
Let $n \geq 1$. Find two compact connected oriented manifolds that are not diffeomorphic and both have the boundary $S^n$. Are there infinitely many?
:::

::: exercise exr:cobd-sphere-signature {level=1}
Show in two ways that $\sigma(S^{4k}) = 0$ for $k \geq 1$: from the definition, and from @thm:cobd-signature. Do the same for $S^{2k} \times S^{2k}$.
:::

::: exercise exr:cobd-one {level=2}
(a) Deduce $\mathfrak{N}_1 = 0$ and $\Omega_1 = 0$ from the classification of compact 1-manifolds.

(b) Find all connected cobordisms from $S^1$ to $S^1$ up to diffeomorphism. Use the classification of closed surfaces. Which of them are orientable? Which one has the largest Euler characteristic?
:::

::: exercise exr:cobd-handlebody {level=2}
Let $V_g$ be the ball $D^3$ with $g$ orientable handles of index $1$. Show that $\partial V_g$ is connected and orientable with $\chi = 2 - 2g$. Conclude that each connected closed oriented surface is the boundary of such a manifold.
:::

::: exercise exr:cobd-rp-odd {level=2}
(a) Let $M$ be a closed manifold with a diffeomorphism $\tau$ without fixed points such that $\tau \circ \tau = \mathrm{id}$. Show that $M$ bounds.

(b) Find such a $\tau$ on $\mathbb{R}P^{2k-1}$. *Hint:* the space $\mathbb{R}^{2k}$ is $\mathbb{C}^k$.
:::

::: exercise exr:cobd-double {level=2}
Prove the first claim of @prop:cobd-euler without @eq:hndl-euler-boundary. Let $M = \partial W$, let $\dim M$ be even, and use the double of $W$ (@def:tubn-double).
:::

::: exercise exr:cobd-sum-signature {level=2}
(a) Show that $\sigma(M \mathbin{\#} N) = \sigma(M) + \sigma(N)$ for connected closed oriented manifolds of dimension $4k$, $k \geq 1$.

(b) Let $b \geq 0$ and $s$ be integers. Show that there is a connected closed oriented 4-manifold with $\dim H^2(M; \mathbb{R}) = b$ and $\sigma(M) = s$ exactly if $|s| \leq b$ and $s \equiv b$ modulo $2$.
:::

::: exercise exr:cobd-cp-signature {level=2}
Write down the matrices of the forms of $\mathbb{C}P^2 \times \mathbb{C}P^2$ and of $\mathbb{C}P^4$ on $H^4$, and find both signatures from the matrices. Then compare with part 3 of @thm:cobd-signature. Which conclusion about $\mathbb{C}P^2 \times \mathbb{C}P^2 \sqcup (-\mathbb{C}P^4)$ does the signature allow, and which one does it not allow?
:::

::: exercise exr:cobd-cube {level=2}
Let $f \colon S^2 \to S^2$ be the map $z \mapsto z^3$ with $f(\infty) = \infty$.

(a) Find the framed set $f^{-1}(1)$ for the basis $b = (1, i)$ of $\mathbb{C} = T_1S^2$. Draw it.

(b) Now let the value $w = e^{is}$ go once around the circle, $0 \leq s \leq 2\pi$, with the basis $(1, i)$ at each $w$. This gives a framed cobordism from $f^{-1}(1)$ to $f^{-1}(1)$. Describe its components. How does the frame move along them?
:::

::: exercise exr:cobd-sphere-bundle {level=3}
Let $E \to B$ be a smooth vector bundle of rank $r \geq 1$ over a closed manifold, with a smooth length on the fibres. Let $S(E)$ be the manifold of the vectors of length $1$.

(a) Show that $S(E)$ bounds.

(b) Deduce that the unit tangent bundle of each closed manifold bounds. Which 3-manifold do you get for $S^2$?

(c) Let $M \to B$ be a double covering of a closed manifold. Find a line bundle $E$ with $M \cong S(E)$. Compare the manifold of part (a) with the one of @exr:cobd-rp-odd.
:::

::: exercise exr:cobd-points {level=3 source=milnor1965}
Let $M$ be a connected closed manifold of dimension $n \geq 2$. Consider framed submanifolds of codimension $n$, that is, finite sets of points with a basis of the tangent space at each point.

(a) Let $x$ and $y$ be points and $c$ a path from $x$ to $y$. Show how a basis at $x$ moves along $c$ to a basis at $y$, and that this gives a framed cobordism between the two framed points. Up to framed cobordism the result depends only on the orientation of the basis.

(b) Show that two points in a chart bound together if their bases have opposite orientations in the chart.

(c) Let $M$ be oriented. Deduce that the framed cobordism classes are $\mathbb{Z}$, by the sum of the signs. So $\pi_n(S^n) = \mathbb{Z}$ by the degree.

(d) Let $M$ be not orientable. Show that there are exactly two classes.
:::

::: exercise exr:cobd-mapping-torus {level=3}
(a) Let $M$ be a closed oriented manifold. Show that $M \times S^1$ is the oriented boundary of a compact manifold.

(b) Let $F$ be a closed oriented manifold of dimension $4k - 1$, and let $\varphi \colon F \to F$ be a diffeomorphism that preserves the orientation. The *mapping torus* $T_\varphi$ is $[0, 1] \times F$ with $(1, x)$ glued to $(0, \varphi(x))$. Show that $\sigma(T_\varphi) = 0$. *Hint:* let $L$ be the image of the boundary map $\Delta \colon H^{2k-1}(F; \mathbb{R}) \to H^{2k}(T_\varphi; \mathbb{R})$, and use @lem:cobd-half.
:::

::: exercise exr:cobd-rp4 {level=3}
For a closed manifold $M$ of dimension $n$ let $w_1(M) \in H^1(M; \mathbb{Z}/2)$ be the class whose value on a loop is $1$ exactly if the loop turns the orientation around.

(a) Show that the number $\langle w_1(M)^n, [M] \rangle \in \mathbb{Z}/2$ is $0$ if $M$ bounds. So it is an invariant of cobordism.

(b) You may use that $w_1(M \times N) = w_1(M) \times 1 + 1 \times w_1(N)$. Compute the number for $\mathbb{R}P^4$ and for $\mathbb{R}P^2 \times \mathbb{R}P^2$. Conclude that $\mathfrak{N}_4$ has at least four elements.
:::

::: exercise exr:cobd-arf {level=4 source=pontryagin1959}
This exercise shows that $\pi_{n+2}(S^n) \cong \mathbb{Z}/2$ for $n \geq 4$. Let $(S, v)$ be a framed closed surface in $S^{n+2}$. For a finite union $C$ of disjoint embedded circles in $S$ let $\nu_C$ be a normal field of $C$ in $S$. Then $(v, \nu_C)$ is a frame of $C$ in $S^{n+2}$. Let $q(C) \in \mathbb{Z}/2$ be its number $\delta$ of @eq:cobd-delta.

(a) Show that $q(C) = 0$ if $C$ is the boundary of a compact region $F$ of $S$.

(b) Let $C$ and $C'$ be transverse in $S$. Smooth each crossing such that the directions of the circles fit. Show that the result $C''$ has $q(C'') = q(C) + q(C') + \#(C \cap C')$. Deduce that $q$ is a function on $H_1(S; \mathbb{Z}/2)$ with $q(x + y) = q(x) + q(y) + x \cdot y$.

(c) Let $S$ be connected, and let $C \subset S$ be one circle that does not separate $S$, with $q(C) = 0$. Show that $S$ is framed cobordant to the surface that we get by surgery along $C$. Its genus is smaller by $1$.

(d) Show that each framed surface is framed cobordant to $\emptyset$ or to a torus on which $q = 1$ for all three nonzero classes. So there are at most two elements.

(e) Let $e_1, f_1, \dots, e_g, f_g$ be a basis of $H_1(S; \mathbb{Z}/2)$ with $e_i \cdot f_i = 1$ and all other products $0$. The *Arf invariant* is $\sum_i q(e_i) q(f_i)$ [@arf1941]. You may use that it does not depend on the basis. Show that it does not change under a framed cobordism. *Hint:* cut the cobordism into levels.

(f) Take two circles whose frames make one more turn than the frame $u_0$ of the disc. Show that their product is a framed torus with the Arf invariant $1$.
:::

::: exercise exr:cobd-even {level=2 compute=true}
Start with orthogonal sums of copies of $E_8$, $-E_8$ and $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$, with at least one copy of the last form. Change the basis by 100 random slides (replace the basis vector $i$ by its sum or difference with the basis vector $j$). The result is a form with integer entries, even diagonal entries and determinant $\pm 1$.

(a) Compute the signature of 1000 such forms from the matrices with @alg:cobd-signature. Which remainders modulo $8$ occur?

(b) Do the same for sums of $(1)$ and $(-1)$. What is different?
:::

::: exercise exr:cobd-lean {level=2 lean=true}
This is @lem:cobd-half in Lean. The form is positive on $P$ and negative on $N$, and $V$ is their direct sum. The subspace $L$ is isotropic and has half the dimension. Show that $P$ and $N$ have the same dimension. Where is the symmetry of the form used?

```lean
import Mathlib.Basic.Real.Basic
import Mathlib.LinearAlgebra.BilinearForm.Basic
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

open Module

theorem half_isotropic {V : Type*} [AddCommGroup V] [Module ℝ V]
    [FiniteDimensional ℝ V] (B : LinearMap.BilinForm ℝ V)
    (L P N : Submodule ℝ V) (hL : ∀ x ∈ L, ∀ y ∈ L, B x y = 0)
    (hdim : 2 * finrank ℝ L = finrank ℝ V)
    (hP : ∀ x ∈ P, x ≠ 0 → 0 < B x x) (hN : ∀ x ∈ N, x ≠ 0 → B x x < 0)
    (h : IsCompl P N) : finrank ℝ P = finrank ℝ N := by
  sorry
```
:::

## Talk about it

- Two people classify closed surfaces. One of them uses diffeomorphisms, and the other one uses cobordism. What does each of them learn, and which list is easier to use?
- The empty set is a manifold of each dimension here. Which statements of the chapter would be harder to say without it?
- The signature is defined for one manifold, without any $W$. Why does it know something about all compact $W$ with the boundary $M$?

*Project.* Choose a trivial circle made of a long strip of paper or a belt, and mark one edge as the pushed curve $U^+$. Give the strip $0$, $1$, $2$ and $4$ half turns before you close it. For which numbers of half turns does the edge define a frame? Count the linking number of the two edges from a diagram, and compare it with part 1 of @thm:cobd-hopf-classes. Then test the belt: fix one end, make two full turns, and undo them by moving the other end around without turning it. Does this also work with one full turn? Which statement of the chapter does this show?
