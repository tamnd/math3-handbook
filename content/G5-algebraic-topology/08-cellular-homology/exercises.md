---
title: Exercises
---

::: exercise exr:cell-power-map {level=1}
Let $f_k(z) = z^k$ on $S^1 \subseteq \mathbb{C}$, for an integer $k$.

1. For $k \ge 1$, find $\deg f_k$ with @lem:cell-local-sum, as in @fig:cell-local-degree.
2. For $k \le -1$, write $f_k = f_{-k} \circ r$ with the reflection $r(z) = \bar{z}$, and find $\deg f_k$ by @thm:cell-degree-properties.
3. Find $\deg f_0$, and the degree of the suspension $S f_k$ on $S^2$.
:::

::: exercise exr:cell-platonic {level=1}
A regular polyhedron has faces that are regular $p$-gons, with $q$ of them at each vertex, where $p, q \ge 3$.

1. Show that $2 E = p F = q V$.
2. Use Euler's formula (@cor:cell-euler-polyhedra) to show that $\frac{1}{p} + \frac{1}{q} = \frac{1}{2} + \frac{1}{E}$.
3. Find all pairs $(p, q)$, and check the numbers of @fig:cell-polyhedra.
:::

::: exercise exr:cell-s2-s1 {level=1}
Give $S^2 \times S^1$ the product structure with one cell in each of the dimensions $0$, $1$, $2$ and $3$.

1. Explain why $d_1 = 0$ and $d_2 = 0$.
2. Show that $d_3 = 0$ with the reflection argument of @sec:cell-computations.
3. Write down $H_k(S^2 \times S^1)$ and $\chi(S^2 \times S^1)$.
:::

::: exercise exr:cell-moore {level=1}
Let $k \ge 1$, and let $X_k$ be the circle with one $2$-cell attached by the map $z \mapsto z^k$.

1. Find the cellular complex of $X_k$ and its homology.
2. For which $k$ is $X_k$ homeomorphic to $\mathbb{R}P^2$? For which $k$ is it contractible?
3. Find $\chi(X_k)$, and show that $X_k$ and $X_l$ have the same homology only when $k = l$.
:::

::: exercise exr:cell-rp3 {level=2}
1. Compute $H_*(\mathbb{R}P^3)$ from @prop:cell-rpn, and again from the lens spaces with $m = 2$.
2. Show that the quotient map $p \colon S^3 \to \mathbb{R}P^3$ has degree $\pm 2$, with the generators of the two groups $H_3 \cong \mathbb{Z}$. Use @lem:cell-local-sum on a collapse of $\mathbb{R}P^3$ onto $\mathbb{R}P^3 / \mathbb{R}P^2 \cong S^3$, and @eq:cell-symmetric.
3. Explain why the same argument gives $0$ for $S^2 \to \mathbb{R}P^2$ followed by the collapse onto $\mathbb{R}P^2 / \mathbb{R}P^1$.
:::

::: exercise exr:cell-cpn-euler {level=2}
1. Show that $\chi(\mathbb{C}P^n) = n + 1$ from the cells and from the Betti numbers.
2. Show that $c_k \ge b_k$ for each CW structure on a space, and deduce that each CW structure on $\mathbb{C}P^n$ has at least $n + 1$ cells.
3. Show that each CW structure on $\mathbb{R}P^n$ has at least two cells for $n \ge 1$. Can a structure on $\mathbb{R}P^2$ have exactly two cells?
:::

::: exercise exr:cell-even-sphere-fields {level=2}
Let $n$ be even.

1. Show that each map $f \colon S^n \to S^n$ has a point $x$ with $f(x) = x$ or $f(x) = -x$. Use @prop:cell-antipodal.
2. Deduce that $S^n$ has no continuous tangent field with no zero, as in @prop:cell-hairy-ball.
3. Find a map $S^n \to S^n$ with no fixed point, and a map with no point $x$ such that $f(x) = -x$.
:::

::: exercise exr:cell-covering-euler {level=2}
1. Check @prop:cell-covering-euler for the covering $S^{2n} \to \mathbb{R}P^{2n}$. Show that if $\mathbb{R}P^{2n}$ covers a finite CW complex with $k$ sheets, then $k = 1$.
2. Let $M_g$ cover $N_h$ with $k$ sheets. Show that $2 - 2 g = k (2 - h)$, and deduce that $g = h - 1$ if $k = 2$. What does the formula allow for $h = 2$?
3. Find the rank of a subgroup of index $3$ in the free group $F_2$, and draw one Schreier graph that realizes it.
:::

::: exercise exr:cell-surface-degree {level=2}
Let $T^2 = S^1 \times S^1$ have the product structure with one vertex, two edges and one $2$-cell, and let $f(z, w) = (z^k, w^l)$ for integers $k$ and $l$.

1. Show that $f$ is cellular.
2. Show that $f$ has degree $k l$, with the generator $[T^2]$ of @prop:cell-surfaces on both sides. Use the chain map $f_2$ and local degrees on the open $2$-cell.
3. Deduce that the torus has a self-map of each degree, while each map $S^2 \to T^2$ has degree $0$.
:::

::: exercise exr:cell-lean-rank-nullity {level=2 lean=true}
The proof of @thm:cell-euler-invariance uses $c_k = z_k + r_k$ at each degree. Prove the rank and nullity theorem over $\mathbb{Q}$ in Lean, and then the form in which the dimensions are integers and the quotient by the image appears.

```lean
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

open Module

example {V W : Type*} [AddCommGroup V] [Module ℚ V] [AddCommGroup W] [Module ℚ W]
    [FiniteDimensional ℚ V] (f : V →ₗ[ℚ] W) :
    finrank ℚ (LinearMap.range f) + finrank ℚ (LinearMap.ker f) = finrank ℚ V := by
  sorry

example {V W : Type*} [AddCommGroup V] [Module ℚ V] [AddCommGroup W] [Module ℚ W]
    [FiniteDimensional ℚ V] [FiniteDimensional ℚ W] (f : V →ₗ[ℚ] W) :
    (finrank ℚ W : ℤ) - finrank ℚ V =
      (finrank ℚ (W ⧸ LinearMap.range f) : ℤ) - finrank ℚ (LinearMap.ker f) := by
  sorry
```
:::

::: lean exr:cell-lean-rank-nullity
:::

::: exercise exr:cell-compute-projective {level=2 compute=true}
Use the functions `RPn`, `CPn`, `Homology`, `EulerCells` and `EulerBetti` of `examples/G5/cellular/cellular.go`.

1. Print the boundary matrices and the homology of $\mathbb{R}P^n$ and $\mathbb{C}P^n$ for $n \le 10$, and check @prop:cell-rpn and @prop:cell-cpn.
2. Check that $\chi(\mathbb{R}P^n)$ is $1$ for $n$ even and $0$ for $n$ odd, by both functions.
3. Use `Product` to compute $H_*(\mathbb{R}P^2 \times \mathbb{R}P^2)$. Explain why its Betti numbers are those of a point, and why $\chi = 1 = \chi(\mathbb{R}P^2)^2$.
:::

::: exercise exr:cell-compute-polytopes {level=2 compute=true}
Write a function that takes the face numbers $f_0, \ldots, f_{d-1}$ of a convex polytope and returns the alternating sum of @eq:cell-euler-poincare.

1. Check it on the five Platonic solids, the $d$-simplex, the $d$-cube and the $d$-dimensional cross-polytope for $d \le 8$. The $d$-cube has $f_k = 2^{d-k} \binom{d}{k}$, and the $d$-simplex has $f_k = \binom{d+1}{k+1}$.
2. Check it on the regular polytopes of dimension $4$, with face numbers $(24, 96, 96, 24)$, $(120, 720, 1200, 600)$ and $(600, 1200, 720, 120)$.
3. Prove the formula for the $d$-cube and the $d$-simplex by the binomial theorem.
:::

::: exercise exr:cell-cellular-proof {level=3}
This exercise completes @thm:cell-cellular-singular.

1. Let $f \colon X \to Y$ be a cellular map. Show that the isomorphism $H^{\mathrm{CW}}_n \cong H_n$ commutes with the maps induced by $f$. Check each of the four isomorphisms of the proof, for $X$ of any dimension, using part 3 of @lem:cell-skeleta for $H_n(X^{n+1}) \cong H_n(X)$.
2. Show that the cellular complex of a Delta complex, with the cells of its simplices, is its simplicial chain complex of Chapter 6, up to the signs of the generators.
:::

::: exercise exr:cell-antipodal-proof {level=3}
This exercise proves part 1 of @prop:cell-antipodal by cells, by induction on $n$. Give $S^n$ the structure with two cells $e^k_+$ and $e^k_-$ in each dimension $k \le n$, the open upper and lower hemispheres of $S^k \subseteq S^n$. Let $\Phi_\pm(y) = (y, \pm \sqrt{1 - |y|^2})$ on $D^k$.

1. Show that both cells of dimension $k$ are attached by the identity of $S^{k-1}$, so $d(e^k_+) = d(e^k_-)$. Show that $z_k = e^k_+ - e^k_-$ generates the cycles of degree $k$ for $k \ge 1$.
2. Show that the antipodal map $a$ is cellular, and that $a \circ \Phi_+ = \Phi_- \circ (-\mathrm{id}_{D^k})$.
3. Use the induction hypothesis $\deg a = (-1)^k$ on $S^{k-1}$ to show that $a_k(e^k_+) = (-1)^k e^k_-$ and $a_k(e^k_-) = (-1)^k e^k_+$.
4. Deduce that $a$ acts on $z_n$ by $(-1)^{n+1}$, and conclude.
:::

::: exercise exr:cell-lens {level=3}
Let $L$ be the lens space of @prop:cw-lens, of dimension $2 n - 1$.

1. Use part 3 of @prop:cw-lens to show that $d_{2k-1} = 0$ for $2 \le k \le n$. The two hemispheres $u \le 0$ and $u \ge 0$ map onto the $(2k - 2)$-cell, one of them after the rotation $\rho$, and the reflection $u \mapsto -u$ exchanges them.
2. Write the homology of $L(m, r)$, and of the lens space of dimension $5$ with $m = 3$.
3. Show that $L(m, r)$ and $\mathbb{R}P^3$ have the same homology only for $m = 2$, and that $L(m, r)$ is never homotopy equivalent to $S^3$.
:::

::: exercise exr:cell-free-action {level=3}
Let $G$ be a group that acts freely on $S^{2n}$ by homeomorphisms, so that $g(x) \neq x$ for each $g \neq 1$ and each $x$.

1. Show that $g \mapsto \deg g$ is a homomorphism $G \to \{ \pm 1 \}$.
2. Use part 2 of @prop:cell-antipodal to show that this homomorphism is injective. Deduce that $G$ has order $1$ or $2$.
3. If $G$ is finite, the action is a covering space action and the orbit space is a finite CW complex, show that $|G| \le 2$ again by @prop:cell-covering-euler and the orbit space $S^{2n}/G$.
4. Show that each finite cyclic group acts freely on $S^{2n-1}$.
:::

::: exercise exr:cell-hopf1927 {level=4 source=hopf1927}
Hopf's paper of 1927 extends the index sum to vector fields on manifolds of each dimension. This exercise checks one field. Let $n \ge 2$, and let $\sigma \colon S^n \setminus \{ N \} \to \mathbb{R}^n$ be the stereographic projection from the north pole $N$.

1. Let $e$ be a unit vector of $\mathbb{R}^n$. Show that the field $v = (d \sigma)^{-1} e$ on $S^n \setminus \{ N \}$ extends continuously to $S^n$ by $v(N) = 0$, and that $N$ is its only zero.
2. Near $N$ use the chart $w = x / |x|^2$, where $x = \sigma(p)$. Show that the field there points in the direction of $e - 2 (u \cdot e) u$ at the point $w = t u$, with $u \in S^{n-1}$ and $t > 0$ small.
3. Let $g(u) = e - 2 (u \cdot e) u$ on $S^{n-1}$. Show that $g(u) = g(-u)$, that $-e$ has exactly the two preimages $\pm e$, and that $g$ has degree $\pm (1 + (-1)^n)$. Use @eq:cell-symmetric and @prop:cell-antipodal.
4. Conclude that the zero of $v$ has the index $\pm \chi(S^n)$, in line with Hopf's theorem, and compare with @fig:cell-hairy-ball for $n = 2$.
:::

::: exercise exr:cell-whitehead1949 {level=4 source=whitehead1949}
Whitehead named CW complexes after two conditions on a space divided into cells. The closure of each cell meets only finitely many cells, which is *closure finiteness*. A set is closed when it meets each closed cell in a closed set, which is the *weak topology*.

1. Show that a CW complex in the sense of @def:cw-complex has both properties. Use @thm:cw-compact-finite and part 3 of @lem:cw-topology.
2. Let $Y$ be the union of the segments from $0$ to the points $(1, 1/m)$ of $\mathbb{R}^2$ for $m \ge 1$, with the subspace topology of $\mathbb{R}^2$. Divide it into the vertex $0$, the end points and the open segments. Show that it is closure finite. Let $B$ contain the point of the $m$-th segment at the distance $1/m$ from $0$, for each $m$. Show that $B$ meets each closed cell in a closed set, but that $B$ is not closed in $Y$.
3. Divide the disc $D^2$ into the open disc and the points of $S^1$, each a $0$-cell. Show that the weak topology holds and closure finiteness fails. Show that $H_0$ of the union of the $0$-cells is $\mathbb{Z}$, so that @lem:cell-skeleta fails for this division.
:::
