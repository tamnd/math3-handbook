---
title: Bloom filters
---

Sometimes a rare wrong "yes" to the question "is $y$ in the set?" does no harm. A spell checker may accept a few wrong words, and a cache may make a few useless trips to the disk. Then we need not store the keys. Bloom proposed in 1970 to store only an array of bits [@bloom1970].

::: definition def:hash-bloom (Bloom filter) {lean="none: planned for Math3/D15/Ch03Hashing.lean, which is not written yet"}
Let $m, k \ge 1$, and let $h_1, \dots, h_k \colon U \to \{0, \dots, m - 1\}$ be hash functions. A **Bloom filter** for a set $S \subseteq U$ is an array of $m$ bits. It starts with all bits $0$, and the insertion of a key $x$ sets the bits $h_1(x), \dots, h_k(x)$ to $1$. A query for $y$ answers "yes" if the bits $h_1(y), \dots, h_k(y)$ are all $1$, and "no" otherwise. A false positive is the answer "yes" for some $y \notin S$.
:::

A key of $S$ always gets the answer "yes", so the filter has no false negatives. The filter uses $m$ bits, whatever the size of the keys. In this section and the next, the functions are fully random: the $k(n + 1)$ values $h_i(x)$, for the $n$ keys of $S$, one query $y \notin S$ and $i = 1, \dots, k$, are independent and uniform on $\{0, \dots, m - 1\}$. The $k$ values of one key may coincide. A [[false-positive>|false positive]] rate in this model is a probability over the functions, for one fixed query $y$.

@fig:hash-bloom shows a filter with $m = 16$ and $k = 3$, in which the keys $x$, $y$ and $z$ set the bits $\{1, 5, 12\}$, $\{3, 5, 9\}$ and $\{7, 12, 14\}$. Now $7$ bits are $1$, so a query with three fresh random values gets a false "yes" with probability $(7/16)^3 \approx 0.084$.

::: figure fig:hash-bloom {fig=d15-hash-bloom width=0.8}
A Bloom filter with $16$ bits and $k = 3$. The keys $x$, $y$ and $z$ set the bits $1$, $3$, $5$, $7$, $9$, $12$ and $14$ (shaded). The query $w$ reads the bits $3$, $7$ and $14$, all set, and gets a false "yes". The query $v$ reads the bits $2$, $9$ and $12$, and bit $2$ is $0$, so it gets "no".
:::

So the rate depends on the number of bits that remain $0$. The next proposition shows that this number is concentrated near its mean.

::: proposition prop:hash-bloom-zeros (The number of zeros) {lean="none: planned for Math3/D15/Ch03Hashing.lean, which is not written yet"}
Insert $n$ keys into a Bloom filter with $m$ bits and $k$ fully random functions, and let $X$ be the number of bits that remain $0$. Then
$$ \mathbb{E}X = m\Bigl(1 - \frac{1}{m}\Bigr)^{kn} , $$
and for each $t > 0$,
$$ \mathbb{P}(X - \mathbb{E}X \ge t) \le e^{-2t^2/(kn)} \qquad \text{and} \qquad \mathbb{P}(X - \mathbb{E}X \le -t) \le e^{-2t^2/(kn)} . $$
:::

::: proof
The filter is a function of the $N = kn$ values $\xi_1, \dots, \xi_N$ of the functions at the keys, which are independent and uniform on $\{0, \dots, m - 1\}$. A bit $b$ remains $0$ exactly when no $\xi_j$ equals $b$. This has probability $(1 - \frac{1}{m})^{kn}$, and linearity of expectation over the $m$ bits gives $\mathbb{E}X$.

Let $X = f(\xi_1, \dots, \xi_N)$. If one value $\xi_j$ changes from $b$ to $b'$, then only the bits $b$ and $b'$ can change. The bit $b'$ may turn from $0$ to $1$, and the bit $b$ may turn from $1$ to $0$, so $X$ changes by at most $1$. The bounded differences inequality (@thm:expo-bounded-differences) with all $c_j = 1$ and $C = kn$ gives both tails.
:::

Write $p_0 = (1 - \frac{1}{m})^{kn}$ for the expected share of zeros. With $t = \delta m$, the share $X/m$ lies within $\delta$ of $p_0$ with probability at least $1 - 2e^{-2\delta^2 m^2/(kn)}$, which tends to $1$ for $m = 8n$, $k = 6$ and large $n$.

A query $y \notin S$ meets a $1$ with probability $1 - X/m$ at each of its $k$ values. The classical formula of [@bloom1970] replaces $X/m$ by its mean and gives the rate $(1 - p_0)^k$, or its approximation $(1 - e^{-kn/m})^k$. Bose and others showed that this is not exact [@boseetal2008]. The next proposition shows which way it errs, and by how much at most.

::: proposition prop:hash-bloom-rate (The false positive rate) {lean="none: planned for Math3/D15/Ch03Hashing.lean, which is not written yet"}
Let $m \ge 2$ and $n, k \ge 1$, and let $\rho$ be the probability that a query for a fixed $y \notin S$ gets the answer "yes", with fully random functions.

1. $\rho = \mathbb{E}\bigl[(1 - X/m)^k\bigr]$.
2. $(1 - e^{-kn/m})^k \le (1 - p_0)^k \le \rho$. The second inequality is an equality for $k = 1$, and strict for $k \ge 2$.
3. For each $\delta > 0$,
$$ \rho \le \bigl(1 - e^{-kn/(m-1)} + \delta\bigr)^k + e^{-2\delta^2 m^2/(kn)} . $$
For $\delta = \sqrt{kn\ln m}/m$ the last term is $1/m^2$.
:::

::: proof
*Part 1.* The values $h_1(y), \dots, h_k(y)$ are independent of the filter and of each other. Given the filter, each of them lands on a $1$ with probability $(m - X)/m$, so all of them do with probability $(1 - X/m)^k$. Taking the expectation gives $\rho$.

*Part 2.* Since $1 - x \le e^{-x}$, we have $p_0 = (1 - \frac{1}{m})^{kn} \le e^{-kn/m}$, which gives the first inequality. Let $\varphi(t) = (1 - t/m)^k$, which is convex on the open interval $(-1, m)$ that contains all values of $X$. Jensen's inequality (@thm:jensen) gives $\rho = \mathbb{E}\varphi(X) \ge \varphi(\mathbb{E}X) = (1 - p_0)^k$. For $k = 1$ the function $\varphi$ is affine, so equality holds. For $k \ge 2$ the function $\varphi$ is strictly convex, so $\varphi(t) > \varphi(\mu) + \varphi'(\mu)(t - \mu)$ for $t \ne \mu = \mathbb{E}X$. Now $X$ is not constant: all $kn \ge 2$ values may be equal, which gives $X = m - 1$, or two of them may differ, which gives $X \le m - 2$, and both have positive probability. So $X \ne \mu$ with positive probability, and taking expectations gives $\rho > \varphi(\mu)$.

*Part 3.* We have $\ln(1 - \frac{1}{m}) = -\ln(1 + \frac{1}{m - 1}) \ge -\frac{1}{m - 1}$, so $p_0 \ge e^{-kn/(m-1)}$. Let $G$ be the event $X/m > p_0 - \delta$. On $G$,
$$ \Bigl(1 - \frac{X}{m}\Bigr)^k \le (1 - p_0 + \delta)^k \le \bigl(1 - e^{-kn/(m-1)} + \delta\bigr)^k . $$
Off $G$ the variable $(1 - X/m)^k$ is at most $1$, and $\mathbb{P}(G^c) = \mathbb{P}(X - \mathbb{E}X \le -\delta m) \le e^{-2\delta^2 m^2/(kn)}$ by @prop:hash-bloom-zeros. Adding the two parts bounds $\rho$. For the given $\delta$, the exponent is $2\delta^2 m^2/(kn) = 2\ln m$.
:::

So the classical formula is too low, but only a little when $m$ is large. For $m = 8n$, $k = 6$ and $n = 10^6$, part 3 with $\delta = 0.001221$ gives the upper bound $0.021878$, so the true rate lies between $0.02158$ and $0.02188$.

For small filters the error is large. The number of ones is $m - X$, and by the count of surjections, $m - X = j$ has probability $\binom{m}{j} j!\,S(kn, j)/m^{kn}$, where $S(N, j)$ is a Stirling number of the second kind. So
$$ \rho = \sum_{j=1}^{m} \Bigl(\frac{j}{m}\Bigr)^k \binom{m}{j} \frac{j!\,S(kn, j)}{m^{kn}} , $$ {#eq:hash-bloom-exact}
which is the exact law of [@boseetal2008]. The test `TestBloomExact` computes it with exact fractions, and checks it by brute force in small cases. It finds the exact rate larger than $(1 - p_0)^k$ for all $m \le 12$, $n \le 4$ and $2 \le k \le 6$. For $m = 8$, $n = 1$ and $k = 6$ the exact rate is $0.043438$, against $(1 - p_0)^k = 0.028046$ and $(1 - e^{-kn/m})^k = 0.021577$. In large filters the numbers come close. The test `TestBloomSim` made $100$ filters with $m = 8000$, $n = 1000$ and $k = 6$, with the generator `rand.NewPCG(2026, 8)`, and asked $10^5$ new queries of each. The mean number of zeros was $3779.52$, against $\mathbb{E}X = 3778.76$. The share of false "yes" answers was $0.021498$, against $(1 - p_0)^k = 0.021583$, about one standard error away.

::: pitfall pit:hash-bloom-rate (The rate is for one query)
The rate $\rho$ is the probability of a false "yes" for one query $y$ that does not depend on the functions. It is not the share of false "yes" answers in a fixed filter, which is $(1 - X/m)^k$ and varies from filter to filter. A repeated query for the same $y$ gets the same answer, so repeated queries are not independent trials.
:::

::: check chk:hash-bloom

1. Can a Bloom filter answer "no" for a key of $S$?
2. For $m = 16$, $k = 3$ and $n = 3$, what is $\mathbb{E}X$?
3. Why is $\rho$ equal to $(1 - p_0)^k$ when $k = 1$?
:::
