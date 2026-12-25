---
title: Completion
---

The quotient $M/I^nM$ records an element of $M$ up to an error in $I^nM$. The quotients form a tower $\cdots \to M/I^3M \to M/I^2M \to M/IM$, with the natural surjections (@fig:acmp-inverse-limit). It is an inverse system in the sense of A5, @def:igal-inverse-limit, of modules or of rings.

::: definition def:acmp-completion (The $I$-adic completion)
The **$I$-adic completion** of an $A$-module $M$ is the inverse limit
$$ \hat{M} = \varprojlim M/I^nM = \Big\{ (x_n)_{n \ge 1} : x_n \in M/I^nM , \; x_{n+1} \mapsto x_n \text{ for all } n \Big\} . $$
For $M = A$ it is a ring $\hat{A}$, with the operations in each entry, and $\hat{M}$ is an $\hat{A}$-module by $(a_n)(x_n) = (a_nx_n)$.
:::

::: lean def:acmp-completion
:::

::: figure fig:acmp-inverse-limit {fig=a7-acmp-inverse-limit width=0.7}
The tower of the rings $A/I^n$ with the natural surjections between them, and the completion $\hat{A}$ on top. An element of $\hat{A}$ maps to one element on each floor, and these elements are compatible.
:::

The natural map $M \to \hat{M}$ sends $x$ to the sequence of its classes. Its kernel is
$$ \ker(M \to \hat{M}) = \bigcap_{n \ge 1} I^nM , $$ {#eq:acmp-kernel}
so it is injective exactly when the $I$-adic topology of $M$ is Hausdorff. The projection $\hat{M} \to M/I^nM$ is surjective, since $M$ already maps onto $M/I^nM$. An element of $\hat{M}$ is given by a sequence $m_1, m_2, \dots$ of elements of $M$ with $m_{n+1} - m_n \in I^nM$, and two such sequences give the same element when $m_n - m'_n \in I^nM$ for all $n$. In particular an infinite sum $\sum_{n \ge 0} y_n$ with $y_n \in I^nM$ defines an element of $\hat{M}$.

Two extreme cases are useful. If $I^n = 0$ for some $n$, then the tower is constant from there on, and $\hat{M} = M$. If $I = A$, then every quotient is $0$, and $\hat{M} = 0$.

::: lemma lem:acmp-compare (Completion by another filtration)
Let $(M_n)$ be a filtration of $M$ for which there is a $c \ge 0$ with $I^nM \subseteq M_n$ and $M_{n+c} \subseteq I^nM$ for all $n$. Then the natural map $\hat{M} \to \varprojlim M/M_n$ is an isomorphism.
:::

::: proof
The inclusions $I^nM \subseteq M_n$ give the map $(x_n) \mapsto (x_n \bmod M_n)$. In the other direction, $M_{n+c} \subseteq I^nM$ gives maps $M/M_{n+c} \to M/I^nM$. They send $(y_n)$ to the sequence with the entry $y_{n+c} \bmod I^nM$. Both composites send a sequence to itself, since its entries are compatible.
:::

::: lean lem:acmp-compare
:::

By the proof of @prop:acmp-same-topology, every stable $I$-filtration satisfies the condition.

## Power series and $p$-adic integers

::: proposition prop:acmp-power-series (Power series as a completion)
For every ring $A$, the completion of $A[x_1, \dots, x_n]$ at $(x_1, \dots, x_n)$ is the ring $A[[x_1, \dots, x_n]]$ of formal power series.
:::

::: proof
Let $\mathfrak{a} = (x_1, \dots, x_n)$. The ideal $\mathfrak{a}^m$ consists of the polynomials whose terms all have degree at least $m$. So each class modulo $\mathfrak{a}^m$ has one representative of degree less than $m$. A compatible sequence is a sequence of polynomials $s_m$ of degree less than $m$, where $s_m$ is $s_{m+1}$ without its terms of degree $m$. This is the same as one formal sum of terms, a power series $f$ with the truncations $s_m$ (@fig:acmp-power-series). The terms of degree less than $m$ of a sum or a product depend only on such terms of the factors, so the operations agree.
:::

::: lean prop:acmp-power-series
:::

::: figure fig:acmp-power-series {fig=a7-acmp-power-series width=0.75}
The power series $1/(1 - x) = 1 + x + x^2 + \cdots$ in $k[[x]]$. Its truncations are one point on each floor $k[x]/(x^n)$ of the tower. Each arrow removes the highest term.
:::

We compute with a power series up to a fixed degree. The inverse of $f = f_0 + f_1x + \cdots$ exists exactly when $f_0$ is a unit. Its coefficients come from $f g = 1$, one after the other.

::: algorithm alg:acmp-power-series (The inverse of a truncated power series)
Input: a prime $p$, an integer $m \ge 1$, and $f$ modulo $x^m$ over the field $\mathbb{F}_p$, with $f_0 \neq 0$. Output: $g$ modulo $x^m$ with $fg = 1$.

1. Put $g_0 = f_0^{-1}$.
2. For $n = 1, \dots, m - 1$ put $g_n = -g_0(f_1g_{n-1} + f_2g_{n-2} + \dots + f_ng_0)$.
:::

```go file=examples/A7/completion/completion.go region=power-series
g[0] = inv
for n := 1; n < len(f); n++ {
    var s int64 // the coefficient of x^n in f*g without the term f_0*g_n
    for i := 1; i <= n; i++ {
        s = (s + f[i]*g[n-i]) % p
    }
    g[n] = (p - s) % p * inv % p // so that the coefficient of x^n in f*g is 0
}
```

For $\mathbb{Z}$ and $I = (p)$ the completion is the ring $\mathbb{Z}_p$ of the $p$-adic integers, by its definition in A5. Each $x_n \in \mathbb{Z}/p^n$ has one representative $c_0 + c_1p + \dots + c_{n-1}p^{n-1}$ with digits $0 \le c_j < p$, and $x_{n+1}$ keeps the digits of $x_n$. So a $p$-adic integer is a sequence of digits, written $c_0 + c_1p + c_2p^2 + \cdots$. An integer $b$ prime to $p$ is a unit modulo each $p^n$, so $\mathbb{Z}_p$ contains the localization $\mathbb{Z}_{(p)}$, the fractions $a/b$ with $p \nmid b$.

::: algorithm alg:acmp-digits (The $p$-adic digits of a fraction)
Input: a prime $p$, integers $a$ and $b$ with $p \nmid b$, and $n \ge 0$. Output: the first $n$ digits of $a/b$ in $\mathbb{Z}_p$. Repeat $n$ times:

1. Output the digit $c$ with $0 \le c < p$ and $bc \equiv a \pmod p$.
2. Replace $a$ with $(a - bc)/p$.
:::

The step is correct, since $a/b = c + p\,a'/b$ with $a' = (a - bc)/p$. For $1/3$ in $\mathbb{Z}_5$ the values of $a$ are $1, -1, -2, -1, -2, \dots$, and the digits are $2, 3, 1, 3, 1, \dots$. The digits of a fraction are periodic from some point on: since $|a'| \le \max(|a|, |b|)$, the number $a$ takes only finitely many values. Conversely, digits that are periodic from some point on give a fraction. If a block of $l$ digits with the value $u$ repeats, its sum is $u(1 + p^l + p^{2l} + \cdots) = u/(1 - p^l)$, and the digits before it only add an integer and a factor $p^j$. A square root of $-1$ in $\mathbb{Z}_5$ is not rational, so its digits $2, 1, 2, 1, 3, 4, \dots$ never become periodic.

## The completion is complete

::: definition def:acmp-complete-local (Complete local ring)
An $A$-module $M$ is $I$-adically complete when $M \to \hat{M}$ is an isomorphism. A **complete local ring** is a local ring $A$ with maximal ideal $\mathfrak{m}$ that is $\mathfrak{m}$-adically complete.
:::

::: lean def:acmp-complete-local
:::

So a complete module is Hausdorff, and every sum $\sum y_n$ with $y_n \in I^nM$ has one value in $M$. Is $\hat{M}$ itself complete? Its topology is given by the submodules $I^n\hat{M}$. We must compare them with the kernels of the maps $\hat{M} \to M/I^nM$, and here the ideal has to be finitely generated.

::: proposition prop:acmp-complete (The completion is complete)
Let $I$ be a finitely generated ideal of $A$, and $M$ any $A$-module. For every $n \ge 1$ the kernel of $\hat{M} \to M/I^nM$ is $I^n\hat{M}$, so
$$ \hat{M}/I^n\hat{M} \cong M/I^nM . $$ {#eq:acmp-same-quotients}
The module $\hat{M}$ is $I$-adically complete. The ring $\hat{A}$ is $I\hat{A}$-adically complete.
:::

::: proof
The image of $I^n\hat{M}$ in $M/I^nM$ is $0$. Conversely, let $\xi$ be in the kernel, given by $m_1, m_2, \dots$ with $m_{j+1} - m_j \in I^jM$. We may take $m_n = 0$. Let $I^n = (b_1, \dots, b_s)$. For $j \ge n$, $I^jM = I^nI^{j-n}M$, so
$$ m_{j+1} - m_j = \sum_{i=1}^{s} b_i\, y_{ij} \qquad \text{with } y_{ij} \in I^{j-n}M . $$
The sum $\eta_i = \sum_{j \ge n} y_{ij}$ defines an element of $\hat{M}$. Then $\sum_i b_i\eta_i$ and $\xi$ agree in every $M/I^mM$, since both are the class of $\sum_{n \le j < l} (m_{j+1} - m_j) = m_l$ for large $l$. So $\xi = \sum_i b_i\eta_i \in I^n\hat{M}$.

By @eq:acmp-same-quotients the towers of $M$ and $\hat{M}$ are the same, and $\hat{M}$ maps isomorphically to the limit of its own tower. For $\hat{A}$ note that $I^n\hat{A} = (I\hat{A})^n$.
:::

::: lean prop:acmp-complete
:::

In a Noetherian ring every ideal is finitely generated, so there the proposition always applies. For an ideal that is not finitely generated, $\hat{M}$ can fail to be complete. We do not prove this here.

::: proposition prop:acmp-local (Completion at a maximal ideal)
Let $\mathfrak{m}$ be a maximal ideal of a ring $A$, and $\hat{A}$ the $\mathfrak{m}$-adic completion.

1. The ring $\hat{A}$ is local. Its maximal ideal is the kernel of $\hat{A} \to A/\mathfrak{m}$, and its residue field is $A/\mathfrak{m}$.
2. If $\mathfrak{m}$ is finitely generated, then the maximal ideal is $\mathfrak{m}\hat{A}$, and $\hat{A}$ is a complete local ring.
:::

::: proof
Let $\mathfrak{n}$ be the kernel of the surjection $\hat{A} \to A/\mathfrak{m}$. It is a proper ideal, and $\hat{A}/\mathfrak{n} \cong A/\mathfrak{m}$. Let $a = (a_n)$ be an element outside $\mathfrak{n}$. The only prime ideal of $A/\mathfrak{m}^n$ is $\mathfrak{m}/\mathfrak{m}^n$, and $a_n$ is not in it. So $a_n$ is a unit, with an inverse $b_n$. Inverses are unique, so the $b_n$ are compatible, and $(b_n)$ is the inverse of $a$. Thus every element outside $\mathfrak{n}$ is a unit, and $\hat{A}$ is local with the maximal ideal $\mathfrak{n}$ (A6, @prop:flen-local-ideal). Part 2 is @prop:acmp-complete, with $n = 1$ for the ideal $\mathfrak{n} = \mathfrak{m}\hat{A}$.
:::

::: lean prop:acmp-local
:::

So $\mathbb{Z}_p$ is a complete local ring with maximal ideal $(p)$ and residue field $\mathbb{F}_p$, and $k[[x_1, \dots, x_n]]$ is one with residue field $k$. For any maximal ideal $\mathfrak{m}$, the localization $A \to A_{\mathfrak{m}}$ gives isomorphisms $A/\mathfrak{m}^n \cong A_{\mathfrak{m}}/\mathfrak{m}^nA_{\mathfrak{m}}$, because $A/\mathfrak{m}^n$ is local already. So $A$ and $A_{\mathfrak{m}}$ have the same completion.

::: check chk:acmp-completion
1. Give the first three entries of the sequence of $1/3$ in $\mathbb{Z}_5$, and check them.
2. Find the inverse of $1 + 2x + x^2$ in $\mathbb{F}_3[[x]]$ modulo $x^4$.
3. Find the completion of $k[x]$ at $I = (x^2)$ and at $I = (1)$.
:::
