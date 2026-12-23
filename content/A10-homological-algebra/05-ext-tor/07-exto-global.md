---
title: Global dimension
---

## One number for a ring

How long are the resolutions that a ring needs? By @prop:exto-dimension the two conditions "$\operatorname{pd} M \leq n$ for all $M$" and "$\operatorname{id} N \leq n$ for all $N$" both say that $\operatorname{Ext}_R^{n+1}$ is $0$ on all pairs of modules. So the two suprema in the next definition agree.

::: definition def:exto-global-dimension (Global dimension) {lean="none: Mathlib has no the global dimension of a ring"}
The **global dimension** of a ring $R \neq 0$ is
$$ \operatorname{gl.dim} R = \sup_M \operatorname{pd} M = \sup_N \operatorname{id} N \in \{0, 1, 2, \dots, \infty\} , $$ {#eq:exto-global-dimension}
where $M$ and $N$ run through the left $R$-modules.
:::

We use left modules in the whole section.

::: example ex:exto-global (Small values)
1. $\operatorname{gl.dim} R = 0$ exactly when all modules are projective, that is, when $R$ is semisimple (@thm:ssm-ring-modules).
2. A principal ideal domain that is not a field has the global dimension $1$. By @cor:exto-pid it is at most $1$. For $a \neq 0$ that is not a unit, the module $R/(a)$ has torsion, so it is not projective.
3. $\operatorname{gl.dim} \mathbb{Z}/4 = \infty$ by @ex:exto-tor-z4, and $\operatorname{gl.dim} k[x]/(x^2) = \infty$ by @ex:exto-algebras.
:::

Auslander proved that the cyclic modules are enough.

::: theorem thm:exto-cyclic-test (Auslander's test) {lean="none: the statement uses the global dimension of a ring, which Mathlib does not have"}
$\operatorname{gl.dim} R = \sup_I \operatorname{pd}(R/I)$, where $I$ runs through the left ideals of $R$.
:::

::: proof
The right side is at most the left side. Let it be $n < \infty$, and let $N$ be a module. Take an exact sequence
$$ 0 \to N \to I^0 \to \cdots \to I^{n-1} \to C \to 0 $$
with injective $I^j$, and $C = N$ if $n = 0$. Dimension shifting gives $\operatorname{Ext}_R^1(R/I, C) \cong \operatorname{Ext}_R^{n+1}(R/I, N) = 0$ for each left ideal $I$. By @eq:exto-ext-long-first the restriction $\operatorname{Hom}_R(R, C) \to \operatorname{Hom}_R(I, C)$ is onto. So $C$ is injective by Baer's criterion (@thm:injf-baer), and $\operatorname{id} N \leq n$.
:::

## Polynomial rings

::: theorem thm:exto-polynomial-ring (Global dimension of a polynomial ring) {lean="none: the statement uses the global dimension of a ring, which Mathlib does not have"}
Let $R \neq 0$ be a ring. Then $\operatorname{gl.dim} R[x] = \operatorname{gl.dim} R + 1$, where $\infty + 1 = \infty$.
:::

::: proof
*A short resolution.* For an $R$-module $L$ the elements of $R[x] \otimes_R L$ are the sums $\sum_j x^j \otimes m_j$. The ring $R[x]$ is free as a right $R$-module. So a projective resolution of $L$ over $R$ gives a projective resolution of $R[x] \otimes_R L$ over $R[x]$, and by @thm:chcx-adjunction
$$ \operatorname{Ext}_{R[x]}^i(R[x] \otimes_R L, X) \cong \operatorname{Ext}_R^i(L, X) $$ {#eq:exto-induced}
for every $R[x]$-module $X$. Now let $M$ be an $R[x]$-module. The sequence
$$ 0 \to R[x] \otimes_R M \xrightarrow{\ \varphi\ } R[x] \otimes_R M \to M \to 0, \qquad \varphi(f \otimes m) = fx \otimes m - f \otimes xm , $$ {#eq:exto-characteristic}
with $f \otimes m \mapsto fm$ on the right, is exact. Indeed $\varphi(\sum_j x^j \otimes m_j) = \sum_j x^j \otimes (m_{j-1} - xm_j)$ with $m_{-1} = 0$. If this is $0$ and $m_r$ is the last term that is not $0$, then the coefficient $m_r$ of $x^{r+1}$ is $0$, a contradiction. So $\varphi$ is injective. Modulo the image of $\varphi$ we have $x^j \otimes m \equiv 1 \otimes x^jm$. So an element $\sum_j x^j \otimes m_j$ is congruent to $1 \otimes \sum_j x^jm_j$, and it is in the image if $\sum_j x^jm_j = 0$.

*At most $n + 1$.* Let $\operatorname{gl.dim} R = n$. By @eq:exto-induced $\operatorname{Ext}_{R[x]}^i(R[x] \otimes_R M, X) = 0$ for $i > n$. The long exact sequence of @eq:exto-characteristic gives $\operatorname{Ext}_{R[x]}^{n+2}(M, X) = 0$ for all $M$ and $X$.

*At least $n + 1$.* Let $L$ and $X$ be $R$-modules with $\operatorname{Ext}_R^n(L, X) \neq 0$. Let $x$ act as $0$ on both. For $M = L$ the map $\varphi$ is the multiplication by $x$. The element $x$ is central in $R[x]$, so $\varphi$ acts on $\operatorname{Ext}_{R[x]}^i(R[x] \otimes_R L, X)$ in the same way as the multiplication by $x$ on $X$, which is $0$. So the long exact sequence splits into the short exact sequences
$$ 0 \to \operatorname{Ext}_R^{i}(L, X) \to \operatorname{Ext}_{R[x]}^{i+1}(L, X) \to \operatorname{Ext}_R^{i+1}(L, X) \to 0 . $$
For $i = n$ we get $\operatorname{Ext}_{R[x]}^{n+1}(L, X) \neq 0$. If $\operatorname{gl.dim} R = n$ is finite, such $L$ and $X$ exist. If it is $\infty$, they exist for arbitrarily large $n$.
:::

So $\operatorname{gl.dim} k[x_1, \dots, x_n] = n$ for a field $k$, and $\operatorname{gl.dim} \mathbb{Z}[x_1, \dots, x_n] = n + 1$.

::: proposition prop:exto-morita (Morita invariance) {lean="none: the statement uses Morita equivalence of rings, which Mathlib does not have"}
Rings with equivalent categories of modules have the same global dimension. In particular $\operatorname{gl.dim} M_r(R) = \operatorname{gl.dim} R$ for $r \geq 1$.
:::

::: proof
An equivalence of categories keeps exact sequences and projective objects (@thm:mrt-keeps). So it keeps projective resolutions and their lengths. The rings $R$ and $M_r(R)$ are equivalent by @thm:mrt-matrix.
:::

::: check chk:exto-global
1. Find the global dimension of $\mathbb{Z}[x]$, of $\mathbb{Q} \times \mathbb{Q}$ and of $M_3(\mathbb{Z})$.
2. Give a module over $k[x, y]$ with projective dimension $1$.
3. Why is $\operatorname{gl.dim} k[x]/(x^2) = \infty$ no contradiction to $\operatorname{gl.dim} k[x] = 1$?
:::
