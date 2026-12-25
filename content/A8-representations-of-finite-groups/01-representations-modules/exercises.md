---
title: Exercises
---

::: exercise exr:rgal-cyclic-shift {level=1}
Let $C_4 = \langle g \rangle$ act on $\mathbb{C}^4$ by the cyclic shift $ge_i = e_{i+1}$, with indices $0, 1, 2, 3$ read mod $4$.

1. Write the matrices of $g$, $g^2$ and $g^3$, and their traces.
2. For $\lambda$ with $\lambda^4 = 1$, show that $u_\lambda = \sum_i \lambda^{-i}e_i$ satisfies $gu_\lambda = \lambda u_\lambda$.
3. Deduce that $\mathbb{C}^4$ is a direct sum of four subrepresentations of degree $1$.
:::

::: exercise exr:rgal-determinant {level=1}
Let $\rho$ be a representation of $G$. Show that $g \mapsto \det\rho(g)$ is a linear character. Find it for the plane of the triangle and for the permutation representation of $S_n$ on $k^n$.
:::

::: exercise exr:rgal-regular-c3 {level=1}
Write the three matrices of the regular representation of $C_3 = \{1, g, g^2\}$ in the basis $1, g, g^2$. Show that it is equivalent to the permutation representation of $C_3$ on $\{1, 2, 3\}$ with $g \mapsto (1\ 2\ 3)$.
:::

::: exercise exr:rgal-q8-check {level=1}
Let $I_i$, $J$ and $K$ be the matrices of $i$, $j$ and $k$ in @sec:rgal-examples.

1. Check that $I_i^2 = J^2 = K^2 = -I$, $I_iJ = K$ and $JI_i = -K$.
2. Show that $\pm I, \pm I_i, \pm J, \pm K$ are eight distinct matrices, and that the map from $Q_8$ is a faithful representation.
3. Show that it is irreducible over $\mathbb{C}$.
:::

::: exercise exr:rgal-kernel-image {level=2}
Let $f: V \to W$ be an intertwining map and $U$ a subrepresentation of $V$.

1. Show that $g(v + U) = \rho(g)v + U$ is a well defined representation on $V/U$.
2. Show that $f$ gives an equivalence $V/\ker f \cong \operatorname{im} f$.
3. If $V$ and $W$ are irreducible, show that $f$ is $0$ or an equivalence, without the language of modules.
:::

::: exercise exr:rgal-dual-tensor-hom {level=2}
Let $V$ and $W$ have degrees $n$ and $m$.

1. Show that the trace of $g$ on $\operatorname{Hom}(V, W)$ is $\operatorname{tr}\sigma(g) \cdot \operatorname{tr}\rho(g^{-1})$. Hint: use the basis $E_{ij}$ of the matrices.
2. Find the element of $V^{*} \otimes V$ that $\Phi$ of @prop:rgal-dual-tensor-hom sends to the identity map, and show that it is invariant.
:::

::: exercise exr:rgal-linear-d4-q8 {level=2}
Use @prop:rgal-linear-abelianization to find all linear characters of $D_4$ and of $Q_8$ over $\mathbb{C}$. Show that $D_4' = \{1, r^2\}$ and $Q_8' = \{\pm 1\}$, and that each group has four linear characters.
:::

::: exercise exr:rgal-standard-s4 {level=2}
Show that the standard representation $V_0$ of $S_4$ over $\mathbb{C}$ is irreducible. Hint: for $w \in V_0$ with $w_i \ne w_j$, compute $w - (i\ j)w$. Does the argument work for $S_n$?
:::

::: exercise exr:rgal-tensor-square {level=2}
Let $V$ be a representation over a field with $1 + 1 \ne 0$.

1. Show that $V \otimes V = \mathrm{Sym} \oplus \mathrm{Alt}$ as representations.
2. Show that the trace of $g$ on $\mathrm{Sym}$ is $\tfrac{1}{2}(\operatorname{tr}\rho(g)^2 + \operatorname{tr}\rho(g^2))$, and find the trace on $\mathrm{Alt}$.
3. Check the traces of @sec:rgal-constructions for the plane of the triangle.
:::

::: exercise exr:rgal-lift-s4 {level=2}
Let $N$ be a normal subgroup of $G$.

1. Show that lifting is a bijection from the representations of $G/N$ to the representations of $G$ with $N$ in the kernel, and that it keeps irreducibility.
2. Let $V$ be the lift to $S_4$ of the plane of the triangle by $S_4 \to S_3$. Find the trace of $V$ at $(1\ 2)$, $(1\ 2\ 3)$, $(1\ 2)(3\ 4)$ and $(1\ 2\ 3\ 4)$. Is $V$ faithful?
:::

::: exercise exr:rgal-cube-diagonals {level=2 compute=true}
Write a program that builds the $24$ rotations of the cube from the quarter turn $(x, y, z) \mapsto (-y, x, z)$ and the third turn $(x, y, z) \mapsto (z, x, y)$. For each rotation write the $4 \times 4$ permutation matrix of its action on the diagonals $d_1, \dots, d_4$. Check with @alg:rgal-check-rep that these matrices form a representation, check that they are distinct, and count the traces.
:::

::: exercise exr:rgal-lean-inverse {level=2 lean=true}
Mathlib writes `Representation k G V` for a representation, a monoid homomorphism from `G` to the linear maps of `V`. Prove $\rho(g^{-1})\rho(g) = 1$ with `map_mul`, `inv_mul_cancel` and `map_one`.

```lean
import Mathlib

example {k G V : Type*} [CommRing k] [Group G] [AddCommGroup V] [Module k V]
    (ρ : Representation k G V) (g : G) : ρ g⁻¹ * ρ g = 1 := by
  sorry
```
:::

::: lean exr:rgal-lean-inverse
:::

::: exercise exr:rgal-abelian-closed {level=3}
Let $k$ be an algebraically closed field of any characteristic.

1. Show by induction on $\dim V$ that commuting linear maps of a space $V \ne 0$ of finite dimension have a common eigenvector.
2. Deduce that every irreducible representation of a finite abelian group over $k$ has degree $1$.
3. Show that $g \mapsto \begin{pmatrix} 0 & 1 \\ 1 & 1 \end{pmatrix}$ is an irreducible representation of $C_3$ over $\mathbb{F}_2$ of degree $2$.
:::

::: exercise exr:rgal-p-group {level=3}
Let $G$ be a $p$-group and $k$ a field of characteristic $p$. Let $V \ne 0$ be a representation of $G$ over $k$.

1. Let $v \ne 0$ and let $W$ be the $\mathbb{F}_p$-span of the vectors $gv$. Show that $W$ is a finite set that $G$ permutes.
2. Use A3, @prop:act-fixed-points-mod-p, to show that $V^G \ne 0$.
3. Deduce that the only irreducible representation of $G$ over $k$ is the trivial one.
:::

::: exercise exr:rgal-faithful-cyclic {level=3}
Show that a finite abelian group with a faithful irreducible representation over $\mathbb{C}$ is cyclic. Which cyclic groups have one?
:::

::: exercise exr:rgal-klein-f2 {level=3}
Let $C_2 \times C_2 = \langle a, b \rangle$ and consider its representations of degree $2$ over $\mathbb{F}_2$.

1. Show that the elements $t \ne I$ of $\mathrm{GL}_2(\mathbb{F}_2)$ with $t^2 = I$ are the three matrices $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$, $\begin{pmatrix} 1 & 0 \\ 1 & 1 \end{pmatrix}$ and $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$, and that no two of them commute.
2. Deduce that there are $10$ homomorphisms $C_2 \times C_2 \to \mathrm{GL}_2(\mathbb{F}_2)$.
3. Show that each of the $9$ nontrivial ones keeps exactly one line, which has no invariant complement, and that they fall into $3$ classes up to equivalence.
:::

::: exercise exr:rgal-schur1905 {level=4 source=schur1905}
Schur stated his lemma for matrices. Let $\rho$ and $\sigma$ be irreducible matrix representations of $G$ over $\mathbb{C}$, of degrees $m$ and $n$.

1. Let $P$ be an $n \times m$ matrix with $\sigma(g)P = P\rho(g)$ for all $g$. Show that $P = 0$ or $m = n$ and $P$ is invertible, and that $P = cI$ when $\sigma = \rho$.
2. For any $n \times m$ matrix $X$, show that $P = \sum_g \sigma(g)X\rho(g^{-1})$ satisfies the condition of part 1.
3. Deduce that $\sum_g \sigma(g)_{ij}\rho(g^{-1})_{kl} = 0$ for all $i, j, k, l$ when $\rho$ and $\sigma$ are not equivalent, and that $\sum_g \rho(g)_{ij}\rho(g^{-1})_{kl} = \tfrac{|G|}{m}\delta_{il}\delta_{jk}$.
:::

::: exercise exr:rgal-q8-real {level=4 source=serre1977}
Let $Q_8$ act on the quaternions $\mathbb{H} = \mathbb{R}^4$ by multiplication from the left.

1. Show that this real representation of degree $4$ is irreducible over $\mathbb{R}$.
2. Show that the intertwining maps $\mathbb{H} \to \mathbb{H}$ are the right multiplications $x \mapsto xq$, so that they form a division ring that is not $\mathbb{R}$.
3. Use A6, @prop:artw-rq8, to list the irreducible representations of $Q_8$ over $\mathbb{R}$.
:::
