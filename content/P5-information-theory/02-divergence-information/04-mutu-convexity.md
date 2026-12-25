---
title: Convexity
---

Two urns hold coins of different kinds. We take a coin from the first urn with the probability $\lambda$ and from the second urn otherwise, and we do not look which urn it was. Is it now easier or harder to tell the true coin from a belief about it? Mixing hides something, so it should be harder.

For laws $p_1, p_2$ and $\lambda \in [0, 1]$, the mixture $\lambda p_1 + (1 - \lambda) p_2$ is again a law. For example, let $(p_1, q_1)$ be the coins $0.5$ and $0.9$, and let $(p_2, q_2)$ be the coins $0.9$ and $0.5$. Both divergences are positive, $0.737$ and $0.531$. For $\lambda = \frac12$ both mixtures are the coin $0.7$, and the divergence is $0$.

::: theorem thm:mutu-jointly-convex (The divergence is convex in the pair) {lean="none: not in Mathlib in this form"}
Let $p_1, p_2, q_1, q_2$ be laws on $\mathcal{X}$ and $\lambda \in [0, 1]$. Then
$$ D(\lambda p_1 + (1 - \lambda) p_2 \,\Vert\, \lambda q_1 + (1 - \lambda) q_2) \le \lambda D(p_1 \,\Vert\, q_1) + (1 - \lambda) D(p_2 \,\Vert\, q_2) , $$ {#eq:mutu-jointly-convex}
where $0 \cdot \infty$ is $0$. If the right side is finite, the left side is finite too.
:::

::: proof
For $\lambda = 0$ and $\lambda = 1$ both sides are equal. Let $0 < \lambda < 1$ and fix $x$. By @lem:mutu-log-sum for the numbers $\lambda p_1(x)$, $(1 - \lambda) p_2(x)$ and $\lambda q_1(x)$, $(1 - \lambda) q_2(x)$, the term of the left side for $x$ is at most
$$ \lambda p_1(x) \log \frac{\lambda p_1(x)}{\lambda q_1(x)} + (1 - \lambda) p_2(x) \log \frac{(1 - \lambda) p_2(x)}{(1 - \lambda) q_2(x)} . $$
The factors $\lambda$ and $1 - \lambda$ in the quotients cancel. Add over all $x$.
:::

With $q_1 = q_2 = q$ the theorem says that $D(p \,\Vert\, q)$ is convex in $p$. For the uniform law $u$ on $m$ letters this is $\log m - H(p)$. So $H$ is concave. This is a second proof of a fact from Chapter 1.

## Information as a function of the law and the channel

The mutual information of the input and the output of a channel depends on two things. The sender chooses the law $p$ of the input, and nature gives the channel $W$. By @prop:mutu-forms we can write
$$ I(p, W) = H(pW) - \sum_{x \in \mathcal{X}} p(x) H(W_x) $$ {#eq:mutu-ipw}
for the information between the input and the output.

::: theorem thm:mutu-concave-convex (Concave in the law, convex in the channel) {lean="none: not in Mathlib"}
1. For a fixed channel $W$, the function $p \mapsto I(p, W)$ is concave on the laws on $\mathcal{X}$.
2. For a fixed law $p$, the function $W \mapsto I(p, W)$ is convex on the channels from $\mathcal{X}$ to $\mathcal{Y}$. The mixture of $W$ and $V$ is the channel with the laws $\lambda W_x + (1 - \lambda) V_x$.
:::

::: proof
1. The map $p \mapsto pW$ respects mixtures: $(\lambda p + (1 - \lambda) r)W = \lambda pW + (1 - \lambda) rW$. The entropy is concave, as we saw above, so $p \mapsto H(pW)$ is concave. The sum in @eq:mutu-ipw is linear in $p$. A concave function minus a linear one is concave.

2. Let $M = \lambda W + (1 - \lambda) V$. The joint law of input and output for $M$ is $p(x) M_x(y)$, and it is the mixture of the joint laws for $W$ and $V$. The product of the marginals is $p(x) (pM)(y)$. Since $pM = \lambda pW + (1 - \lambda) pV$, it is also the mixture of the two products. So @thm:mutu-jointly-convex gives $I(p, M) \le \lambda I(p, W) + (1 - \lambda) I(p, V)$.
:::

::: example ex:mutu-mixtures (Two mixtures)
Take binary symmetric channels and @eq:mutu-noisy-bit.

A fair input bit and the noise $0.1$ give $0.531$ bits, and the noise $0.3$ gives $0.119$ bits. The mean is $0.325$. The mixture with $\lambda = \frac12$ is the channel with the noise $0.2$, and it gives $0.278$ bits. The difference is the value of knowing which channel was used.

Now fix the noise $0.1$. The laws with the chances $0.1$ and $0.9$ give $0.211$ bits each. Their mixture is the fair bit, and it gives $0.531$ bits.
:::

The two parts have different uses. A sender looks for the largest value over $p$, and a concave function has no false peaks. Chapter 7 finds this maximum. Someone who may keep only a rough copy of the data looks for the least value over $W$, and there convexity helps. Chapter 11 returns to this.

## Small changes change the information a little

::: proposition prop:mutu-continuous (Mutual information is continuous) {lean="none: not in Mathlib"}
Let $p_k \to p$ be laws on $\mathcal{X}$ and $W^{(k)} \to W$ channels from $\mathcal{X}$ to $\mathcal{Y}$, with convergence for each $x$ and $y$. Then $I(p_k, W^{(k)}) \to I(p, W)$.
:::

::: proof
The function $\varphi(t) = t \log \frac1t$ with $\varphi(0) = 0$ is continuous on $[0, 1]$. Only the point $0$ needs a proof. For $t > 0$ we have $\ln \frac1{\sqrt t} \le \frac1{\sqrt t}$, so $0 \le \varphi(t) \le \frac{2 \sqrt t}{\ln 2}$, and this tends to $0$.

So the entropy $H(r) = \sum_y \varphi(r(y))$ is a continuous function of the law $r$ on a finite set. The numbers $(p_k W^{(k)})(y)$ are finite sums of products, and they converge to $(pW)(y)$. Hence both parts of @eq:mutu-ipw converge.
:::

This includes laws with zeros. The divergence does not behave so well. For $k \ge 2$ let $q_k = (\frac1k, 1 - \frac1k)$, and let $p = (\frac12, \frac12)$. Then all numbers $D(p \,\Vert\, q_k)$ are finite. They tend to $\infty$, because the limit of $q_k$ has a zero. And $p_k = (\frac1k, 1 - \frac1k)$ with $q = (0, 1)$ has $D(p_k \,\Vert\, q) = \infty$ for each $k$, while the limits are equal. Information escapes this, since a joint law is never compared with a product that is $0$ where the joint law is positive.

::: check chk:mutu-convexity
1. Let $p_1, p_2$ be laws, $\lambda \in (0, 1)$, and $p = \lambda p_1 + (1 - \lambda) p_2$. Show with @eq:mutu-mean-divergence that $\lambda D(p_1 \,\Vert\, p) + (1 - \lambda) D(p_2 \,\Vert\, p) \le h(\lambda)$.
2. The channels $W$ and $V$ send a bit $x$ to $x$ and to $1 - x$. Find $I(p, W)$, $I(p, V)$ and $I(p, \frac12 W + \frac12 V)$ for a fair input.
:::
