---
title: Solutions
---

## Check yourself

::: answer chk:tay-polynomial
1. Let $f(x) = x^3 - 2x$ and $h = x - 2$. Then $f(2) = 4$, $f'(2) = 3 \cdot 4 - 2 = 10$, $f''(2) = 12$ and $f''' = 6$. So $T_3 = 4 + 10h + 6h^2 + h^3$, and this is $f$ itself, by @ex:tay-polynomials.
2. The derivatives of $1/x$ at 1 are $1$, $-1$ and $2$. So $T_2(x) = 1 - (x - 1) + (x - 1)^2$.
3. For $\cos$, $T_4(x) = 1 - x^2/2 + x^4/24$. For $1/(1 - x)$, $T_4(x) = 1 + x + x^2 + x^3 + x^4$.
:::

::: answer chk:tay-remainder
1. Here $f''(t) = 2/(1 - t)^3$, so @eq:tay-lagrange gives $R_1(x) = x^2/(1 - \xi)^3$ for some $\xi$ between 0 and $x$. The exact remainder is $x^2/(1 - x)$. So $(1 - \xi)^3 = 1 - x$, and $\xi = 1 - \sqrt[3]{1 - x}$.
2. Since $T_3 = T_4$, we use @cor:tay-bound with $n = 4$. The fifth derivative is $\cos$, with $|\cos| \le 1$. So the error is at most $|x|^5/120 \le 1/120$ on $[-1, 1]$.
3. Then $f^{(n+1)} = 0$, so $R_n = 0$ and $f = T_n$. This agrees with @ex:tay-polynomials.
:::

::: answer chk:tay-bounds
1. We need $3/(n+1)! < 10^{-12}$. For $n = 14$ the bound is $2.3 \times 10^{-12}$, and for $n = 15$ it is $1.4 \times 10^{-13}$. So $n = 15$.
2. $T_1(0.02) = 1.01$. The second derivative is $-\tfrac14 (1 + t)^{-3/2}$, with absolute value at most $\tfrac14$ for $t \ge 0$. So the error is at most $\tfrac18 (0.02)^2 = 5 \times 10^{-5}$, and $\sqrt{1.02} < 1.01$. The true value is $1.0099505\ldots$.
3. It gives an error of at most $10^5/120 > 833$. This is true but of no use, since $|\sin 10| \le 1$ and $T_3(10) = 10 - 1000/6 < -156$. The polynomial $T_3$ is a good approximation only near 0.
:::

::: answer chk:tay-extrema
1. $f'(x) = 4x^3 - 4x = 4x(x - 1)(x + 1)$ and $f''(x) = 12x^2 - 4$. Since $f''(0) = -4$, there is a local maximum at 0. Since $f''(\pm 1) = 8$, there are local minima at $-1$ and 1.
2. We have $\cos 0 = 1$, $\cos'(0) = -\sin 0 = 0$ and $\cos''(0) = -1 \ne 0$. So the order of contact is 1.
3. For example $-x^4$, as in @fig:tay-second-derivative-test.
:::

::: answer chk:tay-little-o
1. Yes to both. Since $|x^2 \sin(1/x)| \le x^2$, the quotient by $x$ is at most $|x|$, which tends to 0, and the quotient by $x^2$ is bounded by 1.
2. $(1 + x)^2/(1 - x) = (1 + 2x + x^2)\big(1 + x + x^2 + o(x^2)\big) = 1 + 3x + 4x^2 + o(x^2)$. So $T_2 = 1 + 3x + 4x^2$.
3. $1/(1 - x) - 1 - x = x^2/(1 - x)$, so the quotient is $1/(1 - x)$, and the limit is 1.
:::

::: answer chk:tay-flat
1. $p_1(u) = 2u^3$, and $p_2(u) = 2u^3 \cdot 2u^3 - u^2 \cdot 6u^2 = 4u^6 - 6u^4$. So $f''(x) = (4x^{-6} - 6x^{-4}) \exp(-1/x^2)$.
2. No. The derivatives of $\exp(-1/x^2)$ at 0 are 0, so $g$ has the Taylor series of $\exp$ at 0. At $x = 1$ this series converges to $e$, but $g(1) = e + 1/e$.
3. Here $R_n(x) = f(x)$ for all $n$, a fixed positive number for $x \ne 0$. So no bound for $R_n(x)$ can tend to 0. The derivatives of $f$ near 0 grow so fast with $n$ that $M/(n+1)!$ does not tend to 0.
:::

## Exercises

::: solution exr:tay-polynomial-practice
With $h = x - a$:

1. The derivatives of $x^4$ at 1 are $1, 4, 12, 24$, so $T_3 = 1 + 4h + 6h^2 + 4h^3$.
2. The derivatives of $1/x$ at 1 are $1, -1, 2, -6$, so $T_3 = 1 - h + h^2 - h^3$.
3. The derivatives of $\sqrt x$ at 4 are $2$, $\tfrac14$, $-\tfrac1{32}$ and $\tfrac{3}{256}$. So $T_3 = 2 + \tfrac14 h - \tfrac1{64} h^2 + \tfrac1{512} h^3$.
4. By induction $f^{(k)}(x) = (-1)^k (k + 1)!\, (1 + x)^{-k-2}$, so $f^{(k)}(0)/k! = (-1)^k (k + 1)$ and $T_3 = 1 - 2x + 3x^2 - 4x^3$.
:::

::: solution exr:tay-cbrt-bound
1. Let $f(x) = (1 + x)^{1/3}$. Then $f'(0) = \tfrac13$, $f''(0) = -\tfrac29$ and $T_2(x) = 1 + x/3 - x^2/9$.
2. $f'''(t) = \tfrac{10}{27} (1 + t)^{-8/3}$, which is at most $\tfrac{10}{27}$ for $t \ge 0$. So the error is at most $\tfrac{10}{27 \cdot 6} (0.1)^3 = \tfrac{5}{81} \times 10^{-3} < 6.2 \times 10^{-5}$.
3. $T_2(0.1) = 1.0322222\ldots$, and the true error is $5.79 \times 10^{-5}$, a little less than the bound.
:::

::: solution exr:tay-second-test-practice
1. $f'(x) = 4x^3 - 12x^2 + 8x = 4x(x - 1)(x - 2)$ and $f''(x) = 12x^2 - 24x + 8$. So $f''(0) = 8$, $f''(1) = -4$ and $f''(2) = 8$: local minima at 0 and 2, and a local maximum at 1. In fact $f(x) = x^2 (x - 2)^2 \ge 0$.
2. As in @ex:tay-second-test: a local maximum at $-1$ and a local minimum at 1.
3. The only critical point is 0, with $f''(0) = 0$, so the test gives no answer. The function is strictly increasing, so 0 is not an extremum.
4. Again $f''(0) = 0$ and the test gives no answer. Here 0 is a minimum, since $x^4 \ge 0$.
:::

::: solution exr:tay-o-practice
1. True: $(x^3 + x^4)/x^2 = x + x^2 \to 0$.
2. False: $x^2/x^3 = 1/x$ is not bounded near 0.
3. True: $|1/(1 + x)| \le 2$ for $|x| \le \tfrac12$.
4. True: $|x|^{3/2}/|x| = |x|^{1/2} \to 0$.
5. False in general. The function $|x|^{5/2}$ is $o(x^2)$ but not $o(x^3)$. The correct rule is $o(x^2) + o(x^3) = o(x^2)$.
:::

::: solution exr:tay-sin-cubic
1. The Taylor polynomials of $\sin$ at 0 satisfy $T_3 = T_4 = x - x^3/6$, and the fifth derivative is $\cos$, with $|\cos| \le 1$. By @cor:tay-bound with $n = 4$, the error is at most $|x|^5/120 \le 0.5^5/120 = 2.604 \times 10^{-4}$.
2. $T_3(0.5) = 0.4791667$, so the true error is $2.589 \times 10^{-4}$. The bound is close, since $\cos$ is near 1 on $[0, 0.5]$.
3. The term of degree 4 is 0, so $T_3 = T_4$ and we may use $R_4$. The remainder $R_3$ with the bound $|\sin| \le 1$ for the fourth derivative gives only $0.5^4/24 = 2.6 \times 10^{-3}$, ten times more.
:::

::: solution exr:tay-limits
1. $\sin x = x - x^3/6 + o(x^3)$, so the quotient is $-\tfrac16 + o(x^3)/x^3 \to -\tfrac16$.
2. $\cos x = 1 - x^2/2 + o(x^2)$, so the limit is $\tfrac12$.
3. $\exp(x) = 1 + x + x^2/2 + o(x^2)$, so the limit is $\tfrac12$.
4. By @exr:tay-cbrt-bound, $\sqrt[3]{1 + x} = 1 + x/3 - x^2/9 + o(x^2)$, so the limit is $-\tfrac19$.
:::

::: solution exr:tay-derivatives-from-series
1. By @ex:tay-uniqueness with $m = 5$, $T_{11} = 1 - x^2 + x^4 - x^6 + x^8 - x^{10}$. The coefficient of $x^{10}$ is $f^{(10)}(0)/10! = -1$, so $f^{(10)}(0) = -10! = -3628800$. The coefficient of $x^{11}$ is 0, so $f^{(11)}(0) = 0$.
2. With $u = x^3$ in the geometric sum, $g(x) = x^2 + x^5 + x^8 + x^{11}/(1 - x^3)$. The last term is $o(x^9)$, so $T_9 = x^2 + x^5 + x^8$ by @prop:taylor-uniqueness. The coefficient of $x^8$ is 1, so $g^{(8)}(0) = 8! = 40320$.
:::

::: solution exr:tay-inequalities
1. By @thm:taylor-lagrange with $n = 1$ at 0, $\exp(x) = 1 + x + \exp(\xi) x^2/2$. The last term is positive for $x \ne 0$.
2. With $n = 1$ for $\cos$ at 0, $\cos x = 1 - \cos(\xi) x^2/2$. Since $\cos \xi \le 1$, this is at least $1 - x^2/2$.
3. With $n = 2$ for $\sin$ at 0, $T_2(x) = x$ and the third derivative is $-\cos$. So $\sin x = x - \cos(\xi) x^3/6 \ge x - x^3/6$ for $x \ge 0$, since $\cos \xi \le 1$.
:::

::: solution exr:tay-compute-e
In Python:

```python
from fractions import Fraction
from math import factorial

n = 0
while Fraction(3, factorial(n + 1)) >= Fraction(1, 10**51):
    n += 1
s = sum(Fraction(1, factorial(k)) for k in range(n + 1))
hi = s + Fraction(3, factorial(n + 1))
digits = lambda q: str(q.numerator * 10**55 // q.denominator)
print(n, digits(s), digits(hi))
```

The loop stops at $n = 42$. The two numbers agree in the first 51 decimals, and so
$$ e = 2.71828182845904523536028747135266249775724709369995\ldots $$
with 50 proved decimals. For part 4: an error less than $10^{-50}$ does not decide the 50th decimal when the digits after it are close to $000\ldots$ or $999\ldots$. With $n = 41$ the lower and the upper bound differ in the 50th decimal. So we must check that the two bounds share the digits.
:::

::: hint exr:tay-higher-test
By @thm:taylor-peano, $f(x) - f(c) = \big(f^{(n)}(c)/n!\big) (x - c)^n + o\big((x - c)^n\big)$. Choose $\delta$ so that the term $o\big((x - c)^n\big)$ is less than half the first term in absolute value. Then $f(x) - f(c)$ has the sign of $f^{(n)}(c) (x - c)^n$ for $0 < |x - c| < \delta$. For part 4, $x^5 - x^4$ has $f^{(4)}(0) = -24$, a local maximum, and $x^3 + x^5$ has $f'''(0) = 6$, no extremum.
:::

::: hint exr:tay-e-irrational
For 1, $n!/k!$ is an integer for $k \le n$. For 2, multiply @eq:tay-e-error by $n!$. For 3, $n!\, e = n!\, p/q$ is an integer since $q \le n$. So $n!(e - s_n)$ is an integer in the interval $(0, 3/(n + 1))$, and $3/(n + 1) \le 1$ for $n \ge 2$.
:::

::: hint exr:tay-log-series
For 2, the Lagrange form gives $|R_n(x)| = |x|^{n+1}/\big((n + 1)(1 + \xi)^{n+1}\big) \le 1/(n + 1)$. For 3, the point $\xi$ may lie near $-0.9$, and then the bound is about $9^{n+1}/(n + 1)$. For 4, the Cauchy form gives $|R_n(x)| = |x| \big((\xi - x)/(1 + \xi)\big)^n/(1 + \xi)$ with $x < \xi < 0$. Show that $(\xi - x)/(1 + \xi) \le |x|$, and use $1 + \xi > 1 + x$.
:::

::: hint exr:tay-bump
For 1, show by induction that $g^{(k)}(x) = q_k(1/x) \exp(-1/x)$ for $x > 0$ with polynomials $q_k$, and use $\exp(s) > s^m/m!$ with $s = 1/x$. For $x < 0$ all derivatives are 0. For 2, use the product rule and the chain rule. For 3, the denominator is positive everywhere, since $x > 0$ or $1 - x > 0$. Use the quotient rule.
:::

::: hint exr:tay-borel
Let $H$ be the function of @exr:tay-bump, and let $\varphi(x) = H(2 - 2|x|)$. Then $\varphi$ is smooth, $\varphi = 1$ on $[-\tfrac12, \tfrac12]$, and $\varphi = 0$ outside $(-1, 1)$. Let $f_k(x) = a_k \varphi(\lambda_k x) x^k/k!$. Then $f_k^{(j)}(0)$ is $a_k$ for $j = k$ and 0 for $j \ne k$. Choose $\lambda_k$ so large that $|f_k^{(j)}(x)| \le 2^{-k}$ for all $x$ and all $j < k$. Then $f = \sum_k f_k$ and the series of its derivatives converge uniformly. Chapter 14 shows that $f$ is smooth and that we may differentiate term by term.
:::
