---
title: Abel's method and the zeta function
---

## The method

*Abel's method* gives the series $\sum a_n$ the sum $s$ if $\sum a_n x^n$ converges for $|x| < 1$ and $\sum a_n x^n \to s$ as $x \to 1-$. Then $s$ is the Abel sum of the series. The method acts on the partial sums too. The Cauchy product with $\sum x^n = \frac{1}{1 - x}$ gives
$$ \sum_{n=0}^{\infty} a_n x^n = (1 - x) \sum_{n=0}^{\infty} s_n x^n , \qquad |x| < 1 , $$ {#eq:smby-abel-partial}
and the weights $(1 - x) x^n$ on the right are positive with the sum 1 for $0 < x < 1$.

Abel's method is regular. This is Abel's theorem (@thm:abel). N1 proves it for real series, and we apply it to $\sum \operatorname{Re} a_n$ and $\sum \operatorname{Im} a_n$. It also follows from @eq:smby-abel-partial with the first half of @thm:smby-silverman-toeplitz.

There is a simple reason why Abel's method often gives a natural number. If $f(x) = \sum a_n x^n$ converges for $|x| < 1$ and has a holomorphic continuation to a neighborhood of $x = 1$, then the Abel sum exists, and it is the value of the continuation at 1. For $\sum (-1)^n x^n$ the continuation is $\frac{1}{1 + x}$. It has a pole at $-1$, so the series diverges at $x = 1$. But the function is not disturbed at 1. The next theorem uses this for a large family.

## The alternating zeta series

For $\operatorname{Re} s > 1$ the series $\sum_{n \ge 1} n^{-s}$ is $\zeta(s)$. We subtract the even terms twice:
$$ \sum_{n=1}^{\infty} (-1)^{n-1} n^{-s} = \zeta(s) - 2 \sum_{n=1}^{\infty} (2n)^{-s} = (1 - 2^{1-s}) \, \zeta(s) , \qquad \operatorname{Re} s > 1 . $$ {#eq:smby-eta}
The right side has a meaning on the whole plane. At $s = 1$ the factor $1 - 2^{1-s}$ has a zero and $\zeta$ has a simple pole, so the product has a removable singularity there. The left side converges only for $\operatorname{Re} s > 0$. Its Abel sum exists for every $s$.

::: theorem thm:smby-abel-eta (Abel sums and the zeta function) {lean="none: Mathlib has Abel's limit theorem and the zeta function, but no Abel sums of divergent series"}
For each $s \in \mathbb{C}$, the series $\sum_{n \ge 1} (-1)^{n-1} n^{-s}$ has the Abel sum $(1 - 2^{1-s}) \, \zeta(s)$. At $s = 1$ this means the limit value, which is $\ln 2$.
:::

::: proof
*Step 1: auxiliary functions.* Let $h_0(w) = \frac{w}{1 + w}$ and $h_{m+1}(w) = w \, h_m'(w)$. Each $h_m$ is a rational function with $h_m(0) = 0$ and with no pole except $-1$. For $|w| < 1$,
$$ h_m(w) = \sum_{n=1}^{\infty} (-1)^{n-1} n^m w^n . $$

*Step 2: an integral.* Let $U = \{ x \in \mathbb{C} : \operatorname{Re} x > -\frac12 \}$. For $x \in U$ and $\operatorname{Re} s + m > 1$ let
$$ G_m(s, x) = \frac{1}{\Gamma(s + m)} \int_0^\infty t^{s + m - 1} \, h_m(x e^{-t}) \, dt . $$ {#eq:smby-abel-integral}
We show that $G_m$ is holomorphic in $x \in U$ for fixed $s$, and holomorphic in $s$ for fixed $x$. Let $|x| \le R$, $x \in U$ and $1 < \operatorname{Re} s + m \le B$. The point $w = x e^{-t}$ lies in the compact set $\{ |w| \le R, \ \operatorname{Re} w \ge -\frac12 \}$. There $h_m(w)/w$ is continuous, since $h_m(0) = 0$ and the pole $-1$ is outside. So $|h_m(w)| \le C |w|$ with a constant $C$, and
$$ | t^{s + m - 1} h_m(x e^{-t}) | \le C R \, (1 + t^B) \, e^{-t} . $$
The integral over $[k, k + 1]$ is holomorphic in $x$ and in $s$ by @prop:cif-integral-holomorphic. The bound makes the sum over $k = 0, 1, 2, \dots$ uniformly convergent (@prop:nsp-m-test), so its limit is holomorphic by @thm:cif-weierstrass. The factor $1/\Gamma(s + m)$ is holomorphic too.

*Step 3: the power series.* Let $0 < x < 1$. We put the series of $h_m$ into @eq:smby-abel-integral and use $\int_0^\infty t^{z-1} e^{-nt} \, dt = \Gamma(z) \, n^{-z}$ for $\operatorname{Re} z > 0$. With $\sigma = \operatorname{Re} s$ the sum of the absolute values is
$$ \sum_{n=1}^{\infty} n^m x^n \int_0^\infty t^{\sigma + m - 1} e^{-nt} \, dt = \Gamma(\sigma + m) \sum_{n=1}^{\infty} n^{-\sigma} x^n < \infty . $$
So we may exchange the sum and the integral (@thm:fub-tonelli, @thm:fub-fubini), and
$$ G_m(s, x) = \sum_{n=1}^{\infty} (-1)^{n-1} n^m x^n \, n^{-s-m} = \sum_{n=1}^{\infty} (-1)^{n-1} n^{-s} x^n , \qquad 0 < x < 1 . $$

*Step 4: the limit.* By step 2 the function $x \mapsto G_m(s, x)$ is continuous at $x = 1$. So the Abel sum exists, and it is $L(s) = G_m(s, 1)$. The left side does not depend on $m$, and for each $s$ some $m$ is allowed. By step 2 the function $L$ is entire.

*Step 5: the value.* For $\operatorname{Re} s > 1$ the series converges, and $L(s) = (1 - 2^{1-s}) \zeta(s)$ by Abel's theorem and @eq:smby-eta. Both sides are holomorphic on $\mathbb{C} \setminus \{1\}$ by @thm:gz-functional-equation. This set is connected, so they agree on it by the identity theorem (@thm:cif-identity). At $s = 1$ the series is $1 - \frac12 + \frac13 - \cdots = \ln 2$, and $L(1) = \ln 2$ by Abel's theorem. Since $L$ is continuous, this is also the limit of $(1 - 2^{1-s}) \zeta(s)$ as $s \to 1$.
:::

For $\operatorname{Re} s > 1$ we can take $m = 0$ and $x = 1$ in @eq:smby-abel-integral, and $h_0(e^{-t}) = \frac{1}{e^t + 1}$ gives
$$ (1 - 2^{1-s}) \, \zeta(s) = \frac{1}{\Gamma(s)} \int_0^\infty \frac{t^{s-1}}{e^t + 1} \, dt . $$
The integral converges for $\operatorname{Re} s > 0$, and by the identity theorem the equation is true there.

::: example ex:smby-abel-values (Powers of integers with alternating signs)
For an integer $n \ge 1$, @thm:smby-abel-eta at $s = 1 - n$ and @prop:gz-zeta-bernoulli give the Abel sum
$$ 1^{n-1} - 2^{n-1} + 3^{n-1} - \cdots = (1 - 2^n) \, \zeta(1 - n) = (2^n - 1) \, \frac{B_n}{n} \qquad (n \ge 2) . $$ {#eq:smby-abel-powers}
For $n = 1$ the sum is $-\zeta(0) = \frac12$. For $n = 2$ and $n = 4$ it is $\frac14$ and $-\frac18$, and for odd $n \ge 3$ it is 0. So $1 - 8 + 27 - 64 + \cdots$ has the Abel sum $-\frac18$. All partial sums are integers, and none of them is near it.
:::

::: example ex:smby-abel-half (The limit in numbers)
The table has the values of $\sum_{n \ge 1} (-1)^{n-1} n^{-s} x^n$ and the Abel sums.

| $s$ | $x = 0.9$ | $x = 0.99$ | $x = 0.999$ | Abel sum |
| --- | --- | --- | --- | --- |
| $\frac12$ | $0.5655259$ | $0.6010845$ | $0.6045184$ | $0.6048986$ |
| $0$ | $0.4736842$ | $0.4974874$ | $0.4997499$ | $0.5$ |
| $-1$ | $0.2493075$ | $0.2499937$ | $0.2499999$ | $0.25$ |
| $-3$ | $-0.1236178$ | $-0.1249874$ | $-0.1249999$ | $-0.125$ |
| $\frac12 + 2i$ | $0.7061532 + 0.3258998 \, i$ | $0.7543641 + 0.3760207 \, i$ | $0.7589897 + 0.3810964 \, i$ | $0.7595015 + 0.3816610 \, i$ |

For $s = \frac12$ the series converges, with the sum $(1 - \sqrt2) \, \zeta(\frac12) = 0.6048986434$, but after $10^6$ terms the partial sum still has an error of $5 \cdot 10^{-4}$. @fig:smby-abel shows the functions for the four real values of $s$.
:::

::: figure fig:smby-abel {fig=n23-smby-abel width=0.85}
The functions $\sum_{n \ge 1} (-1)^{n-1} n^{-s} x^n$ on $[0, 1)$ for $s = \frac12$, $0$, $-1$ and $-3$, from top to bottom at the right end. The dots at $x = 1$ are the Abel sums $0.605$, $\frac12$, $\frac14$ and $-\frac18$. For $s \le 0$ the series diverges at $x = 1$, but the functions continue smoothly beyond this point.
:::

::: pitfall pit:smby-abel-positive (No Abel sum for 1 + 2 + 3 + ...)
The theorem is about alternating signs. Without them the function has its singularity at $x = 1$ itself: $\sum_{n \ge 1} n x^n = \frac{x}{(1 - x)^2} \to \infty$. If $a_n \ge 0$ for all $n$ and $\sum a_n$ diverges, then $\sum a_n x^n \to \infty$ as $x \to 1-$. So Abel's method never sums a divergent series with terms $\ge 0$.
:::

::: check chk:smby-abel
1. Find the Abel sum of $1 - 4 + 7 - 10 + \cdots$ from the values for $s = 0$ and $s = -1$.
2. Which Abel sum does $1 - 4 + 9 - 16 + \cdots$ have? Check it with $h_2(w) = \frac{w (1 - w)}{(1 + w)^3}$.
3. Why does the proof use $h_m$ with a large $m$ for $\operatorname{Re} s \le 1$, and not only $h_0$?
:::
