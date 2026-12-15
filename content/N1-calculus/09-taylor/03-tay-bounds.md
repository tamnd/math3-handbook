---
title: Error bounds in practice
---

@cor:tay-bound turns a Taylor polynomial into a computation with a guaranteed error. We need two things: a bound $M$ for $f^{(n+1)}$ between $a$ and $x$, and the arithmetic of $T_n(x)$. This section gives three examples.

::: example ex:tay-e-digits (The digits of $e$)
Let $s_n = \sum_{k=0}^{n} 1/k!$. By @ex:tay-exp-remainder with $x = 1$ there is a $\xi \in (0, 1)$ with
$$ e - s_n = \frac{\exp(\xi)}{(n+1)!} . $$
Since $1 < \exp(\xi) < e < 3$ by the monotonicity of $\exp$ and @eq:cpl-e-bounds, we get
$$ \frac{1}{(n+1)!} < e - s_n < \frac{3}{(n+1)!} . $$ {#eq:tay-e-error}
The table shows $s_n$ and the upper bound. The bound for $n = 10$ is less than $10^{-7}$, so $e = 2.7182818\ldots$ with seven correct decimals.

| $n$ | $s_n$ | $3/(n+1)!$ |
|---|---|---|
| 5 | 2.716666666666667 | $4.2 \times 10^{-3}$ |
| 10 | 2.718281801146385 | $7.5 \times 10^{-8}$ |
| 15 | 2.718281828458994 | $1.4 \times 10^{-13}$ |
| 20 | 2.718281828459045 | $5.9 \times 10^{-20}$ |

The lower bound in @eq:tay-e-error shows that $e \ne s_n$ for each $n$. @exr:tay-e-irrational makes this into a proof that $e$ is irrational.
:::

::: example ex:tay-sqrt (A square root by hand)
To compute $\sqrt{1.1}$, take $f(x) = \sqrt{1 + x}$ and $T_2(x) = 1 + x/2 - x^2/8$ from @ex:tay-polynomials. Then $T_2(0.1) = 1 + 0.05 - 0.00125 = 1.04875$. The third derivative is $f'''(t) = \tfrac38 (1 + t)^{-5/2}$, which is at most $\tfrac38$ for $t \ge 0$. By @cor:tay-bound with $n = 2$,
$$ 0 < \sqrt{1.1} - 1.04875 \le \frac{3/8}{3!} (0.1)^3 = \frac{0.001}{16} = 6.25 \times 10^{-5} . $$
The remainder is positive since $f''' > 0$. The true value is $\sqrt{1.1} = 1.0488088\ldots$, and the true error is $5.88 \times 10^{-5}$, close to the bound. @fig:tay-sqrt shows $T_1$, $T_2$ and $T_3$ on a larger interval. They are good near 0 and bad near $-1$, where the derivatives of $f$ are not bounded.
:::

::: figure fig:tay-sqrt {fig=n1-taylor-sqrt width=0.8}
The graph of $\sqrt{1 + x}$ on $(-1, 3]$, in ink, and its Taylor polynomials $T_1$, $T_2$ and $T_3$ at 0, in colour. The polynomials agree with the function near 0. At $x = -1$ the function has a vertical tangent, and no polynomial follows it there.
:::

The sign of the remainder is often as useful as its size. For $\sqrt{1 + x}$ the remainder $R_1$ is negative, since $f'' < 0$. This gives the inequality $\sqrt{1 + x} \le 1 + x/2$ for $x > -1$: the graph lies below its tangent line, as for each concave function.

::: example ex:tay-sin-band (A band around the sine)
For $\sin$ at 0 we have $T_3 = T_4$, so we can use the remainder of order 4. The fifth derivative is $\cos$, with $|\cos| \le 1$, so @cor:tay-bound with $n = 4$ gives
$$ \Big| \sin x - \Big(x - \frac{x^3}{6}\Big) \Big| \le \frac{|x|^5}{120} \quad \text{for all real } x . $$ {#eq:tay-sin-band}
So the graph of $\sin$ lies in the band between $T_3(x) - |x|^5/120$ and $T_3(x) + |x|^5/120$, as in @fig:tay-remainder-band. The band is thin near 0 and wide far from 0. At $x = 1$ it gives $\sin 1 = 0.8333\ldots$ with an error of at most $1/120 < 0.0084$. The true value is $\sin 1 = 0.84147\ldots$.
:::

::: figure fig:tay-remainder-band {fig=n1-remainder-band width=0.8}
The graph of $\sin$, in ink, inside the band between $T_3(x) - |x|^5/120$ and $T_3(x) + |x|^5/120$, shaded. The dashed curve is $T_3$. The band is narrow near 0, where the error bound is small.
:::

The bound of @cor:tay-bound is sharp only when $|f^{(n+1)}|$ stays near $M$. When $f^{(n+1)}$ is much smaller than $M$ over most of the interval, the true error is smaller than the bound.

::: check chk:tay-bounds
1. How large must $n$ be in @eq:tay-e-error for an error less than $10^{-12}$?
2. Use $T_1$ of $\sqrt{1 + x}$ at 0 to estimate $\sqrt{1.02}$, and bound the error.
3. What does @eq:tay-sin-band give at $x = 10$? Why is this of no use?
:::
