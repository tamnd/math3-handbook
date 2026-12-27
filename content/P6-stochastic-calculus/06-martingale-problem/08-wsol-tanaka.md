---
title: "Tanaka's example"
---

We return to the equation of Section 6.1 with the tools of this chapter. It separates the notions of Sections 6.2 and 6.3: a weak solution exists and its law is unique, but two solutions on one space with one Brownian motion can differ. By @thm:wsol-yamada-watanabe, pathwise uniqueness must then fail, and here it fails in the simplest way.

::: proposition prop:wsol-tanaka (Tanaka's equation)
For the equation $dX_t = \operatorname{sgn}(X_t) \, dB_t$ with $X_0 = 0$ of @eq:wsol-tanaka:
1. there is a weak solution;
2. uniqueness in law holds, and every solution is a Brownian motion;
3. if $(X, B)$ is a solution, then so is $(-X, B)$, and pathwise uniqueness fails.
:::

::: proof
*Part 1.* Let $X$ be a Brownian motion on a space with the usual conditions, and let $B = \int \operatorname{sgn}(X) \, dX$. Then $B$ is a continuous local martingale with $\langle B \rangle_t = \int_0^t \operatorname{sgn}(X_s)^2 \, ds = t$, so it is a Brownian motion by @thm:bdg-levy. By @eq:itoi-associativity, $\int_0^t \operatorname{sgn}(X_s) \, dB_s = \int_0^t \operatorname{sgn}(X_s)^2 \, dX_s = X_t$. So $X$ is adapted, $X_0 = 0$, and $(X, B)$ is a weak solution in the sense of @def:wsol-weak-solution.

*Part 2.* Let $(X, B)$ be any solution. Then $X = \int \operatorname{sgn}(X) \, dB$ is a continuous local martingale with $X_0 = 0$ and $\langle X \rangle_t = t$ (@prop:itoi-stopping). By @thm:bdg-levy it is a Brownian motion, so its law is $\mathbb{W}$ whatever the solution.

*Part 3.* With $\operatorname{sgn}(0) = -1$ we have $\operatorname{sgn}(-y) = -\operatorname{sgn}(y) - 2 \cdot \mathbf{1}_{\{y = 0\}}$ for all $y$: for $y \ne 0$ the indicator is $0$, and for $y = 0$ both sides are $-1$. Hence
$$ \int_0^t \operatorname{sgn}(-X_s) \, dB_s = -X_t - 2 \int_0^t \mathbf{1}_{\{X_s = 0\}} \, dB_s . $$
The last integral is a continuous local martingale with the bracket $\int_0^t \mathbf{1}_{\{X_s = 0\}} \, ds$. By Part 2, $X_s$ is normal with the variance $s$, so $\mathbb{P}(X_s = 0) = 0$ for $s > 0$, and by @thm:fub-fubini the bracket has mean $0$. So the bracket is $0$, and the integral is $0$ by @cor:qvs-bracket-zero. Hence $-X_t = \int_0^t \operatorname{sgn}(-X_s) \, dB_s$, and $(-X, B)$ is a solution on the same space with the same Brownian motion. Since $\mathbb{P}(X_1 = 0) = 0$, the two solutions differ, and pathwise uniqueness fails.
:::

So uniqueness in law does not imply pathwise uniqueness, and the step of @thm:wsol-yamada-watanabe from pathwise uniqueness to uniqueness in law cannot be reversed. On the grid the reflection is visible. For the path of @ex:wsol-tanaka-path, the left sums of $\operatorname{sgn}(X) \, dX$ and of $\operatorname{sgn}(-X) \, d(-X)$ agree at every step with $X_{t_k} \ne 0$. At the first step $X_0 = 0$, where both signs are $-1$, the steps are $-X_h$ and $X_h$. So the two grid paths of $B$ differ by the constant $2 X_h = 0.0474$ after the first step, and this gap tends to $0$ with the step. @fig:wsol-reflection shows both pictures.

::: figure fig:wsol-reflection {fig=p6-wsol-reflection width=0.95 panels=2}
(a) The path $X$ of @ex:wsol-tanaka-path (solid) and its reflection $-X$ (dashed). (b) The left sums of $\operatorname{sgn}(X) \, dX$ (solid) and of $\operatorname{sgn}(-X) \, d(-X)$ (dashed). They differ only through the first step, by $2 X_h = 0.0474$. In the limit both solutions have the same Brownian motion $B$.
:::

The Lévy step of Part 1 can be tested on samples. With the generator of `examples/P6/weaksolutions` and the seed $61$, $20000$ paths of $X$ with $500$ steps on $[0, 1]$ give values of $B_1$ with the mean $-0.0041$ (standard error $0.0071$) and the variance $1.0003$ (standard error $0.0100$). The fraction with $B_1 \le 1$ is $0.8444$, against $\Phi(1) = 0.8413$. All three agree with the law $N(0, 1)$ of a Brownian motion at time $1$. Since the signs are taken at the left end of each step, $B_1$ on the grid is exactly $N(0, 1)$, so the test checks the code more than the theorem.

Part 3 shows that $B$ cannot tell $X$ from $-X$. More is true. In Section 9.7, Tanaka's formula for $\lvert X \rvert$ writes $B$ as a function of the path $\lvert X \rvert$. Then the filtration of $B$ is contained in that of $\lvert X \rvert$, and the sign of $X$ cannot be a function of $B$. So no solution of @eq:wsol-tanaka, on any space, is adapted to the completed filtration of $B$. Engelbert and Schmidt found which equations $dX_t = \sigma(X_t) \, dB_t$ in dimension one have weak solutions and which have unique laws, in terms of the zeros of $\sigma$ and the local integrability of $\sigma^{-2}$ [@engelbertschmidt1985]. Tanaka's equation is the simplest case in which a solution exists and is unique in law but is not a function of $B$.

::: check chk:wsol-tanaka
1. Does $(-X, B)$ solve the equation if we use the convention $\operatorname{sgn}(0) = 0$ instead? Is $X \equiv 0$ then a solution?
2. Why does Part 2 not need any condition on the probability space?
:::
