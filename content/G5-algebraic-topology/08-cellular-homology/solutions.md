---
title: Solutions
---

## Check yourself

::: answer chk:cell-examples
1. The cube has $8$ vertices, $12$ edges and $6$ faces, and $8 - 12 + 6 = 2$.
2. Each letter $a_i$ occurs twice with the exponent $+1$, so $d_2 = 2 a_1 + 2 a_2 + 2 a_3$. The one vertex gives $d_1 = 0$. So $H_1(N_3) = \mathbb{Z}^3 / \langle 2 (a_1 + a_2 + a_3) \rangle$. In the basis $a_1 + a_2 + a_3$, $a_2$, $a_3$ this is $\mathbb{Z}/2 \oplus \mathbb{Z}^2$.
3. For the wedge, $d_1 = 0$ since both $1$-cells are loops, and $d_2 = 0$ since the $2$-cell is attached by a constant map. For the torus, $d_1 = 0$ and $d_2 = a + b - a - b = 0$. Both complexes are $\mathbb{Z} \xleftarrow{0} \mathbb{Z}^2 \xleftarrow{0} \mathbb{Z}$. The spaces are not homotopy equivalent: the wedge has the free group $F_2$ as its fundamental group, which is not abelian, and the torus has $\mathbb{Z}^2$.
:::

::: answer chk:cell-degree
1. By @prop:cell-antipodal the degrees are $(-1)^2 = 1$, $(-1)^3 = -1$ and $(-1)^4 = 1$. The antipodal maps of $S^1$ and $S^3$ are homotopic to the identity, by the rotations $x \mapsto e^{i \pi t} x$. That of $S^2$ is not, since its degree is $-1$.
2. The preimages are $(0, 0, 1)$ and $(0, 0, -1)$. Near the first, $f$ is the identity, with local degree $1$. Near the second, $f$ is the reflection $x_2 \mapsto -x_2$, with local degree $-1$. The sum is $0$, which is $\deg f$, since $f$ misses the open lower hemisphere (part 3 of @thm:cell-degree-properties).
3. If $f$ had no fixed point, then $\deg f = (-1)^3 = -1$ by @prop:cell-antipodal. If $f(x) \neq -x$ for all $x$, then $\deg f = 1$. Neither is $0$.
:::

::: answer chk:cell-cellular
1. The groups $C^{\mathrm{CW}}_k$ are $0$ for $k$ even and $k \ge 2$, and for $k = 1$. Each $d_k$ with $k$ odd ends in such a group, or in $C_0$ only for $k = 1$, where $C_1 = 0$. Each $d_k$ with $k$ even starts in a zero group. So all $d_k$ are $0$.
2. A $1$-cell from $v$ to $w$ has $d_1 = w - v$ by part 2 of @thm:cell-boundary-formula. The simplicial boundary is $\partial [v, w] = w - v$. So the two complexes agree.
3. Here $d_1 = 0$, so $H_1 = \mathbb{Z}^3 / \operatorname{im} d_2$ and $H_2 = \ker d_2$. Both ranks are at most $3$, and both equal $3$ when $d_2 = 0$, as for the wedge of three circles and three spheres.
:::

::: answer chk:cell-computations
1. The complex is $\mathbb{Z} \xleftarrow{0} \mathbb{Z} \xleftarrow{2} \mathbb{Z} \xleftarrow{0} \mathbb{Z} \xleftarrow{2} \mathbb{Z} \xleftarrow{0} \mathbb{Z} \xleftarrow{2} \mathbb{Z}$, from $C_0$ to $C_6$. So $H_*(\mathbb{R}P^6) = \mathbb{Z}, \mathbb{Z}/2, 0, \mathbb{Z}/2, 0, \mathbb{Z}/2, 0$.
2. For $a a b b$, $d_2 = 2 a + 2 b$, and $H_1 = \mathbb{Z}^2 / \langle 2 (a + b) \rangle \cong \mathbb{Z} \oplus \mathbb{Z}/2$, with the basis $a + b$, $b$. For $a b a b^{-1}$, $d_2 = 2 a$ and $H_1 = \mathbb{Z}/2 \oplus \mathbb{Z}$. The groups agree, as they must for the same surface.
3. The product has one cell of dimension $0$, two of dimension $1$, one of dimension $2$, one of dimension $3$, two of dimension $4$ and one of dimension $5$. Each boundary between neighbouring dimensions removes a factor $e^1$, and the reflection in that coordinate cancels the two local degrees. The other boundaries come from constant maps. So $H_* = \mathbb{Z}, \mathbb{Z}^2, \mathbb{Z}, \mathbb{Z}, \mathbb{Z}^2, \mathbb{Z}$.
:::

::: answer chk:cell-euler
1. The product of the structures $e^0 \cup e^1$, $e^0 \cup e^1$ and $e^0 \cup e^2$ has the counts $1, 2, 2, 2, 1$ in the dimensions $0$ to $4$, so $\chi = 1 - 2 + 2 - 2 + 1 = 0$. All boundaries are $0$, so the Betti numbers are the same counts, with the same sum.
2. Let $P$ and $H$ be the numbers of pentagons and hexagons. Then $F = P + H$, $2 E = 5 P + 6 H$ and $3 V = 5 P + 6 H$. So $V - E + F = (5 P + 6 H) (\frac{1}{3} - \frac{1}{2}) + P + H = \frac{P}{6}$. Euler's formula gives $P = 12$.
3. No to both. A covering with $k$ sheets would give $\chi(N_2) = 0 = k \cdot 1$ in the first case and $\chi(N_3) = -1 = k \cdot 0$ in the second.
:::

::: answer chk:cell-approximation
1. The rotation by $\theta$ is cellular exactly when it fixes the vertex $1$, that is, when $\theta$ is a multiple of $2 \pi$. Each map $z \mapsto z^k$ fixes $1$, and the $1$-skeleton is all of $S^1$, so all of them are cellular.
2. The chain map $f_1$ is multiplication by an integer $m$ on $C^{\mathrm{CW}}_1 = \mathbb{Z}$. Since $H_1 = \mathbb{Z} / 2 \mathbb{Z}$ is a quotient of $C_1$, $f_*$ on $H_1$ is multiplication by $m$ modulo $2$.
3. Give $S^1$ and $S^2$ the structures with one vertex. A cellular map $S^1 \to S^2$ sends $S^1$ into the $1$-skeleton of $S^2$, which is the vertex. By @thm:cell-approximation each map is homotopic to such a constant map.
:::

## Exercises

::: solution exr:cell-power-map
1. The point $1$ has the $k$ preimages $e^{2 \pi i j / k}$. Near each, $f_k$ is a homeomorphism onto an arc round $1$ that keeps the direction, so each local degree is $1$, and $\deg f_k = k$.
2. On the circle $z^{-1} = \bar{z}$, so $z^k = \bar{z}^{-k} = f_{-k}(r(z))$. Thus $\deg f_k = \deg f_{-k} \cdot \deg r = (-k)(-1) = k$, by parts 1 and 6 of @thm:cell-degree-properties.
3. The map $f_0$ is constant, so it is not onto and has degree $0$. By part 5 of @thm:cell-degree-properties, $\deg S f_k = k$ for every $k$.
:::

::: solution exr:cell-platonic
1. Each edge lies on two faces and joins two vertices. Each face has $p$ edges, and each vertex lies on $q$ edges. Counting the pairs (edge, face) and (edge, vertex) gives $2 E = p F$ and $2 E = q V$.
2. Substitute $V = 2 E / q$ and $F = 2 E / p$ in $V - E + F = 2$ and divide by $2 E$.
3. Since $\frac{1}{E} > 0$, we need $\frac{1}{p} + \frac{1}{q} > \frac{1}{2}$, that is, $(p - 2)(q - 2) < 4$. With $p, q \ge 3$ the solutions are $(3, 3)$, $(3, 4)$, $(4, 3)$, $(3, 5)$ and $(5, 3)$. They give $E = 6, 12, 12, 30, 30$, and then $(V, F) = (4, 4)$, $(6, 8)$, $(8, 6)$, $(12, 20)$ and $(20, 12)$. These are the tetrahedron, octahedron, cube, icosahedron and dodecahedron of @fig:cell-polyhedra.
:::

::: solution exr:cell-s2-s1
1. The $1$-cell $e^0 \times e^1$ is a loop at the one vertex, so $d_1 = 0$. The $2$-cell $e^2 \times e^0$ is attached by a constant map, so $d_2 = 0$.
2. The $3$-cell $e^2 \times e^1$ can meet only $e^2 \times e^0$. A point of this open cell has the two preimages $(x, \pm 1)$ in $\partial (D^2 \times D^1)$. The reflection $t \mapsto -t$ swaps them, has degree $-1$ and does not change the attaching map. By @eq:cell-symmetric the local degrees cancel, and $d_3 = 0$.
3. All boundaries are $0$, so $H_k(S^2 \times S^1) \cong \mathbb{Z}$ for $k = 0, 1, 2, 3$, and $\chi = 1 - 1 + 1 - 1 = 0$.
:::

::: solution exr:cell-moore
1. The complex is $\mathbb{Z} \xleftarrow{0} \mathbb{Z} \xleftarrow{k} \mathbb{Z}$, since the attaching map has degree $k$ on the circle. So $H_0 = \mathbb{Z}$, $H_1 = \mathbb{Z}/k$ and $H_2 = 0$.
2. For $k = 1$ the attaching map is a homeomorphism, and $X_1 \cong D^2$ is contractible. For $k = 2$ it is the map $z \mapsto z^2$ of @prop:cw-projective, and $X_2 \cong \mathbb{R}P^2$. For $k \ge 2$, $H_1 \ne 0$, so $X_k$ is not contractible. For $k \ne 2$, $H_1 \not\cong \mathbb{Z}/2$, so $X_k \not\cong \mathbb{R}P^2$.
3. $\chi(X_k) = 1 - 1 + 1 = 1$ for every $k$. The group $H_1 = \mathbb{Z}/k$ has $k$ elements, so it determines $k$.
:::

::: solution exr:cell-rp3
1. By @prop:cell-rpn the complex is $\mathbb{Z} \xleftarrow{0} \mathbb{Z} \xleftarrow{2} \mathbb{Z} \xleftarrow{0} \mathbb{Z}$, and $H_* = \mathbb{Z}, \mathbb{Z}/2, 0, \mathbb{Z}$. The lens space with $m = 2$ and $n = 2$ is $\mathbb{R}P^3$, and @sec:cell-computations gives the same list.
2. Let $q \colon \mathbb{R}P^3 \to \mathbb{R}P^3 / \mathbb{R}P^2$. Since $d_3 = 0$ and $H_3(\mathbb{R}P^2) = 0$, the map $j_3$ is an isomorphism, and $q_*$ maps $H_3(\mathbb{R}P^3)$ isomorphically onto $H_3$ of the quotient sphere. So $\deg p = \pm \deg (q \circ p)$. The map $q \circ p$ satisfies $q \circ p \circ a = q \circ p$. A point of the open $3$-cell has the two preimages $\pm x$, and the local degree at $x$ is some $\varepsilon = \pm 1$. On $S^3$ the antipodal map has degree $1$, so by @eq:cell-symmetric both local degrees are $\varepsilon$, and $\deg (q \circ p) = 2 \varepsilon$.
3. On $S^2$ the antipodal map has degree $-1$, so the two local degrees are $\varepsilon$ and $-\varepsilon$, and the sum is $0$. This is the boundary $d_3 = 0$ of @fig:cell-rpn-boundary.
:::

::: solution exr:cell-cpn-euler
1. There is one cell in each dimension $0, 2, \ldots, 2 n$, so $\chi = n + 1$. By @prop:cell-cpn the Betti numbers are $1$ in these dimensions and $0$ otherwise, with the same sum.
2. $H_k$ is a quotient of $\ker d_k$, which is a subgroup of $\mathbb{Z}^{c_k}$. So $b_k \le \operatorname{rank} \ker d_k \le c_k$. For $\mathbb{C}P^n$ the total number of cells is at least $\sum_k b_k = n + 1$.
3. For $n \ge 1$, $H_0 \ne 0$ and $H_1 \ne 0$, so $c_0 \ge 1$ and $c_1 \ge 1$. For $\mathbb{R}P^2$, $H_1 = \mathbb{Z}/2$ is a quotient of a subgroup of $\mathbb{Z}^{c_1}$ by a nonzero image of $d_2$, so also $c_2 \ge 1$. A structure on $\mathbb{R}P^2$ needs at least three cells, and the standard one has three.
:::

::: solution exr:cell-even-sphere-fields
1. If $f$ has no fixed point, then $\deg f = (-1)^{n+1} = -1$, by part 2 of @prop:cell-antipodal. If $f(x) \ne -x$ for all $x$, then $\deg f = 1$, by part 3. Both cannot hold, so $f$ has a point with $f(x) = x$ or $f(x) = -x$.
2. If $v$ were a tangent field with no zero, then $f(x) = v(x) / |v(x)|$ is orthogonal to $x$, so $f(x) \ne \pm x$ for all $x$. This contradicts part 1.
3. The antipodal map has no fixed point, and the identity has no point with $f(x) = -x$.
:::

::: solution exr:cell-covering-euler
1. $\chi(\mathbb{R}P^{2n}) = 1$, since there is one cell in each dimension $0$ to $2 n$, and $\chi(S^{2n}) = 2 = 2 \cdot 1$, as @prop:cell-covering-euler predicts for the covering with two sheets. If $\mathbb{R}P^{2n}$ covers a finite complex $Y$ with $k$ sheets, then $1 = k \chi(Y)$, so $k = 1$.
2. @prop:cell-covering-euler gives $\chi(M_g) = k \chi(N_h)$, that is, $2 - 2 g = k (2 - h)$. For $k = 2$ this is $2 - 2 g = 4 - 2 h$, so $g = h - 1$. For $h = 2$ it reads $2 - 2 g = 0$, so $g = 1$, and it gives no condition on $k$.
3. By @prop:pres-schreier-index the rank is $3 (2 - 1) + 1 = 4$. One Schreier graph has the vertices $0, 1, 2$, the edges $a$ from $i$ to $i + 1$ modulo $3$, and a loop $b$ at each vertex. It has $3$ vertices and $6$ edges, and $1 - \chi = 1 - (3 - 6) = 4$.
:::

::: solution exr:cell-surface-degree
1. The vertex $(1, 1)$ is fixed, and the $1$-skeleton $S^1 \times \{ 1 \} \cup \{ 1 \} \times S^1$ goes into itself.
2. Let $\Phi(s, t) = (e^{2 \pi i s}, e^{2 \pi i t})$ on the square $[0, 1]^2$, and let $q$ collapse the $1$-skeleton. Take $k, l \ne 0$. A point $\Phi(s_0, t_0)$ of the open cell has the $|k l|$ preimages $(s, t)$ in the open square with $k s \equiv s_0$ and $l t \equiv t_0$ modulo $1$. Near each, $q \circ f$ is the linear map $(s, t) \mapsto (k s, l t)$ in these coordinates. Its local degree is the sign of $k l$, since a positive scaling is homotopic to the identity and a reflection has degree $-1$. So $f_2(e) = |k l| \operatorname{sign}(k l) \, e = k l \, e$. If $k$ or $l$ is $0$, then $f$ maps $T^2$ into the $1$-skeleton, and $f_2 = 0$. Since $j_2 [T^2] = e$ on both sides and $j_2$ commutes with $f$, $f_* [T^2] = k l [T^2]$.
3. The map $(z, w) \mapsto (z^d, w)$ has degree $d$. A map $S^2 \to T^2$ has degree $0$ by the lift to $\mathbb{R}^2$ in @sec:cell-degree.
:::

::: solution exr:cell-lean-rank-nullity
The first statement is `LinearMap.finrank_range_add_finrank_ker` in Mathlib. For the second, `Submodule.finrank_quotient_add_finrank` gives $\dim (W / \operatorname{im} f) + \dim \operatorname{im} f = \dim W$. The two equations of natural numbers become one equation of integers, and `omega` solves it.

```lean
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

open Module

example {V W : Type*} [AddCommGroup V] [Module ℚ V] [AddCommGroup W] [Module ℚ W]
    [FiniteDimensional ℚ V] (f : V →ₗ[ℚ] W) :
    finrank ℚ (LinearMap.range f) + finrank ℚ (LinearMap.ker f) = finrank ℚ V := by
  exact LinearMap.finrank_range_add_finrank_ker f

example {V W : Type*} [AddCommGroup V] [Module ℚ V] [AddCommGroup W] [Module ℚ W]
    [FiniteDimensional ℚ V] [FiniteDimensional ℚ W] (f : V →ₗ[ℚ] W) :
    (finrank ℚ W : ℤ) - finrank ℚ V =
      (finrank ℚ (W ⧸ LinearMap.range f) : ℤ) - finrank ℚ (LinearMap.ker f) := by
  have h1 := LinearMap.finrank_range_add_finrank_ker f
  have h2 := Submodule.finrank_quotient_add_finrank (LinearMap.range f)
  omega
```

The second form is the cokernel minus the kernel. Summed over the degrees with alternating signs, it is the step from cells to Betti numbers. Mathlib defines `HomologicalComplex.eulerChar`, the alternating sum of the dimensions of the chains, and `HomologicalComplex.homologyEulerChar`, the alternating sum of the dimensions of the homology. Their equality is the new step.
:::

::: solution exr:cell-compute-projective
1. The test `Example` in `cellular_test.go` prints the homology of $\mathbb{R}P^1$ to $\mathbb{R}P^{10}$ and of $\mathbb{C}P^1$ to $\mathbb{C}P^3$. For instance $\mathbb{R}P^{10}$ gives $\mathbb{Z}$, five times $\mathbb{Z}/2$ in the odd degrees, and $0$ in the even degrees from $2$ to $10$. The boundary matrices are $(0)$ and $(2)$ in turn for $\mathbb{R}P^n$, and empty for $\mathbb{C}P^n$.
2. The cells give $\sum_{k=0}^{n} (-1)^k$, which is $1$ for $n$ even and $0$ for $n$ odd. The Betti numbers are $b_0 = 1$, and $b_n = 1$ for $n$ odd, with the same sums.
3. The program gives $\mathbb{Z}$, $\mathbb{Z}/2 \oplus \mathbb{Z}/2$, $\mathbb{Z}/2$, $\mathbb{Z}/2$, $0$. All groups above degree $0$ are finite, so $b_0 = 1$ and the other Betti numbers are $0$, as for a point. The cells of a product multiply, so $\chi(X \times Y) = \chi(X) \chi(Y)$, which is $1 \cdot 1$ here.
:::

::: solution exr:cell-compute-polytopes
1. A short loop over the face numbers gives $2$ for the Platonic solids, and $1 + (-1)^{d-1}$ for the $d$-simplex, the $d$-cube and the cross-polytope, with $f_k = 2^{k+1} \binom{d}{k+1}$ for the cross-polytope. The test `TestPolyhedra` checks the solids and the $4$-cube.
2. $24 - 96 + 96 - 24 = 0$, $120 - 720 + 1200 - 600 = 0$ and $600 - 1200 + 720 - 120 = 0$, as $\chi(S^3) = 0$.
3. For the cube, $\sum_{k=0}^{d} (-1)^k 2^{d-k} \binom{d}{k} = (2 - 1)^d = 1$, and the term $k = d$ is $(-1)^d$. So the sum up to $d - 1$ is $1 - (-1)^d = 1 + (-1)^{d-1}$. For the simplex, put $j = k + 1$. Then $\sum_{j=1}^{d} (-1)^{j-1} \binom{d+1}{j} = 1 + (-1)^{d+1}$, since the full alternating sum over $0 \le j \le d + 1$ is $(1 - 1)^{d+1} = 0$.
:::

::: solution exr:cell-cellular-proof
1. The proof uses $H_n(X^{n-1}) = 0$, $H_{n-1}(X^{n-2}) = 0$ and $H_n(X^{n+1}) \cong H_n(X)$. The first two are part 2 of @lem:cell-skeleta, which uses only finite skeleta. The third is part 3, whose proof covers the infinite case by compactness: each chain lies in a finite skeleton. A cellular map $f$ maps each pair $(X^k, X^{k-1})$ to $(Y^k, Y^{k-1})$ and each $X^k$ to $Y^k$. The maps $j_n$ and $\partial_{n+1}$ and the inclusions $X^{n+1} \to X$ are natural for such maps, by @thm:exc-long-exact. So $f_*$ commutes with each of the four isomorphisms of the proof, and the composite isomorphism $H^{\mathrm{CW}}_n(X) \cong H_n(X)$ commutes with $f$.
2. Let $e_\alpha$ be the cell of an $n$-simplex $\sigma \colon \Delta^n \to X$, and choose $\iota_n$ as the class of the identity simplex of $\Delta^n$ in $H_n(\Delta^n, \partial \Delta^n)$. Then $\partial \iota_n = \sum_i (-1)^i \delta_i$, and by the proof of @thm:cell-boundary-formula, $d_n(e_\alpha)$ corresponds to the class of $\sum_i (-1)^i \sigma \circ \delta_i$. Each $\sigma \circ \delta_i$ is the characteristic map of a face. So $d_n(e_\alpha) = \sum_i (-1)^i e_{\sigma \delta_i}$, which is the simplicial boundary.
:::

::: solution exr:cell-antipodal-proof
1. $\Phi_\pm$ restricted to $S^{k-1} = \partial D^k$ is $y \mapsto (y, 0)$, the identity of $S^{k-1}$. So $d(e^k_+) = d(e^k_-)$, and $z_k$ is a cycle. For $k \ge 2$ the cycle $z_{k-1} = d(e^k_+)$ is not $0$. For $k = 1$, $d(e^1_\pm) = (1, 0) - (-1, 0) \ne 0$. So $\ker d_k = \mathbb{Z} z_k$.
2. $a$ maps $S^k$ to itself for each $k$, so it is cellular. And $a(\Phi_+(y)) = (-y, -\sqrt{1 - |y|^2}) = \Phi_-(-y)$.
3. The map $-\mathrm{id}$ of $(D^k, S^{k-1})$ acts on $H_k(D^k, S^{k-1}) \cong \tilde{H}_{k-1}(S^{k-1})$ as the antipodal map of $S^{k-1}$. By the induction hypothesis it is multiplication by $(-1)^k$. For $k = 1$ it swaps the two points of $S^0$ and acts by $-1$ on $\tilde{H}_0(S^0)$. So $a_k(e^k_+) = (-1)^k e^k_-$, and in the same way $a_k(e^k_-) = (-1)^k e^k_+$.
4. $a_n(z_n) = (-1)^n (e^n_- - e^n_+) = (-1)^{n+1} z_n$. Since $H_n(S^n) \cong \ker d_n = \mathbb{Z} z_n$ and the isomorphism commutes with the cellular map $a$, $\deg a = (-1)^{n+1}$.
:::

::: solution exr:cell-lens
1. Let $f$ be the attaching map of the $(2k - 1)$-cell, followed by the collapse onto the $(2k - 2)$-cell. By part 3 of @prop:cw-lens, $f(x, u) = q \Phi_k(x)$ for $u \le 0$ and $f(x, u) = q \Phi_k(\rho(x))$ for $u \ge 0$. Let $g(x, u) = (\rho(x), -u)$. Then $f = f \circ g$ near each point of the upper hemisphere. A point of the open cell has one preimage $p$ with $u < 0$ and one preimage $g^{-1}(p)$ with $u > 0$. The argument of @eq:cell-symmetric only uses $f = f \circ g$ near the point, so the two local degrees differ by the factor $\deg g$. Here $\rho$ is complex linear and so homotopic to the identity, and $u \mapsto -u$ is a reflection. So $\deg g = -1$, and $d_{2k-1} = 0$.
2. $H_*(L(m, r)) = \mathbb{Z}, \mathbb{Z}/m, 0, \mathbb{Z}$. For dimension $5$ and $m = 3$, $H_* = \mathbb{Z}, \mathbb{Z}/3, 0, \mathbb{Z}/3, 0, \mathbb{Z}$.
3. $H_1(L(m, r)) = \mathbb{Z}/m$ and $H_1(\mathbb{R}P^3) = \mathbb{Z}/2$, so they agree only for $m = 2$. Since $m \ge 2$, $H_1 \neq 0 = H_1(S^3)$.
:::

::: solution exr:cell-free-action
1. Each $g$ is a homeomorphism, so $\deg g = \pm 1$, and $\deg (g h) = \deg g \deg h$ by part 1 of @thm:cell-degree-properties.
2. For $g \ne 1$ the map $g$ has no fixed point, so $\deg g = (-1)^{2n+1} = -1$. So the kernel is trivial, and $G$ embeds in $\{ \pm 1 \}$.
3. The orbit map is a covering with $|G|$ sheets. So $2 = \chi(S^{2n}) = |G| \, \chi(S^{2n}/G)$, and $|G|$ divides $2$.
4. $\mathbb{Z}/m$ acts on $S^{2n-1} \subseteq \mathbb{C}^n$ by $z \mapsto e^{2 \pi i j / m} z$. For $j \not\equiv 0$ this has no fixed point, since $e^{2 \pi i j / m} z = z$ forces $z = 0$.
:::

::: solution exr:cell-hopf1927
1. The inverse projection $\sigma^{-1}$ is conformal with the factor $2 / (1 + |x|^2)$. So $|v| = 2 / (1 + |x|^2)$, which tends to $0$ as the point tends to $N$, that is, as $|x| \to \infty$. Away from $N$, $d \sigma^{-1}$ is injective, so $v \ne 0$.
2. The chart $w = x / |x|^2$ is the stereographic projection from the south pole, and it sends $N$ to $w = 0$. Its derivative at $x$ sends $e$ to $(|x|^2 e - 2 (x \cdot e) x) / |x|^4 = |x|^{-2} (e - 2 (u \cdot e) u)$, with $u = x / |x| = w / |w|$.
3. $g(-u) = g(u)$ is clear. If $g(u) = -e$, then $(u \cdot e) u = e$, so $u = \pm e$, and $g(\pm e) = -e$. Near $e$, write $u = e + h$ with $h \perp e$. Then $g(u) = -e - 2 h + O(|h|^2)$, so $g$ is a local homeomorphism there, with local degree $\varepsilon = \pm 1$. The antipodal map of $S^{n-1}$ has degree $(-1)^n$, so @eq:cell-symmetric gives $\deg g = \varepsilon (1 + (-1)^n)$.
4. The index is the degree of the direction of $v$ on a small sphere round the zero, which is $\pm \deg g = \pm (1 + (-1)^n) = \pm \chi(S^n)$. For $n = 2$, in complex notation, $e - 2 (u \cdot e) u = 1 - (u + \bar{u}) u = -u^2$, the field $-w^2$ of @fig:cell-hairy-ball, and the index is $2$.
:::

::: solution exr:cell-whitehead1949
1. The closure of a cell is the compact set $\Phi_\alpha(D^n)$, which meets finitely many cells by @thm:cw-compact-finite. If $F$ meets each closed cell in a closed set, then each $\Phi_\alpha^{-1}(F)$ is closed, so $F$ is closed by part 3 of @lem:cw-topology.
2. Each closed segment meets three cells: itself, its end point and $0$. The set $B$ meets each closed segment in one point and each vertex in at most one point, so these intersections are closed. But the points of $B$ tend to $0 \notin B$, so $B$ is not closed in $Y$.
3. The closed cells are the points of $S^1$ and the whole disc $D^2$. A set that meets $D^2$ in a closed set is closed, so the weak topology holds. The closure of the open disc meets all the uncountably many $0$-cells, so closure finiteness fails. The union of the $0$-cells is the circle, which is path connected, so its $H_0$ is $\mathbb{Z}$ and not free on the $0$-cells. Part 1 of @lem:cell-skeleta fails for $k = 0$.
:::
