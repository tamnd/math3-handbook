---
title: When is an input law the best one?
---

Suppose somebody gives you an input law and says that it is the best. You cannot compare it with all other laws one by one. This section gives a test with one number for each input letter.

The numbers are the divergences $D(W_x \,\Vert\, q)$ of the rows from the output law $q$. By @eq:cpty-mean the information is their mean. We first look at what happens if we replace $q$ by another law $r$.

::: lemma lem:cpty-compensation (A wrong output law) {lean="none: not in Mathlib"}
Let $W$ be a channel, $p$ a law on $\mathcal{X}$ with the output law $q = pW$, and $r$ a law on $\mathcal{Y}$. Then
$$ \sum_{x} p(x) \, D(W_x \,\Vert\, r) = I(p, W) + D(q \,\Vert\, r) , $$ {#eq:cpty-compensation}
where both sides can be $\infty$.
:::

::: proof
Suppose first that there is a letter $y$ with $r(y) = 0 < q(y)$. Then $D(q \,\Vert\, r) = \infty$. Since $q(y) = \sum_x p(x) W(y \mid x)$, some $x$ has $p(x) > 0$ and $W(y \mid x) > 0$. So $D(W_x \,\Vert\, r) = \infty$, and both sides are $\infty$.

Now let $r(y) > 0$ for each $y$ with $q(y) > 0$. If $p(x) > 0$ and $W(y \mid x) > 0$, then $q(y) \ge p(x) W(y \mid x) > 0$ and so $r(y) > 0$. For such a pair
$$ \log \frac{W(y \mid x)}{r(y)} = \log \frac{W(y \mid x)}{q(y)} + \log \frac{q(y)}{r(y)} , $$
and all numbers are finite. Multiply by $p(x) W(y \mid x)$ and add over all such pairs. The left sides give the left side of @eq:cpty-compensation. The first terms on the right give $I(p, W)$ by @eq:cpty-mean. The last terms give $\sum_{y : q(y) > 0} q(y) \log \frac{q(y)}{r(y)} = D(q \,\Vert\, r)$.
:::

The left side is the mean cost, beyond the entropy of each row, of a reader who believes in the output law $r$. The belief $q$ is the best one, and each other belief costs $D(q \,\Vert\, r)$ more. A mean is at most the largest of its numbers, so the lemma gives for all laws $p$ and $r$
$$ I(p, W) \le \max_{x} D(W_x \,\Vert\, r) , \qquad \text{and so} \qquad C \le \max_{x} D(W_x \,\Vert\, r) . $$ {#eq:cpty-upper}
Each law $p$ gives a lower bound $I(p, W)$ for the capacity, and each law $r$ gives an upper bound. If the two numbers agree, the capacity is found. The theorem says that they agree for a best law and its output.

::: theorem thm:cpty-kkt (Test for a best input law) {lean="none: not in Mathlib"}
Let $W$ be a channel and $p$ a law on $\mathcal{X}$ with the output law $q = pW$. Then $p$ is a best input law exactly if there is a number $K$ with
$$ D(W_x \,\Vert\, q) \le K \quad \text{for each } x \in \mathcal{X} , \qquad D(W_x \,\Vert\, q) = K \quad \text{if } p(x) > 0 . $$ {#eq:cpty-kkt}
In this case $K = C$.
:::

::: proof
*The condition is enough.* Let @eq:cpty-kkt hold. By @eq:cpty-mean, $I(p, W)$ is a mean of numbers equal to $K$, so $C \ge I(p, W) = K$. And @eq:cpty-upper with $r = q$ gives $C \le K$. So $p$ is a best law and $K = C$.

*The condition is necessary.* Let $p$ be a best law and fix a letter $x$. For $0 < \lambda < 1$ we move a little weight to $x$:
$$ p_\lambda = (1 - \lambda) p + \lambda \delta_x , \qquad q_\lambda = p_\lambda W = (1 - \lambda) q + \lambda W_x . $$
The information of $p_\lambda$ is a mean of divergences from $q_\lambda$. We split off the part of $\delta_x$ and use @lem:cpty-compensation for $p$ and $r = q_\lambda$:
$$ I(p_\lambda, W) = (1 - \lambda) \sum_{x'} p(x') D(W_{x'} \,\Vert\, q_\lambda) + \lambda D(W_x \,\Vert\, q_\lambda) \ge (1 - \lambda) C + \lambda D(W_x \,\Vert\, q_\lambda) . $$
The left side is at most $C$. We subtract $(1 - \lambda) C$, divide by $\lambda$, and get
$$ D(W_x \,\Vert\, q_\lambda) \le C \qquad \text{for each } \lambda \in (0, 1) . $$ {#eq:cpty-lambda}

Now let $\lambda \to 0$. The divergence is a finite sum over the letters $y$ with $W(y \mid x) > 0$. Each term satisfies
$$ W(y \mid x) \log \frac{W(y \mid x)}{q_\lambda(y)} \ge W(y \mid x) \log W(y \mid x) , $$ {#eq:cpty-term}
since $q_\lambda(y) \le 1$. So no term can go to $-\infty$. If one of these letters had $q(y) = 0$, then $q_\lambda(y) = \lambda W(y \mid x) \to 0$, and its term would go to $\infty$. This contradicts @eq:cpty-lambda. So $q(y) > 0$ for each $y$ with $W(y \mid x) > 0$. Then every term converges, because $q_\lambda(y) \to q(y) > 0$, and we get $D(W_x \,\Vert\, q) \le C$.

This holds for each $x$. The mean of these numbers under $p$ is $I(p, W) = C$. A mean of numbers that are at most $C$ is $C$ only if each number with a positive weight is equal to $C$. So @eq:cpty-kkt holds with $K = C$.
:::

The test has a meaning. $D(W_x \,\Vert\, q)$ says how much the letter $x$ surprises a reader who knows only the output law. If a letter had more than the others, the sender would gain by using it more often. At the best law all letters in use are equally good, and no unused letter is better.

A best law reaches every output that can be reached at all, as the proof shows. If $W(y \mid x) > 0$ for some $x$, then $q(y) > 0$, although the letter $x$ itself can have $p(x) = 0$.

::: corollary cor:cpty-minimax (Capacity as a radius) {lean="none: not in Mathlib"}
For each channel $W$,
$$ C = \min_{q} \max_{x} D(W_x \,\Vert\, q) , $$ {#eq:cpty-minimax}
where $q$ runs over all laws on $\mathcal{Y}$. The minimum is reached by exactly one law $q^*$. Each best input law has the output law $q^*$.
:::

::: proof
Let $p$ be a best law and $q^* = pW$. By @thm:cpty-kkt, $\max_x D(W_x \,\Vert\, q^*) = C$. Let $r$ be any law on $\mathcal{Y}$. By @lem:cpty-compensation,
$$ \max_x D(W_x \,\Vert\, r) \ge \sum_x p(x) D(W_x \,\Vert\, r) = C + D(q^* \,\Vert\, r) \ge C . $$ {#eq:cpty-radius-gap}
So the minimum is $C$. If $r$ reaches it, then $D(q^* \,\Vert\, r) = 0$ and $r = q^*$ by @thm:mutu-nonnegative. If $p'$ is another best law, then its output law reaches the minimum too, by the first step. So it is $q^*$.
:::

Think of the divergence as a kind of distance. Then $q^*$ is the center of the rows, and $C$ is the radius: no row is farther away than $C$. The rows with positive weight lie at the distance $C$. The divergence is not symmetric, so this is a picture and not geometry. But it says why the output law is unique while the input law need not be.

::: example ex:cpty-three-rows (Three rows and their center)
Let the channel have the rows $(0.7, 0.2, 0.1)$, $(0.1, 0.8, 0.1)$ and $(0.3, 0.3, 0.4)$. The algorithm of @sec:cpty-blahut finds the input law and its output law
$$ p = (0.4240, 0.4701, 0.1059) , \qquad q = (0.3756, 0.4926, 0.1318) . $$
With more digits, the three divergences $D(W_x \,\Vert\, q)$ all start with 0.328844. By @eq:cpty-upper the largest one bounds the capacity from above, and their mean bounds it from below. So $C = 0.32884$ up to the last digit.

Now replace the third row by $(0.4, 0.5, 0.1)$. The best law is $(0.4822, 0.5178, 0)$ with the output law $q = (0.3893, 0.5107, 0.1)$. The divergences are 0.32198, 0.32198 and 0.00037. The third letter is far below the others, so the test allows its weight 0. No use of this letter can help.
:::

@fig:cpty-radius draws both channels. The curve starts and ends on the lower side of the triangle. The points between the curve and this side have a smaller divergence from $q^*$ than $C$.

::: figure fig:cpty-radius {fig=p5-cpty-radius width=1.0 panels=2}
The rows of the two channels of @ex:cpty-three-rows as points in the triangle of all laws on three outputs. The ring is the center $q^*$. The curve contains the laws $r$ with $D(r \,\Vert\, q^*) = C$. Left: all three rows lie on the curve. Right: the third row lies inside, and its input letter has the weight 0.
:::

::: check chk:cpty-kkt
1. A channel has the rows $(1, 0)$, $(0, 1)$ and $(\frac12, \frac12)$. Show with the test that the law $(\frac12, \frac12, 0)$ is best.
2. For the Z-channel with the error $\frac12$ take $r = (\frac34, \frac14)$. Which upper bound for $C$ do you get? How far is it from $I(p, W)$ for the uniform law $p$?
3. A channel has the best law $(\frac12, \frac12, 0)$ and $C = 0.4$, and the third row has the divergence 0.4 from $q^*$ too. Does this mean that there is a second best law?
:::
