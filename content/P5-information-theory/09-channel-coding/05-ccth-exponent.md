---
title: Exponentially small errors
---

Now fix a rate $R < C$ and let $n$ grow. The bounds so far say that the error goes to 0. Robert Gallager found a short proof that it goes to 0 exponentially fast. The proof bounds the chance of a union in a more flexible way than the union bound.

If events have the chances $a_1, a_2, \ldots$, the chance of their union is at most $\min(1, \sum_i a_i)$. For $0 < \rho \le 1$ we have $\min(1, a) \le a^\rho$ for all $a \ge 0$. So the chance is at most $(\sum_i a_i)^\rho$. With $\rho = 1$ this is the union bound. A smaller $\rho$ is better when the sum is larger than 1.

For a law $p$ on $\mathcal{X}$ and $0 \le \rho \le 1$ let
$$ E_0(\rho, p) = - \log \sum_{y \in \mathcal{Y}} \Big( \sum_{x \in \mathcal{X}} p(x) \, W(y \mid x)^{\frac1{1 + \rho}} \Big)^{1 + \rho} . $$ {#eq:ccth-e0}
Here $0^u = 0$ for $u > 0$. If the inner sum is 0 for some $y$, the letter $y$ has $q(y) = 0$ and adds 0.

::: theorem thm:ccth-gallager (Gallager's bound) {lean="none: not in Mathlib"}
Let $W$ be a discrete memoryless channel, $p$ a law on $\mathcal{X}$, and $n \ge 1$, $M \ge 2$. For each $\rho$ with $0 \le \rho \le 1$ there is an $(n, M)$ code with an average error of at most
$$ (M - 1)^\rho \, 2^{-n E_0(\rho, p)} . $$ {#eq:ccth-gallager}
:::

::: proof
For $\rho = 0$ the sum in @eq:ccth-e0 is $\sum_y q(y) = 1$. So the bound is 1, and each code satisfies it. Let $0 < \rho \le 1$ and $s = \frac1{1 + \rho}$.

*One code.* Let the words $x^n(1), \ldots, x^n(M)$ be given. The decoder takes a message with the largest $W^n(y^n \mid x^n(m))$, and the smallest one if there are several. Let the message $m$ be sent, and let $y^n$ be an output with $W^n(y^n \mid x^n(m)) > 0$. If the decoder is wrong, some $m' \ne m$ has $W^n(y^n \mid x^n(m')) \ge W^n(y^n \mid x^n(m))$. Then
$$ \sum_{m' \ne m} \Big( \frac{W^n(y^n \mid x^n(m'))}{W^n(y^n \mid x^n(m))} \Big)^s \ge 1 , $$
and the $\rho$-th power of the sum is at least 1 too. We multiply by $W^n(y^n \mid x^n(m))$ and add over the outputs. Since $1 - s \rho = s$, this gives
$$ \lambda_m \le \sum_{y^n} W^n(y^n \mid x^n(m))^s \, \Big( \sum_{m' \ne m} W^n(y^n \mid x^n(m'))^s \Big)^\rho . $$ {#eq:ccth-lambda-rho}
Outputs with $W^n(y^n \mid x^n(m)) = 0$ add 0 on the right side.

*The mean over codes.* Draw all letters of all words independently with the law $p$. Fix $y^n$ and the word $x^n(m)$. The function $u \mapsto u^\rho$ is concave on $[0, \infty)$, so by @prop:jensen-finite the mean of the $\rho$-th power is at most the $\rho$-th power of the mean. The mean of each of the $M - 1$ terms is $B(y^n) = \sum_{x^n} p(x^n) W^n(y^n \mid x^n)^s$. Then we take the mean over $x^n(m)$, which gives another factor $B(y^n)$. So the mean of $\lambda_m$ is at most
$$ (M - 1)^\rho \sum_{y^n} B(y^n)^{1 + \rho} . $$ {#eq:ccth-gallager-block}
Each factor of a word belongs to one letter, so $B(y^n) = \prod_i \sum_x p(x) W(y_i \mid x)^s$. The sum over $y^n$ of the product is the product of $n$ equal sums over one letter. Each of them is $2^{-E_0(\rho, p)}$. This bounds the mean of $\lambda_m$ for each $m$, so it bounds the mean of the average error. At least one code is not worse than the mean.
:::

With $M = \lceil 2^{nR} \rceil$ we have $M - 1 \le 2^{nR}$, and the bound becomes $2^{-n (E_0(\rho, p) - \rho R)}$. We may choose $\rho$ and $p$. The function
$$ E_r(R) = \max_{0 \le \rho \le 1} \, \max_p \, \big( E_0(\rho, p) - \rho R \big) $$ {#eq:ccth-er}
is the **random coding exponent**. The maximum exists, because $E_0$ is continuous on a closed and bounded set of pairs $(\rho, p)$. So for each rate $R > 0$ and each $n$ there is a code with $\lceil 2^{nR} \rceil$ messages and an average error of at most $2^{-n E_r(R)}$.

::: proposition prop:ccth-exponent-positive (Positive below capacity) {lean="none: not in Mathlib"}
For each law $p$ we have $E_0(0, p) = 0$, and the derivative of $\rho \mapsto E_0(\rho, p)$ at $\rho = 0$ from the right is $I(p, W)$. So $E_r(R) > 0$ for each $R < C$.
:::

::: proof
Let $A_y(\rho) = \sum_x p(x) W(y \mid x)^{1/(1 + \rho)}$, where we keep only terms with $p(x) W(y \mid x) > 0$, and only letters $y$ with $q(y) > 0$. Then $A_y(0) = q(y)$ and $A_y'(0) = - \sum_x p(x) W(y \mid x) \ln W(y \mid x)$. Let $F(\rho) = \sum_y A_y(\rho)^{1 + \rho}$. So $F(0) = 1$ and
$$ F'(0) = \sum_y q(y) \Big( \ln q(y) + \frac{A_y'(0)}{q(y)} \Big) = - \sum_{x, y} p(x) W(y \mid x) \ln \frac{W(y \mid x)}{q(y)} = - I(p, W) \ln 2 . $$
Since $E_0 = - \log F$, its derivative at 0 is $- \frac{F'(0)}{F(0) \ln 2} = I(p, W)$. For $R < C$ take a best law $p$. Then $E_0(\rho, p) - \rho R$ is 0 at $\rho = 0$ and has the derivative $C - R > 0$ there. So it is positive for small $\rho > 0$.
:::

This is a third proof of the coding theorem, with a rate of convergence. A code with twice the length has the square of the bound.

## The symmetric channel

For the noise $p$ with $0 < p < \frac12$ and fair input bits, @eq:ccth-e0 becomes
$$ E_0(\rho) = \rho - (1 + \rho) \log \big( p^{\frac1{1 + \rho}} + (1 - p)^{\frac1{1 + \rho}} \big) . $$ {#eq:ccth-e0-bsc}
The fair bit is the best law for each $\rho$. Let $s = \frac1{1 + \rho}$. For each input law the two inner sums $A_0$ and $A_1$ in @eq:ccth-e0 have the sum $p^s + (1 - p)^s$. The function $u \mapsto u^{1 + \rho}$ is convex, so $A_0^{1 + \rho} + A_1^{1 + \rho}$ is smallest for $A_0 = A_1$, and the fair bit gives this. So $E(R)$ in the next proposition is $E_r(R)$.

::: proposition prop:ccth-bsc-exponent (What the exponent means) {lean="none: not in Mathlib"}
Let $E(R) = \max_{0 \le \rho \le 1} (E_0(\rho) - \rho R)$ with @eq:ccth-e0-bsc, and let $\delta_1 = \frac{\sqrt p}{\sqrt p + \sqrt{1 - p}}$ and $R_1 = 1 - h(\delta_1)$.

1. If $R_1 \le R \le 1 - h(p)$, then $E(R) = d(\delta \,\Vert\, p)$, where $p \le \delta \le \delta_1$ and $h(\delta) = 1 - R$.
2. If $0 \le R \le R_1$, then $E(R) = E_0(1) - R$.
:::

::: proof
Let $s = \frac1{1 + \rho}$, let $a = p^s + (1 - p)^s$ and $\delta(\rho) = \frac{p^s}a$. As $\rho$ goes from 0 to 1, the odds $(\frac{p}{1 - p})^s$ increase, so $\delta(\rho)$ increases from $p$ to $\delta_1 < \frac12$. Differentiate @eq:ccth-e0-bsc. The derivative of $s$ is $-s^2$, so
$$ E_0'(\rho) = 1 - \log a + s \big( \delta \log p + (1 - \delta) \log (1 - p) \big) = 1 - h(\delta) . $$
The last step uses $\log \delta = s \log p - \log a$ and $\log (1 - \delta) = s \log (1 - p) - \log a$. So $E_0'$ decreases from $1 - h(p)$ to $R_1$.

If $R$ is between these values, the maximum is at the point with $1 - h(\delta) = R$. There $\log a = h(\delta) + s \, (\delta \log p + (1 - \delta) \log (1 - p))$. With $(1 + \rho) s = 1$ we get
$$ E_0(\rho) - \rho R = \rho \, h(\delta) - (1 + \rho) \log a = - h(\delta) - \delta \log p - (1 - \delta) \log (1 - p) = d(\delta \,\Vert\, p) . $$
If $R \le R_1$, then $E_0(\rho) - \rho R$ does not decrease on $[0, 1]$, and the maximum is at $\rho = 1$.
:::

Part 1 has a picture. A cloud of radius $\delta n$ around a codeword has about $2^{n h(\delta)}$ words, and $2^{nR}$ such clouds fill the space when $h(\delta) = 1 - R$. By the count of types in Chapter 4, $d(\delta \,\Vert\, p)$ is the exponent of the chance that the noise flips $\delta n$ bits. So for these rates a random code fails about as often as the noise leaves the cloud, and no code can hope for much more.

The rate at which the maximum in @eq:ccth-er moves away from $\rho = 1$ is called the *critical rate*. Here it is $R_1$. Below it the exponent is a straight line. There a random code fails because two of its words are too close by bad luck.

::: example ex:ccth-exponent (Noise 0.1)
Here $C = 0.531$, $\delta_1 = \frac14$ and $R_1 = 1 - h(\frac14) = 0.189$. The exponent at the rate 0 is $E_0(1) = 0.322$.

| rate $R$ | 0.1 | 0.25 | 0.4 | 0.5 |
| --- | --- | --- | --- | --- |
| best $\rho$ | 1 | 0.693 | 0.245 | 0.051 |
| $E_r(R)$ | 0.222 | 0.0820 | 0.0151 | 0.00078 |

At $R = 0.4$ and $n = 1000$ the bound $2^{-n E_r}$ is 0.000028, and the sum @eq:ccth-bsc-sum is 0.000018. At $R = 0.5$ the bounds are 0.58 and 0.156. Near the capacity the exponent is so small that the older bound says little, and the formula with $\sqrt n$ is the better guide.
:::

@fig:ccth-exponent shows the curve.

::: figure fig:ccth-exponent {fig=p5-ccth-exponent width=1.0}
The random coding exponent for the noise 0.1. The line with the slope $-1$ ends at the critical rate 0.189. From there the curve bends and touches the axis at the capacity 0.531.
:::

## Is this the best exponent?

Let $E(R)$ now be the best possible exponent, the limit of $- \frac1n \log$ of the smallest average error of all $(n, \lceil 2^{nR} \rceil)$ codes, if it exists. We state what is known.

- The *sphere packing bound* says that $E(R)$ is at most the supremum of $E_0(\rho, p) - \rho R$ over all $\rho \ge 0$ and all $p$. Between the critical rate and the capacity the best $\rho$ is at most 1, so there $E_r$ is the true exponent [@polyanskiywu2025].
- At the rate 0 a random code is not the best. For the binary symmetric channel the best exponent for $R \to 0$ is $- \frac14 \log (4 p (1 - p))$, a result of Shannon, Gallager and Berlekamp [@shannongallagerberlekamp1967]. For $p = 0.1$ this is 0.368, while $E_r(0) = 0.322$.
- For the binary symmetric channel with $0.046 \le p < \frac12$ Alexander Barg and Andrew McGregor proved in 2005 that $E_r$ is also the true exponent in some interval directly below the critical rate [@bargmcgregor2005].

For the rates between 0 and this interval the best exponent of this channel was not known on 27 December 2026. For a smaller $p$ this holds for the rates between 0 and the critical rate. Yury Polyanskiy and Yihong Wu call the best value for each rate "perhaps the most famous open question in all of channel coding" [@polyanskiywu2025].

::: check chk:ccth-exponent
1. Compute $E_0(1)$ for the erasure channel with $\alpha = \frac12$ and fair input bits.
2. At which step does the proof of @thm:ccth-gallager need $\rho \le 1$?
3. A code for the noise 0.1 and the rate 0.25 must have an error of at most $10^{-6}$. Which length $n$ is enough by Gallager's bound?
4. What does the bound say for a channel with $C = 0$?
:::
