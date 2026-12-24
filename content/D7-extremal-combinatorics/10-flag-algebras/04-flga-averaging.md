---
title: Averages and squares
---

## Forgetting the roots

In @sec:flga-opening we had a number $x_v$ for each vertex, and we took the mean over all $v$. Now we have a value for each choice of $k$ roots, and again we take the mean over all choices. A flag with forgotten roots is a graph, but we must keep the chance to find the roots in the right places.

::: definition def:flga-average (Average of a flag)
Let $\sigma$ be a type of size $k$ and $F = (M, \theta)$ a $\sigma$-flag. Let $q_\sigma(F)$ be the probability that a random injective map $\eta \colon [k] \to V(M)$ gives a $\sigma$-flag $(M, \eta)$ isomorphic to $F$. The *average* of $F$ is the element
$$ [\![ F ]\!]_\sigma = q_\sigma(F) \, M $$
of $\mathcal{A}^\emptyset$. For combinations $f = \sum_F a_F F$ we put $[\![ f ]\!]_\sigma = \sum_F a_F [\![ F ]\!]_\sigma$.
:::

We write $[\![ f ]\!]$ if the type is clear. @fig:flga-averaging shows how to find the factor.

::: figure fig:flga-averaging {fig=d7-flga-averaging width=0.95}
The average of the flag $\alpha_4$. Its graph is the path with two edges. A random root is one of its three vertices. Two of the three choices, the ends of the path, give a flag isomorphic to $\alpha_4$. The middle vertex gives $\alpha_3$. So the factor is $\frac23$, and $[\![ \alpha_4 ]\!]$ is $\frac23$ times the path.
:::

::: example ex:flga-average-table (The six flags with one root)
Let $D_i$ be the graph on three vertices with $i$ edges. The same count for all six flags of @ex:flga-one-root gives

| $F$ | $\alpha_0$ | $\alpha_1$ | $\alpha_2$ | $\alpha_3$ | $\alpha_4$ | $\alpha_5$ |
|---|---|---|---|---|---|---|
| $[\![ F ]\!]$ | $D_0$ | $\frac23 D_1$ | $\frac13 D_1$ | $\frac13 D_2$ | $\frac23 D_2$ | $D_3$ |

Also $[\![ e ]\!]$ is the graph $K_2$, with the factor 1. We write $\rho$ for $K_2$ as an element of $\mathcal{A}^\emptyset$, since $\varphi(K_2)$ is the edge density.
:::

The next lemma is the reason for the definition. For a graph $G$ and a random injective map $\Theta \colon [k] \to V(G)$, all maps equally likely, let $X_F$ be the random number
$$ X_F = p(F; (G, \Theta)) \text{ if } (G, \Theta) \text{ is a } \sigma\text{-flag, and } X_F = 0 \text{ if not} . $$ {#eq:flga-random-roots}

::: lemma lem:flga-average (The average is a mean value)
Let $F = (M, \theta)$ be a $\sigma$-flag of size $\ell$, and let $G \in \mathcal{G}$ have $n \ge \ell$ vertices. Then $\mathbb{E}\, X_F = q_\sigma(F)\, p(M; G)$.
:::

::: proof
After $\Theta$ choose a random set $S$ of $\ell - k$ other vertices, and let $U = S \cup \Theta([k])$. If the roots do not span $\sigma$, then $(G[U], \Theta)$ is not a $\sigma$-flag. So $\mathbb{E}\, X_F$ is the probability that $(G[U], \Theta)$ is a flag isomorphic to $F$. Now look at the same choice in the other order. All sets $U$ of $\ell$ vertices are equally likely, and for a given $U$ all injective maps from $[k]$ to $U$ are equally likely. For the flag $F$ we need $G[U] \cong M$, with the probability $p(M; G)$. Then $\Theta$ is a good map with the probability $q_\sigma(F)$.
:::

::: corollary cor:flga-average-defined (Averages respect the relations)
The map $f \mapsto [\![ f ]\!]_\sigma$ is a well-defined linear map from $\mathcal{A}^\sigma$ to $\mathcal{A}^\emptyset$.
:::

::: proof
We must show that the element @eq:flga-relations has the average 0. Let $F = (M_0, \theta_0)$, and let $G \in \mathcal{G}$ have $m$ vertices. By @lem:flga-chain $X_F = \sum_N p(F; N)\, X_N$ for each choice of the roots, where $N \in \mathcal{F}^\sigma_m$. (If the roots do not span $\sigma$, both sides are 0.) We take the mean and use @lem:flga-average. For a flag $N$ of size $m$ with the graph $M_N$, the density $p(M_N; G)$ is 1 if $G \cong M_N$ and 0 otherwise. So
$$ q_\sigma(F)\, p(M_0; G) = \sum_{N :\, M_N \cong G} p(F; N)\, q_\sigma(N) . $$
Multiply by $G$ and add over all $G \in \mathcal{F}^\emptyset_m$. The left side becomes $q_\sigma(F) M_0$ in $\mathcal{A}^\emptyset$. The right side becomes $\sum_N p(F; N) [\![ N ]\!]_\sigma$.
:::

::: pitfall pit:flga-average-product (The average is not multiplicative)
In general $[\![ fg ]\!] \ne [\![ f ]\!] \cdot [\![ g ]\!]$. The left side is the mean of a product, and the right side is the product of two means. Also the average of the unit is not always 1. If $\sigma$ has at least two vertices, then $[\![ 1_\sigma ]\!]_\sigma = q_\sigma(1_\sigma)\, \sigma$, and this is the probability that random roots span $\sigma$ in the right order. For the type with one edge it is $\rho$. For the type with the vertices $1, 2, 3$ and the edge $12$ it is $\frac13 D_1$, since two of the six injective maps are good.
:::

## The average of a square

For $h = \sum_M c_M M$ in $\mathbb{R}\mathcal{F}^\emptyset$ and a graph $G$ with enough vertices we write $p(h; G) = \sum_M c_M\, p(M; G)$.

::: theorem thm:flga-cauchy-schwarz (Cauchy-Schwarz inequality for averages)
Let $\sigma$ be a type of size $k$.

1. Let $f = \sum_F a_F F$ be a combination of $\sigma$-flags of one size $\ell$. Let $m \ge 2\ell - k$, and let $G \in \mathcal{G}$ have $n \ge m$ vertices, with $n > k$. If $f^2$ is written with flags of size $m$ as in @eq:flga-product, then
$$ p([\![ f^2 ]\!]_\sigma; G) \ge - \frac{(\ell - k)^2}{n - k} \Bigl( \sum_F \lvert a_F \rvert \Bigr)^2 . $$ {#eq:flga-square-error}
2. Let $\varphi \colon \mathcal{A}^\emptyset \to \mathbb{R}$ be the limit of a sequence of graphs in $\mathcal{G}$. Then for all $f, g \in \mathcal{A}^\sigma$
$$ \varphi([\![ f^2 ]\!]_\sigma) \ge 0 \qquad \text{and} \qquad \varphi([\![ fg ]\!]_\sigma)^2 \le \varphi([\![ f^2 ]\!]_\sigma)\, \varphi([\![ g^2 ]\!]_\sigma) . $$ {#eq:flga-cauchy-schwarz}
:::

::: proof
Plan: for each choice of the roots in $G$ the number $X = \sum_F a_F X_F$ has a square that is at least 0. We compare $X^2$ with the density of $f^2$ by the product lemma, and then we take the mean.

*Part 1.* Let $\Theta$ be a random injective map from $[k]$ to $V(G)$. If $(G, \Theta)$ is a $\sigma$-flag, put
$$ X = \sum_F a_F\, p(F; (G, \Theta)) , \qquad Y = \sum_{F, F'} a_F a_{F'}\, p(F, F'; (G, \Theta)) . $$
If not, put $X = Y = 0$. By @lem:flga-product each term of $X^2$ differs from the matching term of $Y$ by at most $\lvert a_F a_{F'} \rvert \frac{(\ell - k)^2}{n - k}$. So
$$ Y \ge X^2 - \frac{(\ell - k)^2}{n - k} \sum_{F, F'} \lvert a_F a_{F'} \rvert \ge - \frac{(\ell - k)^2}{n - k} \Bigl( \sum_F \lvert a_F \rvert \Bigr)^2 . $$

It remains to show that $\mathbb{E}\, Y = p([\![ f^2 ]\!]; G)$. By @eq:flga-chain-pairs $Y = \sum_{F, F'} a_F a_{F'} \sum_N p(F, F'; N) X_N$, where $N$ runs over $\mathcal{F}^\sigma_m$ and $X_N$ is the number in @eq:flga-random-roots. The coefficients are the ones of $f^2$ in @eq:flga-product. By @lem:flga-average the mean of $X_N$ is $p([\![ N ]\!]; G)$, and the claim follows by linearity.

*Part 2.* By the chain rule we can write $f$ and $g$ with flags of one common size $\ell$. Let $G_1, G_2, \dots$ be a sequence of graphs with the limit $\varphi$. By part 1 with $G = G_i$ and $i \to \infty$ the first inequality follows, since the right side of @eq:flga-square-error tends to 0.

Now apply it to $f + tg$ for a real number $t$. The product and the average are linear, so
$$ \varphi([\![ f^2 ]\!]) + 2t\, \varphi([\![ fg ]\!]) + t^2 \varphi([\![ g^2 ]\!]) \ge 0 \qquad \text{for all } t \in \mathbb{R} . $$
If $\varphi([\![ g^2 ]\!]) > 0$, put $t = -\varphi([\![ fg ]\!]) / \varphi([\![ g^2 ]\!])$ and multiply by $\varphi([\![ g^2 ]\!])$. If $\varphi([\![ g^2 ]\!]) = 0$, the left side is a linear function of $t$ that is never negative, so $\varphi([\![ fg ]\!]) = 0$.
:::

The theorem does not ask that $G$ contains a copy of $\sigma$. If there is none, the numbers $X$ and $Y$ are 0 for all roots, and the statement is true for a trivial reason. This is how we use a type that is not empty. We need no limit on $\mathcal{A}^\sigma$, only the limit on $\mathcal{A}^\emptyset$.

With $g = 1_\sigma$ and $\sigma = 1$ we have $[\![ 1_\sigma ]\!] = 1$, and @eq:flga-cauchy-schwarz becomes

$$ \varphi([\![ f ]\!])^2 \le \varphi([\![ f^2 ]\!]) . $$ {#eq:flga-mean-square}

The square of the mean is at most the mean of the square, as in @sec:flga-opening.

## Mantel and Goodman in one line each

From now on we write an inequality between elements of $\mathcal{A}^\emptyset$, such as $f \ge 0$, if $\varphi(f) \ge 0$ for each limit $\varphi$ of a sequence of graphs in the class. Take $\sigma = 1$ and the square of $\bar e - e = 1_\sigma - 2e$. By @eq:flga-edge-products and @ex:flga-average-table

$$ [\![ (1_\sigma - 2e)^2 ]\!] = [\![ \alpha_0 + \alpha_2 - \alpha_1 - \alpha_4 + \alpha_3 + \alpha_5 ]\!] = D_0 - \tfrac13 D_1 - \tfrac13 D_2 + D_3 . $$ {#eq:flga-one-square}

This one square proves both theorems.

::: example ex:flga-mantel (Mantel's theorem)
Let $\mathcal{G}$ be the class of the triangle-free graphs, so $D_3$ is missing. We have $1 = D_0 + D_1 + D_2$ and $\rho = \frac13 D_1 + \frac23 D_2$. Compare the coefficients of $D_0$, $D_1$ and $D_2$ on both sides of
$$ \tfrac12 = \rho + \tfrac12 [\![ (1_\sigma - 2e)^2 ]\!] + \tfrac13 D_1 . $$ {#eq:flga-mantel}
On the right they are $\frac12$, then $\frac13 - \frac16 + \frac13 = \frac12$, and $\frac23 - \frac16 = \frac12$. So the identity is true. The average of the square is at least 0 by @thm:flga-cauchy-schwarz, and $D_1 \ge 0$. So $\rho \le \frac12$. This says that a triangle-free graph with $n$ vertices has at most $(\frac12 + o(1)) \binom n2$ edges.

The identity says more. If a limit has $\rho = \frac12$, then $D_1$ and the average of the square are 0. So almost no three vertices span exactly one edge, and almost all degrees are near $\frac n2$, as in $K_{n/2, n/2}$.
:::

::: theorem thm:flga-goodman (Goodman)
1. In the class of all graphs $D_0 + D_3 \ge \frac14$.
2. Let the edges of $K_n$, $n \ge 1$, be colored with two colors. Then there are at least $\frac{1}{24} n (n - 1)(n - 5)$ triangles with one color.
:::

::: proof
For part 1 use @eq:flga-one-square and $1 = D_0 + D_1 + D_2 + D_3$. Comparing coefficients we get
$$ D_0 + D_3 - \tfrac14 = \tfrac34 [\![ (1_\sigma - 2e)^2 ]\!] . $$ {#eq:flga-goodman}
For $D_0$ and $D_3$ both sides have $\frac34$, and for $D_1$ and $D_2$ both have $-\frac14$. By @thm:flga-cauchy-schwarz the right side is at least 0.

For part 2 let $G$ be the graph of the edges of the first color, and let $d(v)$ be its degrees. A triangle with two colors has exactly two vertices at which both colors meet. The number of pairs of edges with different colors at $v$ is $d(v)(n - 1 - d(v)) \le \frac14 (n - 1)^2$. So the number of triangles with one color is
$$ \binom n3 - \frac12 \sum_v d(v) (n - 1 - d(v)) \ge \binom n3 - \frac{n (n-1)^2}{8} = \frac{n (n-1)(n-5)}{24} . $$ {#eq:flga-goodman-count}
:::

This is **Goodman's theorem** [@goodman1959]. Both parts say that about a quarter of all triangles have one color, and no coloring does better: in $K_{t,t}$ the three vertices must be in one part, so $D_0 + D_3$ tends to $2 \cdot \frac18 = \frac14$. The two proofs have the same idea. Part 1 speaks only about limits, but it is a line of algebra. Part 2 keeps the exact numbers, and for small $n$ they need more care: see @exr:flga-goodman-small.

::: check chk:flga-averaging
1. Find $q_\sigma(F)$ for the type with two adjacent vertices and the flag in which the third vertex is adjacent to the root 1 only.
2. Show that $[\![ 1_\sigma - 2e ]\!] = 1 - 2\rho$ for $\sigma = 1$, and that $D_0 - \frac13 D_1 - \frac13 D_2 + D_3 \ge (1 - 2\rho)^2$.
3. Which graphs $G$ have $\frac14$ as the limit of $D_0 + D_3$: the cycles $C_n$, the graphs $K_{t,2t}$, or the graphs $K_t \cup K_t$?
:::
