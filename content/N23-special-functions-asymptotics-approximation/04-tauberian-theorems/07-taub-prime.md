---
title: The prime number theorem
---

## Chebyshev's sum and factorials

For $n \ge 1$ let $\Lambda(n) = \ln p$ if $n = p^j$ with a prime number $p$ and $j \ge 1$, and $\Lambda(n) = 0$ otherwise. For $x > 0$ let $\psi(x) = \sum_{n \le x} \Lambda(n)$, and let $\pi(x)$ be the number of primes up to $x$. Both functions are 0 for $x < 2$. If $m$ is the product of the prime powers $p^a$, then the divisors $d$ of $m$ with $\Lambda(d) \ne 0$ are $p, p^2, \dots, p^a$ for each $p$. So $\ln m = \sum_{d \mid m} \Lambda(d)$. We add over $m \le x$ and write $m = nd$:
$$ T(x) = \ln \lfloor x \rfloor ! = \sum_{nd \le x} \Lambda(d) = \sum_{n \le x} \psi \Big( \frac xn \Big) , \qquad x \ge 1 . $$ {#eq:taub-factorial-identity}
On the other side $T(x) = \sum_{m \le x} \ln m$ is close to an integral. For $N = \lfloor x \rfloor$ the sum lies between $\int_1^N \ln y \, dy$ and $\int_1^N \ln y \, dy + \ln N$. With $\int_1^x \ln y \, dy = x \ln x - x + 1$ we get
$$ |T(x) - (x \ln x - x + 1)| \le \ln x , \qquad x \ge 1 . $$ {#eq:taub-factorial-size}
The two formulas prove @eq:taub-factorial-mean. The first use of @eq:taub-factorial-identity is a bound for $\psi$.

::: lemma lem:taub-chebyshev (Chebyshev's bound) {lean="none: Mathlib has the lemma as Chebyshev.psi_le_const_mul_self; the tie comes with the Lean file of the volume"}
For all $x > 0$ we have $\psi(x) \le 3x$.
:::

::: proof
Let $x \ge 2$. In $T(x) - 2 T(\frac x2)$ each term $\psi(\frac{x}{2n})$ of the second sum is subtracted twice, so
$$ T(x) - 2 T \Big( \frac x2 \Big) = \psi(x) - \psi \Big( \frac x2 \Big) + \psi \Big( \frac x3 \Big) - \cdots \ge \psi(x) - \psi \Big( \frac x2 \Big) . $$
Here we used that $\psi$ is nondecreasing, so the terms after the second can be put in pairs with a sum $\ge 0$. If $\lfloor x \rfloor = 2m$, the left side is $\ln \binom{2m}{m} \le 2m \ln 2$. If $\lfloor x \rfloor = 2m + 1$, it is the logarithm of $\frac{(2m + 1)!}{m! \, m!} = (m + 1) \binom{2m+1}{m} \le (m + 1) 4^m$, because the binomial coefficient occurs twice in the sum $2^{2m+1}$. In both cases
$$ \psi(x) - \psi \Big( \frac x2 \Big) \le x \ln 2 + \ln x . $$
We apply this to $x, \frac x2, \frac x4, \dots$ as long as the number is at least 2. These are at most $\frac{\ln x}{\ln 2}$ numbers, and $\psi$ is 0 at the next one. So $\psi(x) \le 2x \ln 2 + \frac{(\ln x)^2}{\ln 2}$. The function $\frac{(\ln x)^2}{x}$ has its maximum $\frac{4}{e^2}$ at $x = e^2$. This gives $\psi(x) \le (1.387 + 0.782) \, x < 3x$.
:::

The constant 3 is far from the truth, and any constant would do for us. By a program the largest value of $\psi(n)/n$ for $n \le 10^6$ is $1.0388$, at $n = 113$.

## A convolution with a known limit

To use Wiener's theorem we need a function as kernel, and not a sum. So we take one more mean of $T$, with the weight $\frac{dt}{t}$. This is the idea of Ingham [@ingham1945]. Let
$$ h(u) = \begin{cases} e^{-u} \psi(e^u) & (u \ge 0) , \\ 0 & (u < 0) , \end{cases} \qquad k(v) = \begin{cases} e^{-v} \lfloor e^v \rfloor & (v \ge 0) , \\ 0 & (v < 0) . \end{cases} $$ {#eq:taub-prime-functions}
Both functions are bounded, and both are 0 on the negative axis. So $(h * k)(u) = \int_0^u h(u - v) k(v) \, dv$ is a finite integral for $u \ge 0$, and it is 0 for $u < 0$.

::: lemma lem:taub-ingham (The mean of ψ) {lean="none: Mathlib has the bound of Chebyshev and no convolution of this kind"}
For $u \ge 0$ we have
$$ | (h * k)(u) - (u - 2) | \le e^{-u} \Big( 2 + u + \frac{u^2}{2} \Big) . $$
:::

::: proof
Let $x = e^u$. In $\int_1^x T(t) \frac{dt}{t}$ we use @eq:taub-factorial-identity and exchange the finite sum with the integral. The term with $n$ is 0 for $t < n$. With $t = ny$,
$$ \int_1^x T(t) \, \frac{dt}{t} = \sum_{n \le x} \int_n^x \psi \Big( \frac tn \Big) \, \frac{dt}{t} = \sum_{n \le x} \int_1^{x/n} \psi(y) \, \frac{dy}{y} = \int_1^x \Big\lfloor \frac xy \Big\rfloor \psi(y) \, \frac{dy}{y} . $$
In the last integral we put $y = x e^{-v}$. It becomes $\int_0^u \lfloor e^v \rfloor \, \psi(e^{u - v}) \, dv = e^u (h * k)(u)$. Therefore
$$ (h * k)(u) = \frac1x \int_1^x T(t) \, \frac{dt}{t} . $$
By @eq:taub-factorial-size, $\frac{T(t)}{t}$ differs from $\ln t - 1 + \frac1t$ by at most $\frac{\ln t}{t}$. The integral of $\ln t - 1 + \frac1t$ over $[1, x]$ is $x \ln x - 2x + 2 + \ln x$, and the integral of $\frac{\ln t}{t}$ is $\frac12 (\ln x)^2$. We divide by $x = e^u$ and get the claim.
:::

The function $k$ is not integrable, because $k(v) \to 1$. This agrees with the growth of $h * k$. We remove the growth by a combination of shifted copies. Let
$$ K(v) = 2 k(v) - k(v - 1) - k(v - \sqrt2) . $$ {#eq:taub-prime-kernel}
Then $(h * K)(u) = 2 (h * k)(u) - (h * k)(u - 1) - (h * k)(u - \sqrt2)$, and @lem:taub-ingham gives
$$ (h * K)(u) \to 2 (u - 2) - (u - 3) - (u - \sqrt2 - 2) = 1 + \sqrt2 \qquad (u \to \infty) . $$ {#eq:taub-prime-limit}
The function $K$ is bounded, and it is 0 for $v < 0$. For $v \ge \sqrt2$ we write $e^{-v} \lfloor e^v \rfloor = 1 - e^{-v} (e^v - \lfloor e^v \rfloor)$. The constants cancel, and
$$ |K(v)| \le (e + e^{\sqrt2}) \, e^{-v} < 7 e^{-v} \qquad (v \ge \sqrt2) . $$ {#eq:taub-kernel-decay}
So $K \in L^1(\mathbb{R})$. @fig:taub-kernel shows its graph.

::: figure fig:taub-kernel {fig=n23-taub-kernel width=0.85}
The kernel $K$ on $[0, 6]$. For $n = 1, 2, 3, \dots$ it jumps upward by $\frac2n$ at $v = \ln n$, and downward by $\frac1n$ at $v = 1 + \ln n$ and at $v = \sqrt2 + \ln n$. The dashed curves are $\pm (e + e^{\sqrt2}) e^{-v}$ for $v \ge \sqrt2$.
:::

## The transform of the kernel

::: lemma lem:taub-kernel-transform (The transform of K) {lean="none: Mathlib has no transform of this kernel, but it has riemannZeta_ne_zero_of_one_le_re"}
Let $\xi \in \mathbb{R}$ and $z = 2\pi i \xi$. Then $\hat K(0) = 1 + \sqrt2$, and for $\xi \ne 0$
$$ \hat K(\xi) = \big( 2 - e^{-z} - e^{-\sqrt2 \, z} \big) \, \frac{\zeta(1 + z)}{1 + z} . $$ {#eq:taub-kernel-transform}
Moreover $\hat K(\xi) \ne 0$ for all $\xi \in \mathbb{R}$.
:::

::: proof
*The formula for $\operatorname{Re} z > 0$.* With $t = e^v$ and $\lfloor t \rfloor = \sum_{n \le t} 1$ we have
$$ \int_0^\infty k(v) e^{-zv} \, dv = \int_1^\infty \lfloor t \rfloor \, t^{-2-z} \, dt = \sum_{n=1}^{\infty} \int_n^\infty t^{-2-z} \, dt = \frac{1}{1 + z} \sum_{n=1}^{\infty} \frac{1}{n^{1+z}} = \frac{\zeta(1 + z)}{1 + z} . $$
The interchange is allowed by @thm:fub-fubini, because the same calculation with $\operatorname{Re} z$ in the place of $z$ gives a finite number. The shifted function $k(v - a)$ with $a > 0$ gives the factor $e^{-az}$. So $\int_0^\infty K(v) e^{-zv} \, dv$ is the right side of @eq:taub-kernel-transform for each $z$ with $\operatorname{Re} z > 0$.

*The limit.* Let $z = \sigma + 2\pi i \xi$ and $\sigma \to 0+$. On the left, $|K(v) e^{-zv}| \le |K(v)|$, so dominated convergence (@thm:mct-dominated) gives $\hat K(\xi)$. On the right, let first $\xi \ne 0$. Then $\zeta$ is continuous at $1 + 2\pi i \xi$ by @thm:gz-zeta-continuation, and we get the formula. For $\xi = 0$ the same theorem says that $z \, \zeta(1 + z) \to 1$ as $z \to 0$. Moreover $\frac1z (2 - e^{-z} - e^{-\sqrt2 z}) \to 1 + \sqrt2$. So $\hat K(0) = 1 + \sqrt2$.

*No zero.* Let $\xi \ne 0$. By @thm:gz-no-zeros-line, $\zeta(1 + 2\pi i \xi) \ne 0$. Suppose that $e^{-iy} + e^{-i \sqrt2 y} = 2$ with $y = 2\pi \xi$. Two numbers of absolute value 1 have the sum 2 only if both are 1. So $y = 2\pi m$ and $\sqrt2 \, y = 2\pi n$ with integers $m, n$, and $m \ne 0$. Then $\sqrt2 = \frac nm$, and this is false.
:::

Now we see why $K$ has two different shifts. With $2k(v) - 2k(v - 1)$ the factor would be $2 (1 - e^{-z})$, and it is 0 at each integer $\xi$. A second shift that is not a rational multiple of the first one removes all these zeros except the one at $\xi = 0$, where the pole of $\zeta$ cancels it. But near a point where both numbers $e^{-z}$ and $e^{-\sqrt2 z}$ are close to 1 the factor is small.

::: example ex:taub-factor (How small is the factor?)
Let $q(y) = |2 - e^{-iy} - e^{-i \sqrt2 \, y}|$ for $1 \le y \le 200$. A program computes $q$ on a grid with the step $0.1$. The smallest value on the grid is $0.0181$ at $y = 106.7$. This is wrong. The function has narrow minima, and a grid point can miss one. So the program goes to each local minimum on the grid and looks again between the two neighbors.

| Minimum at $y$ | value $q(y)$ | $\frac{y}{2\pi}$ | $\frac{\sqrt2 \, y}{2\pi}$ |
| --- | --- | --- | --- |
| $182.1806$ | $0.00101$ | $28.995$ | $41.005$ |
| $75.4749$ | $0.00587$ | $12.012$ | $16.988$ |
| $106.7057$ | $0.01173$ | $16.983$ | $24.017$ |

The least value is $0.00101$ near $y = 182.18$. The nearest grid point $182.2$ gives $0.0467$. The last two columns show the reason for a small value: $\frac{41}{29}$, $\frac{17}{12}$ and $\frac{24}{17}$ are good rational approximations of $\sqrt2$.

In @eq:taub-kernel-transform the variable is $\xi = \frac{y}{2\pi}$. On $|\xi| \le 20$, which is $|y| \le 125.7$, the least value of $|\hat K|$ is $5.0 \cdot 10^{-5}$ at $\xi = \pm 12.0122$ (@fig:taub-factor). This belongs to the second row. The first row belongs to $\xi = 28.995$, outside this interval.
:::

::: figure fig:taub-factor {fig=n23-taub-factor width=0.85}
The absolute value $|\hat K(\xi)|$ for $|\xi| \le 20$, on a logarithmic scale. It is $1 + \sqrt2$ at $\xi = 0$, and it is never 0. The deepest points are at $\xi = \pm 12.012$, with the value $5.0 \cdot 10^{-5}$.
:::

This is the program for the minima. The step must be small enough that each interval of two steps has at most one minimum.

```go file=examples/N23/tauber/kernel.go region=minima
n := int(math.Round((b - a) / step))
at := func(i int) float64 { return a + float64(i)*step }
for i := 1; i < n; i++ {
    if f(at(i)) > f(at(i-1)) || f(at(i)) > f(at(i+1)) {
        continue
    }
    lo, hi := at(i-1), at(i+1)
    for hi-lo > 1e-9 {
        p, q := lo+(hi-lo)/3, hi-(hi-lo)/3
        if f(p) < f(q) {
            hi = q
        } else {
            lo = p
        }
    }
    points = append(points, (lo+hi)/2)
}
```

## The theorem

::: theorem thm:taub-prime-number (Prime number theorem) {lean="none: Mathlib has the theorem as Chebyshev.tendsto_psi_div_atTop; the tie comes with the Lean file of the volume"}
As $x \to \infty$,
$$ \frac{\psi(x)}{x} \to 1 \qquad \text{and} \qquad \frac{\pi(x) \ln x}{x} \to 1 . $$
:::

::: proof
The plan has four lines.

- The function $h(u) = e^{-u} \psi(e^u)$ is bounded and slowly decreasing, because $\psi$ is nondecreasing.
- The mean $h * K$ tends to $1 + \sqrt2 = \hat K(0)$, from the size of $\ln \lfloor x \rfloor !$.
- The transform $\hat K$ has no zero, from $\zeta(1 + it) \ne 0$. So Pitt's theorem gives $h(u) \to 1$.
- Most primes up to $x$ have a logarithm close to $\ln x$, and this gives $\pi(x)$.

*Step 1. The function $h$.* It is measurable, and $0 \le h \le 3$ by @lem:taub-chebyshev. For $0 \le x \le y$,
$$ h(y) - h(x) \ge \big( e^{-y} - e^{-x} \big) \psi(e^x) = - \big( 1 - e^{-(y - x)} \big) h(x) \ge -3 (y - x) . $$
So $h$ is slowly decreasing, with $\delta = \frac\varepsilon3$ and $X = 0$.

*Step 2. The limit of $\psi(x)/x$.* By @eq:taub-prime-limit, $(K * h)(u) \to 1 + \sqrt2$. By @lem:taub-kernel-transform this is $\hat K(0)$, and $\hat K$ has no zero on $\mathbb{R}$. @thm:taub-pitt with $c = 1$ gives $h(u) \to 1$, and $h(\ln x) = \psi(x)/x$ for $x \ge 1$.

*Step 3. From $\psi$ to $\pi$.* A prime $p \le x$ contributes $\ln p$ to $\psi(x)$ for each power $p^j \le x$. This is at most $\ln x$ for each $p$. So $\psi(x) \le \pi(x) \ln x$, and the lower limit of $\pi(x) \ln x/x$ is at least 1. For the other side let $0 < \alpha < 1$ and $x > 1$. Then
$$ \psi(x) \ge \sum_{x^\alpha < p \le x} \ln p \ge \alpha \ln x \, \big( \pi(x) - x^\alpha \big) , \qquad \text{so} \qquad \frac{\pi(x) \ln x}{x} \le \frac{\psi(x)}{\alpha x} + \frac{\ln x}{x^{1 - \alpha}} . $$ {#eq:taub-pi-from-psi}
The upper limit of the left side is at most $\frac1\alpha$ for each $\alpha < 1$, so it is at most 1.
:::

N5 states this theorem without a proof (@thm:gz-prime-number). T3 proves it with Newman's contour integral, and the Link section of this chapter compares the two proofs. Both use the same information about $\zeta$: it is holomorphic near the line $\operatorname{Re} s = 1$ except for the simple pole at 1, and it has no zero on this line. In our proof the first fact enters in the formula for $\hat K$, and the second one says that we may divide by $\hat K$. No bound for the size of $\zeta$ was needed. The step from the mean to $\psi$ is @thm:taub-wiener, and its proof is complete in this chapter.

::: example ex:taub-prime-table (The numbers)
A sieve computes $\pi(n)$ and $\psi(n)$ for all $n \le 10^6$.

| $x$ | $\pi(x)$ | $\pi(x) \ln x/x$ | $\psi(x)/x$ |
| --- | --- | --- | --- |
| $10^2$ | $25$ | $1.151$ | $0.9405$ |
| $10^3$ | $168$ | $1.161$ | $0.9967$ |
| $10^4$ | $1229$ | $1.132$ | $1.0013$ |
| $10^5$ | $9592$ | $1.104$ | $1.0005$ |
| $10^6$ | $78498$ | $1.084$ | $0.9996$ |

The last column is close to 1. The third column is not, although it has the same limit. The reason is step 3 of the proof: the primes near $x^\alpha$ are counted with the weight $\ln p$ in $\psi$ and with the weight $\ln x$ in $\pi(x) \ln x$. The difference of the two columns is close to $\frac{1}{\ln x}$ for large $x$. For $x = 10^6$ this is $0.072$, and the difference is $0.085$.

```go file=examples/N23/tauber/primes.go region=counts
lambda := make([]float64, N+1)
composite := make([]bool, N+1)
pi, psi = make([]int, N+1), make([]float64, N+1)
for n := 2; n <= N; n++ {
    pi[n] = pi[n-1]
    if !composite[n] {
        pi[n]++
        for m := n * n; m <= N; m += n {
            composite[m] = true
        }
        for q := n; q <= N; q *= n {
            lambda[q] = math.Log(float64(n))
        }
    }
    psi[n] = psi[n-1] + lambda[n]
}
```

The same package tests @eq:taub-kernel-transform by a numerical integration of $K(v) e^{-2\pi i v \xi}$ over $0 \le v \le \ln 10^8$. By @eq:taub-kernel-decay the rest of the integral is at most $6.9 \cdot 10^{-8}$. For $\xi = 0$ the program gives $2.4142136$.
:::

::: check chk:taub-prime
1. Let $a, b > 0$ and $K_{a,b}(v) = 2k(v) - k(v - a) - k(v - b)$. What is the limit of $h * K_{a,b}$ from @lem:taub-ingham, without the prime number theorem?
2. For which $a, b > 0$ does the transform of $K_{a,b}$ have no zero?
3. Deduce from the theorem that $\pi(2x) - \pi(x) \sim \frac{x}{\ln x}$ as $x \to \infty$.
:::
