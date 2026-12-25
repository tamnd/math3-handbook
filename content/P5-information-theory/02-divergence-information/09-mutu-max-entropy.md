---
title: Laws of largest entropy
---

A die was thrown many times, and somebody tells us only the mean: $4.5$ and not $3.5$. Which probabilities should we give to the six faces? Many laws have this mean. The law with $\frac12$ on the faces $4$ and $5$ has it, but it says that a six never occurs. Nobody told us this.

A careful choice is the law with the largest entropy among all laws with the mean $4.5$. It leaves as much open as the information allows. The divergence shows what this law looks like.

## Given means

Let $f_1, \ldots, f_k$ be real functions on $\mathcal{X}$ and $\alpha_1, \ldots, \alpha_k$ real numbers. We look at the laws $p$ with
$$ \sum_{x \in \mathcal{X}} p(x) f_j(x) = \alpha_j \quad \text{for } j = 1, \ldots, k . $$ {#eq:mutu-moments}

::: theorem thm:mutu-max-entropy (Law of maximum entropy) {lean="none: not in Mathlib"}
Let $\lambda_1, \ldots, \lambda_k$ be real numbers such that the law
$$ p^*(x) = \frac1Z \, 2^{\lambda_1 f_1(x) + \cdots + \lambda_k f_k(x)} , \qquad Z = \sum_{x \in \mathcal{X}} 2^{\lambda_1 f_1(x) + \cdots + \lambda_k f_k(x)} , $$ {#eq:mutu-gibbs-law}
satisfies @eq:mutu-moments. Then each law $p$ with @eq:mutu-moments has
$$ H(p^*) - H(p) = D(p \,\Vert\, p^*) . $$ {#eq:mutu-entropy-gap}
So $p^*$ is the only **law of maximum entropy** for these means.
:::

::: proof
All $p^*(x)$ are positive, and $\log \frac1{p^*(x)} = \log Z - \sum_j \lambda_j f_j(x)$. So for each law $p$ with @eq:mutu-moments,
$$ \sum_{x \in \mathcal{X}} p(x) \log \frac1{p^*(x)} = \log Z - \sum_{j=1}^k \lambda_j \alpha_j . $$
The right side does not depend on $p$. For $p = p^*$ the left side is $H(p^*)$. For any $p$ it is $H(p) + D(p \,\Vert\, p^*)$, by @eq:mutu-cross. This gives @eq:mutu-entropy-gap. By @thm:mutu-nonnegative the difference is positive for $p \ne p^*$.
:::

Without conditions ($k = 0$) the law $p^*$ is uniform, and the theorem is $H(p) \le \log \lvert \mathcal{X} \rvert$ again. Each condition on a mean gives one factor $2^{\lambda_j f_j(x)}$.

The theorem does not say that numbers $\lambda_j$ exist. For one condition we can prove it.

::: proposition prop:mutu-max-entropy-one (One condition) {lean="none: not in Mathlib"}
Let $f$ be a function on $\mathcal{X}$ that is not constant, and let $\min f < \alpha < \max f$. Then there is exactly one real $\lambda$ for which the law $p_\lambda(x) = 2^{\lambda f(x)}/Z(\lambda)$ has the mean $\sum_x p_\lambda(x) f(x) = \alpha$.
:::

::: proof
Let $m(\lambda)$ be the mean of $f$ under $p_\lambda$. It is a quotient of differentiable functions with a positive denominator. The derivative of $2^{\lambda f(x)}$ in $\lambda$ is $\ln 2 \cdot f(x) \, 2^{\lambda f(x)}$, so the quotient rule gives
$$ m'(\lambda) = \ln 2 \cdot \Big( \sum_{x \in \mathcal{X}} p_\lambda(x) f(x)^2 - m(\lambda)^2 \Big) . $$ {#eq:mutu-mean-derivative}
The bracket is the variance of $f$ under $p_\lambda$. It is positive, because $f$ is not constant and all $p_\lambda(x)$ are positive. So $m$ is strictly increasing, and there is at most one $\lambda$.

Let $M = \max f$. Divide the numerator and the denominator of $m(\lambda)$ by $2^{\lambda M}$. For $\lambda \to \infty$ all factors $2^{\lambda (f(x) - M)}$ with $f(x) < M$ tend to $0$, and the others are $1$. So $m(\lambda) \to M$. In the same way $m(\lambda) \to \min f$ for $\lambda \to -\infty$. By @thm:intermediate-value the continuous function $m$ takes the value $\alpha$.
:::

The other cases are different. If $\alpha$ is outside $[\min f, \max f]$, no law has this mean. If $f$ is constant, its value is the only possible mean, and all laws have it. The uniform law is then the best one, with $\lambda = 0$. If $\alpha = \max f$, then $p$ must live on the places where $f$ is largest, and the best law is uniform on these places. The case $\alpha = \min f$ is the same with the least value. If $f$ is not constant, this law has zeros, so it has not the form @eq:mutu-gibbs-law.

::: example ex:mutu-die (The die with the mean 4.5)
Here $f(x) = x$ for $x = 1, \ldots, 6$, and each face is $2^\lambda$ times as probable as the face before. The equation $m(\lambda) = 4.5$ has the solution $\lambda = 0.5353$, so the factor is $2^\lambda = 1.449$. The law is
$$ p^* = (0.054, 0.079, 0.114, 0.165, 0.240, 0.348) , \qquad H(p^*) = 2.328 . $$
The law with $\frac12$ on $4$ and $5$ has the entropy $1$ and the divergence $D(p \,\Vert\, p^*) = 1.328$, as @eq:mutu-entropy-gap says. For the mean $2.5$ the probabilities appear in the opposite order, with $-\lambda$. For the mean $3.5$ the best law is the fair die. @fig:mutu-maxent shows the three laws.
:::

::: figure fig:mutu-maxent {fig=p5-mutu-maxent width=1.0 panels=3}
The laws of largest entropy on the six faces of a die for the means $2.5$, $3.5$ and $4.5$. In each panel the quotient of two neighbours is constant: $0.690$, $1$ and $1.449$. The entropies are $2.328$, $2.585$ and $2.328$.
:::

The same form appears in physics. If $f(x)$ is the energy of the state $x$ and the mean energy is known, then the law of largest entropy is the Gibbs law $2^{\lambda f(x)}/Z$ with a negative $\lambda$ at positive temperature. The method is a rule for choosing a law. It does not prove that the die has these probabilities.

## The nearest law in a convex set

For the uniform law $u$ on $m$ letters, $D(p \,\Vert\, u) = \log m - H(p)$. So the law of largest entropy is the law that is nearest to $u$, measured by the divergence. We now replace $u$ by any law $q$, and the means by any closed convex set $C$ of laws. Convex means that with two laws $C$ contains all their mixtures. Closed means that limits of sequences in $C$ are in $C$.

::: theorem thm:mutu-projection (The nearest law) {lean="none: not in Mathlib"}
Let $q$ be a law on $\mathcal{X}$, and let $C$ be a closed convex set of laws on $\mathcal{X}$ that contains a law with a finite divergence from $q$. Then exactly one law $p^* \in C$ has the least value of $D(p \,\Vert\, q)$ over $p \in C$. It is the **information projection** of $q$ on $C$. For all $p \in C$,
$$ D(p \,\Vert\, q) \ge D(p \,\Vert\, p^*) + D(p^* \,\Vert\, q) . $$ {#eq:mutu-pythagoras}
:::

::: proof
*Existence.* Let $S$ be the support of $q$, and let $C_S$ be the set of the laws in $C$ that are $0$ outside $S$. These are the laws of $C$ with a finite divergence from $q$, so $C_S$ is not empty. It is closed and bounded in $\mathbb{R}^{\mathcal{X}}$, hence compact by @thm:cpt-heine-borel. On $C_S$ the function
$$ D(p \,\Vert\, q) = \sum_{x \in S} \Big( p(x) \log p(x) + p(x) \log \frac1{q(x)} \Big) $$
is continuous, since $t \log t$ is continuous on $[0, 1]$. At $t = 0$ this is the limit $t \log t \to 0$. By @thm:mcont-extreme-value it has a least value on $C_S$, at some $p^*$. All other laws of $C$ have the divergence $\infty$.

*Uniqueness.* The function $t \log t$ is strictly convex on $[0, 1]$: it is continuous there, and its derivative $\log t + \frac1{\ln 2}$ is strictly increasing on $(0, 1]$. So for two different laws in $C_S$ the divergence of their midpoint from $q$ is less than the mean of the two divergences. Two different laws with the least value would have a better midpoint, and this law is in $C$.

*The support.* Let $p \in C$. If $D(p \,\Vert\, q) = \infty$, then @eq:mutu-pythagoras is true. Let it be finite, so $p \in C_S$. For $0 \le t \le 1$ the law $p_t = (1 - t) p^* + t p$ is in $C_S$. Put $g(t) = D(p_t \,\Vert\, q)$. Then $g(t) \ge g(0)$ for all $t$. We look at the quotient $\frac{g(t) - g(0)}t$ for $t \to 0$, one place $x \in S$ at a time.

A place with $p^*(x) > 0$ gives a function of $t$ that is differentiable at $0$, with the derivative $(p(x) - p^*(x)) \big( \log \frac{p^*(x)}{q(x)} + \frac1{\ln 2} \big)$. A place with $p^*(x) = 0 < p(x)$ gives the term $t p(x) \log \frac{t p(x)}{q(x)}$. Divided by $t$, it tends to $-\infty$. A place with $p^*(x) = p(x) = 0$ gives $0$. If there were a place with $p^*(x) = 0 < p(x)$, the quotient would tend to $-\infty$, and $g(t) < g(0)$ for small $t$. This is impossible. So $p(x) > 0$ only where $p^*(x) > 0$, and $D(p \,\Vert\, p^*) < \infty$.

*The inequality.* The quotient is never negative, so its limit is not negative. The parts with $\frac1{\ln 2}$ add up to $0$, since $p$ and $p^*$ have the same sum. Hence
$$ 0 \le \sum_{x : p^*(x) > 0} (p(x) - p^*(x)) \log \frac{p^*(x)}{q(x)} . $$ {#eq:mutu-projection-derivative}
The part with $p^*(x)$ is $D(p^* \,\Vert\, q)$. In the part with $p(x)$ write $\frac{p^*(x)}{q(x)} = \frac{p(x)}{q(x)} \big/ \frac{p(x)}{p^*(x)}$ where $p(x) > 0$. All sums are finite, and this part is $D(p \,\Vert\, q) - D(p \,\Vert\, p^*)$. So the right side of @eq:mutu-projection-derivative is $D(p \,\Vert\, q) - D(p \,\Vert\, p^*) - D(p^* \,\Vert\, q)$.
:::

The inequality has the form of a rule for triangles with an angle of at least $90$ degrees, where $D$ stands for the square of a distance.

::: example ex:mutu-projection (A die with the mean at least 4.5)
Let $q = u$ be the fair die, and let $C$ be the set of the laws with the mean at least $4.5$. Let $p^*$ be the law of @ex:mutu-die. For $p \in C$ with the mean $\alpha \ge 4.5$, the first line of the proof of @thm:mutu-max-entropy gives $D(p \,\Vert\, u) - D(p \,\Vert\, p^*) = \log 6 - \log Z + \lambda \alpha$. Since $\lambda > 0$, this is at least $\log 6 - \log Z + 4.5 \lambda = D(p^* \,\Vert\, u)$. So the nearest law is $p^*$, with $D(p^* \,\Vert\, u) = 2.585 - 2.328 = 0.257$.

Take the die that always shows six. It is in $C$, with $D(p \,\Vert\, u) = 2.585$ and $D(p \,\Vert\, p^*) = 1.525$. The inequality says $2.585 \ge 1.525 + 0.257$. For the law with $\frac12$ on $4$ and $5$, whose mean is exactly $4.5$, both sides are equal: $1.585 = 1.328 + 0.257$.
:::

This projection also answers a question about samples. If a fair die is thrown $n$ times and the mean is at least $4.5$, then the probability of this rare event is $2^{-0.257 n}$ up to factors of smaller order. P3 proves this with Sanov's theorem. If the event occurs, the relative numbers of the faces are near $p^*$ with a probability that tends to $1$. We do not prove this second fact. Chapter 4 counts the words with given numbers of letters.

::: check chk:mutu-max-entropy
1. A letter takes values in $\{0, 1, 2\}$ with the mean $1$. Which law has the largest entropy? Which one if the mean is $2$?
2. Among all laws on pairs of bits with $\mathbb{P}(X = 1) = a$ and $\mathbb{P}(Y = 1) = b$, which has the largest entropy?
3. Where does the proof of @thm:mutu-projection use that $C$ is convex?
:::
