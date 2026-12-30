---
title: Moments and derivatives
---

Let $X$ be exponential with the mean $1$, so $\varphi(t) = 1/(1 - it)$. Differentiate as for a real fraction: $\varphi'(t) = i/(1 - it)^2$ and $\varphi''(t) = 2i^2/(1 - it)^3$. At $t = 0$ these are $\varphi'(0) = i$ and $\varphi''(0) = -2$. Compare them with the moments $\mathbb{E} X = 1$ and $\mathbb{E} X^2 = 2$: we get $\varphi'(0) = i \, \mathbb{E} X$ and $\varphi''(0) = i^2 \, \mathbb{E} X^2$. Formally, differentiate $\mathbb{E}[e^{itX}]$ under the mean: each derivative brings down a factor $iX$. This section makes the rule exact, and it needs a sharp bound on the Taylor polynomials of $e^{ix}$.

## Two bounds for the exponential

For real $x$ and $n \ge 0$, let
$$ R_n(x) = e^{ix} - \sum_{k=0}^{n} \frac{(ix)^k}{k!} . $$
The Go program computes $\lvert R_n(x) \rvert$ for $n = 1$ and $2$ and compares it with the smaller of $\lvert x \rvert^{n+1} / (n + 1)!$ and $2 \lvert x \rvert^n / n!$:

| $x$ | $0.1$ | $0.5$ | $1$ | $2$ | $4$ | $8$ |
| --- | --- | --- | --- | --- | --- | --- |
| $\lvert R_1(x) \rvert$ | $0.00500$ | $0.12413$ | $0.48626$ | $1.78749$ | $5.03604$ | $7.10361$ |
| bound for $n = 1$ | $0.00500$ | $0.125$ | $0.5$ | $2$ | $8$ | $16$ |
| $\lvert R_2(x) \rvert$ | $0.00017$ | $0.02074$ | $0.16357$ | $1.23714$ | $7.93117$ | $31.64094$ |
| bound for $n = 2$ | $0.00017$ | $0.02083$ | $0.16667$ | $1.33333$ | $10.66667$ | $64$ |

Near $0$ the first bound is almost exact. For large $x$ the second bound is smaller: it grows like $x^n$ and not like $x^{n+1}$, since $e^{ix}$ stays on the unit circle while the polynomial grows. @fig:chf-taylor draws the error and the two bounds.

::: figure fig:chf-taylor {fig=p3-chf-taylor width=1.0 panels=2}
The error $\lvert R_n(x) \rvert$ of the Taylor polynomial of $e^{ix}$ (solid) for (a) $n = 1$ and (b) $n = 2$, against the bounds $x^{n+1}/(n + 1)!$ (dashed) and $2x^n/n!$ (dotted). The error stays below the smaller of the two.
:::

::: proposition prop:chf-taylor-bound (The Taylor bound for $e^{ix}$)
For real $x$ and $n \ge 0$,
$$ \lvert R_n(x) \rvert \le \min\Big( \frac{\lvert x \rvert^{n+1}}{(n + 1)!} , \frac{2 \lvert x \rvert^n}{n!} \Big) . $$
:::

::: proof
We first show, by induction on $n$, that
$$ R_n(x) = \frac{i^{n+1}}{n!} \int_0^x (x - s)^n e^{is} \, ds . $$ {#eq:chf-taylor-remainder}
Integrals of complex functions are taken for the real and imaginary parts, and $\int_0^x$ means $-\int_x^0$ when $x < 0$. For $n = 0$ the right side is $i \int_0^x e^{is} \, ds = e^{ix} - 1 = R_0(x)$, since $e^{is}$ has the derivative $i e^{is}$ (@lem:chf-complex-exp). Suppose that @eq:chf-taylor-remainder holds for $n$. Integration by parts gives
$$ \int_0^x (x - s)^n e^{is} \, ds = \frac{x^{n+1}}{n + 1} + \frac{i}{n + 1} \int_0^x (x - s)^{n+1} e^{is} \, ds . $$
Multiply by $i^{n+1}/n!$. The first term becomes $(ix)^{n+1}/(n + 1)!$, so
$$ R_{n+1}(x) = R_n(x) - \frac{(ix)^{n+1}}{(n + 1)!} = \frac{i^{n+2}}{(n + 1)!} \int_0^x (x - s)^{n+1} e^{is} \, ds . $$
Since $\lvert e^{is} \rvert = 1$, @eq:chf-taylor-remainder gives $\lvert R_n(x) \rvert \le \frac{1}{n!} \big\lvert \int_0^x \lvert x - s \rvert^n \, ds \big\rvert = \frac{\lvert x \rvert^{n+1}}{(n + 1)!}$.

For the second bound let $n \ge 1$. Since $\frac{i^n}{(n - 1)!} \int_0^x (x - s)^{n-1} \, ds = \frac{(ix)^n}{n!}$, @eq:chf-taylor-remainder for $n - 1$ gives
$$ R_n(x) = R_{n-1}(x) - \frac{(ix)^n}{n!} = \frac{i^n}{(n - 1)!} \int_0^x (x - s)^{n-1} (e^{is} - 1) \, ds . $$
With $\lvert e^{is} - 1 \rvert \le 2$, this is at most $\frac{2}{(n - 1)!} \cdot \frac{\lvert x \rvert^n}{n} = \frac{2 \lvert x \rvert^n}{n!}$. For $n = 0$, $\lvert R_0(x) \rvert = \lvert e^{ix} - 1 \rvert \le 2$.
:::

::: lean prop:chf-taylor-bound
:::

## Moments give derivatives

::: theorem thm:chf-moments (Moments and the derivatives of the characteristic function)
Let $n \ge 1$ and $\mathbb{E} \lvert X \rvert^n < \infty$. Then:

1. $\varphi$ has $n$ continuous derivatives, and $\varphi^{(k)}(t) = \mathbb{E}\big[(iX)^k e^{itX}\big]$ for $k \le n$, so $\varphi^{(k)}(0) = i^k \, \mathbb{E} X^k$;
2. as $t \to 0$,
$$ \varphi(t) = \sum_{k=0}^{n} \frac{(it)^k}{k!} \mathbb{E} X^k + o(\lvert t \rvert^n) ; $$
3. more precisely, for all real $t$,
$$ \Big\lvert \varphi(t) - \sum_{k=0}^{n} \frac{(it)^k}{k!} \mathbb{E} X^k \Big\rvert \le \lvert t \rvert^n \, \mathbb{E}\Big[ \min\Big( \frac{\lvert t \rvert \lvert X \rvert^{n+1}}{(n + 1)!} , \frac{2 \lvert X \rvert^n}{n!} \Big) \Big] . $$
:::

::: proof
Since $\lvert x \rvert^k \le 1 + \lvert x \rvert^n$ for $k \le n$, all the moments $\mathbb{E} \lvert X \rvert^k$ with $k \le n$ are finite.

Part 1. Use induction on $k$. Suppose $\varphi^{(k)}(t) = \mathbb{E}[(iX)^k e^{itX}]$ with $k < n$. The derivative in $t$ of $(ix)^k e^{itx}$ is $(ix)^{k+1} e^{itx}$, whose modulus is at most $\lvert x \rvert^{k+1}$. This envelope does not depend on $t$, and $\mathbb{E} \lvert X \rvert^{k+1} < \infty$. So @thm:mct-parameter-derivative, applied to the real and imaginary parts, gives $\varphi^{(k+1)}(t) = \mathbb{E}[(iX)^{k+1} e^{itX}]$. The same envelope and @thm:mct-parameter-continuity show that each $\varphi^{(k)}$ is continuous.

Part 3. Put $x = tX$ in @prop:chf-taylor-bound and take the mean. By @lem:chf-modulus, the left side is at most $\mathbb{E} \lvert R_n(tX) \rvert$, and the bound of @prop:chf-taylor-bound gives the right side.

Part 2. Let $M_t = \min\big( \lvert t \rvert \lvert X \rvert^{n+1}/(n + 1)! , 2 \lvert X \rvert^n / n! \big)$. Then $M_t \le 2 \lvert X \rvert^n / n!$, which is integrable, and $M_t \to 0$ at each point as $t \to 0$. By the dominated convergence theorem (@thm:mct-dominated), $\mathbb{E} M_t \to 0$, so the bound of part 3 is $o(\lvert t \rvert^n)$.
:::

::: lean thm:chf-moments
:::

The two bounds in part 3 serve different purposes. The first needs $\mathbb{E} \lvert X \rvert^{n+1} < \infty$ and gives an error of the order $\lvert t \rvert^{n+1}$. The second needs only the $n$th moment, and the minimum of the two is what the proof of Lindeberg's theorem in the next chapter uses.

::: corollary cor:chf-second-order (The second-order expansion)
If $\mathbb{E} X = 0$ and $\mathbb{E} X^2 = \sigma^2 < \infty$, then
$$ \varphi(t) = 1 - \frac{\sigma^2 t^2}{2} + o(t^2) \qquad (t \to 0) , $$
and $\big\lvert \varphi(t) - 1 + \frac{\sigma^2 t^2}{2} \big\rvert \le t^2 \, \mathbb{E}\big[ \min\big( \lvert t \rvert \lvert X \rvert^3 / 6 , X^2 \big) \big]$ for all $t$.
:::

::: proof
This is @thm:chf-moments with $n = 2$.
:::

::: lean cor:chf-second-order
:::

For the uniform law on $[-\sqrt{3}, \sqrt{3}]$, which has the mean $0$ and the variance $1$, the characteristic function is $\sin(\sqrt{3} t) / (\sqrt{3} t)$. At $t = 0.1$ it is $0.995007$, and $1 - t^2/2 = 0.995$.

## The converse fails for odd moments

The standard Cauchy law has $\mathbb{E} \lvert X \rvert = \infty$, and $e^{-\lvert t \rvert}$ has no derivative at $0$: the derivative from the right is $-1$ and from the left is $1$. So the absence of a first moment is visible in $\varphi$. In the other direction, @exr:chf-second-derivative shows that if $\varphi''(0)$ exists, then $\mathbb{E} X^2 < \infty$. The same holds for every even order. For odd orders it fails: there are laws with $\mathbb{E} \lvert X \rvert = \infty$ whose characteristic function is differentiable at $0$ [@durrett2019].

::: check chk:chf-moments
1. Use @thm:chf-moments to find $\mathbb{E} X$ and $\mathbb{E} X^2$ for $X$ Poisson with the mean $\lambda$.
2. Which part of @prop:chf-taylor-bound is smaller at $x = 0.1$ and $n = 1$, and which at $x = 8$?
3. Can $1 - t^4$ be the characteristic function near $t = 0$ of a law with a finite variance?
:::
