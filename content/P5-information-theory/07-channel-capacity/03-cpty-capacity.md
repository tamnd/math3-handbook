---
title: Capacity
---

Nature gives the channel, and the sender chooses the law of the input. So we take the largest information over all input laws.

::: definition def:cpty-capacity (Channel capacity) {lean="none: not in Mathlib"}
Let $W$ be a channel from $\mathcal{X}$ to $\mathcal{Y}$ with finite alphabets. The **channel capacity** of $W$ is
$$ C(W) = \max_{p} I(p, W) , $$ {#eq:cpty-capacity}
where the maximum runs over all laws $p$ on $\mathcal{X}$. A law $p$ with $I(p, W) = C(W)$ is a *best input law*.
:::

The unit is bits for each use of the channel. We write $C$ if the channel is clear. The definition needs a proof, since a set of numbers can have an upper bound without a largest element.

::: theorem thm:cpty-exists (The maximum exists) {lean="none: not in Mathlib"}
Let $W$ be a channel from $\mathcal{X}$ to $\mathcal{Y}$ with finite alphabets.

1. There is a best input law. The set of all best input laws is closed and convex.
2. $0 \le C \le \log \min(|\mathcal{X}|, |\mathcal{Y}|)$.
3. $C = 0$ exactly if all rows of $W$ are equal.
:::

::: proof
*Part 1.* The laws on $\mathcal{X}$ form the set $\Delta$ of all vectors in $\mathbb{R}^{|\mathcal{X}|}$ with entries at least 0 and the sum 1. It is bounded and closed, so it is compact by @thm:cpt-heine-borel. The function $p \mapsto I(p, W)$ is continuous on $\Delta$ by @prop:mutu-continuous. So it has a largest value by @thm:mcont-extreme-value.

Let $p_k$ be best laws with $p_k \to p$. Then $p \in \Delta$, and $I(p, W) = \lim I(p_k, W) = C$. So the set of best laws is closed. Let $p$ and $p'$ be best laws and $0 \le \lambda \le 1$. The function is concave (@thm:mutu-concave-convex), so
$$ I(\lambda p + (1 - \lambda) p', W) \ge \lambda C + (1 - \lambda) C = C . $$
The left side is at most $C$, so the mixture is a best law too.

*Part 2.* By @prop:mutu-forms, $I(X; Y) \le H(X)$ and $I(X; Y) \le H(Y)$. By @thm:entr-bounds these are at most $\log |\mathcal{X}|$ and $\log |\mathcal{Y}|$. And $I(p, W) \ge 0$ for each $p$, since it is a mean of divergences.

*Part 3.* If all rows are equal to $r$, then $pW = r$ for each $p$, and all divergences in @eq:cpty-mean are 0. So $C = 0$. Conversely let $C = 0$. Take the uniform law $u$ on $\mathcal{X}$. Then
$$ 0 = I(u, W) = \sum_{x} \frac1{|\mathcal{X}|} D(W_x \,\Vert\, uW) . $$
No term is negative, so each one is 0. By @thm:mutu-nonnegative, $W_x = uW$ for each $x$, and all rows are equal.
:::

A channel with one input letter has $C = 0$ by part 3, as it should be. There is nothing to choose, so there is nothing to tell.

A best law need not be unique. For the typewriter we found two, the uniform law on all keys and the uniform law on every second key. By part 1 each mixture of the two is a third one. The reason is that the information depends only on the output law there, by @eq:cpty-typewriter, and all these laws give a uniform output.

::: figure fig:cpty-mutual {fig=p5-cpty-mutual width=1.0}
The information $I(p, W)$ for three channels with the inputs 0 and 1, against the chance of the input 1. The binary symmetric channel has the noise 0.1, the erasure channel has $\alpha = 0.6$, and the Z-channel has the error $\frac12$. The dots mark the largest values.
:::

@fig:cpty-mutual shows the function that we maximize, for three channels. Each curve is concave, so it has no second peak that could deceive a search. For the first two channels the best law is the fair bit. For the Z-channel it is not. The input 1 suffers from the noise, and the best sender uses it less often. The curve has its peak at 0.4, as we compute in @sec:cpty-examples.

::: example ex:cpty-noiseless (When nothing is lost)
Suppose no two rows of $W$ are positive in the same column. Then the output determines the input, so $H(X \mid Y) = 0$ and $I(X; Y) = H(X)$. The largest value is $\log |\mathcal{X}|$, and only the uniform law reaches it.

The converse is true as well. If $C = \log |\mathcal{X}|$, then a best law has $H(X) - H(X \mid Y) = \log |\mathcal{X}|$. So $H(X) = \log |\mathcal{X}|$ and $H(X \mid Y) = 0$. The law is uniform, so each input letter occurs, and the output determines it. Therefore two different rows have no common column with positive entries.
:::

::: pitfall pit:cpty-largest-entropy (The largest input entropy is not the aim)
The uniform law puts the most information into the channel, but the best law gets the most information out. For the Z-channel with the error $\frac12$ the uniform law gives 0.3113 bits, and the best law gives 0.3219 bits.
:::

::: check chk:cpty-capacity
1. A channel has three inputs, and the rows are $(\frac12, \frac12, 0, 0)$, $(0, 0, 1, 0)$ and $(0, 0, 0, 1)$. Find $C$ without a computation.
2. A channel has 100 inputs and 2 outputs. How large can $C$ be, and when is it that large?
3. Why does the maximum in the definition not change if we allow only laws with rational entries and write a supremum?
:::
