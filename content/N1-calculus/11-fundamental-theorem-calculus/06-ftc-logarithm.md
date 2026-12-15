---
title: The logarithm as an integral
---

The power rule gives an antiderivative of $x^n$ for each integer $n \ne -1$: the function $x^{n+1}/(n+1)$. For $n = -1$ this formula divides by 0, and no power of $x$ has the derivative $1/x$. The first form still gives an antiderivative of $1/t$ on $(0, \infty)$. In this section we study it with the tools of this chapter only. For $x > 0$ let
$$ \ell(x) = \int_1^x \frac{dt}{t} , $$ {#eq:ftc-log}
with the orientation convention @eq:ri-additivity-any-order for $x < 1$. @fig:ftc-log-area shows $\ell(x)$ as an area. For $x > 1$ it is the area under the graph of $1/t$ from 1 to $x$. For $0 < x < 1$ it is the negative of the area from $x$ to 1.

::: figure fig:ftc-log-area {fig=n1-ftc-log-area width=0.8}
The graph of $y = 1/t$ on $[0.25, 4]$. The region from 1 to $x = 2.5$ has the area $\ell(2.5) \approx 0.9163$. The grey region from $0.4$ to 1 has the same area, so $\ell(0.4) \approx -0.9163$. The equality is no accident, since $0.4 = 1/2.5$.
:::

## The rules of a logarithm

We prove that $\ell$ changes products into sums. The proof uses a stretch of the axis. The map $t = a s$ takes the interval $[1, b]$ onto $[a, ab]$. It multiplies each width by $a$ and divides each height of $1/t$ by $a$, so it keeps each area, as @fig:ftc-log-product shows with rectangles.

::: figure fig:ftc-log-product {fig=n1-log-product width=1}
(a) The region under $1/t$ from 1 to $b = 2$, with the rectangles of the lower sum for 8 equal pieces. (b) The region from $a = 1.5$ to $ab = 3$, with the rectangles of the lower sum for 8 equal pieces. Each rectangle in (b) is the image of one rectangle in (a), $1.5$ times as wide and $1.5$ times as low. So the two lower sums are equal, and so are the two upper sums and the two areas.
:::

::: proposition prop:ftc-log-properties (The rules of the logarithm)
The function $\ell : (0, \infty) \to \mathbb{R}$ of @eq:ftc-log has the following properties.

1. $\ell(1) = 0$, and $\ell$ is differentiable on $(0, \infty)$ with $\ell'(x) = 1/x$.
2. $\ell$ is strictly increasing.
3. $\ell(ab) = \ell(a) + \ell(b)$ for all $a, b > 0$.
4. $\ell(1/a) = -\ell(a)$, and $\ell(a^n) = n \, \ell(a)$ for all $a > 0$ and all integers $n$.
5. $\tfrac12 \le \ell(2) \le 1$, and $\ell$ maps $(0, \infty)$ onto $\mathbb{R}$.
:::

::: proof
1. $\ell(1) = \int_1^1 dt/t = 0$. Let $x > 0$ and take $0 < c < \min(1, x)$ and $d > \max(1, x)$. The function $1/t$ is continuous on $[c, d]$. On $[c, d]$ the function $\ell$ is the integral function with the base point $c$ minus the constant $\int_c^1 dt/t$, so @cor:ftc-continuous gives $\ell'(x) = 1/x$.
2. Let $0 < x < y$. On $[x, y]$ we have $1/t \ge 1/y$, so @eq:ri-integral-bounds gives $\ell(y) - \ell(x) = \int_x^y dt/t \ge (y - x)/y > 0$.
3. Fix $a > 0$. By additivity, $\ell(ab) = \ell(a) + \int_a^{ab} dt/t$. The stretch of @cor:ftc-linear-substitution with $c = a$, applied to $f(u) = 1/u$ on $(0, \infty)$, gives
$$ \int_1^b \frac{ds}{a s} = \frac1a \int_a^{ab} \frac{du}{u} . $$
We multiply by $a$: $\int_a^{ab} du/u = \int_1^b ds/s = \ell(b)$. So $\ell(ab) = \ell(a) + \ell(b)$.
4. By part 3, $0 = \ell(1) = \ell(a \cdot \tfrac1a) = \ell(a) + \ell(1/a)$. For $n \ge 1$, part 3 and induction give $\ell(a^n) = \ell(a^{n-1}) + \ell(a) = n \, \ell(a)$, and $\ell(a^0) = \ell(1) = 0$. For $n < 0$, $\ell(a^n) = -\ell(a^{-n}) = n \, \ell(a)$.
5. On $[1, 2]$ we have $\tfrac12 \le 1/t \le 1$, so $\tfrac12 \le \ell(2) \le 1$ by @eq:ri-integral-bounds. Let $y \in \mathbb{R}$, and take an integer $n$ with $n \ge 2|y|$. Then $\ell(2^n) = n \, \ell(2) \ge n/2 \ge y$ and $\ell(2^{-n}) = -n \, \ell(2) \le -n/2 \le y$. The function $\ell$ is continuous on $[2^{-n}, 2^n]$, so the intermediate value theorem (@thm:intermediate-value) gives an $x$ in that interval with $\ell(x) = y$.
:::

::: lean prop:ftc-log-properties
:::

A second proof of part 3 uses derivatives. The function $h(x) = \ell(a x) - \ell(x)$ has the derivative $a \cdot \frac{1}{ax} - \frac1x = 0$ on $(0, \infty)$, by the chain rule. So $h$ is constant (@prop:zero-derivative-constant), and $h(x) = h(1) = \ell(a)$. @exr:ftc-log-characterization uses this idea to show that the rules of the proposition determine $\ell$ up to a factor.

By parts 2 and 5, $\ell$ is a strictly increasing function from $(0, \infty)$ onto $\mathbb{R}$. So there is exactly one number $e$ with $\ell(e) = 1$. Since $\ell(2) \le 1$ and $\ell(4) = 2\ell(2) \ge 1$, the number $e$ lies in $[2, 4]$. Chapter 16 defines the exponential function by its series and the natural logarithm $\ln$ as its inverse. It then proves that $\ln = \ell$, and that $e = \exp(1) \approx 2.71828$. Until then we use only the properties that this section proves.

## Values by sums

The function $1/t$ decreases on $[1, x]$ for $x > 1$. Take the partition of $[1, x]$ into $n$ equal pieces of width $h = (x - 1)/n$. On the $k$-th piece the infimum is the value at the right end, and the supremum is the value at the left end. The program computes both sums in exact rational arithmetic.

```go file=examples/N1/logarithm/logarithm.go region=bounds
one := big.NewRat(1, 1)
h := new(big.Rat).Sub(x, one)
h.Quo(h, big.NewRat(int64(n), 1)) // the width of each piece
lower, upper = new(big.Rat), new(big.Rat)
t := new(big.Rat).Set(one) // the left end of the current piece
for k := 1; k <= n; k++ {
    upper.Add(upper, new(big.Rat).Inv(t)) // M_k = 1/x_{k-1}
    t.Add(t, h)
    lower.Add(lower, new(big.Rat).Inv(t)) // m_k = 1/x_k
}
lower.Mul(lower, h)
upper.Mul(upper, h)
return lower, upper
```

The sums telescope as in the proof of @thm:monotone-integrable: their difference is
$$ U - L = h \Big( 1 - \frac1x \Big) = \frac{(x - 1)(1 - 1/x)}{n} . $$
For $x = 2$ the gap is $1/(2n)$. The table gives the two sums, rounded to six digits.

| $n$ | lower sum | upper sum | gap |
|---:|---:|---:|---:|
| 10 | 0.668771 | 0.718771 | 0.05 |
| 100 | 0.690653 | 0.695653 | 0.005 |
| 1000 | 0.692897 | 0.693397 | 0.0005 |

So $0.69289 < \ell(2) < 0.69340$. The value of $\ln 2$ in Chapter 16 is $0.693147$, which lies in the interval. For $x = 3$ and $n = 2$ the sums are $\tfrac56$ and $\tfrac32$, and for $n = 4$ they are $\tfrac{19}{20}$ and $\tfrac{77}{60}$. So $0.95 < \ell(3) < 1.284$. With $n = 8$ the lower sum is $\tfrac15 + \tfrac16 + \dots + \tfrac1{12} \approx 1.0199$, so $\ell(3) > 1 = \ell(e)$, and $e < 3$.

For $x = 2$ the lower sum with $n$ pieces is
$$ \sum_{k=1}^{n} \frac1n \cdot \frac{1}{1 + k/n} = \sum_{k=1}^{n} \frac{1}{n + k} = \frac{1}{n + 1} + \frac{1}{n + 2} + \dots + \frac{1}{2n} . $$
So these sums of reciprocals tend to $\ell(2)$. This is @ex:ri-limit-of-sum, where Chapter 10 found the integral $\int_0^1 dx/(1 + x)$. By the shift of @cor:ftc-linear-substitution with $d = 1$, that integral is $\int_1^2 dt/t = \ell(2)$.

::: check chk:ftc-logarithm
1. Express $\ell(12)$ in terms of $\ell(2)$ and $\ell(3)$, and $\ell(\tfrac{8}{9})$ as well.
2. Find $\frac{d}{dx} \ell(x^2 + 1)$ for $x \in \mathbb{R}$.
3. Use the table to give an interval of length at most $0.002$ that contains $\ell(4)$.
:::
