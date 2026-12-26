---
title: Real powers
---

What is $2^{\sqrt 2}$? School gives meaning to $2^n$, to $2^{-n} = 1/2^n$ and to $2^{p/q} = \sqrt[q]{2^p}$, but not to an irrational exponent. One could take rationals $r_n \to \sqrt 2$ and hope that $2^{r_n}$ converges. With $\exp$ and $\ln$ there is a shorter way. For an integer $n$, $2^n = (\exp \ln 2)^n = \exp(n \ln 2)$, and the right side makes sense for every real exponent.

::: definition def:real-power (Real powers)
Let $a > 0$ and $x \in \mathbb{R}$. The **real power** $a^x$ is
$$ a^x = \exp(x \ln a) . $$ {#eq:elem-real-power}
:::

::: lean def:real-power
:::

So $2^{\sqrt 2} = \exp(\sqrt 2 \cdot 0.693147\dots) = 2.665144\dots$. The definition agrees with the old one where the old one applies. For an integer $n$, part 4 of @prop:elem-exp-positive gives $\exp(n \ln a) = (\exp \ln a)^n = a^n$. For a rational $p/q$ with $q \ge 1$, $(\exp(\tfrac pq \ln a))^q = \exp(p \ln a) = a^p$, so $\exp(\tfrac pq \ln a)$ is the positive $q$-th root of $a^p$. For $a = e$, $\ln e = 1$ gives $e^x = \exp x$, as in Section 1.

::: proposition prop:power-rules (Rules of exponents)
Let $a, b > 0$ and $x, y \in \mathbb{R}$. Then

1. $a^{x+y} = a^x a^y$ and $a^{-x} = 1/a^x$;
2. $\ln(a^x) = x \ln a$;
3. $(a^x)^y = a^{xy}$;
4. $(ab)^x = a^x b^x$.
:::

::: proof
1. $a^{x+y} = \exp(x \ln a + y \ln a) = \exp(x \ln a) \exp(y \ln a)$ by @thm:exp-add. Then $a^x a^{-x} = a^0 = 1$.
2. $\ln(a^x) = \ln \exp(x \ln a) = x \ln a$ by @eq:elem-log-inverse.
3. $(a^x)^y = \exp(y \ln(a^x)) = \exp(y x \ln a) = a^{xy}$, by part 2.
4. $(ab)^x = \exp(x \ln a + x \ln b) = a^x b^x$, by @prop:log-rules and @thm:exp-add.
:::

::: lean prop:power-rules
:::

@fig:elem-power-family shows the graphs of $a^x$ for five bases. Each passes through $(0, 1)$. For $a > 1$, $\ln a > 0$ and $a^x$ is strictly increasing; for $0 < a < 1$, $\ln a < 0$ and $a^x$ is strictly decreasing; for $a = 1$ it is the constant 1. Since $(1/a)^x = a^{-x}$, the graphs of $2^x$ and $(\tfrac12)^x$ are mirror images in the $y$-axis.

::: figure fig:elem-power-family {fig=n1-power-family width=0.8}
The functions $a^x = \exp(x \ln a)$ for $a = \tfrac12, 1, 2, e, 10$, with $e^x$ in colour. All pass through $(0, 1)$. To the right of the $y$-axis a larger base gives a steeper curve; to the left it gives a lower one.
:::

The derivatives follow from the chain rule. For a fixed $a > 0$,
$$ (a^x)' = (\exp(x \ln a))' = \ln a \cdot a^x . $$ {#eq:elem-power-derivative}
So $e$ is the one base for which the derivative of $a^x$ is $a^x$ itself; for $a = 2$ the factor is $\ln 2 = 0.693$, and for $a = 10$ it is $\ln 10 = 2.303$. For a fixed exponent $r$ and $x > 0$,
$$ (x^r)' = (\exp(r \ln x))' = \exp(r \ln x) \cdot \frac{r}{x} = r x^{r-1} . $$ {#eq:elem-xr-derivative}
This extends @prop:power-rule from integer exponents to all real $r$. For example $(\sqrt x)' = (x^{1/2})' = \tfrac12 x^{-1/2}$, and $(x^{\sqrt 2})' = \sqrt 2 \, x^{\sqrt 2 - 1}$.

For $a > 0$ with $a \ne 1$, the function $a^x$ is strictly monotone with image $(0, \infty)$, and its inverse is the logarithm to the base $a$. Since $a^x = y$ means $x \ln a = \ln y$,
$$ \log_a y = \frac{\ln y}{\ln a} . $$
For example $\log_2 10 = 2.302585/0.693147 = 3.321928$, so $2^{3.321928} = 10$.

::: pitfall pit:elem-negative-base
$a^x$ is defined here only for $a > 0$. For a negative base the rules break down. The real cube root of $-8$ is $-2$, but part 3 of @prop:power-rules would give $(-8)^{1/3} = (-8)^{2/6} = ((-8)^2)^{1/6} = 64^{1/6} = 2$. For a negative base, write the root that you mean, as $\sqrt[3]{-8}$, and do not use the rules of exponents.
:::

## Computing the exponential function

How does a computer find $\exp x$? The series converges for every $x$, but for large $|x|$ it needs many terms, and for negative $x$ it cancels. Summed directly in `float64`, the series for $x = -20$ gives $6.14756 \times 10^{-9}$; the tests of the example below check this. The true value is $\exp(-20) = 2.06115 \times 10^{-9}$. The largest term of the series is $20^{20}/20! \approx 4.3 \times 10^7$, and a `float64` holds about 16 digits, so each large term carries an error near $4.3 \times 10^7 \times 10^{-16} \approx 5 \times 10^{-9}$. That is larger than the answer.

The cure is range reduction. Write $x = k \ln 2 + r$ with an integer $k$ and $|r| \le \tfrac12 \ln 2 = 0.3466$. Then
$$ \exp x = \exp(k \ln 2) \exp r = 2^k \exp r . $$
Multiplying by $2^k$ is exact in binary floating point, and the series for $\exp r$ has small terms, all of one sign when $r > 0$ and quickly falling.

::: algorithm alg:exp-series (exp by range reduction and the series)
1. input: a real $x$
2. set $k$ = the integer nearest to $x / \ln 2$, and $r = x - k \ln 2$, so $|r| \le \tfrac12 \ln 2$
3. compute the terms $t_0 = 1$, $t_n = t_{n-1} \cdot r/n$ until $|t_n| < 2^{-60}$
4. add the terms from the last to the first, and call the sum $s$
5. return $2^k s$
:::

::: lean alg:exp-series
:::

The terms left out add up to less than $|t_n| < 2^{-60}$, since each of them is at most $\tfrac12$ of the one before: the factor is $|r|/(j + 1) < \tfrac12$. This is less than one unit in the last place of $s$, which is at least $0.7$. With $|r| \le 0.3466$, step 3 stops after at most 16 terms. The step $r = x - k \ln 2$ needs care: $\ln 2$ is stored as the sum of two `float64` numbers, `ln2Hi + ln2Lo`, where `ln2Hi` has only 32 significant bits, so that `k*ln2Hi` is exact. The terms are added from the smallest to the largest, which loses less to rounding than the other order.

```go file=examples/N1/elementary/elementary.go region=exp
k := math.Round(x / math.Ln2) // x = k ln 2 + r with |r| <= (ln 2)/2
r := (x - k*ln2Hi) - k*ln2Lo
s, _ := ExpSeries(r)
return math.Ldexp(s, int(k)) // s * 2^k
```

The tests of the example compare `Exp` with the Go library function `math.Exp` at 140001 points of $[-700, 700]$; the largest difference is 2 units in the last place. Some values, from a run on a Linux server with Go 1.26:

| $x$ | $k$ | $r$ | terms | `Exp(x)` | units off `math.Exp` |
| ------ | ------ | ---------- | ------ | -------------------------------- | -------------- |
| $-20$ | $-29$ | $0.101268$ | 12 | $2.0611536224385579 \times 10^{-9}$ | 0 |
| $-1$ | $-1$ | $-0.306853$ | 15 | $0.36787944117144233$ | 0 |
| $1$ | $1$ | $0.306853$ | 15 | $2.7182818284590455$ | 1 |
| $10$ | $14$ | $0.295939$ | 15 | $22026.465794806718$ | 0 |
| $100$ | $144$ | $0.186806$ | 14 | $2.6881171418161356 \times 10^{43}$ | 0 |

The function `Log` of the same example computes $\ln x$ in the same spirit. It writes $x = 2^k m$ with $m$ in $[1/\sqrt 2, \sqrt 2)$, so that $\ln x = k \ln 2 + \ln m$, and computes $\ln m$ from a series of @exr:elem-ln2-series. Its largest error on $[e^{-600}, e^{600}]$ is 2 units in the last place.

::: check chk:elem-powers
1. Compute $\log_2 1024$, $\log_{10} 0.001$ and $\log_3 2$ to four decimals.
2. Find the derivative of $x^x = \exp(x \ln x)$ for $x > 0$.
3. For $x = 5$, find the $k$ and the $r$ of @alg:exp-series.
:::
