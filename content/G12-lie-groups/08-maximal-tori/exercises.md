---
title: Exercises
---

::: exercise exr:mtor-so4 {level=1}
Give a maximal torus $T$ of $SO(4)$, and for each element of its Weyl group a matrix in $N(T)$.
:::

::: exercise exr:mtor-seven-cycle {level=1}
A permutation matrix of $\mathbb{R}^7$ moves the coordinates in one cycle of length $7$. Find its angles.
:::

::: exercise exr:mtor-diag-i {level=1}
Show that $A = \operatorname{diag}(i, -i)$ and $A^{-1}$ are conjugate in $SU(2)$, and find $g$ with $gAg^{-1} = A^{-1}$.
:::

::: exercise exr:mtor-product-rank {level=1}
Find the rank of $U(3) \times Sp(2) \times SO(7)$ and the order of its Weyl group.
:::

::: exercise exr:mtor-independent {level=2}
Let $t = \exp(2\pi i\sum_j x_jH_j)$ as in @thm:mtor-kronecker, with $1, x_1, \dots, x_r$ independent over $\mathbb{Q}$. Show that $\frac1N\sum_{n=1}^N f(t^n) \to \int_T f$ for each continuous $f$ on $T$. Start with $f = e^\lambda$. Conclude again that $t$ is a topological generator.
:::

::: exercise exr:mtor-powers {level=2}
Let $G$ be a compact connected Lie group and $k \ge 1$. Show that each $x \in G$ is $y^k$ for some $y \in G$. Show that $\operatorname{diag}(-2, -\frac12)$ has no square root in $SL(2, \mathbb{R})$.
:::

::: exercise exr:mtor-abelian-so3 {level=2}
Find all maximal abelian subgroups of $SO(3)$. They need not be connected.
:::

::: exercise exr:mtor-weyl-even {level=2}
Embed $SO(2n)$ in $SO(2n + 1)$ as the group that fixes the last basis vector. Find the Weyl group of $SO(2n)$ from that of $SO(2n + 1)$, without roots.
:::

::: exercise exr:mtor-trivial-weyl {level=2}
Let $G$ be a compact Lie group with a maximal torus $T$ such that $N(T) = T$. We do not assume that $G$ is connected. Show that $G = T$.
:::

::: exercise exr:mtor-fixed-points {level=2}
The group $T$ acts on $G/T$ by $s \cdot gT = sgT$. Show that the fixed points are the cosets $nT$ with $n \in N(T)$. Which points are they for $SU(2)/T = S^2$?
:::

::: exercise exr:mtor-order-two {level=2}
Find the conjugacy classes of the elements of order $2$ in $SU(4)$ and in $SO(5)$.
:::

::: exercise exr:mtor-full-rank {level=2}
Let $H$ be a closed connected subgroup of a compact connected Lie group $G$, and let $H$ and $G$ have the same rank. Show that $Z(G) \subseteq H$. Give an example of smaller rank where this is false.
:::

::: exercise exr:mtor-hunt {level=3}
Let $\mathfrak{t}$ and $\mathfrak{t}'$ be maximal abelian subalgebras of the Lie algebra of a compact Lie group $G$.

1. Show that some $H_0 \in \mathfrak{t}$ commutes only with the elements of $\mathfrak{t}$.
2. Let $X \in \mathfrak{g}$, and let $X'$ be a point of the orbit $\operatorname{Ad}(G)X$ that is nearest to $H_0$. Show that $X' \in \mathfrak{t}$.
3. Conclude that $\operatorname{Ad}(g)\mathfrak{t}' = \mathfrak{t}$ for some $g \in G$. This is a second proof of part 2 of @thm:mtor-conjugacy.
:::

::: exercise exr:mtor-generator-fixed {level=3}
Let $G$ be compact and connected, and let $f_x(gT) = xgT$ for $x \in G$.

1. Show that a topological generator $t$ of $T$ has exactly $|W|$ fixed points on $G/T$, and that $1 - df_t$ is invertible with a positive determinant at each one.
2. How many fixed points does $f_x$ have for a regular $x$, and for a singular $x$?
:::

::: exercise exr:mtor-commutator {level=4 source=goto1949}
Let $G$ be a compact connected Lie group with a finite center. Let $w = s_{\alpha_1} \cdots s_{\alpha_\ell}$ be the product of the reflections of a base. Show that $w$ keeps no vector of $i\mathfrak{t}$ except $0$. Conclude that each element of $G$ is a commutator $aba^{-1}b^{-1}$.
:::

::: exercise exr:mtor-maximal-rank {level=4 source=boreldesiebenthal1949}
Find, up to conjugation, the closed connected subgroups of the same rank as $G$ for $G = SU(n)$ and for $G = Sp(2)$.
:::

::: exercise exr:mtor-random-angles {level=2 compute=true}
Compute the angles $\pi \ge \theta_1 \ge \theta_2 \ge 0$ of $10{,}000$ random elements of $SO(5)$, and plot them as points of the triangle $T/W$. Near which edges are there few points? Explain this with @prop:mtor-singular-codimension.
:::

::: exercise exr:mtor-lean {level=2 lean=true}
Let $P$ be an abelian Sylow subgroup of a finite group $G$, and let $s, t \in P$ be conjugate in $G$. Show that $t = nsn^{-1}$ with an $n$ that normalizes $P$. Compare with @prop:mtor-conjugate-in-t. Prove it in Lean.

```lean
import Mathlib.GroupTheory.Transfer

example {G : Type*} [Group G] [Finite G] {p : ℕ} [Fact p.Prime] (P : Sylow p G)
    (hP : ∀ a ∈ P, ∀ b ∈ P, a * b = b * a) (s t g : G) (hs : s ∈ P) (ht : t ∈ P)
    (h : t = g * s * g⁻¹) :
    ∃ n ∈ Subgroup.normalizer (P : Set G), t = n * s * n⁻¹ := by
  sorry
```
:::

::: lean exr:mtor-lean
:::
