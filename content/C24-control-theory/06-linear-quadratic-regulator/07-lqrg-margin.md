---
title: The optimal law forgives errors
---

A motor never gives exactly the force that the law asks for. If the real force is $\mu u$ instead of $u$, is the loop still stable? For $x' = x + u$ with $q = 3$ and $r = 1$ the optimal law is $u = -3x$, and the real loop is $x' = (1 - 3\mu) x$. It is stable for each $\mu > 1/3$: the motor may give any part of the force above one third, or any amount more. The law $u = -1.1 x$ also stabilizes $x' = x + u$, but with the factor $\mu = 0.9$ it fails. This section shows that the optimal law always has a margin of this kind.

::: definition def:lqrg-gain-margin (Gain margin) {lean="none: Mathlib has no control systems"}
Let $A + BK$ be Hurwitz. The **gain margin** of the law $u = Kx$ is the interval of all $\mu$ in the connected component of $\{ \mu \in \mathbb{R} : A + \mu B K \text{ is Hurwitz} \}$ that contains $1$.
:::

The set is open, since the eigenvalues depend continuously on $\mu$, so the gain margin is an open interval around $1$.

::: theorem thm:lqrg-margin (Gain margin of the regulator) {lean="none: Mathlib has no control systems"}
Let $(A, B)$ be stabilizable, let $(Q, A)$ be detectable, and let $K = -R^{-1} B^{\mathsf T} P$ be the optimal gain of @thm:lqrg-infinite.

1. For each real $\mu > \frac12$, the matrix $A + \mu B K$ is Hurwitz. So the gain margin contains $(\frac12, \infty)$.
2. Let $R$ be diagonal, and let $M = \operatorname{diag}(\mu_1, \dots, \mu_m)$ with each $\mu_j > \frac12$. Then $A + B M K$ is Hurwitz.
:::

::: proof
We prove both parts at once. Let $M$ be diagonal with $M R = R M$: in part 1, $M = \mu I$ commutes with each $R$, and in part 2 both matrices are diagonal. Put $F = A + B M K$. Since $B^{\mathsf T} P = -R K$ and $A^{\mathsf T} P + P A = -Q + P G P = -Q + K^{\mathsf T} R K$,
$$ F^{\mathsf T} P + P F = -Q + K^{\mathsf T} R K - K^{\mathsf T} M R K - K^{\mathsf T} R M K = -Q - K^{\mathsf T} R (2M - I) K . $$ {#eq:lqrg-margin}
The matrix $R (2M - I)$ is symmetric and positive definite: in part 2 both factors are diagonal with positive entries, and in part 1 it is $(2\mu - 1) R$. Let $F v = \lambda v$ with $v \ne 0$ and $\operatorname{Re} \lambda \ge 0$. Multiply @eq:lqrg-margin by $v^*$ and $v$:
$$ 2 \operatorname{Re} \lambda \; v^* P v = -v^* Q v - v^* K^{\mathsf T} R (2M - I) K v . $$
Since $P \succeq 0$, both terms on the right vanish, so $Q v = 0$ and $K v = 0$. Then $A v = F v = \lambda v$ with $Q v = 0$, against @thm:obsv-detectable (b). So $F$ is Hurwitz.
:::

So each input channel of the optimal law may lose any part below one half of its force, or gain any amount, one at a time or together, when $R$ is diagonal. The proof used only @eq:lqrg-are, $P \succeq 0$ and detectability, and no knowledge of where the roots of the closed loop lie.

::: example ex:lqrg-margin-sharp (The number one half is sharp)
Let $x' = x + u$ with $r = 1$ and $q > 0$. Then @eq:lqrg-are reads $2p - p^2 + q = 0$, so $p = 1 + \sqrt{1 + q}$ and $K = -p$. The loop $x' = (1 - \mu p) x$ is stable exactly for $\mu > 1/p$, so the gain margin is $(1/p, \infty)$. The table gives $1/p$ for four prices of the state.

| $q$ | $0.01$ | $1$ | $3$ | $100$ |
|---|---|---|---|---|
| $1/p$ | $0.49876$ | $0.41421$ | $0.33333$ | $0.09050$ |

As $q \to 0$, $p \to 2$ and $1/p \to \frac12$. So no number below $\frac12$ works for all data in part 1.
:::

## When detectability fails

Without detectability the optimal law need not stabilize at all. For $x' = x + u$ with $Q = 0$, @sec:lqrg-infinite gives $P = 0$ and $K = 0$, and $A + \mu B K = 1$ for each $\mu$. The margin of a law that stabilizes but is not optimal can be small. The law $u = -1.1 x$ for $x' = x + u$ has the gain margin $(1/1.1, \infty) = (0.909\ldots, \infty)$. It is not optimal for any $q \ge 0$ with $r = 1$. For $q > 0$ the optimal gain has the size $p = 1 + \sqrt{1 + q} > 2$, and for $q = 0$ the optimal gain is $0$.

The margin of @thm:lqrg-margin holds when the law measures the full state. Chapter 7 shows that it can be lost when the state is estimated from an output.

::: check chk:lqrg-margin
1. For $x' = x + u$ with $q = 8$ and $r = 1$, find the gain margin of the optimal law.
2. Where does the proof of @thm:lqrg-margin use detectability?
3. For the double integrator with $\rho = 1$, the law is $u = -x_1 - \sqrt2 \, x_2$. For which $\mu$ is $A + \mu B K$ Hurwitz?
:::
