---
title: Hilbert's formula
---

In this section $L/K$ is a Galois extension with the group $G$, and $\ell/k$ is separable. Then the conjugates of a generator $x$ of $\mathcal{O}_L$ are the elements $\sigma(x)$, and Chapter 7 has a name for the valuation of $\sigma(x) - x$: it is the number $i_G(\sigma)$.

::: theorem thm:ldif-hilbert (Hilbert's formula) {lean="none: the proof needs one generator for the ring of integers, which this library has not stated yet"}
Let $L/K$ be a finite Galois extension with a separable residue extension. Then
$$ d(L/K) = \sum_{\sigma \neq 1} i_G(\sigma) = \sum_{i = 0}^\infty \bigl( \lvert G_i \rvert - 1 \bigr) . $$ {#eq:ldif-hilbert}
:::

::: proof
By @thm:lrmg-monogenic there is an $x$ with $\mathcal{O}_L = \mathcal{O}_K[x]$. The roots of its minimal polynomial are the elements $\sigma(x)$ with $\sigma \in G$. So @eq:ldif-distances is the first formula, by part 1 of @prop:lrmg-lower.

For the second formula we count the pairs $(\sigma, i)$ with $\sigma \neq 1$, $i \geq 0$ and $\sigma \in G_i$ in two ways. For a fixed $\sigma$ the condition is $i_G(\sigma) \geq i + 1$, and it holds for $i_G(\sigma)$ numbers $i \geq 0$. For a fixed $i$ there are $\lvert G_i \rvert - 1$ elements $\sigma$.
:::

The equation @eq:ldif-hilbert is **Hilbert's formula for the different**. The sum is finite, because $G_i = 1$ for large $i$. It says that the exponent of the different is the area between the graph of the orders of the $G_i$ and the line of height $1$.

::: example ex:ldif-hilbert (Four sums)
The orders are in the table at the end of Chapter 7.

- For $\mathbb{Q}_3(\zeta_9)$ they are $6, 3, 3, 1$, so $d = 5 + 2 + 2 = 9$, as in @ex:ldif-zeta-nine. This is the area in @fig:ldif-hilbert.
- For $\mathbb{Q}_2(\zeta_8)$ they are $4, 4, 2, 2, 1$, so $d = 3 + 3 + 1 + 1 = 8$.
- For a ramified quadratic extension with the break $t$ we get $d = t + 1$. This is the observation at the end of @ex:lrmg-quadratic-two.
- For the splitting field of $x^3 - 2$ over $\mathbb{Q}_3$ they are $6, 3, 1$, so $d = 5 + 2 = 7$. For $x^3 - 3$ they are $6, 3, 3, 3, 1$, so $d = 5 + 2 + 2 + 2 = 11$.
:::

::: figure fig:ldif-hilbert {fig=t5-ldif-hilbert width=0.95}
Hilbert's formula for $\mathbb{Q}_3(\zeta_9)$ and for the splitting field of $x^3 - 3$ over $\mathbb{Q}_3$. Each column has the height $\lvert G_i \rvert$. The part above the line $1$ counts for the different. The areas are $9$ and $11$.
:::

A field that is not Galois has no ramification groups. But if it lies in a Galois extension, the formula still helps.

::: corollary cor:ldif-subfield (Subfields) {lean="none: the proof needs Hilbert's formula, which this library has not stated yet"}
Let $H$ be a subgroup of $G$ with the fixed field $M$. Then
$$ d(L/M) = \sum_{\sigma \in H,\, \sigma \neq 1} i_G(\sigma) , \qquad e(L/M)\,d(M/K) = \sum_{\sigma \notin H} i_G(\sigma) . $$ {#eq:ldif-subfield}
:::

::: proof
The first formula is the theorem for $L/M$, since $i_H = i_G$ on $H$ by part 5 of @prop:lrmg-lower. By the rule for towers $e(L/M)d(M/K) = d(L/K) - d(L/M)$, and this is the second sum.
:::

::: example ex:ldif-cubic-from-six (Two pure cubic fields)
Let $L$ be the splitting field of $x^3 - 2$ over $\mathbb{Q}_3$ and $M = \mathbb{Q}_3(\sqrt[3]2)$. The group $H$ has order $2$, and $L/M$ is tame. So $d(L/M) = 1$ and $e(L/M) = 2$. Hence $d(M/\mathbb{Q}_3) = \frac{7 - 1}2 = 3$. For $M = \mathbb{Q}_3(\sqrt[3]3)$ we get $\frac{11 - 1}2 = 5$. Both agree with the polynomials: $(x + 2)^3 - 2$ and $x^3 - 3$ are Eisenstein polynomials with the discriminants $-108 = -2^2 \cdot 3^3$ and $-243 = -3^5$.
:::

## The formula in the upper numbering

The number $d(L/K)$ grows if we make $L$ larger, already because $v_L$ changes. We divide by $e$: let $v_K$ be the valuation on $L$ that extends the one of $K$. The generators of $\mathfrak{D}_{L/K}$ have the valuation $v_K(\mathfrak{D}_{L/K}) = \frac{d(L/K)}e$.

::: corollary cor:ldif-upper (Hilbert's formula in the upper numbering) {lean="none: the proof needs Hilbert's formula and Herbrand's theorem, which this library has not stated yet"}
We have
$$ v_K(\mathfrak{D}_{L/K}) = \int_{-1}^\infty \Bigl( 1 - \frac1{\lvert G^v \rvert} \Bigr) dv . $$ {#eq:ldif-upper}
:::

::: proof
For a whole number $i \geq 0$ and $i - 1 < u \leq i$ we have $G_u = G_i$. So Hilbert's formula is $d(L/K) = \int_{-1}^\infty (\lvert G_u \rvert - 1)du$. We substitute $v = \varphi_{L/K}(u)$. The slope of this function is $\frac{\lvert G_u \rvert}e$ for all $u > -1$ except at the breaks. This is right for $-1 < u < 0$ too, because there $\lvert G_u \rvert = \lvert G_0 \rvert = e$. So $du = \frac e{\lvert G^v \rvert}dv$, and
$$ d(L/K) = \int_{-1}^\infty \bigl( \lvert G^v \rvert - 1 \bigr) \frac e{\lvert G^v \rvert}\,dv . $$
Divide by $e$.
:::

::: example ex:ldif-upper (The same area with other scales)
For $\mathbb{Q}_3(\zeta_9)$ we have $\lvert G^v \rvert = 6$ for $-1 < v \leq 0$ and $3$ for $0 < v \leq 1$. So $v_K(\mathfrak{D}) = \frac56 + \frac23 = \frac32 = \frac96$. For $\mathbb{Q}_2(\zeta_8)$ the orders are $4$ for $-1 < v \leq 1$ and $2$ for $1 < v \leq 2$. The integral is $2 \cdot \frac34 + \frac12 = 2 = \frac84$. @fig:ldif-upper shows both.
:::

::: figure fig:ldif-upper {fig=t5-ldif-upper width=0.95}
The integral for $\mathbb{Q}_3(\zeta_9)$ and for $\mathbb{Q}_2(\zeta_8)$. The height of a step is $1 - \frac1{\lvert G^v \rvert}$. It is always smaller than $1$. So the area is at most the largest upper break plus $1$.
:::

The integrand has values below $1$. If $v_{\max}$ is the largest upper break, then $v_K(\mathfrak{D}_{L/K}) < v_{\max} + 1$ for a ramified extension. In the other direction the integrand is at least $\frac12$ up to $v_{\max}$, so $v_K(\mathfrak{D}_{L/K}) \geq \frac{v_{\max} + 1}2$. The upper break and the different therefore measure nearly the same thing, and neither depends much on the degree of $L/K$.

::: check chk:ldif-hilbert
1. Compute $d(L/K)$ for $L = \mathbb{Q}_2(\sqrt5, \sqrt3)$ from the orders $4, 2, 2, 1$ of $G_{-1}, G_0, G_1, G_2$. Check it with the tower.
2. Let $L/K$ be cyclic of degree $p$ and totally ramified with the break $t$. Find $d(L/K)$.
3. Use @eq:ldif-subfield to find $d(M/\mathbb{Q}_3)$ for the cubic field $M \subset \mathbb{Q}_3(\zeta_9)$.
:::
