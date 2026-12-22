---
title: What the functional equation leaves open
---

The program of this chapter computes $|\zeta(\sigma + it)|$ on three vertical lines.

| $t$ | $\sigma = 2$ | $\sigma = \frac12$ | $\sigma = -1$ | $(t/2\pi)^{3/2}$ |
|---|---|---|---|---|
| $10$ | $1.2006$ | $1.5492$ | $2.4226$ | $2.0078$ |
| $100$ | $1.1920$ | $2.6927$ | $75.6882$ | $63.4936$ |
| $1000$ | $0.9597$ | $0.9978$ | $1926.8716$ | $2007.8451$ |

The first column stays near $1$. The reason is short. For $\sigma = 2$ each term of the series has $|n^{-s}| = n^{-2}$, so $|\zeta(2 + it)| \le \zeta(2) = 1.6449\ldots$ The [[euler-product|Euler product]] gives a bound from below. Each factor has $|1 - p^{-s}|^{-1} \ge (1 + p^{-2})^{-1}$, and the product of these numbers is $\zeta(4)/\zeta(2) = 0.6579\ldots$, because $(1 + p^{-2})^{-1} = (1 - p^{-2})/(1 - p^{-4})$.

The third column grows, and the last column shows how fast. Here the functional equation works. The middle column shows no rule at all, and it is the column that this chapter is about.

## The functional equation as a factor

Put $1 - s$ in place of $s$ in @eq:gz-asymmetric. Then
$$ \zeta(s) = X(s) \, \zeta(1 - s) , \qquad X(s) = 2 (2\pi)^{s - 1} \sin\Big( \frac{\pi s}{2} \Big) \Gamma(1 - s) . $$ {#eq:anzf-factor}
The symmetric form @eq:gz-functional-equation gives the same factor in another shape,
$$ X(s) = \pi^{s - 1/2} \, \frac{\Gamma\big( \frac{1 - s}{2} \big)}{\Gamma\big( \frac s2 \big)} , $$ {#eq:anzf-factor-symmetric}
and it shows that $X(s) X(1 - s) = 1$.

::: example ex:anzf-minus-one (A value to the left)
At $s = -1$ the factor is $X(-1) = 2 (2\pi)^{-2} \sin(-\frac\pi2) \, \Gamma(2) = -\frac{1}{2\pi^2}$. So $\zeta(-1) = -\frac{1}{2\pi^2} \cdot \frac{\pi^2}{6} = -\frac1{12}$. On the line $\sigma = -1$ the values are not so small for long. The sine and the gamma function change with $t$, and $\zeta(2 - it)$ stays between $0.65$ and $1.65$. So the third column of the table is the size of $X(-1 + it)$, up to a factor in this range. Section 2.4 proves that this size is $(t/2\pi)^{3/2}$.
:::

So the equation moves knowledge from the right side of the line $\sigma = \frac12$ to the left side. For $\sigma > 1$ the series is at hand, and for $\sigma < 0$ we use @eq:anzf-factor. In the strip between, both $s$ and $1 - s$ are outside the half-plane of the series.

## The critical strip and its zeros

::: definition def:anzf-critical-strip (Critical strip, critical line)
The **critical strip** is the set of $s$ with $0 < \operatorname{Re} s < 1$. The **critical line** is the line $\operatorname{Re} s = \frac12$. The numbers $-2, -4, -6, \dots$ are the **trivial zeros** of $\zeta$. A zero of $\zeta$ in the critical strip is a **nontrivial zero**, and it is written $\rho = \beta_\rho + i\gamma_\rho$.
:::

These are all the zeros, and N5, Section 12.7 has most of the proof. We collect it in one statement.

::: proposition prop:anzf-zeros (Where the zeros are)
1. The zeros of $\zeta$ outside the critical strip are the trivial zeros, and each of them is simple.
2. If $\rho$ is a nontrivial zero, then $\bar\rho$, $1 - \rho$ and $1 - \bar\rho$ are nontrivial zeros of the same order.
:::

::: proof
For $\sigma > 1$ there is no zero by @thm:gz-euler-product, and for $\sigma = 1$ there is none by @thm:gz-no-zeros-line. Let $\sigma \le 0$ and $s \neq 0$. In @eq:anzf-factor the number $1 - s$ has the real part $1 - \sigma \ge 1$ and is not $1$. So $\zeta(1 - s)$ is finite and not $0$, and $\Gamma(1 - s)$ is finite and not $0$ by @cor:gz-gamma-no-zeros. Therefore $\zeta(s) = 0$ exactly when $\sin\frac{\pi s}{2} = 0$, that is, at $s = -2, -4, \dots$, and the zeros of the sine are simple. At $s = 0$ the value is $\zeta(0) = -\frac12$.

For the second part, $\overline{\zeta(\bar s)}$ and $\zeta(s)$ are holomorphic for $s \neq 1$ and agree for $s > 1$, so they are equal. This gives $\bar\rho$ with its order. In the critical strip $X(s)$ is holomorphic and not $0$, since $\sin\frac{\pi s}{2} \neq 0$ and $\Gamma(1 - s)$ is finite and not $0$ there. So $\zeta(s)$ and $\zeta(1 - s)$ have zeros of the same order at $\rho$.
:::

In the picture at the start of the chapter, all zeros in the strip lie on the dotted line. For a zero on this line, $1 - \bar\rho = \rho$, and the four points of the second part are only two. A zero off the line would come with three others. The [[riemann-hypothesis|Riemann hypothesis]] says that this does not happen. Nothing in this chapter assumes it.

The plan is now as follows. Section 2.2 proves the formula for the theta function that N5 used for the functional equation. Section 2.3 computes $\zeta(s)$ by a finite sum at any height. Section 2.4 finds the size of $\Gamma$ and of $X(s)$, and Section 2.5 fills the strip between the two known edges. Section 2.6 brings the zeros in. The last sections find mean values, special values and the first zeros.

::: check chk:anzf-opening
1. Find $\zeta(-3)$ from $\zeta(4) = \frac{\pi^4}{90}$ and @eq:anzf-factor.
2. Suppose that $0.7 + 100i$ were a zero of $\zeta$. Which other three zeros would there be?
3. Why does @eq:anzf-factor give no bound for $\zeta(\frac12 + it)$?
:::
