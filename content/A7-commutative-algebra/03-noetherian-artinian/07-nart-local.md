---
title: Artinian local rings
---

The structure theorem reduces the study of Artinian rings to the local case. A6 defined local rings (A6, @def:flen-local-ring), and we name the case at hand.

::: definition def:nart-artinian-local (Artinian local ring)
An **Artinian local ring** is a ring that is Artinian and local. We write it $(A, \mathfrak{m}, k)$, with maximal ideal $\mathfrak{m}$ and residue field $k = A/\mathfrak{m}$.
:::

::: lean def:nart-artinian-local
:::

In an Artinian local ring, $\mathfrak{m}$ is the only prime, by @prop:nart-primes-maximal. So $\mathfrak{m}$ is the nilradical, every element of $\mathfrak{m}$ is nilpotent, and every element outside $\mathfrak{m}$ is a unit.

::: proposition prop:nart-local-length (The length of an Artinian local ring)
Let $(A, \mathfrak{m}, k)$ be an Artinian local ring. Then $\mathfrak{m}^n = 0$ for some $n$, each $\mathfrak{m}^i/\mathfrak{m}^{i + 1}$ is a $k$-vector space of finite dimension, and
$$ \ell(A) = \sum_{i = 0}^{n - 1} \dim_k \mathfrak{m}^i/\mathfrak{m}^{i + 1} . $$ {#eq:nart-local-length}
:::

::: proof
@cor:nart-artinian-radical with $r = 1$ gives $\mathfrak{m}^n = 0$. Apply the proof of @lem:nart-chain-length to $\mathfrak{m}_1 = \dots = \mathfrak{m}_n = \mathfrak{m}$. The factors of the chain $A \supseteq \mathfrak{m} \supseteq \dots \supseteq \mathfrak{m}^n = 0$ are the spaces $\mathfrak{m}^i/\mathfrak{m}^{i + 1}$, of finite dimension since $A$ is Artinian. A $k$-vector space of dimension $d$ has length $d$ as an $A$-module, since its $A$-submodules are its subspaces. Length adds along the chain (A6, @thm:flen-length-additive).
:::

::: lean prop:nart-local-length
:::

::: example ex:nart-local-small (Small Artinian local rings)
1. $k[x]/(x^n)$ has $\mathfrak{m} = (x)$, each $\mathfrak{m}^i/\mathfrak{m}^{i + 1}$ of dimension $1$ for $i < n$, and length $n$. Its ideals form a chain (@exr:nart-chain).
2. $\mathbb{Z}/p^n$ has $\mathfrak{m} = (p)$, residue field $\mathbb{F}_p$ and length $n$.
3. $k[x, y]/(x, y)^2$ has $\mathfrak{m} = (x, y)$ with $\mathfrak{m}^2 = 0$, and length $1 + 2 = 3$. Since $\mathfrak{m}^2 = 0$, every subspace of $\mathfrak{m}$ is an ideal. So the lines $(ax + by)$ give infinitely many ideals when $k$ is infinite (@exr:nart-square-zero).
4. $k[x, y]/(x^2, y) \cong k[x]/(x^2)$ has length $2$.
:::

The rings 3 and 4 are fat points in the plane: they have one point, the origin, and some extra room around it. The dual of $\mathfrak{m}/\mathfrak{m}^2$ is the space of the directions in which the point is thick. Ring 3 is thick in every direction, and ring 4 only along the $x$-axis (@fig:nart-fat-points).

::: figure fig:nart-fat-points {fig=a7-nart-fat-points width=0.95}
Two fat points at the origin. For $k[x, y]/(x, y)^2$ the space $\mathfrak{m}/\mathfrak{m}^2$ has the basis $x, y$, and the point is thick in every direction. For $k[x, y]/(x^2, y)$ it has the basis $x$, and the point is thick along the $x$-axis only.
:::

::: example ex:nart-length-four (A ring of length $4$)
Let $A = k[x, y]/(x^2, xy, y^3)$, the ring of @fig:nart-staircase. Its only prime is $\mathfrak{m} = (x, y)$, since $x$ and $y$ are nilpotent. Here $\mathfrak{m}/\mathfrak{m}^2$ has the basis $x, y$. The space $\mathfrak{m}^2/\mathfrak{m}^3$ has the basis $y^2$, since $x^2 = xy = 0$, and $\mathfrak{m}^3 = 0$. So $\ell(A) = 1 + 2 + 1 = 4$. It is also the number of monomials outside the ideal, which form a basis of $A$ (A4, @prop:noeth-standard-basis).
:::

::: algorithm alg:nart-length (The length of $k[x_1, \dots, x_n]/I$ for a monomial ideal)
Input: the exponent vectors of monomials that generate a proper ideal $I$ of $k[x_1, \dots, x_n]$. Output: $\ell(k[x_1, \dots, x_n]/I)$, or the answer that it is infinite.

1. For each $i$, find the least $b_i$ with $x_i^{b_i}$ among the generators. If some $x_i$ has no such power, the length is infinite.
2. Count the monomials $x^a$ with $a_i < b_i$ for all $i$ that no generator divides.
:::

```go file=examples/A7/artinian/artinian.go region=length
bound := make([]int, n) // x_i^bound[i] is the least power of x_i in I
for _, g := range gens {
    for i := 0; i < n; i++ {
        pure := g[i] > 0
        for j := 0; j < n; j++ {
            pure = pure && (j == i || g[j] == 0)
        }
        if pure && (bound[i] == 0 || g[i] < bound[i]) {
            bound[i] = g[i]
        }
    }
}
total := 1
for _, b := range bound {
    if b == 0 {
        return 0, false // no power of this variable lies in I
    }
    total *= b
}
count := 0
m := make([]int, n)
for c := 0; c < total; c++ { // every monomial with m[i] < bound[i]
    for i, r := 0, c; i < n; i++ {
        m[i], r = r%bound[i], r/bound[i]
    }
    standard := true
    for _, g := range gens {
        divides := true
        for i := 0; i < n; i++ {
            divides = divides && g[i] <= m[i]
        }
        standard = standard && !divides
    }
    if standard {
        count++
    }
}
```

The count is a length because the ring is local with residue field $k$. When each $x_i$ has a power in $I$, the only prime is $(x_1, \dots, x_n)$, and @prop:nart-finite-algebra below gives $\ell = \dim_k$. The tests find $4$ for $(x^2, xy, y^3)$, $3$ for $(x, y)^2$ and $12$ for $(x^3, y^4)$. For $(x^2, xy)$ they report an infinite length, as for the line with an embedded point.

## Finite algebras over a field

::: proposition prop:nart-finite-algebra (Finite algebras over a field)
Let $A$ be a $k$-algebra of finite dimension over a field $k$. Then $A$ is Artinian, and with its maximal ideals $\mathfrak{m}_1, \dots, \mathfrak{m}_r$,
$$ \dim_k A = \sum_{i = 1}^{r} \ell(A_{\mathfrak{m}_i}) \, [A/\mathfrak{m}_i : k] . $$ {#eq:nart-finite-algebra}
In particular $r \le \dim_k A$.
:::

::: lean prop:nart-finite-algebra
:::

The first claim is A4, @prop:noeth-artinian-examples. For the formula, @thm:nart-structure splits $A$ into the local rings $A_{\mathfrak{m}_i}$, with residue fields $A/\mathfrak{m}_i$. A composition series of $A_{\mathfrak{m}_i}$ has $\ell(A_{\mathfrak{m}_i})$ factors, each a copy of $A/\mathfrak{m}_i$. The details are @exr:nart-finite-algebra.

For $\mathbb{Q}[x]/(x^4 - 1)$ the formula reads $4 = 1 \cdot 1 + 1 \cdot 1 + 1 \cdot 2$. For the ring of @ex:nart-spec-eight it reads $8 = 3 \cdot 1 + 1 \cdot 1 + 2 \cdot 2$. These are the lengths of @fig:nart-spec-artinian.

The last result puts the conditions of the chapter side by side (@fig:nart-map).

::: corollary cor:nart-discrete (Artinian rings and their spectra)
For a Noetherian ring $A$ the following are equivalent.

1. $A$ is Artinian.
2. $A$ has finitely many prime ideals, and all of them are maximal.
3. $\operatorname{Spec} A$ is finite and discrete.
:::

::: proof
Part 1 gives part 2 by @prop:nart-primes-maximal and @prop:nart-finite-maximal. Part 2 gives part 3 by the argument after @cor:nart-artinian-radical. If part 3 holds, every point $\mathfrak{p}$ is closed, so $V(\mathfrak{p}) = \{\mathfrak{p}\}$ by @eq:prsp-closure-point. No prime strictly contains $\mathfrak{p}$, so $\mathfrak{p}$ is maximal. Then @thm:nart-akizuki gives part 1.
:::

::: lean cor:nart-discrete
:::

::: figure fig:nart-map {fig=a7-nart-map width=0.95}
The conditions of the chapter. An Artinian ring is the same as a Noetherian ring of dimension $0$, by Akizuki's theorem. With @lem:nart-chain-length it is a ring of finite length, and by the structure theorem a finite product of Artinian local rings.
:::

Without the Noetherian condition, part 3 does not give part 1: $k[x_1, x_2, \dots]/(x_1^2, x_2^2, \dots)$ has a spectrum of one point. The spectrum does not see the nilpotents either; the lengths of the local rings measure them.

::: check chk:nart-local
1. Find $\ell(A)$ and the dimensions of $\mathfrak{m}^i/\mathfrak{m}^{i + 1}$ for $A = k[x, y]/(x^2, y^2)$.
2. How many ideals does $\mathbb{F}_2[x, y]/(x, y)^2$ have?
3. A $\mathbb{Q}$-algebra of dimension $3$ has a maximal ideal with residue field $\mathbb{Q}(\sqrt[3]{2})$. What can the ring be?
:::
