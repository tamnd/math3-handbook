---
title: The remainder
---

For $n = 0$ the polynomial $T_0$ is the constant $f(a)$, and the mean value theorem gives $R_0(x) = f(x) - f(a) = f'(\xi)(x - a)$ for some $\xi$ between $a$ and $x$. Taylor's theorem extends this to each $n$: the remainder looks like the next term of the polynomial, with the derivative taken at an unknown point $\xi$.

::: theorem thm:taylor-lagrange (Taylor's theorem with the Lagrange remainder)
Let $f$ be $n + 1$ times differentiable on an open interval $I$, and let $a, x \in I$ with $x \ne a$. Then there is a $\xi$ strictly between $a$ and $x$ with
$$ f(x) = T_n(x) + \frac{f^{(n+1)}(\xi)}{(n+1)!} (x - a)^{n+1} . $$ {#eq:tay-lagrange}
:::

::: lean thm:taylor-lagrange
:::

::: theorem thm:taylor-cauchy (Taylor's theorem with the Cauchy remainder)
Under the hypotheses of @thm:taylor-lagrange there is a $\xi$ strictly between $a$ and $x$ with
$$ R_n(x) = \frac{f^{(n+1)}(\xi)}{n!} (x - \xi)^n (x - a) . $$ {#eq:tay-cauchy}
:::

::: proof
Fix $x$, and let $J$ be the closed interval with the end points $a$ and $x$. For $t \in J$ let
$$ F(t) = f(x) - \sum_{k=0}^{n} \frac{f^{(k)}(t)}{k!} (x - t)^k . $$
This is the remainder at $x$ of the Taylor polynomial at the moving point $t$. So $F(a) = R_n(x)$, and $F(x) = f(x) - f(x) = 0$. Each $f^{(k)}$ with $k \le n$ is differentiable on $I$. By the product rule and the chain rule, the term with $k \ge 1$ has the derivative
$$ \frac{f^{(k+1)}(t)}{k!} (x - t)^k - \frac{f^{(k)}(t)}{(k-1)!} (x - t)^{k-1} , $$
and the term with $k = 0$ has the derivative $f'(t)$. In the sum over $k$ the second part of each term cancels the first part of the term before it. Only the first part of the last term is left, and
$$ F'(t) = -\frac{f^{(n+1)}(t)}{n!} (x - t)^n . $$ {#eq:tay-f-prime}
Now let $G$ be continuous on $J$ and differentiable at the inner points, with $G' \ne 0$ there. By @thm:cauchy-mean-value on $J$ there is an inner point $\xi$ of $J$ with $\big(F(x) - F(a)\big) G'(\xi) = \big(G(x) - G(a)\big) F'(\xi)$, that is,
$$ R_n(x)\, G'(\xi) = \big(G(x) - G(a)\big) \frac{f^{(n+1)}(\xi)}{n!} (x - \xi)^n . $$
For @thm:taylor-lagrange take $G(t) = (x - t)^{n+1}$. Then $G'(\xi) = -(n + 1)(x - \xi)^n \ne 0$ and $G(x) - G(a) = -(x - a)^{n+1}$. Divide by $G'(\xi)$ to get @eq:tay-lagrange. For @thm:taylor-cauchy take $G(t) = t$. Then $G' = 1$ and $G(x) - G(a) = x - a$, which gives @eq:tay-cauchy.
:::

::: lean thm:taylor-cauchy
:::

The two forms are two ways to write the same number $R_n(x)$, with different points $\xi$. The Lagrange form is the one most used. The Cauchy form gives better bounds in some cases, as in @exr:tay-log-series. For $n = 0$ both are the mean value theorem.

The theorem does not say where $\xi$ is, so in practice we use a bound for $f^{(n+1)}$ between $a$ and $x$.

::: corollary cor:tay-bound (The error bound)
Under the hypotheses of @thm:taylor-lagrange, let $|f^{(n+1)}(t)| \le M$ for all $t$ between $a$ and $x$. Then
$$ |f(x) - T_n(x)| \le \frac{M}{(n+1)!} |x - a|^{n+1} . $$ {#eq:tay-bound}
:::

::: lean cor:tay-bound
:::

The bound has two factors that make it small: the power $|x - a|^{n+1}$ for $x$ near $a$, and the factorial $(n+1)!$ for large $n$. The bound $M$ may grow with $n$, and then the factorial has to win.

::: example ex:tay-exp-remainder (The remainder of the exponential)
For $\exp$ at 0, @thm:taylor-lagrange gives
$$ \exp(x) = 1 + x + \frac{x^2}{2!} + \dots + \frac{x^n}{n!} + \frac{\exp(\xi)}{(n+1)!} x^{n+1} $$
with $\xi$ between 0 and $x$. Since $\exp > 0$, the remainder is positive for $x > 0$. So $\exp(x) > 1 + x + \dots + x^n/n!$ for all $x > 0$ and all $n$, and in particular $\exp(x) > x^n/n!$. @sec:tay-flat uses this. For each fixed $x$ we have $|\exp(\xi)| \le \exp(|x|)$ by the monotonicity of $\exp$, and $|x|^{n+1}/(n+1)! \to 0$ as in @ex:ser-ratio. So the remainder tends to 0 as $n \to \infty$, and
$$ \exp(x) = \sum_{k=0}^{\infty} \frac{x^k}{k!} \quad \text{for all real } x . $$
For $x = 1$ this gives $e = \sum_{k \ge 0} 1/k!$, the series of Chapter 4. Chapter 16 proves the facts about $\exp$ that this argument uses.
:::

In the same way, all derivatives of $\sin$ and $\cos$ are bounded by 1, so their remainders at 0 are at most $|x|^{n+1}/(n+1)!$. So the Taylor polynomials of @ex:tay-exp-sin converge to $\sin x$ and $\cos x$ for all $x$.

::: check chk:tay-remainder
1. Write @eq:tay-lagrange for $f(x) = 1/(1 - x)$ at $a = 0$ with $n = 1$, and compare it with the exact remainder of @ex:tay-polynomials.
2. Bound the error of $T_3$ of $\sin$ at 0 on $[-1, 1]$. Use that $T_3 = T_4$.
3. What does @thm:taylor-lagrange say for a polynomial $f$ of degree $n$?
:::
