---
title: Covering a class of sets
---

The logarithm of $N$ in @eq:vcu-uniform comes from the union over all $\Pi(N)$ sums. But many of these sums are nearly equal, because many of the sets are close to each other. We now measure how many sets are different at the scale $\varepsilon$.

For a law $P$ on $S$ the distance of two measurable sets in $L^2(P)$ is
$$ d_P(A, A') = \lVert \mathbf{1}_A - \mathbf{1}_{A'} \rVert_{L^2(P)} = \sqrt{P(A \mathbin{\triangle} A')} . $$ {#eq:vcu-distance}
Two sets that differ only on a set of probability $0$ have the distance $0$. We count such sets as one point, so that $\mathcal{A}$ is a metric space, and use the covering and packing numbers $N(\mathcal{A}, d_P, \varepsilon)$ and $P(\mathcal{A}, d_P, \varepsilon)$ of @def:rmn-covering. The balls are open and have their centres in $\mathcal{A}$. The letter $P$ in front of a bracket with three entries is the packing number, and the index in $d_P$ is the law.

::: example ex:vcu-half-line-cover (Half-lines)
Let $P$ be a law on $\mathbb{R}$ with a density, and let $\mathcal{A}$ hold the half-lines $(-\infty, t]$. Then $d_P$ is the root of the difference of two values of the distribution function. A packing with the distance $\varepsilon$ has values with differences of at least $\varepsilon^2$ in $[0, 1]$, so it has at most $\varepsilon^{-2} + 1$ members. For $\varepsilon = \frac1{10}$ this is $101$, although there are infinitely many half-lines. In this case the packing number grows like $\varepsilon^{-2d}$ with $d = 1$.
:::

::: theorem thm:vcu-covering (Covering numbers of a VC class) {lean="none: Mathlib has no covering numbers in this distance and no VC dimension of an infinite class"}
Let $\mathcal{A}$ be a class of measurable sets with the finite VC dimension $d$. Then for every law $P$ and $0 < \varepsilon < 1$
$$ N(\mathcal{A}, d_P, \varepsilon) \le P(\mathcal{A}, d_P, \varepsilon) \le \Big( \frac2\varepsilon \Big)^{7d} . $$ {#eq:vcu-covering}
:::

The class can be infinite and the space $S$ too, so we need a finite set of points on which many different sets stay different. A random set does it. If $P(A \mathbin{\triangle} A') \ge \varepsilon^2$, then a sample of a few times $\varepsilon^{-2}$ points hits the difference with a large probability. On the sample the number of sets is at most $\Pi$, which is only polynomial.

::: proof
The first inequality is @prop:rmn-packing. For the second one let $A_1, \ldots, A_k \in \mathcal{A}$ have $P(A_i \mathbin{\triangle} A_j) \ge \varepsilon^2$ for $i \ne j$. We show $k \le (2/\varepsilon)^{7d}$. This is clear for $k = 1$, so let $k \ge 2$. Then $d \ge 1$.

*A sample that separates all sets.* Let $m$ be the least whole number with $m \ge 2 \varepsilon^{-2} \log k$, and take $m$ independent points with the law $P$. The probability that none of them is in $A_i \mathbin{\triangle} A_j$ is at most $(1 - \varepsilon^2)^m \le e^{-\varepsilon^2 m} \le k^{-2}$. There are fewer than $k^2/2$ pairs. By the union bound (@thm:union-bound) all pairs are separated with a probability of at least $\frac12$. So there are $m$ points of $S$ at which the vectors of $A_1, \ldots, A_k$ are all different, and $k \le \Pi(m)$.

*A bound for $k$.* If $m < d$, then $k \le 2^m < 2^d$, and the claim holds. Let $m \ge d$. By @eq:vcu-sauer $k \le (em/d)^d$. Since $2 \varepsilon^{-2} \log k \ge 2 \log 2 > 1$, we have $m \le 4 \varepsilon^{-2} \log k$. Put $u = k^{1/d}$, so that $\log k = d \log u$. Then
$$ u \le \frac{em}{d} \le \frac{4e}{\varepsilon^2} \log u \le \frac{4e}{\varepsilon^2} \sqrt u , $$
because $\log u \le \sqrt u$ for $u \ge 1$. So $u \le (4e)^2 \varepsilon^{-4} \le 2^7 \varepsilon^{-7}$, where $16 e^2 = 118.2\ldots < 2^7$. Hence $k = u^d \le (2/\varepsilon)^{7d}$.
:::

The bound holds for all laws $P$, also for the empirical measure $P_N$ of a sample. The proof needs no rule for suprema, since it uses only finitely many sets at a time.

The exponent $7d$ is not the best one. David Haussler found the sharp order for the uniform law on $n$ points: with the distances of @eq:vcu-distance the packing number is at most
$$ e(d + 1) \Big( \frac{2e}{\varepsilon^2} \Big)^d $$ {#eq:vcu-haussler}
[@haussler1995]. By @ex:vcu-half-line-cover the power $\varepsilon^{-2d}$ is correct for $d = 1$. @exr:vcu-haussler proves the bound $2(4e/\varepsilon^2)^d$ for every law, with a sample of only about $4d/\varepsilon^2$ points: the logarithm of $k$ in the choice of $m$ is not needed.

So $\log N(\mathcal{A}, d_P, \varepsilon)$ is at most $7d \log(2/\varepsilon)$. This grows so slowly for $\varepsilon \to 0$ that a net for each scale, with the scales $1, \frac12, \frac14, \ldots$, costs less than one union bound for the smallest scale. Chapter 10 makes this precise and removes the factor $\log N$ from @thm:vcu-uniform.

::: check chk:vcu-covering
1. Let $P$ be the uniform law on $[0, 1]$. Find $P(\mathcal{A}, d_P, \frac12)$ for the class of the half-lines.
2. The class of all subsets of $\{1, \ldots, n\}$ has the VC dimension $n$. Let $P$ be the uniform law on this set. What is $P(\mathcal{A}, d_P, \varepsilon)$ for $\varepsilon \le 1/\sqrt n$? Compare it with @eq:vcu-covering.
3. Where does the proof use that the $A_i$ are finitely many?
:::
