---
title: Exercises
---

::: exercise exr:lgp-so4-dimension {level=1}
Write down a basis of $\mathfrak{so}(4)$, the skew-symmetric $4 \times 4$ matrices, and conclude that $\dim SO(4) = 6$. Find the dimensions of $U(2)$ and of $SL(2, \mathbb{C})$ as real Lie groups. Which of the three groups are compact?
:::

::: exercise exr:lgp-so3-commutator {level=1}
Let $\mathbf{a} = (1, 2, 0)$ and $\mathbf{b} = (0, 1, -1)$. Compute $\hat{\mathbf{a}}\hat{\mathbf{b}} - \hat{\mathbf{b}}\hat{\mathbf{a}}$ as a product of matrices, and check that it is $\widehat{\mathbf{a} \times \mathbf{b}}$.
:::

::: exercise exr:lgp-rotation-exp {level=1}
Compute $e^{tJ}$ for $J = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ from the series, using $J^2 = -I$. Show that $t \mapsto e^{tJ}$ is a one-parameter subgroup of $SO(2)$ with kernel $2\pi\mathbb{Z}$.
:::

::: exercise exr:lgp-gl-bracket {level=2}
On $\mathrm{GL}_2(\mathbb{R})$ use the four entries as coordinates. For $A = E_{12}$ and $B = E_{21}$, write the fields $A^L(g) = gA$ and $B^L(g) = gB$ in coordinates, compute $[A^L, B^L]$ with @prop:vff-bracket-coordinates, and check that it is $(AB - BA)^L$. Then do the same for the right-invariant fields $A^R(g) = Ag$ and $B^R(g) = Bg$, and find the sign.
:::

::: exercise exr:lgp-log-rotation {level=2}
Let $R \in SO(3)$ with $\operatorname{tr} R \ne -1$, and $R \ne I$.

1. Show that $R = R(\mathbf{n}, \theta)$ with $0 < \theta < \pi$, where $\cos\theta = \frac{1}{2}(\operatorname{tr} R - 1)$ and $\hat{\mathbf{n}} = (R - R^{\mathsf{T}})/(2\sin\theta)$. Use @eq:lgp-rodrigues.
2. Find $\theta$ and $\mathbf{n}$ for the matrix that permutes the axes cyclically, $e_1 \mapsto e_2 \mapsto e_3 \mapsto e_1$.
:::

::: exercise exr:lgp-det-diagonal {level=2}
Prove @eq:lgp-det-exp without @thm:lgp-homomorphism for a diagonalizable $A = P D P^{-1}$, with $D$ diagonal over $\mathbb{C}$. Then extend it to all $A$, using that the diagonalizable matrices are dense in $M(n, \mathbb{C})$ and that both sides are continuous.
:::

::: exercise exr:lgp-unitary-sphere {level=2}
The group $U(n)$ acts on the unit sphere $S^{2n - 1} \subset \mathbb{C}^n$ by $A \cdot z = Az$.

1. Show that the action is transitive and that the stabilizer of $e_n$ is a copy of $U(n - 1)$.
2. Check $\dim U(n) - \dim U(n - 1) = 2n - 1$.
3. For $n = 2$, show that $SU(2)$ already acts transitively on $S^3$ with trivial stabilizers, and compare with @eq:lgp-su2.
:::

::: exercise exr:lgp-section {level=2}
Let $V_I = \{ A \in SO(3) : \operatorname{tr} A > -1 \}$.

1. With @eq:lgp-rotation-matrix, show that $\operatorname{tr} R_q = 4a^2 - 1$ for $q = a + bi + cj + dk$, and that $R_{32} - R_{23} = 4ab$, $R_{13} - R_{31} = 4ac$, $R_{21} - R_{12} = 4ad$.
2. Conclude that $s(A) = a + bi + cj + dk$ with $a = \frac{1}{2}\sqrt{1 + \operatorname{tr} A}$ and $(b, c, d) = (A_{32} - A_{23}, A_{13} - A_{31}, A_{21} - A_{12})/(4a)$ is a continuous map $V_I \to S^3$ with $R \circ s$ the identity, as used before @lem:lgp-lifting.
3. Show that $R^{-1}(V_I)$ is the set of the unit quaternions with real part $\ne 0$, and that it is the disjoint union of $s(V_I)$ and $-s(V_I)$.
:::

::: exercise exr:lgp-right-invariant {level=3}
In the affine group with @eq:lgp-affine, find the right-invariant fields $v^R(g) = d(R_g)_e v$ for $v_1 = \partial/\partial a$ and $v_2 = \partial/\partial b$ at $(1, 0)$, where $R_g(h) = hg$. Compute their bracket and compare it with $[E_1, E_2] = E_2$ of @sec:lgp-lie-algebra. Then show for any Lie group that the inversion $\iota(g) = g^{-1}$ carries $v^L$ to $-v^R$, and conclude that $[v^R, w^R] = -[v, w]^R$.
:::

::: exercise exr:lgp-gl2-not-onto {level=3}
1. Show that $-I$ is an exponential in $\mathrm{GL}_2(\mathbb{R})$, although it is not the exponential of any real $2 \times 2$ matrix with a real eigenvalue.
2. Let $g = \begin{pmatrix} -1 & 1 \\ 0 & -1 \end{pmatrix}$. Show that if $e^X = g$, then $X$ commutes with $g$, and so $X = aI + bE$ with $E$ of @eq:lgp-sl2-brackets.
3. Conclude that $g$ is not the exponential of any real matrix, although $\det g = 1$.
:::

::: exercise exr:lgp-so4 {level=3}
Identify $\mathbb{R}^4$ with $\mathbb{H}$, and for unit quaternions $p$ and $q$ let $F_{(p, q)}(x) = p x \bar{q}$.

1. Show that $(p, q) \mapsto F_{(p, q)}$ is a Lie group homomorphism $S^3 \times S^3 \to SO(4)$.
2. Find its kernel.
3. Show that its derivative at $(1, 1)$ is an isomorphism $\mathfrak{su}(2) \oplus \mathfrak{su}(2) \to \mathfrak{so}(4)$. Use $\dim SO(4) = 6$.
:::

::: exercise exr:lgp-closed-real {level=3}
Let $H$ be a closed subgroup of $(\mathbb{R}, +)$.

1. Show that $\{ x : tx \in H \text{ for all } t \}$ is $\{0\}$ or $\mathbb{R}$, as @eq:lgp-closed-algebra suggests.
2. In the first case, show as in Step 2 of the proof of @thm:lgp-closed-subgroup that $H \cap (-\varepsilon, \varepsilon) = \{0\}$ for some $\varepsilon > 0$, and conclude that $H = c\mathbb{Z}$ for some $c \ge 0$.
3. Deduce that the closed subgroups of $S^1$ are $S^1$ and the finite cyclic groups.
:::

::: exercise exr:lgp-lie1888 {level=4 source=lie1888}
Lie studied groups of transformations through their infinitesimal generators [@lie1888]. Let $SL(2, \mathbb{R})$ act on the line, where it is defined, by $x \mapsto \frac{ax + b}{cx + d}$.

1. Show that the generators of the one-parameter subgroups $e^{tE}$, $e^{tH}$ and $e^{tF}$ are $\partial/\partial x$, $2x \, \partial/\partial x$ and $-x^2 \, \partial/\partial x$.
2. Compute their brackets and compare with @eq:lgp-sl2-brackets. Explain the sign with @sec:lgp-actions.
3. Lie proved that a finite-dimensional Lie algebra of fields on the line is locally of dimension at most $3$. Show that $\partial/\partial x$, $x\,\partial/\partial x$, $x^2\,\partial/\partial x$ and $x^3\,\partial/\partial x$ span a space that is not closed under the bracket.
:::

::: exercise exr:lgp-vonneumann1929 {level=4 source=vonneumann1929}
Von Neumann showed that each closed group of matrices is a Lie group [@vonneumann1929]. A step of his method is that continuous one-parameter groups of matrices are exponentials.

1. Let $\gamma \colon \mathbb{R} \to \mathrm{GL}_n(\mathbb{R})$ be a continuous homomorphism. Show that $\gamma(t)$ lies in the domain of $\log$ for small $t$.
2. Show that $\log\gamma(t/2) = \frac{1}{2}\log\gamma(t)$ for small $t$, and then $\log\gamma(rt) = r \log\gamma(t)$ for dyadic rationals $r \in [0, 1]$.
3. Conclude that $\gamma(t) = e^{tA}$ for some $A$, and so $\gamma$ is smooth.
:::

::: exercise exr:lgp-hamilton1844 {level=4 source=hamilton1844}
Hamilton found the quaternions in 1843 [@hamilton1844].

1. Show that $q \bar{q} = |q|^2$ and that $q^{-1} = \bar{q}/|q|^2$ for $q \ne 0$, so that $\mathbb{H}$ is a division algebra.
2. Derive Euler's identity for the product of two sums of four squares from $|pq| = |p| \, |q|$.
3. Show that a quaternion $q$ with $q^2 = -1$ is a pure unit quaternion, and so the square roots of $-1$ form a sphere $S^2$.
:::

::: exercise exr:lgp-rodrigues1840 {level=4 source=rodrigues1840}
Rodrigues found the composition of rotations in terms of half-angles [@rodrigues1840]. For $R(\mathbf{n}, \theta)$ with $|\theta| < \pi$, let $\boldsymbol{\rho} = \tan\frac{\theta}{2} \, \mathbf{n}$.

1. Show that $q = \cos\frac{\theta}{2}(1 + \boldsymbol{\rho})$ is a unit quaternion with $R_q = R(\mathbf{n}, \theta)$.
2. For two rotations with vectors $\boldsymbol{\rho}_1$ and $\boldsymbol{\rho}_2$, show with @eq:lgp-pure-product that the composite $R_2 R_1$ has the vector
$$ \boldsymbol{\rho} = \frac{\boldsymbol{\rho}_1 + \boldsymbol{\rho}_2 + \boldsymbol{\rho}_2 \times \boldsymbol{\rho}_1}{1 - \boldsymbol{\rho}_1 \cdot \boldsymbol{\rho}_2} , $$
when $\boldsymbol{\rho}_1 \cdot \boldsymbol{\rho}_2 \ne 1$.
3. Compose the rotations by $\pi/2$ about $e_1$ and then about $e_2$.
:::

::: exercise exr:lgp-compute {level=2 compute=true}
Use `Exp`, `Rodrigues`, `RotationOf` and `Det` of the package `examples/G4/liegroup`.

1. For $\mathbf{w} = (1, 2, 2)$ compute `Exp` of $\hat{\mathbf{w}}$ and compare with `Rodrigues`. Then do the same for $t\mathbf{w}$ with $t = 10, 100, 1000$, and report how the error grows.
2. For the matrix $\begin{pmatrix} i & 0 \\ 0 & -i \end{pmatrix} \in \mathfrak{su}(2)$, written as a real $4 \times 4$ matrix, compute `Exp` of $t$ times it, and find the least $t > 0$ with the value $-I$ and the least with $I$.
3. Check $\det e^A = e^{\operatorname{tr} A}$ for a random $5 \times 5$ matrix with entries in $[-2, 2]$, and check that `RotationOf` gives the same matrix for $q$ and $-q$.
:::

::: exercise exr:lgp-lean {level=2 lean=true}
In Mathlib the unit circle `Circle` is a Lie group, an instance of `LieGroup (𝓡 1) ω Circle`, where `ω` asks for analytic operations. Prove the three statements below: the instance itself, that the inversion is analytic, and that each left translation is analytic. Use `contMDiff_inv` and `ContMDiff.mul`.

```lean
import Mathlib.Geometry.Manifold.Instances.Sphere
open scoped Manifold ContDiff

example : LieGroup (𝓡 1) ω Circle := by
  sorry

example : ContMDiff (𝓡 1) (𝓡 1) ω (fun z : Circle => z⁻¹) := by
  sorry

example (w : Circle) : ContMDiff (𝓡 1) (𝓡 1) ω (fun z : Circle => w * z) := by
  sorry
```
:::
