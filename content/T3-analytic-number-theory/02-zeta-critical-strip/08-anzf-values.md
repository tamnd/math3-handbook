---
title: Special values and signs
---

Two numbers of the last sections are still open: the value $\zeta'(0)$ in the constant $B$, and a proof that no zero lies below the first one that we see. The first number gives the second result.

## Values on the real line

::: proposition prop:anzf-zeta-prime-zero (The values at 0)
$\zeta(0) = -\frac12$ and $\zeta'(0) = -\frac12 \log 2\pi$.
:::

::: proof
The first value is in @ex:anzf-zero-value. For the second, differentiate @eq:anzf-zeta-first at $s = 0$. The first term gives $-1$. The last term is $\frac{s (s + 1)}{2}$ times a holomorphic function, and the factor vanishes at $0$ with the derivative $\frac12$. So $\zeta'(0) = -1 + \frac12 J$ with $J = \int_1^\infty \frac{\{x\} - \{x\}^2}{x^2} \, dx$. The same integral is in Stirling's formula. In @eq:anzf-stirling the shift $x \mapsto x - 1$ gives $R(1) = \frac12 J$. Since $\log \Gamma(1) = 0$, the formula at $z = 1$ says $0 = -1 + \frac12 \log 2\pi + \frac12 J$. So $\zeta'(0) = -1 + 1 - \frac12 \log 2\pi$.
:::

On $(0, 1)$ the zeta function is negative. N5 deduces this from @eq:gz-eta. The formula @eq:anzf-zeta-em gives it with a number: for $K = 0$ and $N = 1$ the remainder is between $0$ and $\frac\sigma{12}$, so
$$ \zeta(\sigma) \le \frac{1}{\sigma - 1} + \frac12 + \frac{\sigma}{12} < -1 + \frac12 + \frac1{12} < 0 \qquad (0 < \sigma < 1) . $$ {#eq:anzf-negative}
For example, $\zeta(\frac12) = -1.4603545\ldots$ So a nontrivial zero is never real.

At the even integers $\zeta(2k)$ is a rational multiple of $\pi^{2k}$ by @eq:gz-zeta-even, and at the negative integers the values are rational (@prop:gz-zeta-bernoulli). At the odd integers $3, 5, 7, \dots$ no such formula is known. The formula @eq:anzf-zeta-em with $N = 10$ and $K = 5$ gives $\zeta(3) = 1.2020569031596$ with an error below $2 \cdot 10^{-14}$. Apéry proved that $\zeta(3)$ is irrational [@apery1979]. We state this without proof. It is not known whether $\zeta(5)$ is irrational.

## No zeros below height 14

One can find zeros by looking for changes of sign. How does one prove that a region has none? The sum over the zeros gives an answer. It is $0.0230957\ldots$, all its terms are positive, and each zero of small height would add a large term. So a few known zeros leave no room for a low one.

::: proposition prop:anzf-no-low-zero (No low zeros)
$\zeta$ has no nontrivial zero $\rho$ with $|\gamma_\rho| \le 14$.
:::

::: proof
The plan: find ten zeros above $14$ and subtract their terms from the sum. Then show that zeros below $14$ would come at least two at a time, and that two are too many.

*Step 1: ten zeros.* The Hardy function $Z(t) = e^{i\vartheta(t)} \zeta(\frac12 + it)$ of @eq:gz-hardy-z is real. Its angle is $\vartheta(t) = \operatorname{Im} \log\Gamma(\frac14 + \frac{it}{2}) - \frac t2 \log \pi$. We computed it at eleven points.

| $t$ | $14$ | $14.2$ | $21.1$ | $25.1$ | $30.5$ | $33$ |
|---|---|---|---|---|---|---|
| $Z(t)$ | $-0.106$ | $0.052$ | $-0.088$ | $0.124$ | $-0.096$ | $0.091$ |

| $t$ | $37.6$ | $41$ | $43.4$ | $48.1$ | $49.8$ |
|---|---|---|---|---|---|
| $Z(t)$ | $-0.027$ | $0.120$ | $-0.137$ | $0.142$ | $-0.037$ |

The values of $\zeta$ come from @eq:anzf-zeta-em with $N = 20$ and $K = 6$, and the bound for the error is below $2 \cdot 10^{-6}$ at all points. The angle comes from the main term of @eq:anzf-stirling at $z = \frac14 + \frac{it}{2}$. By @eq:anzf-stirling-bound with $\delta = \frac\pi2$ its error is at most $\frac{1}{6|z|} \le 0.024$. An error in the angle changes the value by at most that error times $|\zeta(\frac12 + it)|$. So each sign in the table is proved.

The signs alternate. So $Z$ has a zero between each two neighbors, and $\zeta$ has ten different zeros on the critical line. If $p$ is the right end of its interval, a zero $\frac12 + i\gamma_\rho$ and its conjugate add $\frac{1}{1/4 + \gamma_\rho^2} \ge \frac{1}{1/4 + p^2}$ to the sum of $\operatorname{Re} \frac1\rho$. The ten right ends $14.2, 21.1, \dots, 49.8$ give together at least $0.01344$. By @eq:anzf-b-sum and @eq:anzf-b-value the sum over all zeros is less than $0.02310$. So all the other zeros together add less than $0.00966$.

*Step 2: zeros on the line below 14.* At $s = \frac12 + it$ we have $s (s - 1) = -(\frac14 + t^2)$, and @eq:anzf-xi gives
$$ \xi\big( \tfrac12 + it \big) = -\tfrac12 \big( \tfrac14 + t^2 \big) \, \pi^{-1/4} \, \big| \Gamma\big( \tfrac14 + \tfrac{it}{2} \big) \big| \, Z(t) . $$ {#eq:anzf-xi-hardy}
So $\xi(\frac12 + 14i) > 0$, since $Z(14) < 0$. Also $\xi(\frac12) > 0$, since $\zeta(\frac12) < 0$. A real function changes its sign exactly at its zeros of odd order. So the number of zeros with $0 < t < 14$, counted with their orders, is even. If it is not $0$, there are at least two, and with their conjugates they add at least $\frac{2}{1/4 + 14^2} = 0.01019\ldots$ This is more than $0.00966$. So there are none.

*Step 3: zeros off the line.* Let $\rho = \beta + i\gamma_\rho$ be such a zero with $|\gamma_\rho| \le 14$. By @eq:anzf-negative it is not real. So by @prop:anzf-zeros there are four different zeros $\beta \pm i\gamma_\rho$ and $1 - \beta \pm i\gamma_\rho$. They add
$$ \frac{2\beta}{\beta^2 + \gamma_\rho^2} + \frac{2 (1 - \beta)}{(1 - \beta)^2 + \gamma_\rho^2} \ge \frac{2\beta + 2 (1 - \beta)}{1 + \gamma_\rho^2} \ge \frac{2}{197} = 0.01015\ldots $$
This is again more than $0.00966$, so there is no such zero.
:::

The first zero is at $14.1347\ldots$, so the bound $14$ is near the truth. The proof used no table of zeros, only eleven values of $\zeta$ with proved errors. The same method does not go much higher, because the sum keeps room for about two more low pairs. Section 7.2 counts the zeros up to any height with the argument principle.

::: check chk:anzf-values
1. Suppose that we knew only that $\zeta$ has the zero near $14.13$. Which bound for $|\gamma_\rho|$ would Step 3 give for zeros off the line?
2. Why must the terms $\operatorname{Re} \frac1\rho$ be positive for this proof?
3. What are the signs of $\zeta(\sigma)$ on $(1, \infty)$, $(0, 1)$ and $(-2, 0)$?
:::
