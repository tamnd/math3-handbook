---
title: The divergence of two laws
---

The cost of a wrong belief in @eq:mutu-cost is a sum over the two sides of a coin. The same sum makes sense for each finite set.

As in Chapter 1 we put $0 \log 0 = 0$. We also put $0 \log \frac0t = 0$ for each $t \ge 0$, and $s \log \frac s0 = \infty$ for $s > 0$. The last rule says that a belief can be infinitely wrong: it gives the probability $0$ to something that happens.

::: definition def:mutu-divergence (Divergence of two laws) {lean="none: Mathlib has it for finite measures and in nats as InformationTheory.klDiv"}
Let $p$ and $q$ be laws on the finite set $\mathcal{X}$. The **divergence of two laws** $p$ and $q$ is
$$ D(p \,\Vert\, q) = \sum_{x \in \mathcal{X}} p(x) \log \frac{p(x)}{q(x)} . $$ {#eq:mutu-divergence}
It is $\infty$ if there is an $x$ with $q(x) = 0 < p(x)$, and it is a finite number if there is no such $x$. For two coins with the chances $a$ and $b$ we write
$$ d(a \,\Vert\, b) = a \log \frac ab + (1 - a) \log \frac{1 - a}{1 - b} . $$ {#eq:mutu-two-coins}
:::

The first law is the true one, and the second law is the belief. The order matters.

The divergence has many names. In P2 it is the Kullback-Leibler divergence, in P3 it is the relative entropy, and P8 works with a functional that is called entropy. These volumes use the natural logarithm. So their numbers are the numbers here times $\ln 2 = 0.693$.

::: example ex:mutu-two-coins (The two mistakes of the player)
The two costs of @sec:mutu-opening are $d(0.5 \,\Vert\, 0.9) = 0.737$ and $d(0.9 \,\Vert\, 0.5) = 0.531$. For the belief in a fair coin, @eq:mutu-two-coins is $d(a \,\Vert\, \frac12) = 1 - h(a)$, with the entropy $h(a)$ of a coin. So $d(a \,\Vert\, \frac12)$ is at most $1$. The other direction has no bound: $d(\frac12 \,\Vert\, b)$ tends to $\infty$ as $b \to 0$ or $b \to 1$. @fig:mutu-divergence shows both.
:::

::: figure fig:mutu-divergence {fig=p5-mutu-divergence width=1.0 panels=2}
Left: the cost $d(0.5 \,\Vert\, b)$ of the belief $b$ when the coin is fair. It is $0$ for $b = 0.5$ and grows without bound at both ends. Right: the cost $d(a \,\Vert\, 0.5)$ of the belief in a fair coin when the chance is $a$. It is never more than $1$. The dots are the two mistakes of the player, $0.737$ and $0.531$.
:::

The entropy measures the cost of a law for a player who knows it, and the divergence is what a wrong belief adds. If $D(p \,\Vert\, q) < \infty$, we can split the logarithm of the quotient, and
$$ \sum_{x : p(x) > 0} p(x) \log \frac1{q(x)} = H(p) + D(p \,\Vert\, q) . $$ {#eq:mutu-cross}
In the example with eight letters this is $4.25 = 3 + 1.25$.

## The divergence is never negative

::: theorem thm:mutu-nonnegative (The divergence is never negative) {lean="none: Mathlib has the case of equality as InformationTheory.klDiv_eq_zero_iff"}
For all laws $p$ and $q$ on $\mathcal{X}$, $D(p \,\Vert\, q) \ge 0$, with equality exactly if $p = q$.
:::

::: proof
If $D(p \,\Vert\, q) = \infty$, then $p(x) > 0 = q(x)$ for some $x$. So $p \ne q$, and the inequality is strict. Let $D(p \,\Vert\, q) < \infty$. Then both sums in
$$ D(p \,\Vert\, q) = \sum_{x : p(x) > 0} p(x) \log \frac1{q(x)} - \sum_{x : p(x) > 0} p(x) \log \frac1{p(x)} $$
are finite. By @lem:entr-gibbs the first sum is at least the second one, and they are equal exactly if $q = p$.
:::

So a true belief is the only one that costs nothing. For the uniform law $u$ on $m$ letters, $D(p \,\Vert\, u) = \log m - H(p)$. The theorem says again that $H(p) \le \log m$, and it says what is missing: the divergence from the uniform law.

## The log sum inequality

Many inequalities of this chapter compare a sum of terms $a_i \log(a_i/b_i)$ with one term for the totals. Take $a = (3, 1)$ and $b = (1, 1)$. The sum is $3 \log 3 + 0 = 4.755$. The totals give $4 \log \frac42 = 4$. Adding up before taking the quotient loses something.

::: lemma lem:mutu-log-sum (Log sum inequality) {lean="none: a new tie, two terms are the Lean exercise of this chapter"}
Let $a_1, \ldots, a_n$ and $b_1, \ldots, b_n$ be nonnegative numbers with the sums $a$ and $b$. The **log sum inequality** is
$$ \sum_{i=1}^n a_i \log \frac{a_i}{b_i} \ge a \log \frac ab . $$ {#eq:mutu-log-sum}
Equality holds exactly if $a_i b = b_i a$ for all $i$. This includes the case that both sides are $\infty$.
:::

::: proof
Let $a = 0$. Then all $a_i$ are $0$, both sides are $0$, and $a_i b = 0 = b_i a$.

Let $a > 0$ and $b = 0$. Then all $b_i$ are $0$ and some $a_i$ is positive. Both sides are $\infty$, and $a_i b = 0 = b_i a$ for all $i$.

Let $a > 0$ and $b > 0$. Then $p_i = a_i/a$ and $q_i = b_i/b$ are two laws. If $b_i = 0 < a_i$ for some $i$, the left side is $\infty$, and the right side is finite. Here $a_i b > 0 = b_i a$, as claimed. If there is no such $i$, then all terms are finite. For $a_i > 0$ we have $\log \frac{a_i}{b_i} = \log \frac{p_i}{q_i} + \log \frac ab$, so
$$ \sum_{i=1}^n a_i \log \frac{a_i}{b_i} = a \, D(p \,\Vert\, q) + a \log \frac ab . $$
By @thm:mutu-nonnegative this is at least $a \log \frac ab$, with equality exactly if $p = q$. This means $a_i b = b_i a$ for all $i$.
:::

In the example $D(p \,\Vert\, q)$ is the divergence of $(\frac34, \frac14)$ from $(\frac12, \frac12)$, which is $0.189$. The gap is $4 \cdot 0.189 = 0.755$.

## The chain rule

Let $p$ and $q$ be laws on pairs $(x, y)$. We compare them in two steps: first the laws of $x$, then the laws of $y$ for a given $x$. Write $p(x, y) = p_1(x) V_x(y)$ and $q(x, y) = q_1(x) W_x(y)$. Here $p_1$ and $q_1$ are the marginals on $\mathcal{X}$, and $V_x$ and $W_x$ are the conditional laws. If $p_1(x) = 0$ or $q_1(x) = 0$, any law may stand for $V_x$ or $W_x$.

::: proposition prop:mutu-divergence-chain (Chain rule for the divergence) {lean="none: Mathlib has a form for kernels as InformationTheory.klDiv_compProd_eq_add"}
For laws $p$ and $q$ on $\mathcal{X} \times \mathcal{Y}$ as above,
$$ D(p \,\Vert\, q) = D(p_1 \,\Vert\, q_1) + \sum_{x : p_1(x) > 0} p_1(x) \, D(V_x \,\Vert\, W_x) . $$ {#eq:mutu-divergence-chain}
Both sides can be $\infty$. In particular $D(p^n \,\Vert\, q^n) = n D(p \,\Vert\, q)$ for laws $p$ and $q$ on $\mathcal{X}$ and $n \ge 1$.
:::

::: proof
If $q_1(x) = 0 < p_1(x)$ for some $x$, then $D(p_1 \,\Vert\, q_1) = \infty$. Some $y$ has $p(x, y) > 0 = q(x, y)$, so the left side is also $\infty$. Suppose that there is no such $x$. Then a pair with $p(x, y) > 0$ has $q(x, y) = 0$ exactly if $W_x(y) = 0 < V_x(y)$. So again both sides are $\infty$ at the same time.

In the remaining case all terms are finite. For $p(x, y) > 0$ we have
$$ \log \frac{p(x, y)}{q(x, y)} = \log \frac{p_1(x)}{q_1(x)} + \log \frac{V_x(y)}{W_x(y)} . $$
Multiply by $p_1(x) V_x(y)$ and add over all pairs. Since $\sum_y V_x(y) = 1$, the first part gives $D(p_1 \,\Vert\, q_1)$. The second part gives the sum in @eq:mutu-divergence-chain.

For $p^n$ and $q^n$ the last sample is independent of the first $n - 1$ samples. So $V_x = p$ and $W_x = q$ for each word $x$ of length $n - 1$, and $D(p^n \,\Vert\, q^n) = D(p^{n-1} \,\Vert\, q^{n-1}) + D(p \,\Vert\, q)$. Induction on $n$ gives the claim.
:::

So $100$ tosses of the first player cost $100 \cdot 0.737 = 73.7$ doublings, as in @sec:mutu-opening.

## It is no metric

::: pitfall pit:mutu-metric (The divergence is not a distance)
The divergence is positive for two different laws, and $0$ for equal laws. A distance needs more. It is not symmetric: $0.737$ and $0.531$ in @ex:mutu-two-coins. The triangle inequality also fails. For the chances $0.5$, $0.7$ and $0.9$ we have
$$ d(0.5 \,\Vert\, 0.7) + d(0.7 \,\Vert\, 0.9) = 0.1258 + 0.2217 = 0.3475 < 0.7370 = d(0.5 \,\Vert\, 0.9) . $$
Two small mistakes together can cost more than twice the price of each. A better comparison is the square of a distance: a step of double size costs about four times as much. @sec:mutu-pinsker and @sec:mutu-max-entropy make this precise.
:::

::: check chk:mutu-divergence
1. Compute $D(p \,\Vert\, q)$ and $D(q \,\Vert\, p)$ for $p = (\frac12, \frac12, 0)$ and $q = (\frac14, \frac14, \frac12)$.
2. Let $p$ be a law on $\mathcal{X}$, let $A$ be a set with $p(A) > 0$, and let $p_A(x) = p(x)/p(A)$ for $x \in A$ and $p_A(x) = 0$ elsewhere. Compute $D(p_A \,\Vert\, p)$.
3. For which nonnegative numbers is the log sum inequality with $b_1 = \cdots = b_n = 1$ an equality?
:::
