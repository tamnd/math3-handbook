---
title: Small sample spaces
---

A second way to remove randomness is to search all outcomes. A uniform choice of $n$ bits has $2^n$ outcomes, far too many. But many proofs use only part of the independence, and a sample space that keeps this part can be much smaller.

## Limited independence

::: definition def:drnd-k-wise (k-wise independence)
Let $k \ge 1$ be an integer. Random variables $X_1, \dots, X_n$ on one probability space are **k-wise independent** if each subfamily of at most $k$ of them is a family of independent random variables, as in @def:independent-random-variables.
:::

::: lean def:drnd-k-wise
:::

For $k = 2$ this is pairwise independence, and for $k \ge n$ it is independence of the whole family. Pairwise independence does not give independence (@prop:pairwise-not-mutual).

A proof needs only $k$-wise independence if each mean it uses involves at most $k$ of the variables. For example, with pairwise independent uniform sides each edge is still cut with probability $1/2$, and @eq:drnd-cut-mean-zero holds.

A **small sample space** is a sample space with few points, often a number polynomial in $n$, that carries random variables with the needed independence. It turns a proof into an algorithm: list all points, and keep the best. A parallel computer can test all points at the same time. N. Alon, L. Babai and A. Itai, and M. Luby, used this for fast parallel algorithms for a maximal independent set [@alonbabaiitai1986; @luby1986].

## Pairwise independent bits

Let $B_1, \dots, B_b$ be independent uniform bits. For a nonempty set $S \subseteq [b]$ let
$$ Y_S = \sum_{i \in S} B_i \bmod 2 , $$ {#eq:drnd-parity}
the parity of the bits in $S$. @fig:drnd-pairwise lists these bits for $b = 3$.

::: proposition prop:drnd-pairwise-bits (Pairwise independent bits) {lean="none: a finite but long computation of the joint laws"}
Let $b \ge 1$. The $2^b - 1$ bits $Y_S$, for the nonempty sets $S \subseteq [b]$, are pairwise independent, and each is uniform on $\{0, 1\}$. Their sample space has $2^b$ points. For $b \ge 2$ they are not 3-wise independent.
:::

::: proof
Let $S \ne \emptyset$ and $i \in S$. Given the bits other than $B_i$, $Y_S$ is $B_i$ plus a fixed number modulo 2, so $Y_S$ is uniform. Let $T \ne S$ be nonempty; by symmetry let $i \in S \setminus T$. Given the bits other than $B_i$, $Y_T$ is fixed and $Y_S$ is uniform, so for all $u, v \in \{0, 1\}$,
$$ \mathbb{P}(Y_S = u, Y_T = v) = \frac12 \mathbb{P}(Y_T = v) = \frac14 = \mathbb{P}(Y_S = u) \, \mathbb{P}(Y_T = v) . $$
The space is that of $B_1, \dots, B_b$, with $2^b$ points. For $b \ge 2$, $Y_{\{1\}} = Y_{\{2\}} = 0$ forces $Y_{\{1, 2\}} = 0$, so these three bits are all 0 with probability $1/4$, not $1/8$.
:::

::: figure fig:drnd-pairwise {fig=d4-drnd-pairwise width=1}
The sample space of @prop:drnd-pairwise-bits for $b = 3$. The 8 rows are the values of $(B_1, B_2, B_3)$, and the 7 columns are the bits $Y_S$ for the nonempty $S \subseteq \{1, 2, 3\}$; dark cells are 1. Each column has four 1s. Each two columns show each of the pairs 00, 01, 10, 11 in exactly 2 rows. The column of $\{1, 2\}$ is the sum modulo 2 of the columns of $\{1\}$ and $\{2\}$.
:::

Give vertex $v$ the side $Y_S$, where $S$ is the set of positions of the 1 bits of $v$ in base 2. With $b$ the least integer with $2^b > n$, the vertices $1, \dots, n$ get distinct nonempty sets, and the space has $2^b \le 2n$ points. The function `EnumerationCut` tests them all and finds a cut with at least $m/2$ edges in time $O(n(n \log n + m))$, since the parity of a set $S$ takes up to $\log_2 n + 1$ steps. This is slower than @alg:drnd-max-cut, but the tests are independent of each other. @ex:indep-max-cut shows such a search on the Petersen graph.

## Polynomials over a field

For larger $k$, polynomials give a sample space. Let $p$ be a prime. The remainders modulo $p$ form a field $\mathbb{F}_p$ (@def:field). Fix $k$ with $1 \le k \le p$. Choose coefficients $a_0, \dots, a_{k-1}$ independent and uniform in $\mathbb{F}_p$, and let
$$ f(x) = a_0 + a_1 x + \dots + a_{k-1} x^{k-1} , \qquad X_c = f(c) \quad \text{for } c \in \mathbb{F}_p . $$ {#eq:drnd-poly-space}
The sample space is the set of $p^k$ coefficient vectors, with the uniform distribution.

::: theorem thm:drnd-polynomial-space (Polynomial sample space) {lean="none: needs interpolation over `𝔽_p` turned into independence; the proof is long"}
Let $p$ be a prime and $1 \le k \le p$. The $p$ random variables $X_0, \dots, X_{p-1}$ of @eq:drnd-poly-space are $k$-wise independent, and each is uniform on $\mathbb{F}_p$. Their sample space has $p^k$ points.
:::

::: proof
First, a nonzero polynomial $g$ of degree $d$ over $\mathbb{F}_p$ has at most $d$ roots, by induction on $d$. A root $c$ gives $g(x) = (x - c) h(x)$ by division, with $h$ of degree $d - 1$. Each other root is a root of $h$, since a field has no zero divisors.

Let $c_1, \dots, c_k$ be distinct elements of $\mathbb{F}_p$, and consider the map that sends the coefficients $(a_0, \dots, a_{k-1})$ to the values $(f(c_1), \dots, f(c_k))$. If two coefficient vectors give the same values, their difference is a polynomial of degree less than $k$ with the $k$ roots $c_1, \dots, c_k$. So the difference is 0, and the map is injective. It maps a set of $p^k$ elements to a set of $p^k$ elements, so it is a bijection. Hence each vector of values $(v_1, \dots, v_k)$ comes from exactly one coefficient vector, and
$$ \mathbb{P}(X_{c_1} = v_1, \dots, X_{c_k} = v_k) = p^{-k} . $$
Now let $I$ be a set of $l \le k$ elements of $\mathbb{F}_p$. Since $k \le p$, we can add $k - l$ elements to $I$. Summing the formula over the values of the added variables shows that the variables in $I$ take each vector of values with probability $p^{-l}$. For $l = 1$ each $X_c$ is uniform, and so the joint probability is the product of the $l$ probabilities $1/p$.
:::

::: algorithm alg:drnd-kwise-space (Polynomial sample space)
1. for each row $r = 0, \dots, p^k - 1$, take the base-$p$ digits of $r$ as the coefficients $a_0, \dots, a_{k-1}$
2. compute $f(c)$ for $c = 0, \dots, p - 1$ by Horner's rule, modulo $p$
3. store the $p$ values as row $r$
:::

The function `PolySpace` builds the space; its main step reads:

```go file=examples/D4/derandom/derandom.go region=kwise-space
space := make([][]int, rows)
for r := range space {
    coef := make([]int, k)
    for j, q := 0, r; j < k; j++ {
        coef[j] = q % p
        q /= p
    }
    space[r] = make([]int, p)
    for x := 0; x < p; x++ {
        value := 0
        for j := k - 1; j >= 0; j-- {
            value = (value*x + coef[j]) % p
        }
        space[r][x] = value
    }
}
```

The test checks that for $p = 7$ and $k = 3$ each triple of variables takes each triple of values in exactly one row. For $n$ variables, take a prime $p \ge n$ and use $X_0, \dots, X_{n-1}$. A. Joffe gave this construction in 1974 [@joffe1974]. @fig:drnd-polynomials shows the space for $p = 5$ and $k = 2$.

::: figure fig:drnd-polynomials {fig=d4-drnd-polynomials width=1}
The space of @thm:drnd-polynomial-space for $p = 5$ and $k = 2$: the 25 lines $f(x) = a_0 + a_1 x$ over $\mathbb{F}_5$. (a) The 5 lines with $f(1) = 2$, drawn as their values at $x = 0, \dots, 4$; at each other point they take each value once. (b) The number of lines with $(f(1), f(3)) = (u, v)$, for each $u, v \in \mathbb{F}_5$: each of the 25 cells holds 1.
:::

## A pairwise independent search

Chapter 2 finds an independent set of at least $n/(2d)$ vertices in a graph with average degree $d \ge 1$ (@thm:altr-independent). Its proof picks a random set of vertices and deletes one end of each edge inside it. Only pairs of vertices matter, so pairwise independence is enough.

::: proposition prop:drnd-independent-set (Independent sets by pairwise independence) {lean="none: rests on thm:drnd-polynomial-space and a search algorithm"}
Let $G$ be a graph with $n \ge 1$ vertices, $m$ edges and average degree $d = 2m/n \ge 1$. Let $p \ge n$ be a prime. A search over $p^2$ points finds an independent set of $G$ with more than $n/(2d) - 1/8$ vertices, in time $O(p^2 (n + m))$.
:::

::: proof
Name the vertices $0, \dots, n-1$; they are distinct elements of $\mathbb{F}_p$. Choose $a, b$ uniform in $\mathbb{F}_p$, and let $X_v = a + b v \bmod p$. By @thm:drnd-polynomial-space with $k = 2$ the $X_v$ are pairwise independent and uniform. Let $r$ be an integer nearest to $p/d$, so $0 \le r \le p$, and let $S = \{ v \colon X_v < r \}$. Each vertex is in $S$ with probability $q = r/p$, and each two vertices are both in $S$ with probability $q^2$. Let $e(S)$ be the number of edges with both ends in $S$. Then
$$ \mathbb{E}\big[ \lvert S \rvert - e(S) \big] = nq - mq^2 = \frac{n}{2d} - \frac{nd}{2} \left( q - \frac1d \right)^2 . $$
Here $\lvert q - 1/d \rvert = \lvert r - p/d \rvert / p \le 1/(2p)$, and $nd = 2m \le n(n-1) < p^2$. So the mean is more than $n/(2d) - 1/8$, and some point $(a, b)$ gives $\lvert S \rvert - e(S) > n/(2d) - 1/8$. Delete one end of each edge inside $S$. The rest is an independent set with at least $\lvert S \rvert - e(S)$ vertices. The search tests the $p^2$ points, each in time $O(n + m)$.
:::

By Bertrand's postulate there is a prime $p$ with $n \le p \le 2n$, so the time is $O(n^2 (n + m))$.

::: check chk:drnd-kwise
1. Write the 4 rows of the sample space of @prop:drnd-pairwise-bits for $b = 2$.
2. For $p = 3$ and $k = 2$, how many points has the space of @thm:drnd-polynomial-space, and how many of them have $X_0 = 1$ and $X_2 = 0$?
3. Why does the proof of @thm:drnd-polynomial-space need $k \le p$?
:::
