---
title: Janson's inequality
---

The upper bound pays for the dependent pairs with the term $\Delta/2$ in the exponent. When $\Delta$ is small against $\mu$, the two sides of the estimate meet.

## The inequality

The following theorem is **Janson's inequality**. The proof is the one of R. Boppana and J. Spencer [@boppanaspencer1989]. It conditions on the earlier events and uses Harris's inequality for each event in turn.

::: theorem thm:jsn-janson (Janson's inequality) {lean="none: Janson's inequality is not in Mathlib; the proof uses Harris and conditional probabilities"}
In the setting of @def:jsn-setting,
$$ \mathbb{P}\Big( \bigcap_{i=1}^{m} A_i^c \Big) \le e^{-\mu + \Delta/2} . $$ {#eq:jsn-janson}
:::

::: proof
For $m = 0$ both sides are $1$. Let $m \ge 1$, and for $1 \le i \le m + 1$ let $C_i = \bigcap_{j < i} A_j^c$, so that $C_1$ is the whole space and $C_{m+1}$ is the event of the theorem. If some $\mathbb{P}(C_i) = 0$, then $\mathbb{P}(C_{m+1}) = 0$, since $C_{m+1} \subseteq C_i$. So let all $\mathbb{P}(C_i) > 0$. We show, for each $i \le m$,
$$ \mathbb{P}(A_i \mid C_i) \ge \mathbb{P}(A_i) - \sum_{j < i, \, j \sim i} \mathbb{P}(A_i \cap A_j) . $$ {#eq:jsn-step}
If $\mathbb{P}(A_i) = 0$, the right side is at most $0$, and @eq:jsn-step holds. Let $\mathbb{P}(A_i) > 0$. Split $C_i = D \cap I$, where $D = \bigcap_{j < i, \, j \sim i} A_j^c$ and $I = \bigcap_{j < i, \, j \not\sim i} A_j^c$. Then $\mathbb{P}(I) \ge \mathbb{P}(C_i) > 0$, and
$$ \mathbb{P}(A_i \mid C_i) = \frac{\mathbb{P}(A_i \cap D \cap I)}{\mathbb{P}(D \cap I)} \ge \frac{\mathbb{P}(A_i \cap D \cap I)}{\mathbb{P}(I)} . $$
The event $I$ depends only on the points outside $B_i$, and $A_i$ only on the points of $B_i$, so $\mathbb{P}(A_i \cap I) = \mathbb{P}(A_i) \, \mathbb{P}(I)$. Hence the right side equals $\mathbb{P}(A_i) \, \mathbb{P}(D \cap I \mid A_i) / \mathbb{P}(I \mid A_i)$.

Given $A_i$, the set $R$ holds the points of $B_i$ with probability $1$, and each other point $x$ with probability $p_x$, independently. So the conditional law of $R$ is the product measure with $p'_x = 1$ for $x \in B_i$ and $p'_x = p_x$ otherwise. Under this measure $D$ and $I$ are intersections of decreasing events, so they are down-sets. By @thm:corr-harris, $\mathbb{P}(D \cap I \mid A_i) \ge \mathbb{P}(D \mid A_i) \, \mathbb{P}(I \mid A_i)$. So
$$ \mathbb{P}(A_i \mid C_i) \ge \mathbb{P}(A_i) \, \mathbb{P}(D \mid A_i) \ge \mathbb{P}(A_i) \Big( 1 - \sum_{j < i, \, j \sim i} \mathbb{P}(A_j \mid A_i) \Big) , $$
by the union bound for $D^c$. This is @eq:jsn-step.

Now $\mathbb{P}(C_{i+1}) = \mathbb{P}(C_i) \big( 1 - \mathbb{P}(A_i \mid C_i) \big)$. By @eq:jsn-step and $1 + x \le e^x$,
$$ \mathbb{P}(C_{m+1}) = \prod_{i=1}^{m} \big( 1 - \mathbb{P}(A_i \mid C_i) \big) \le \exp\Big( -\sum_{i=1}^{m} \mathbb{P}(A_i) + \sum_{i=1}^{m} \sum_{j < i, \, j \sim i} \mathbb{P}(A_i \cap A_j) \Big) . $$
Each unordered pair $\{i, j\}$ with $i \sim j$ appears once in the double sum and twice in $\Delta$. So the exponent is $-\mu + \Delta/2$.
:::

Conditioning on the earlier independent events costs nothing, and the earlier dependent events lower the conditional probability of $A_i$ by at most their union bound. The term $\Delta/2$ is needed. For $B_1 = B_2 = \{1\}$ and $p_1 = 1/2$ the two events are equal, with $\mu = 1$ and $\Delta = 1$. The probability of neither is $1/2$, more than $e^{-\mu} \approx 0.37$ and less than $e^{-1/2} \approx 0.61$.

Together with @eq:jsn-harris, the theorem gives two sides. If each $\mathbb{P}(A_i) \le \varepsilon < 1$, then
$$ e^{-\mu / (1 - \varepsilon)} \le \mathbb{P}\Big( \bigcap_{i=1}^{m} A_i^c \Big) \le e^{-\mu + \Delta/2} . $$ {#eq:jsn-two-sides}
So for a sequence of families with $\varepsilon \to 0$ and $\Delta = o(\mu)$, the logarithm of the probability is $-(1 + o(1)) \mu$.

::: proposition prop:jsn-triangle-free (No triangle in G(n, p)) {lean="none: rests on thm:jsn-janson"}
Let $n \ge 3$, let $X$ be the number of triangles of $G(n, p)$, and let $\mu = \binom{n}{3} p^3$ and $\Delta = 3 (n - 3) p^2 \mu$.

1. If $0 \le p < 1$, then $e^{-\mu / (1 - p^3)} \le \mathbb{P}(X = 0) \le e^{-\mu + \Delta/2}$. So if $p > 0$ and $p \, n^{1/2} \to 0$, then $\ln \mathbb{P}(X = 0) = -(1 + o(1)) \mu$.
2. If $3 (n - 3) p^2 \ge 1$, then $(1 - p)^{\binom{n}{2}} \le \mathbb{P}(X = 0) \le e^{-n^2 p / 36}$.
:::

::: proof
1. This is @eq:jsn-two-sides for @ex:jsn-triangles, with $\varepsilon = p^3$. If $p \, n^{1/2} \to 0$, then $\Delta / \mu = 3 (n - 3) p^2 \to 0$ and $p^3 \to 0$.
2. The graph with no edges has no triangle, and this gives the lower bound. The condition says $\Delta \ge \mu$, and $\mu > 0$. So @thm:jsn-extended below gives $\mathbb{P}(X = 0) \le e^{-\mu^2/(2\Delta)}$, with
$$ \frac{\mu^2}{2 \Delta} = \frac{\mu}{6 (n - 3) p^2} = \frac{n (n - 1)(n - 2) \, p}{36 (n - 3)} \ge \frac{n^2 p}{36} , $$
since $(n - 1)(n - 2) \ge n (n - 3)$.
:::

At $p = c/n$ the bounds of part 1 tend to $e^{-c^3/6}$, the limit of @prop:gnp-cycles-poisson. For $3(n - 3)p^2 \ge 1$ and $p \le 1/2$ both bounds of part 2 are $e^{-\Theta(n^2 p)}$, since $\ln(1 - p) \ge -2p$ there. So the order of $-\ln \mathbb{P}(X = 0)$ changes from $n^3 p^3$ to $n^2 p$ near $p = n^{-1/2}$.

## Bounds and estimates

A program computes both bounds for the triangles from the formulas of @ex:jsn-triangles.

::: algorithm alg:jsn-bounds (The bounds of Harris and Janson for triangles)
1. compute $\mu = \binom{n}{3} p^3$ and $\Delta = 3(n - 3) p^2 \mu$, both $0$ for $n < 3$
2. compute the lower bound $(1 - p^3)^{\binom{n}{3}}$ as $\exp\big(\binom{n}{3} \ln(1 - p^3)\big)$, with a function for $\ln(1 + x)$ that stays accurate for small $x$
3. compute the upper bound as the least of $1$ and $e^{-\mu + \Delta/2}$, and, if $\Delta \ge \mu > 0$, of $e^{-\mu^2/(2\Delta)}$
4. return the two bounds
:::

```go file=examples/D4/janson/janson.go region=bounds
mu, delta := TriangleMuDelta(n, p)
harris = 1.0
if n >= 3 {
    // math.Log1p keeps the bound accurate when p^3 is tiny; at p = 1 it gives -Inf and harris = 0.
    harris = math.Exp(binom(n, 3) * math.Log1p(-p*p*p))
}
janson = math.Min(1, math.Exp(-mu+delta/2))
if delta >= mu && mu > 0 {
    janson = math.Min(janson, math.Exp(-mu*mu/(2*delta)))
}
```

For $G(6, 1/2)$ the program gives $0.0692$ and $0.574$ around the exact value $0.177$. Here $e^{-\mu + \Delta/2} \approx 1.37$ says nothing, and the bound $0.574$ comes from the extended form below. For $G(100, 0.03)$ the bounds are $0.0127$ and $0.0225$. @fig:jsn-bounds divides the bounds and the estimates by $e^{-\mu}$. The test of the package draws $20000$ samples for each of the ten values of $p$ with its own seed, and it checks that each estimate lies between the bounds up to three standard errors.

::: figure fig:jsn-bounds {fig=d4-jsn-bounds width=1}
The bounds of Harris (gray) and Janson (blue) on the probability that $G(100, p)$ has no triangle, and the estimates of @fig:jsn-opening (seed 2026) with bars of two standard errors, all divided by $e^{-\mu}$. Harris's bound stays within $0.001$ of $1$. At $pn = 3$ the estimate is $1.50$ and Janson's bound $1.77$ times $e^{-\mu}$. The estimates at $pn = 0.3$, $0.9$ and $1.8$ lie above Janson's bound by at most $1.1$ standard errors.
:::

## The extended form

For $\Delta \ge \mu$ the bound $e^{-\mu + \Delta/2}$ is at least $e^{-\mu/2}$, and for $\Delta \ge 2\mu$ it is at least $1$. A smaller family of events has a smaller $\Delta$, and the right choice of a subfamily gives a useful bound.

::: theorem thm:jsn-extended (The extended Janson inequality) {lean="none: rests on thm:jsn-janson"}
In the setting of @def:jsn-setting, suppose that $\Delta \ge \mu > 0$. Then
$$ \mathbb{P}\Big( \bigcap_{i=1}^{m} A_i^c \Big) \le e^{-\mu^2 / (2 \Delta)} . $$ {#eq:jsn-extended}
:::

::: proof
For a set $S \subseteq [m]$ let $\mu_S = \sum_{i \in S} \mathbb{P}(A_i)$, and let $\Delta_S$ be the sum of $\mathbb{P}(A_i \cap A_j)$ over the ordered pairs $i, j \in S$ with $i \sim j$. The events $A_i$ with $i \in S$ are again in the setting of @def:jsn-setting. By @thm:jsn-janson,
$$ \mathbb{P}\Big( \bigcap_{i=1}^{m} A_i^c \Big) \le \mathbb{P}\Big( \bigcap_{i \in S} A_i^c \Big) \le e^{-\mu_S + \Delta_S / 2} . $$
Now let $S$ be random, with each $i$ in $S$ with probability $q \in [0, 1]$, independently. A single index is in $S$ with probability $q$, and a pair $i \ne j$ with probability $q^2$, so $\mathbb{E}[\mu_S - \Delta_S/2] = q \mu - q^2 \Delta / 2$. Some set $S$ has $\mu_S - \Delta_S/2$ at least this mean. Take $q = \mu / \Delta$, which lies in $(0, 1]$. Then $q \mu - q^2 \Delta/2 = \mu^2/\Delta - \mu^2/(2\Delta) = \mu^2/(2\Delta)$.
:::

The two forms together give, for $\mu > 0$,
$$ \mathbb{P}\Big( \bigcap_{i=1}^{m} A_i^c \Big) \le \exp\Big( -\frac12 \min\Big( \mu, \frac{\mu^2}{\Delta} \Big) \Big) , $$ {#eq:jsn-combined}
where $\mu^2/\Delta$ is read as $+\infty$ for $\Delta = 0$. Indeed, for $\Delta < \mu$ the exponent of @eq:jsn-janson is at most $-\mu/2$.

::: example ex:jsn-k4 (No copy of $K_4$ in $G(100, p)$)
Let $B_S$ be the six pairs of a $4$-set $S$ of vertices. Two $4$-sets are dependent when they share $2$ or $3$ vertices, and then their union holds $11$ or $9$ edges. So
$$ \mu = \binom{n}{4} p^6 , \qquad \Delta = \binom{n}{4} \Big( 6 \binom{n - 4}{2} p^{11} + 4 (n - 4) p^9 \Big) . $$
For $n = 100$ and $p = 0.1$ we get $\mu = 3.92$ and $\Delta = 2.58$, and Janson's bound is $e^{-2.63}$. At $p = 0.1114$ the two sums are equal. For larger $p$ the bound $e^{-\mu + \Delta/2}$ turns up, and it passes $1$ at $p = 0.132$. At $p = 0.3$ we have $\mu = 2859$, and the extended form gives $e^{-18.6}$. @fig:jsn-extended shows the three bounds against $p$.
:::

::: figure fig:jsn-extended {fig=d4-jsn-extended width=1}
The natural logarithm of three bounds on the probability that $G(100, p)$ has no copy of $K_4$. Janson's bound (blue) has its least value, about $-3.95$, near $p = 0.117$, and passes $0$ at $p = 0.132$. The extended form (orange) starts where $\Delta = \mu$, at the dashed line $p = 0.1114$, and falls to $-18.6$ at $p = 0.3$. Harris's lower bound (gray) falls below $-20$ before $p = 0.14$.
:::

For large $p$ the term $6 \binom{n-4}{2} p^{11}$ dominates $\Delta$, and $\mu^2 / \Delta$ is about $n^2 p / 72$. The lower bound of Harris is about $e^{-\mu}$, with $\mu$ of the order $n^4 p^6$. So for $K_4$ the two sides are far apart at large $p$. For triangles, part 2 of @prop:jsn-triangle-free shows that the extended form gives the right order.

::: check chk:jsn-janson
1. Where does the proof of @thm:jsn-janson use that $A_i$ and $I$ are independent?
2. Check @eq:jsn-janson for $\Omega = \{1, 2, 3\}$, each $p_x = 1/2$, $B_1 = \{1, 2\}$ and $B_2 = \{2, 3\}$.
3. For which $q$ does the proof of @thm:jsn-extended give $e^{-\mu + \Delta/2}$?
:::
