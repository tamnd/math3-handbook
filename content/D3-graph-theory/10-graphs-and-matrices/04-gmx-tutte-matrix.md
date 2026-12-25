---
title: The Tutte matrix
---

Chapter 2 found maximum matchings with the blossom algorithm. A determinant gives a shorter test for a perfect matching: put random numbers into a matrix and compute its rank. The test can fail, but with a probability as small as we like.

## A determinant that detects perfect matchings

::: definition def:gmx-tutte-matrix (Tutte matrix)
Let $G$ be a graph with the vertices $1, \dots, n$, and take a variable $x_{ij}$ for each edge $ij$ with $i < j$. The **Tutte matrix** $T(G)$ is the $n \times n$ matrix with the entry $x_{ij}$ at $(i, j)$ and $-x_{ij}$ at $(j, i)$ for each edge $ij$ with $i < j$, and $0$ at every other position.
:::

::: lean def:gmx-tutte-matrix
:::

The matrix is skew-symmetric: $T^{\mathsf T} = -T$. Its determinant is a polynomial in the variables $x_{ij}$, with integer coefficients. @exr:gmat-tutte-matrix asked for the following theorem of Tutte [@tutte1947]. We prove it here.

::: theorem thm:gmx-tutte-matrix (Tutte's determinant theorem) {lean="none: the Tutte matrix is not in Mathlib; the expansion of its determinant is long"}
The polynomial $\det T(G)$ is not zero if and only if $G$ has a perfect matching. For each perfect matching $M$, the monomial $\prod_{e \in M} x_e^2$ has the coefficient 1 in $\det T(G)$.
:::

::: proof
By @thm:det-formula, $\det T = \sum_\sigma \operatorname{sgn}\sigma \prod_i T_{i\sigma(i)}$. A term is not zero only if $i\sigma(i)$ is an edge for every $i$. Then $\sigma$ has no fixed points, and each of its cycles follows edges of $G$. A cycle $(i\,j)$ of length 2 uses the edge $ij$ twice and gives $T_{ij}T_{ji} = -x_{ij}^2$.

First we cancel the permutations $\sigma$ with an odd cycle. Among the vertices on odd cycles of $\sigma$, take the least one. Let $\sigma'$ be $\sigma$ with the odd cycle through this vertex reversed. Then $\sigma'$ has the same odd cycles as sets, so the same choice reverses it back, and $\sigma'' = \sigma$. The cycle has length at least 3, so $\sigma' \ne \sigma$. Both permutations have the same lengths of cycles, so $\operatorname{sgn}\sigma' = \operatorname{sgn}\sigma$. Reversal replaces each factor $T_{i\sigma(i)}$ on the cycle by $T_{\sigma(i)i} = -T_{i\sigma(i)}$. The cycle has odd length, so the product changes sign. So the terms of $\sigma$ and $\sigma'$ cancel.

The other terms come from permutations whose cycles are all even. Every other edge of an even cycle gives a perfect matching of its vertices, and a cycle of length 2 is one edge. So if $G$ has no perfect matching, no term is left, and $\det T = 0$.

Let $M$ be a perfect matching, and let $\sigma_M$ swap the two ends of each edge of $M$. It has $n/2$ cycles of length 2, so $\operatorname{sgn}\sigma_M = (-1)^{n/2}$ and its term is $(-1)^{n/2}\prod_{e \in M}(-x_e^2) = \prod_{e \in M} x_e^2$. Another permutation with only even cycles gives this monomial only if it has every variable to the power 2. A cycle of length at least 4 uses distinct edges once each, so the permutation has only cycles of length 2, on the edges of $M$. It is $\sigma_M$, and the coefficient is 1.
:::

@fig:gmx-tutte-matrix shows the theorem for $K_4$. There $\det T$ is the square of a polynomial. This holds for every skew-symmetric matrix of even size: the polynomial is the Pfaffian, which A2 treats with alternating forms.

::: figure fig:gmx-tutte-matrix {fig=d3-gmx-tutte-matrix width=0.85}
Left: the Tutte matrix of $K_4$. Right: the three perfect matchings of $K_4$. The determinant is $(x_{12}x_{34} - x_{13}x_{24} + x_{14}x_{23})^2$, and each matching gives one term of the polynomial in the parentheses.
:::

## The Schwartz-Zippel lemma

A polynomial in many variables is hard to expand, but easy to evaluate at a point, and a polynomial that is not zero is rarely zero at a random point. The **Schwartz-Zippel lemma** of J. T. Schwartz and R. Zippel bounds the probability [@schwartz1980; @zippel1979].

::: theorem thm:gmx-schwartz-zippel (The Schwartz-Zippel lemma)
Let $p$ be a polynomial in $x_1, \dots, x_m$ over a field $F$, not zero, of total degree $d$. Let $S \subseteq F$ be a finite set, and choose $s_1, \dots, s_m$ from $S$ independently and uniformly. Then
$$ \Pr\big[p(s_1, \dots, s_m) = 0\big] \le \frac{d}{\lvert S \rvert} . $$
:::

::: proof
Induction on $m$. For $m = 1$, a polynomial of degree $d$ that is not zero has at most $d$ roots in $F$. For $m \ge 2$, write $p = \sum_{i=0}^{t} x_1^i q_i(x_2, \dots, x_m)$ with $q_t \ne 0$. Then $q_t$ has total degree at most $d - t$. Let $A$ be the event $q_t(s_2, \dots, s_m) = 0$. By induction, $\Pr[A] \le (d - t)/|S|$. If $A$ does not occur, then $p(x_1, s_2, \dots, s_m)$ is a polynomial in $x_1$ of degree $t$, not zero, and $s_1$ is a root with probability at most $t/|S|$. So
$$ \Pr[p = 0] \le \Pr[A] + \Pr[p = 0 \text{ and not } A] \le \frac{d - t}{\lvert S \rvert} + \frac{t}{\lvert S \rvert} . $$
:::

::: lean thm:gmx-schwartz-zippel
:::

::: corollary cor:gmx-random-matching-test (A random test for a perfect matching) {lean="none: rests on Tutte's determinant theorem"}
Let $G$ have $n$ vertices and let $q$ be a prime. Give each variable of $T(G)$ a value from $\{0, 1, \dots, q - 1\}$, independently and uniformly, and compute the determinant modulo $q$. If $G$ has no perfect matching, the result is always 0. If $G$ has one, the result is 0 with probability at most $n/q$.
:::

::: proof
By @thm:gmx-tutte-matrix, $\det T$ is zero or a polynomial with integer coefficients and a coefficient 1. In the field $\mathbb{F}_q$ it is still not zero, since the coefficient 1 stays 1. Each term has degree $n$. Apply @thm:gmx-schwartz-zippel with $F = \mathbb{F}_q$ and $S = F$.
:::

::: algorithm alg:gmx-tutte-test (A random test for a perfect matching)
Input: a graph $G$ on $n$ vertices and a prime $q$.

1. if $n$ is odd, output no
2. for each edge $ij$ with $i < j$, choose $s_{ij}$ uniformly from $\{0, \dots, q - 1\}$; put $s_{ij}$ at $(i, j)$ and $q - s_{ij}$ at $(j, i)$
3. compute the rank of this matrix modulo $q$ by Gaussian elimination
4. output yes if the rank is $n$, and no otherwise
:::

A yes is always right, and a no is wrong with probability at most $n/q$. The function `HasPerfectMatching` in `examples/D3/spectral` works with $q = 2^{31} - 1$. It fills the matrix in this way:

```go file=examples/D3/spectral/spectral.go region=tutte
for _, e := range g.Edges() {
    i, j := e[0], e[1]
    x := rng.Uint64N(P) // a random value of the variable x_ij, from 0 to P - 1
    t[i][j] = x
    t[j][i] = (P - x) % P // the entry -x_ij modulo P
}
```

and then tests the rank:

```go file=examples/D3/spectral/spectral.go region=tutte-test
t := TutteMatrix(g, rng)
return RankModP(t) == n // the determinant is nonzero modulo P
```

Gaussian elimination takes about $n^3$ operations. The rank also gives the size of a maximum matching, by a theorem of L. Lovász [@lovasz1979].

::: theorem thm:gmx-lovasz-rank (The rank of the Tutte matrix) {lean="none: rests on the Tutte matrix and the Tutte-Berge formula"}
The rank of $T(G)$ over the field of rational functions in the variables $x_{ij}$ is $2\nu(G)$.
:::

We prove only the lower bound. Let $M$ be a maximum matching, and $U$ the set of its $2\nu(G)$ vertices. The rows and columns of $U$ form the Tutte matrix of $G[U]$, which has the perfect matching $M$. By @thm:gmx-tutte-matrix its determinant is not zero, so the rank is at least $2\nu(G)$. With random values, the rank is $2\nu(G)$ with probability at least $1 - n/q$. The tests compare `MatchingNumber` with the blossom algorithm of Chapter 2 on 400 random graphs.

## Domino tilings

A domino covers two adjacent squares of a board. A tiling of an $m \times n$ board by dominoes is a perfect matching of the grid graph $P_m \square P_n$: each domino is an edge between two squares. For $m = 2$, the left column holds one vertical domino or two horizontal ones, so the number $f(n)$ of tilings satisfies $f(n) = f(n - 1) + f(n - 2)$, with $f(1) = 1$ and $f(2) = 2$. These are Fibonacci numbers, and $f(5) = 8$. @fig:gmx-dominoes shows the eight tilings.

For each fixed $m$ the numbers satisfy a linear recurrence in $n$, for example $f(n) = 4f(n - 2) - f(n - 4)$ for $m = 3$, but the recurrences get long as $m$ grows. P. W. Kasteleyn, and independently H. N. V. Temperley and M. E. Fisher, found a product formula for all $m$ and $n$ [@kasteleyn1961; @temperley1961].

::: theorem thm:gmx-kasteleyn (Kasteleyn's formula) {lean="none: needs Pfaffians and plane graphs, which Mathlib does not have"}
The number of domino tilings of an $m \times n$ board is
$$ \prod_{j=1}^{\lceil m/2 \rceil} \prod_{k=1}^{\lceil n/2 \rceil} \left( 4\cos^2\frac{\pi j}{m+1} + 4\cos^2\frac{\pi k}{n+1} \right) . $$
:::

We do not prove it. The idea is to choose signs in the Tutte matrix of the grid so that all the terms of its Pfaffian have the same sign. Then the count is $\sqrt{|\det|}$ of a matrix whose eigenvalues come from those of paths. For $m = 2$ and $n = 5$ the factors are $1 + 3$, $1 + 1$ and $1 + 0$, with the product 8. For the $4 \times 4$ board the product is 36. When $m$ and $n$ are both odd, the factor for $j = (m+1)/2$ and $k = (n+1)/2$ is 0, as it must be.

::: figure fig:gmx-dominoes {fig=d3-gmx-dominoes width=0.85}
Left: the eight domino tilings of the $2 \times 5$ board. Right: a tiling of the $4 \times 4$ board, one of 36, and the perfect matching of the grid graph that it gives.
:::

::: check chk:gmx-tutte-matrix
1. Show that $\det T(G) = 0$ when $n$ is odd, from $T^{\mathsf T} = -T$ and no other fact.
2. Find $\det T(P_4)$ for the path $1, 2, 3, 4$.
3. Find the number of domino tilings of the $2 \times 3$ board in two ways: by the recurrence and by @thm:gmx-kasteleyn.
:::
