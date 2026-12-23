---
title: Energy and Frostman's lemma
---

Upper bounds for a dimension come from covers. Lower bounds come from measures: if $\mu$ lives on $A$ and small balls have little mass, then every cover needs many sets. This is the mass distribution principle (@thm:haus-mass-distribution). For compact sets, Frostman's lemma says that this method never fails.

## Loads on dyadic cubes

The *dyadic cubes* of $\mathbb{R}^n$ with the side $\ell = 2^{-k}$, $k \in \mathbb{Z}$, are the products of intervals $[i 2^{-k}, (i + 1) 2^{-k})$ with $i \in \mathbb{Z}$. Two of them are disjoint, or one contains the other. We write $\ell(Q)$ for the side of $Q$. Think of $\ell(Q)^s$ as the *capacity* of $Q$: the largest load that $Q$ can carry. We put mass on some small cubes until no more fits.

::: lemma lem:mdns-greedy (A full load)
Let $0 < s \le n$, let $Q_0$ be a dyadic cube, and let $I_1, I_2, \dots$ be finitely or countably many disjoint dyadic cubes in $Q_0$, at least one. Then there are numbers $t_i \ge 0$ such that the measure $\mu(B) = \sum_i t_i \, |B \cap I_i|$ satisfies

1. $\mu(Q) \le \ell(Q)^s$ for every dyadic cube $Q \subset Q_0$;
2. $\mu(Q_0) = \sum_j \ell(Q_j)^s$ for countably many disjoint dyadic cubes $Q_j \subset Q_0$ whose union contains all $I_i$.

So $\mu(Q_0) \ge \dfrac{2^s}{\omega_s n^{s/2}} \, \mathcal{H}^s_\infty \Big( \bigcup_i I_i \Big)$.
:::

::: proof
Choose the numbers one after the other. Let $\mu_i(B) = \sum_{j \le i} t_j |B \cap I_j|$, and let $t_i$ be the largest number $t \ge 0$ with
$$ \mu_{i-1}(Q) + t \, |I_i| \le \ell(Q)^s \qquad \text{for all dyadic } Q \text{ with } I_i \subset Q \subset Q_0 . $$ {#eq:mdns-greedy}
These are finitely many conditions, and $t = 0$ satisfies them because the load before was allowed. So $t_i$ exists, and in one of the conditions there is equality. This cube $Q$ is *full*: it has $\mu_i(Q) = \ell(Q)^s$, and it can take no more later.

*Part 1.* Let $Q \subset Q_0$ be a dyadic cube. If $Q$ contains some of the $I_i$, or if it is disjoint from all of them, then $\mu_i(Q) \le \ell(Q)^s$ for all $i$ by construction, and $\mu(Q)$ is the limit. Otherwise $Q$ is a proper part of one $I_i$. Then, because $s \le n$,
$$ \mu(Q) = \mu(I_i) \, \frac{\ell(Q)^n}{\ell(I_i)^n} \le \ell(I_i)^s \Big( \frac{\ell(Q)}{\ell(I_i)} \Big)^s = \ell(Q)^s . $$

*Part 2.* Each $I_i$ lies in a full cube, and it lies in a maximal full cube, since all are in $Q_0$. The maximal full cubes $Q_j$ are disjoint, and they contain all $I_i$. Hence $\mu(Q_0) = \sum_j \mu(Q_j) = \sum_j \ell(Q_j)^s$. The diameter of $Q_j$ is $\sqrt{n} \, \ell(Q_j)$. So the content of the union is at most $\frac{\omega_s}{2^s} n^{s/2} \sum_j \ell(Q_j)^s$.
:::

The lemma says that the largest load equals the cost of the cheapest cover by dyadic cubes. No load can be larger than the cost of a cover, by part 1, and here both are equal. @fig:mdns-frostman shows an example for $s = 1$ in the plane. The order of the small squares changes the load of each square, but not the sum.

::: figure fig:mdns-frostman {fig=n20-mdns-frostman width=0.95}
(a) A set of squares with the side $\frac18$, and the load of each in units of $\frac18$, for $s = 1$. The squares with thick lines are full. (b) The capacities in the same units, level by level. The total load $\frac78$ is the sum of the sides of the full squares $\frac12 + \frac14 + \frac18$.
:::

## Frostman's lemma

::: theorem thm:mdns-frostman (Frostman's lemma)
Let $A \subset \mathbb{R}^n$ be compact and $s > 0$. The following are equivalent.

1. $\mathcal{H}^s(A) > 0$.
2. $\mathcal{H}^s_\infty(A) > 0$.
3. There is a Radon measure $\mu$ on $\mathbb{R}^n$ with $\mu(\mathbb{R}^n \setminus A) = 0$, $\mu(A) > 0$ and
$$ \mu(\overline{B}(x, r)) \le r^s \qquad \text{for all } x \in \mathbb{R}^n \text{ and } r > 0 . $$ {#eq:mdns-frostman}

If they hold, the measure can be chosen with $\mu(A) \ge \dfrac{\mathcal{H}^s_\infty(A)}{2^{n+s} \, n^{s/2} \, \omega_s}$.
:::

The step from 2 to 3 is **Frostman's lemma**.

::: proof
*From 1 to 2.* Suppose that $\mathcal{H}^s_\infty(A) = 0$. For every $\varepsilon > 0$ there is a cover of $A$ with $\frac{\omega_s}{2^s} \sum_j (\operatorname{diam} U_j)^s < \varepsilon$. Each diameter is less than $2 (\varepsilon/\omega_s)^{1/s}$, which is small with $\varepsilon$. So $\mathcal{H}^s_\delta(A) = 0$ for every $\delta > 0$, and $\mathcal{H}^s(A) = 0$.

*From 3 to 1.* Let $U$ be a closed bounded set that contains a point $x$, and let $d = \operatorname{diam} U$. For $d > 0$ we have $\mu(U) \le \mu(\overline{B}(x, d)) \le d^s$. For $d = 0$ let $r \to 0$ in @eq:mdns-frostman, so $\mu(U) = 0$. Now @thm:haus-mass-distribution with the constant of N20 gives $\mathcal{H}^s(A) \ge \omega_s 2^{-s} \mu(A) > 0$.

*From 2 to 3.* If $s > n$, then $\mathcal{H}^s(A) = 0$, and there is nothing to prove. Let $s \le n$. After a translation $A \subset Q_0 = [0, L)^n$ with a power $L$ of $2$. For $k$ with $2^{-k} \le L$ let $I_1, I_2, \dots$ be the dyadic cubes with the side $2^{-k}$ that meet $A$. They are finitely many, and they cover $A$. Let $\mu_k$ be the measure of @lem:mdns-greedy. Then
$$ \frac{2^s}{\omega_s n^{s/2}} \, \mathcal{H}^s_\infty(A) \le \mu_k(\mathbb{R}^n) \le L^s . $$ {#eq:mdns-frostman-mass}

We estimate the mass of a ball $\overline{B}(x, r)$. Let $\ell$ be the power of $2$ with $2r < \ell \le 4r$. In each coordinate the ball has the width $2r < \ell$, so it meets at most $2$ of the intervals of length $\ell$. Hence it meets at most $2^n$ dyadic cubes with the side $\ell$. If $\ell \le L$, each of them has at most the mass $\ell^s \le (4r)^s$. If $\ell > L$, the whole mass is at most $L^s \le (4r)^s$. In both cases $\mu_k(\overline{B}(x, r)) \le 2^n (4r)^s$.

By @thm:hcov-weak-compactness a subsequence converges weak-star to a Radon measure $\mu'$. All $\mu_k$ live in the bounded set $Q_0$. So their total masses converge to the total mass of $\mu'$, as we see with a function that is $1$ on $\overline{Q_0}$. The measure $\mu_k$ lives in the set of the points at distance at most $\sqrt{n} \, 2^{-k}$ from $A$. A bounded open set at a positive distance from $A$ has measure $0$ for large $k$, and by @prop:hcov-weak-limits for $\mu'$ too. So $\mu'(\mathbb{R}^n \setminus A) = 0$. The same proposition gives $\mu'(B(x, r')) \le 2^n (4r')^s$ for all $r'$, and $r' \to r$ from above gives the bound for the closed ball.

The measure $\mu = 2^{-n-2s} \mu'$ satisfies @eq:mdns-frostman, and the lower bound in @eq:mdns-frostman-mass becomes the bound for $\mu(A)$.
:::

## The energy

::: definition def:mdns-energy (Energy)
Let $\mu$ be a Radon measure on $\mathbb{R}^n$ with $\mu(\mathbb{R}^n) < \infty$ and let $s > 0$. The $s$-**energy of a measure** $\mu$ is
$$ I_s(\mu) = \int \int \frac{d\mu(x) \, d\mu(y)}{|x - y|^s} \in [0, \infty] , $$ {#eq:mdns-energy}
where $|x - y|^{-s} = \infty$ for $x = y$.
:::

For $n = 3$ and $s = 1$ this is, up to a constant, the electric energy of a charge with the distribution $\mu$. If $\mu$ has a point $x$ with $\mu(\{x\}) > 0$, then $I_s(\mu) = \infty$. In general, a finite energy means that the mass is spread out.

::: example ex:mdns-segment-energy (The energy of a segment)
Let $\mu$ be Lebesgue measure on $[0, 1]$. For $0 < s < 1$
$$ I_s(\mu) = 2 \int_0^1 \int_0^x (x - y)^{-s} \, dy \, dx = 2 \int_0^1 \frac{x^{1-s}}{1 - s} \, dx = \frac{2}{(1 - s)(2 - s)} . $$
For $s \ge 1$ the inner integral is $\infty$ for every $x > 0$, so $I_s(\mu) = \infty$. For example, $I_{1/2}(\mu) = \frac83$. The energy tends to $\infty$ for $s \to 1$, and $1$ is the dimension of the segment.
:::

::: lemma lem:mdns-energy (Energy, balls and covers)
Let $\mu$ be a Radon measure on $\mathbb{R}^n$ with $0 < M = \mu(\mathbb{R}^n) < \infty$, and let $s > 0$.

1. If $\mu(\overline{B}(x, r)) \le b \, r^t$ for all $x$ and $r > 0$, with constants $b$ and $t > s$, then $I_s(\mu) \le M^2 + \frac{b s}{t - s} M$.
2. If $I_s(\mu) < \infty$ and $\mu(\mathbb{R}^n \setminus A) = 0$ for a Borel set $A$, then
$$ \mathcal{H}^s_\infty(A) \ge \frac{\omega_s}{2^s} \cdot \frac{M^2}{4 \, I_s(\mu)} . $$ {#eq:mdns-energy-content}
:::

::: proof
*Part 1.* For fixed $x$ the layer-cake formula (@prop:fub-layer-cake) gives
$$ \int \frac{d\mu(y)}{|x - y|^s} = \int_0^\infty \mu \{ y : |x - y|^{-s} > u \} \, du \le M + \int_1^\infty b \, u^{-t/s} \, du = M + \frac{b s}{t - s} , $$
where we used the total mass for $u \le 1$ and the ball of radius $u^{-1/s}$ for $u > 1$. Integrate over $x$.

*Part 2.* Let $E = I_s(\mu)$ and $p(x) = \int |x - y|^{-s} \, d\mu(y)$. The set $G = \{ x \in A : p(x) \le 2E/M \}$ has at least the mass $M/2$. Otherwise $p > 2E/M$ on a set of mass more than $M/2$, and the energy would be more than $E$. Let $A \subset \bigcup_j U_j$. We can take the $U_j$ closed, since the closure has the same diameter. For each $j$ with $U_j \cap G \ne \emptyset$ choose $x_j$ in this set, and let $d_j = \operatorname{diam} U_j$. If $d_j > 0$, then
$$ \frac{\mu(U_j)}{d_j^s} \le \int_{U_j} \frac{d\mu(y)}{|x_j - y|^s} \le \frac{2E}{M} . $$
If $d_j = 0$, then $\mu(U_j) = 0$, since a finite energy excludes point masses. We add these bounds: $\frac M2 \le \mu(G) \le \frac{2E}{M} \sum_j d_j^s$. So $\sum_j d_j^s \ge \frac{M^2}{4E}$ for every cover.
:::

::: corollary cor:mdns-energy-dimension (The dimension by energies)
Let $A \subset \mathbb{R}^n$ be compact. Then $\dim_H A$ is the supremum of the numbers $s > 0$ for which there is a Radon measure $\mu$ with $0 < \mu(A) < \infty$, $\mu(\mathbb{R}^n \setminus A) = 0$ and $I_s(\mu) < \infty$. If there is no such $s$, the supremum is $0$.
:::

::: proof
If $I_s(\mu) < \infty$ for such a measure, then $\mathcal{H}^s(A) \ge \mathcal{H}^s_\infty(A) > 0$ by @lem:mdns-energy, so $\dim_H A \ge s$. Conversely let $0 < s < \dim_H A$, and choose $t$ with $s < t < \dim_H A$. Then $\mathcal{H}^t(A) > 0$, and @thm:mdns-frostman gives a measure on $A$ with $\mu(\overline{B}(x, r)) \le r^t$. By the first part of @lem:mdns-energy its $s$-energy is finite.
:::

For a finite or countable compact set every measure on it has a point mass. So no energy is finite, and the supremum is the one of the empty set, as it must be for dimension $0$. The corollary says nothing about $s = \dim_H A$ itself. There a measure with finite $s$-energy can exist only if $\mathcal{H}^s(A) = \infty$ (@exr:mdns-infinite-measure).

::: check chk:mdns-frostman
1. For which $s$ does the natural measure of the Cantor set satisfy a bound $\nu(\overline{B}(x, r)) \le b \, r^s$?
2. In the proof of @thm:mdns-frostman the measures $\mu_k$ do not live on $A$. Why does the limit?
3. Compute $I_{1/2}$ for Lebesgue measure on $[0, L]$.
:::
