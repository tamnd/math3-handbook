---
title: Entropy is concave
---

Two coins lie in a box. The first shows heads with the chance 0.1, the second with the chance 0.9. Take one of them without a look, and flip it. The result is a fair flip: heads has the chance $\frac12 \cdot 0.1 + \frac12 \cdot 0.9 = \frac12$. Each coin has the entropy 0.469, but the mixture has the entropy 1. Mixing makes a law less certain. This section proves that it always does, and bounds the increase.

For two laws $p$ and $q$ on $\mathcal{X}$ and a number $\lambda \in [0, 1]$, the mixture $\lambda p + (1 - \lambda) q$ is the law with the chances $\lambda p(x) + (1 - \lambda) q(x)$. You get a letter with this law in two steps: a coin $J$ chooses between $p$ and $q$, and then the letter is drawn from the chosen law.

::: theorem thm:entr-concave (Entropy is concave) {lean="none: planned, from Real.concaveOn_negMulLog"}
Let $p$ and $q$ be laws on a finite alphabet, and let $0 \le \lambda \le 1$. Then
$$ H(\lambda p + (1 - \lambda) q) \ge \lambda H(p) + (1 - \lambda) H(q) , $$
with equality exactly if $\lambda = 0$, $\lambda = 1$ or $p = q$.
:::

::: proof
For $\lambda = 0$ and $\lambda = 1$ both sides agree. Let $0 < \lambda < 1$. Let $J$ be 1 with the chance $\lambda$ and 2 with the chance $1 - \lambda$. Given $J = 1$ let $X$ have the law $p$, and given $J = 2$ the law $q$. Then $X$ has the law $\lambda p + (1 - \lambda) q$, and $H(X \mid J) = \lambda H(p) + (1 - \lambda) H(q)$. So the claim is $H(X) \ge H(X \mid J)$, which is @thm:entr-conditioning. Equality holds exactly if $X$ and $J$ are independent. This means that the two conditional laws $p$ and $q$ are equal.
:::

The same proof works for more laws. If $J$ has the values $1, \ldots, k$ with the chances $\lambda_1, \ldots, \lambda_k > 0$, then $H(\lambda_1 p_1 + \cdots + \lambda_k p_k) \ge \lambda_1 H(p_1) + \cdots + \lambda_k H(p_k)$, with equality exactly if all the laws $p_j$ are equal.

How much can the mixture gain? At most the entropy of the coin that chooses.

::: proposition prop:entr-mixing (Upper bound for a mixture) {lean="none: planned"}
Let $p$ and $q$ be laws on a finite alphabet, and let $0 \le \lambda \le 1$. Then
$$ H(\lambda p + (1 - \lambda) q) \le \lambda H(p) + (1 - \lambda) H(q) + h(\lambda) , $$
with equality exactly if $\lambda = 0$, $\lambda = 1$ or the supports of $p$ and $q$ are disjoint.
:::

::: proof
For $\lambda = 0$ and $\lambda = 1$ both sides agree, since $h(0) = h(1) = 0$. Let $0 < \lambda < 1$, $\mu = 1 - \lambda$ and $r = \lambda p + \mu q$. Then $r(x) \ge \lambda p(x)$ and $r(x) \ge \mu q(x)$. Split $H(r)$ into two sums, over the support of $p$ and over the support of $q$:
$$ H(r) = \sum_x \lambda p(x) \log \frac1{r(x)} + \sum_x \mu q(x) \log \frac1{r(x)} \le \sum_x \lambda p(x) \log \frac1{\lambda p(x)} + \sum_x \mu q(x) \log \frac1{\mu q(x)} . $$
Since $\log \frac1{\lambda p(x)} = \log \frac1\lambda + \log \frac1{p(x)}$, the first sum on the right is $\lambda \log \frac1\lambda + \lambda H(p)$. In the same way the second is $\mu \log \frac1\mu + \mu H(q)$. The total is $\lambda H(p) + \mu H(q) + h(\lambda)$. Equality holds exactly if $r(x) = \lambda p(x)$ on the support of $p$ and $r(x) = \mu q(x)$ on the support of $q$. This says that no letter has $p(x) > 0$ and $q(x) > 0$.
:::

@fig:entr-concave shows both bounds for two laws on three letters. The entropy of the mixture starts and ends on the chord. In between it lies above the chord by at most $h(\lambda)$.

::: figure fig:entr-concave {fig=p5-entr-concave width=0.9}
The entropy of $\lambda p + (1 - \lambda) q$ for $p = (0.8, 0.2, 0)$ and $q = (0, 0.1, 0.9)$, between its two bounds. For $\lambda = \frac12$ the three values are 0.595, 1.458 and 1.595. The upper bound is not reached, since both laws give a chance to the second letter.
:::

## Making two chances more equal

Take a little chance from a likely letter and give it to a less likely one. Then the entropy grows. For the proof we look at the function $\varphi(t) = t \log(1/t)$ with $\varphi(0) = 0$, one letter at a time.

::: proposition prop:entr-transfer (Transfer of mass) {lean="none: planned, from Real.concaveOn_negMulLog"}
1. For $s, t \in [0, 1]$ and $0 \le \lambda \le 1$, $\varphi(\lambda s + (1 - \lambda) t) \ge \lambda \varphi(s) + (1 - \lambda) \varphi(t)$. For $0 < \lambda < 1$ equality holds only if $s = t$.
2. Let $p$ be a law on a finite alphabet, and let $a$ and $b$ be letters with $p(a) < p(b)$. Let $0 < \delta < p(b) - p(a)$. Move the mass $\delta$ from $b$ to $a$. Then the entropy becomes larger.
:::

::: proof
*Part 1.* Let $m = \lambda s + (1 - \lambda) t$. If $m = 0$, then $\lambda s = 0$ and $(1 - \lambda) t = 0$, and both sides are 0. For $0 < \lambda < 1$ this case has $s = t = 0$. Let $m > 0$. Then
$$ \varphi(s) \le s \log \frac1m + (\log e)(m - s) , $$
with equality only for $s = m$. For $s > 0$ this is $\ln u \le u - 1$ at $u = m/s$, times $s \log e$. For $s = 0$ it says $0 \le (\log e) \, m$, and this is strict. The same holds for $t$. Multiply by $\lambda$ and $1 - \lambda$ and add. The last terms cancel, and the right side is $m \log \frac1m = \varphi(m)$. If $0 < \lambda < 1$ and equality holds, then $s = m = t$.

*Part 2.* Let $s = p(a)$, $t = p(b)$, and write $\delta = (1 - \lambda)(t - s)$ with $0 < \lambda < 1$. The new chances are $s + \delta = \lambda s + (1 - \lambda) t$ and $t - \delta = (1 - \lambda) s + \lambda t$. By part 1, used two times,
$$ \varphi(s + \delta) + \varphi(t - \delta) > \varphi(s) + \varphi(t) . $$
The other letters keep their chances, so the entropy grows.
:::

For the law $(0.7, 0.2, 0.1)$ the entropy is 1.157. Move 0.1 from the first letter to the last one: the law $(0.6, 0.2, 0.2)$ has the entropy 1.371.

A transfer is a simple case of a random renaming. Let $M$ be a square matrix with entries $M(x, y) \ge 0$, whose rows and columns all have the sum 1. Such a matrix is called doubly stochastic. Draw $x$ from $p$, and then replace it by $y$ with the chance $M(x, y)$. The new law is $(pM)(y) = \sum_x p(x) M(x, y)$. For a transfer, $M$ exchanges $a$ and $b$ with the chance $1 - \lambda$ and does nothing otherwise. In @exr:entr-doubly-stochastic you prove $H(pM) \ge H(p)$ for each doubly stochastic $M$. The condition on the columns matters. If each letter is replaced by one fixed letter $y_0$, the rows have the sum 1, but the new law has the entropy 0.

::: check chk:entr-concavity
1. Mix the sure laws on two different letters with $\lambda = \frac14$. What are the two bounds, and where is the entropy of the mixture?
2. Use concavity to show again that $h(p) \le 1$. Mix the laws $(p, 1 - p)$ and $(1 - p, p)$.
3. In part 2 of @prop:entr-transfer, what happens for $\delta = p(b) - p(a)$?
:::
