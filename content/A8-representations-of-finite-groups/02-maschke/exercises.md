---
title: Exercises
---

::: exercise exr:msk-swap-average {level=1}
Let $C_2 = \{1, s\}$ act on $\mathbb{R}^2$ by the swap $s(x, y) = (y, x)$, and let $W$ be the line of $(1, 1)$.

1. Find the projection $\pi$ onto $W$ along the line of $(1, 2)$.
2. Compute $\bar{\pi} = \frac{1}{2}(\pi + s\pi s)$, and check that its kernel is the line of $(1, -1)$.
:::

::: exercise exr:msk-nilpotent-f3 {level=1}
In $\mathbb{F}_3[C_3]$ with $C_3 = \{1, g, g^2\}$, let $N = 1 + g + g^2$. Show that $N^2 = 0$ and that $gN = N$. Deduce that the line of $N$ in the regular representation has no invariant complement.
:::

::: exercise exr:msk-regular-invariants {level=1}
Let $G$ act on $k[G]$ by left multiplication. Show that the invariant vectors are the multiples of $N = \sum_g g$, in every characteristic. When $\operatorname{char} k \nmid |G|$, find $\rho(e)$ applied to $1$.
:::

::: exercise exr:msk-square-vertices {level=1}
Let $D_4$ act on the $4$ vertices of a square. Count the fixed vertices of each of the $8$ elements. Use them to find the number of orbits on the vertices and on the ordered pairs of vertices. Deduce that $\mathbb{C}^4$ is a sum of three inequivalent irreducible representations.
:::

::: exercise exr:msk-converse-augmentation {level=2}
Let $\operatorname{char} k = p$ divide $|G|$. The augmentation ideal $I = \ker\varepsilon$ is the kernel of $\varepsilon(\sum_g a_g g) = \sum_g a_g$. Give a second proof of @prop:msk-converse by showing that $I$ has no invariant complement in $k[G]$. Hint: a complement is a line on which every $g \in G$ acts as the identity.
:::

::: exercise exr:msk-invariants-dim {level=2}
Fill in two steps around @prop:msk-invariants-dim.

1. Let $P$ be a projection of a finite-dimensional space. Show that $V = \operatorname{im} P \oplus \ker P$ and that $\operatorname{tr} P = \operatorname{rank} P$ in $k$.
2. Use @eq:msk-hom-dim and @prop:msk-diagonalizable to show that $\dim\operatorname{Hom}_G(V, W) = \dim\operatorname{Hom}_G(W, V)$ over $\mathbb{C}$.
:::

::: exercise exr:msk-diagonalizable {level=2}
Give a second proof of @prop:msk-diagonalizable: put $\rho$ in unitary form and use the spectral theorem for normal operators of A2, Chapter 9. Then show that the statement fails for the shear over $\mathbb{F}_2$ and for the rotation by $120^\circ$ over $\mathbb{R}$.
:::

::: exercise exr:msk-unitary-subgroup {level=2}
Let $G$ be a finite subgroup of $GL_n(\mathbb{C})$. Show that there is an invertible $P$ with $PGP^{-1} \subseteq U(n)$, the group of unitary matrices. State and prove the same fact for a finite subgroup of $GL_n(\mathbb{R})$ and the orthogonal group $O(n)$.
:::

::: exercise exr:msk-integers {level=2}
Let $\mathbb{Z}$ act on $\mathbb{C}^2$ by $\rho(n) = \begin{pmatrix} 1 & n \\ 0 & 1 \end{pmatrix}$.

1. Check that $\rho$ is a representation, and find all invariant lines.
2. Show that $\rho$ is not completely reducible, and that there is no invariant inner product.
3. Which step of the proof of @thm:msk-maschke fails?
:::

::: exercise exr:msk-c2-reps {level=2}
Let $\operatorname{char} k \neq 2$ and $C_2 = \{1, g\}$. Put $e_{\pm} = \frac{1}{2}(1 \pm g)$.

1. Show that $e_+ + e_- = 1$, $e_+e_- = 0$ and $e_{\pm}^2 = e_{\pm}$.
2. Show that every representation $V$ is $V_+ \oplus V_-$, where $g$ acts as $\pm 1$ on $V_{\pm}$.
3. Show that $k[C_2] \cong k \times k$ as algebras.
:::

::: exercise exr:msk-s4-complement {level=2 compute=true}
Write a program that builds the $24$ permutation matrices of $S_4$ on $\mathbb{Q}^4$. Let $\pi(x) = x_4(1, 1, 1, 1)$, the projection onto the line of $(1, 1, 1, 1)$ along the span of $e_1, e_2, e_3$. Average $\pi$ over $S_4$ with @alg:msk-complement, print $\bar{\pi}$, and check that its kernel is the space $V_0$ of vectors of sum $0$.
:::

::: exercise exr:msk-lean {level=2 lean=true}
Mathlib states Maschke's theorem for a module `V` over the group algebra `MonoidAlgebra k G`. The hypothesis `NeZero (Nat.card G : k)` says that $|G| \neq 0$ in $k$. Prove the statement with `MonoidAlgebra.Submodule.exists_isCompl`.

```lean
import Mathlib

example {k G V : Type*} [Field k] [Group G] [Finite G] [NeZero (Nat.card G : k)]
    [AddCommGroup V] [Module (MonoidAlgebra k G) V] (p : Submodule (MonoidAlgebra k G) V) :
    ∃ q : Submodule (MonoidAlgebra k G) V, IsCompl p q := by
  sorry
```
:::

::: lean exr:msk-lean
:::

::: exercise exr:msk-regular-wedderburn {level=3}
Give a second proof of @thm:msk-regular from A6, @thm:artw-sum-of-squares. Show that $M_n(\mathbb{C})$, as a left module over itself, is the sum of $n$ copies of the column space $\mathbb{C}^n$. Show that the column spaces of the $r$ factors are irreducible, pairwise inequivalent, and that every irreducible representation is one of them.
:::

::: exercise exr:msk-maschke-hom {level=3}
Prove Maschke's theorem by the route of A6, @exr:ssm-maschke1899, in the language of @sec:msk-averaging. Let $W \subseteq V$, and let $q : V \to W$ be linear with $q|_W = \mathrm{id}_W$.

1. Show that restriction $\operatorname{Hom}(V, W) \to \operatorname{End}(W)$ is an onto intertwining map.
2. Apply the averaging operator of $\operatorname{Hom}(V, W)$ to $q$. Show that the result is an intertwining map that is the identity on $W$, and that it equals $\bar{\pi}$ of @eq:msk-average-projection.
:::

::: exercise exr:msk-multiplicity {level=3}
Let $V$ and $V'$ be representations over $\mathbb{C}$, with multiplicities $m_i$ and $m'_i$ of the irreducible $W_i$.

1. Show that $\dim\operatorname{Hom}_G(V, V') = \sum_i m_im'_i$.
2. Show that $V \cong V'$ exactly when $\dim\operatorname{Hom}_G(W_i, V) = \dim\operatorname{Hom}_G(W_i, V')$ for all $i$.
3. Find $\dim\operatorname{End}_G(\mathbb{C}[G])$ in terms of the degrees.
:::

::: exercise exr:msk-quadrics {level=3}
Let $S_3$ permute $x_1, x_2, x_3$ in the $6$-dimensional space of homogeneous polynomials of degree $2$. Find the traces, the multiplicities of the trivial, sign and plane representations, and a basis of each isotypic component.
:::

::: exercise exr:msk-maschke1899 {level=4 source=maschke1899}
Maschke stated his theorem for matrices with a block of zero coefficients. Let $\rho(g) = \begin{pmatrix} A(g) & B(g) \\ 0 & D(g) \end{pmatrix}$ be a matrix representation over $\mathbb{C}$.

1. Show that $A$ and $D$ are representations and that $B(gh) = A(g)B(h) + B(g)D(h)$.
2. Put $X = \frac{1}{|G|}\sum_h B(h)D(h)^{-1}$. Show that $A(g)X - XD(g) = -B(g)$.
3. Deduce that $P = \begin{pmatrix} I & -X \\ 0 & I \end{pmatrix}$ makes every $P\rho(g)P^{-1}$ block diagonal.
:::

::: exercise exr:msk-weyl-compact {level=4 source=weyl1925}
Let $T$ be the circle group of complex numbers of absolute value $1$, and let $\rho : T \to GL_n(\mathbb{C})$ be continuous. For a continuous $f$ on $T$ put $\int f = \frac{1}{2\pi}\int_0^{2\pi} f(e^{i\theta})\,d\theta$.

1. Show that $\int f(zw)\,dz = \int f(z)\,dz$ for each $w \in T$.
2. Average an inner product with $\int$, and deduce that $\rho$ is completely reducible.
3. Show that each irreducible continuous representation of $T$ has degree $1$.
4. Explain why the same method fails for $\mathbb{Z}$ in @exr:msk-integers.
:::
