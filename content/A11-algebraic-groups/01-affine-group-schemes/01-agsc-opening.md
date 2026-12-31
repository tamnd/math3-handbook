---
title: Equations that have no points
---

The group $\mathrm{SL}_2$ is a rule. For each commutative $k$-algebra $R$ it gives the group $\mathrm{SL}_2(R)$ of the matrices with entries $a, b, c, d \in R$ and $ad - bc = 1$. A homomorphism of algebras $u \colon R \to R'$, applied to each entry, keeps the determinant $1$ and respects products. So it gives a homomorphism of groups $\mathrm{SL}_2(u)$, and $\mathrm{SL}_2$ is a functor from algebras to groups (@fig:agsc-functor).

::: figure fig:agsc-functor {fig=a11-agsc-functor width=0.9}
An affine group scheme as a functor: an algebra map $u \colon R \to R'$ gives the group map $G(u) \colon G(R) \to G(R')$, which sends a point $g \colon \mathcal{O}(G) \to R$ to $u \circ g$.
:::

A point of $\mathrm{SL}_2$ over $R$ is the same as a homomorphism of algebras
$$ \mathcal{O}(\mathrm{SL}_2) = k[a, b, c, d]/(ad - bc - 1) \longrightarrow R , $$
since such a homomorphism is fixed by the images of the generators. So $\mathrm{SL}_2$ is an affine group scheme in the sense of F14 (@def:tnag-group-scheme).

## Why all algebras

The group $\mathrm{SL}_2(\mathbb{F}_p)$ has $p(p^2 - 1)$ elements. This counts points over one field. Over $k[\varepsilon]$ we can ask for the points that map to $1$ under $\varepsilon \mapsto 0$. They are the $1 + \varepsilon X$ with $\det(1 + \varepsilon X) = 1 + \varepsilon \operatorname{tr} X = 1$, so they form the space $\mathfrak{sl}_2$ of the $X$ with $\operatorname{tr} X = 0$. Section 1.5 builds the Lie algebra in this way for every group.

For other groups the points over fields tell almost nothing. Let $\operatorname{char} k = p > 0$ and $\mu_p(R) = \{ x \in R : x^p = 1 \}$. Then $\mu_p(K) = \{1\}$ for each field $K \supseteq k$, but the algebra $k[x]/\big((x - 1)^p\big)$ has dimension $p$, while the trivial group has the algebra $k$.

## The question of the chapter

What does the algebra see that the points do not see? It sees a Lie algebra at $e$ (Section 1.5) and whether the group is smooth (Section 1.6). It sees finite groups with one point, such as $\mu_p$, $\alpha_p$ and the Frobenius kernels (Sections 1.3 and 1.8). Over an algebraically closed field the points determine exactly the smooth groups (Section 1.7).

From Chapter 2 to Chapter 11 the field $k$ is algebraically closed, and the groups are linear algebraic groups, which @thm:agsc-points identifies with the smooth affine group schemes of finite type. Group schemes that are not smooth come back in Chapters 11 and 12.

::: check chk:agsc-opening
1. Which matrices $1 + \varepsilon X$ lie in $\mathrm{GL}_2(k[\varepsilon])$?
2. Find all $x \in \mathbb{F}_3[\varepsilon]$ with $x^3 = 1$.
3. Let $k$ have characteristic $0$ and $n \geq 1$. Is $k[x]/(x^n - 1)$ reduced?
:::
