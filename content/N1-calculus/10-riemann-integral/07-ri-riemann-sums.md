---
title: Riemann sums
---

Lower and upper sums need the infimum and the supremum of $f$ on each piece, and these are hard to compute for most functions. A computer, or a person with a table of values, takes one value of $f$ in each piece instead. This is Riemann's own form of the integral, from 1854.

::: definition def:riemann-sum (Riemann sum)
Let $P = \{x_0, \dots, x_n\}$ be a partition of $[a, b]$. A choice of points $t_k \in [x_{k-1}, x_k]$, one in each piece, is a set of tags, and $P$ with the tags $t = (t_1, \dots, t_n)$ is a **tagged partition**. The **Riemann sum** of $f$ for the tagged partition is
$$ S(f, P, t) = \sum_{k=1}^{n} f(t_k) \, \Delta x_k . $$
:::

::: lean def:riemann-sum
:::

Since $m_k \le f(t_k) \le M_k$ for each $k$, each Riemann sum lies between the lower and the upper sum:
$$ L(f, P) \le S(f, P, t) \le U(f, P) . $$ {#eq:ri-riemann-between}
For an increasing function, the left ends as tags give the lower sum and the right ends give the upper sum. In general the lower sum need not be a Riemann sum, since the infimum need not be a value. @fig:ri-riemann-sum-tags shows four Riemann sums for one partition.

::: figure fig:ri-riemann-sum-tags {fig=n1-riemann-sum-tags width=1}
The function $f(x) = 0.6 + 1.2x - 0.35x^2$ on $[0, 3]$ with five equal pieces. Each rectangle has the height $f(t_k)$ at its tag, the dot on the graph. (a) Left ends, (b) right ends, (c) midpoints, (d) tags at the fractions $0.15$, $0.8$, $0.45$, $0.9$, $0.3$ of the pieces. The integral is $4.05$, and the four sums are $3.8520$, $4.1220$, $4.0815$ and $3.9950$.
:::

The four sums differ, but all four lie within $0.2$ of the integral $4.05$, which Chapter 11 computes. The midpoint sum is the closest, with an error of $0.0315$. For $x^2$ on $[0, 1]$ with $n$ equal pieces the midpoint sum is
$$ \frac1n \sum_{k=1}^{n} \Big( \frac{k - \tfrac12}{n} \Big)^2 = \frac13 - \frac{1}{12 n^2} , $$
which the tests of the Go program check for $n \le 40$. Its error falls like $1/n^2$, and the error of the lower and the upper sums falls like $1/n$. Chapter 13 explains the difference.

To say that Riemann sums "tend to the integral as the pieces get small", we need a measure of the size of the pieces.

::: definition def:mesh (Mesh)
The **mesh** of a partition $P$ is the width of its widest piece:
$$ \operatorname{mesh}(P) = \max \{ \Delta x_k : k = 1, \dots, n \} . $$
:::

::: lean def:mesh
:::

A refinement has a mesh that is no larger. The partition into $n$ equal pieces has the mesh $(b - a)/n$. A small mesh is a stronger demand than a small gap for one partition: it asks that all pieces are short, wherever they lie.

::: theorem thm:riemann-sums-converge (Riemann sums converge to the integral)
Let $f$ be bounded on $[a, b]$, and let $I$ be a real number. The following are equivalent.

1. The function $f$ is integrable on $[a, b]$, and $\int_a^b f = I$.
2. For each $\varepsilon > 0$ there is a $\delta > 0$ such that $|S(f, P, t) - I| < \varepsilon$ for each partition $P$ with $\operatorname{mesh}(P) < \delta$ and each choice of tags $t$.
:::

::: proof
First, 1 implies 2. Let $\varepsilon > 0$. By @thm:riemann-criterion there is a partition $P_0 = \{y_0, \dots, y_N\}$ with $U(f, P_0) - L(f, P_0) < \varepsilon/2$. Let $B > 0$ be a bound with $|f(x)| \le B$ on $[a, b]$, and put
$$ \delta = \frac{\varepsilon}{8NB} . $$
Let $P$ be a partition with $\operatorname{mesh}(P) < \delta$, and let $P' = P \cup P_0$. We compare $U(f, P)$ with $U(f, P')$. A piece of $P$ that has no point of $P_0$ inside it, ends excluded, is also a piece of $P'$, and it gives the same term in both sums. A piece of $P$ that has points of $P_0$ inside it is cut into smaller pieces in $P'$. Its term $M_k \Delta x_k$ in $U(f, P)$ and the sum of the terms of its smaller pieces in $U(f, P')$ both lie in $[-B \Delta x_k, B \Delta x_k]$, so they differ by at most $2B \Delta x_k < 2B\delta$. Only the $N - 1$ inner points $y_1, \dots, y_{N-1}$ of $P_0$ can lie inside a piece of $P$, and each lies inside at most one piece, so at most $N - 1$ pieces of $P$ are cut. Hence
$$ U(f, P) < U(f, P') + 2NB\delta \le U(f, P_0) + 2NB\delta , $$
by @lem:ri-refinement for the second step. In the same way $L(f, P) > L(f, P_0) - 2NB\delta$. Subtract:
$$ U(f, P) - L(f, P) < U(f, P_0) - L(f, P_0) + 4NB\delta < \frac{\varepsilon}{2} + \frac{\varepsilon}{2} = \varepsilon . $$
Both $I$ and $S(f, P, t)$ lie in $[L(f, P), U(f, P)]$, by @prop:ri-lower-le-upper and @eq:ri-riemann-between, so $|S(f, P, t) - I| < \varepsilon$.

Next, 2 implies 1. Let $\varepsilon > 0$, take $\delta$ as in 2, and fix one partition $P$ with $\operatorname{mesh}(P) < \delta$. On each piece, $M_k - \varepsilon/(b - a)$ is not an upper bound of the values, so there is a tag $t_k$ with $f(t_k) > M_k - \varepsilon/(b - a)$ (@prop:reals-sup-approx). For these tags,
$$ S(f, P, t) > \sum_{k=1}^{n} \Big( M_k - \frac{\varepsilon}{b - a} \Big) \Delta x_k = U(f, P) - \varepsilon , $$
so $U(f, P) < S(f, P, t) + \varepsilon < I + 2\varepsilon$. With tags near the infima, in the same way, $L(f, P) > I - 2\varepsilon$. So $U(f, P) - L(f, P) < 4\varepsilon$, and $f$ is integrable by @thm:riemann-criterion. Its integral lies in $[L(f, P), U(f, P)] \subseteq (I - 2\varepsilon, I + 2\varepsilon)$ for each $\varepsilon > 0$, so it is $I$.
:::

::: lean thm:riemann-sums-converge
:::

The theorem says that the definition of Darboux, by lower and upper sums, and the definition of Riemann, by tagged sums with a small mesh, give the same integrable functions and the same integrals. The first form is easier for proofs, and the second for computation. With sequences it reads as follows.

::: corollary cor:ri-riemann-sequence (Limits of Riemann sums)
Let $f$ be integrable on $[a, b]$, and let $(P_n, t^{(n)})$ be tagged partitions with $\operatorname{mesh}(P_n) \to 0$. Then $S(f, P_n, t^{(n)}) \to \int_a^b f$. In particular, for equal pieces and right ends as tags,
$$ \lim_{n \to \infty} \frac{b - a}{n} \sum_{k=1}^{n} f\Big( a + k \, \frac{b - a}{n} \Big) = \int_a^b f . $$
:::

::: proof
Let $\varepsilon > 0$ and take $\delta$ from @thm:riemann-sums-converge. Since $\operatorname{mesh}(P_n) \to 0$, there is an $N$ with $\operatorname{mesh}(P_n) < \delta$ for $n \ge N$, and then $|S(f, P_n, t^{(n)}) - \int f| < \varepsilon$.
:::

::: lean cor:ri-riemann-sequence
:::

The corollary turns some limits of sums into integrals. The trick is to see the sum as a Riemann sum.

::: example ex:ri-limit-of-sum (A limit as an integral)
Find $\lim_{n \to \infty} \sum_{k=1}^{n} \frac{k^2}{n^3}$. Write the term as $\frac1n \big( \frac kn \big)^2$. This is the Riemann sum of $x^2$ on $[0, 1]$ with $n$ equal pieces and right ends as tags, so the limit is $\int_0^1 x^2 \, dx = \tfrac13$.

In the same way,
$$ \frac{1}{n + 1} + \frac{1}{n + 2} + \dots + \frac{1}{2n} = \frac1n \sum_{k=1}^{n} \frac{1}{1 + k/n} \to \int_0^1 \frac{dx}{1 + x} = \int_1^2 \frac{dt}{t} . $$
The function $1/(1 + x)$ is continuous, so the limit exists. Chapter 11 shows that this integral is $\ln 2 \approx 0.693$; Chapter 16 develops the function $\ln$.
:::

::: pitfall pit:ri-one-sequence
Convergence of the Riemann sums along one sequence of partitions with fixed tags does not prove integrability. For Dirichlet's function of @sec:ri-not-integrable with equal pieces and right ends as tags, all tags are rational, and each sum is 1, so the sums converge. Other tags give other limits. Part 2 of @thm:riemann-sums-converge asks for all partitions with a small mesh and all tags.
:::

::: check chk:ri-riemann-sums
1. Compute the Riemann sum of $f(x) = x^2$ on $[0, 2]$ for $P = \{0, \tfrac12, 1, 2\}$ with midpoints as tags.
2. What is the mesh of the partition $\{0, 0.1, 0.5, 0.6, 1\}$? Give a refinement with mesh $0.2$.
3. Write $\lim_{n \to \infty} \sum_{k=1}^{n} \frac{n + k}{n^2}$ as an integral and compute it.
:::
