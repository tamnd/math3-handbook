---
title: Rational functions
---

## The type of a rational function

A quotient of two polynomials costs about as much as a polynomial with the same number of coefficients. For smooth functions it often gains only a little. Near a corner or a pole it gains much more.

::: definition def:chba-type (Type) {lean="none: Mathlib has the field of rational functions as RatFunc, but no type in this sense; the definition comes with the Lean file of the volume"}
Let $m, n \ge 0$. A rational function $r$ has the **type of a rational function** $(m, n)$ if $r = \frac pq$ with real polynomials $p$ of degree at most $m$ and $q \ne 0$ of degree at most $n$. The numerator comes first.
:::

A function of the type $(m, n)$ also has each type $(m', n')$ with $m' \ge m$ and $n' \ge n$. Let $r = \frac pq \ne 0$ in lowest terms, that is, $p$ and $q$ have no common factor of positive degree. The *defect* of $r$ in the type $(m, n)$ is $\min(m - \deg p, \; n - \deg q)$. The defect of $r = 0$ is $n$.

For $f \in C[a, b]$ we look at the functions of the type $(m, n)$ without a pole in $[a, b]$. They do not form a linear space, since the sum of two of them has the type $(m + n, 2n)$ in general. So no theorem of @sec:chba-haar or @sec:chba-alternation applies. The main results are still true in a changed form, and we state them without proof [@trefethen2019, Chapter 24]. There is exactly one best approximation $r$ of $f$ of the type $(m, n)$. A function $r$ of this type with the defect $\delta$ is the best one if and only if $f - r$ takes the values $\pm \lVert f - r \rVert$ with alternate signs at $m + n + 2 - \delta$ points. For $n = 0$ this is the theorem for polynomials. @exr:chba-rational-alternation proves that the alternation is enough.

::: example ex:chba-defect (A defect)
The function $f = |x|$ has the best polynomial $x^2 + \frac18$ of degree 2, with the error $\frac18$ and five alternation points $-1$, $-\frac12$, $0$, $\frac12$, $1$. In the type $(3, 0)$ the defect is $\min(3 - 2, 0 - 0) = 0$, and one needs $3 + 0 + 2 = 5$ points. So the same polynomial is best for the type $(3, 0)$. In the type $(3, 1)$ the defect is 1, and one again needs 5 points. So no rational function of the type $(3, 1)$ is closer to $|x|$ than $x^2 + \frac18$.
:::

## Newman's theorem

For polynomials the error $E_n(|x|)$ falls like $\frac1n$ and not faster, see Section 13.9. Newman showed in 1964 that rational functions do much better [@newman1964]. The idea is to choose a function that is equal to $|x|$ at 0 and at points $\pm \xi^k$ that accumulate at 0 like a geometric sequence.

::: theorem thm:chba-newman (Newman) {lean="none: Mathlib has no theorem on rational approximation; the proof comes with the Lean file of the volume"}
Let $n \ge 5$, $\xi = e^{-1/\sqrt n}$, and
$$ p(x) = \prod_{k=1}^{n-1} (x + \xi^k) , \qquad r(x) = x \, \frac{p(x) - p(-x)}{p(x) + p(-x)} . $$ {#eq:chba-newman}
Then $r$ is a rational function of the type $(n, n)$ without a pole on $\mathbb{R}$, and
$$ \big| \, |x| - r(x) \, \big| \le 3 \, e^{-\sqrt n} \qquad (-1 \le x \le 1) . $$
:::

This is **Newman's theorem on rational approximation**.

*Plan of the proof.* For $x > 0$ the error is about $2x$ times the quotient $\frac{p(-x)}{p(x)}$. This is a product of the numbers $\frac{\xi^k - x}{\xi^k + x}$. On a logarithmic scale the points $\xi^k$ have equal distances, so for each $x$ that is not too small many factors are well below 1. For the smallest $x$ the error is at most $x$.

::: proof
*The function $r$.* The sum $p(x) + p(-x)$ is twice the even part of $p$, and $p(x) - p(-x)$ is twice the odd part. The degree of $p$ is $n - 1$. So $r$ has the type $(n - 1, n - 1)$ for odd $n$ and $(n, n - 2)$ for even $n$. For real $x > 0$ we have $|\xi^k - x| < \xi^k + x$ for all $k$, so $|p(-x)| < p(x)$, and the denominator is positive. It is also positive at 0, and it is even. So $r$ has no pole on $\mathbb{R}$. The function $r$ is even, so it is enough to look at $0 \le x \le 1$. Let $R(x) = \frac{p(-x)}{p(x)}$. Then
$$ x - r(x) = \frac{2x \, p(-x)}{p(x) + p(-x)} = \frac{2x \, R(x)}{1 + R(x)} . $$ {#eq:chba-newman-error}

*Small $x$.* Let $0 \le x \le \xi^n = e^{-\sqrt n}$. All factors $\xi^k - x$ are positive, so $0 < R(x) \le 1$ and $0 \le x - r(x) \le x \le e^{-\sqrt n}$.

*One product for all other $x$.* Let $g(i) = \frac{1 - \xi^i}{1 + \xi^i}$ for $i \ge 1$. These numbers lie between 0 and 1 and increase with $i$. Let $\xi^{j+1} \le x \le \xi^j$ with $0 \le j \le n - 1$. For $k \le j$ we have $x \le \xi^k$, and
$$ \frac{\xi^k - x}{\xi^k + x} \le \frac{\xi^k - \xi^{j+1}}{\xi^k + \xi^{j+1}} = g(j + 1 - k) . $$
For $k \ge j + 1$ we have $x \ge \xi^k$, and
$$ \frac{x - \xi^k}{x + \xi^k} \le \frac{\xi^j - \xi^k}{\xi^j + \xi^k} = g(k - j) . $$
We multiply over $1 \le k \le n - 1$. Since $g$ increases,
$$ |R(x)| \le \prod_{i=1}^{j} g(i) \cdot \prod_{i=1}^{n-1-j} g(i) \le \prod_{i=1}^{j} g(i) \cdot \prod_{i=j+1}^{n-1} g(i) = \prod_{i=1}^{n-1} g(i) . $$

*The size of the product.* For $0 \le t < 1$ we have $\ln \frac{1 - t}{1 + t} = -2 \big( t + \frac{t^3}{3} + \cdots \big) \le -2t$. So
$$ \prod_{i=1}^{n-1} g(i) \le \exp \Big( -2 \sum_{i=1}^{n-1} \xi^i \Big) , \qquad \sum_{i=1}^{n-1} \xi^i = \frac{1 - \xi^{n-1}}{\xi^{-1} - 1} . $$
With $s = \sqrt n$ we claim that twice this sum is at least $s$, that is,
$$ 2 \big( 1 - e^{-s + 1/s} \big) \ge s \, \big( e^{1/s} - 1 \big) \qquad (s \ge \sqrt5) . $$
The left side increases with $s$. The right side is $\frac{e^u - 1}{u}$ with $u = \frac1s$, which increases with $u$ and so decreases with $s$. For $s = \sqrt5$ the left side is $1.6656\ldots$ and the right side is $1.2610\ldots$ So the claim is true.

*The end.* For $\xi^n \le x \le 1$ we now have $|R(x)| \le \rho$ with $\rho = e^{-\sqrt n} \le e^{-\sqrt5} < 0.107$. By @eq:chba-newman-error
$$ |x - r(x)| \le \frac{2 \rho}{1 - \rho} \le \frac{2}{0.893} \, \rho < 3 \, e^{-\sqrt n} . $$
:::

The proof has room, and the true errors are smaller than the bound.

| $n$ | largest error of $r$ | $3 e^{-\sqrt n}$ | $8 e^{-\pi \sqrt n}$ |
| --- | --- | --- | --- |
| 5 | $0.0742591$ | $0.320634$ | $0.00711626$ |
| 9 | $0.0105868$ | $0.149361$ | $6.45596 \cdot 10^{-4}$ |
| 16 | $0.00147906$ | $0.0549469$ | $2.78987 \cdot 10^{-5}$ |
| 25 | $4.18090 \cdot 10^{-4}$ | $0.0202138$ | $1.20561 \cdot 10^{-6}$ |

For comparison, $E_{20}(|x|) = 0.0139866$. Newman's function with $n = 9$ is already better than each polynomial of degree 20.

@fig:chba-newman shows the error for two degrees.

::: figure fig:chba-newman {fig=n23-chba-newman width=1}
The absolute value of the error $|x| - r(x)$ of Newman's function on $[10^{-4}, 1]$. Both axes show logarithms to the base 10. The error is 0 at the points $\xi^k$ (dots on the axis), which have equal distances on this scale. (a) For $n = 9$ the largest error is $0.0106$, at $x = 1$. (b) For $n = 16$ it is $0.00148$, in the first arch at $x = 0.0034$.
:::

The program needs one loop. The variable `quotient` is $R(|x|)$.

```go file=examples/N23/bestapprox/newman.go region=newman
xi, node := math.Exp(-1/math.Sqrt(float64(n))), 1.0
quotient := 1.0 // p(-|x|)/p(|x|)
x = math.Abs(x)
for k := 1; k < n; k++ {
    node *= xi
    quotient *= (node - x) / (node + x)
}
return x * (1 - quotient) / (1 + quotient)
```

Where are the poles of $r$? If $\operatorname{Re} x > 0$, then $|x + \xi^k| > |x - \xi^k|$ for each $k$, so $|p(x)| > |p(-x)|$, and in the left half-plane it is the other way round. So all zeros of $p(x) + p(-x)$ are on the imaginary axis. They accumulate at 0 like the points $\xi^k$. A polynomial has no poles that could do this work.

## The exact rate

Let $E_{n,n}(|x|)$ be the best error for the type $(n, n)$. Newman's theorem says $E_{n,n}(|x|) \le 3 e^{-\sqrt n}$ for $n \ge 5$. The factor in the exponent can be improved to $\pi$ and not further. Varga, Ruttan and Carpenter computed these numbers for even $n \le 80$ and conjectured a limit, and Stahl proved it in 1993 [@stahl1993a; @filip2018, Section 7]:
$$ \lim_{n \to \infty} \frac{E_{n,n}(|x|)}{8 \, e^{-\pi \sqrt n}} = 1 . $$ {#eq:chba-stahl}
We state this without proof. Stahl later found the constants for $x^\alpha$ on $[0, 1]$ too [@stahl2003]. @fig:chba-rates compares the three sizes.

::: figure fig:chba-rates {fig=n23-chba-rates width=0.9}
Errors for $|x|$ on $[-1, 1]$ against $n$, on a logarithmic scale. Dots: the best polynomials of degree $n$, for even $n$ from 2 to 50. Squares: Newman's function for $n = 5, 9, 16, 25, 36, 49$. Line: the function $8 e^{-\pi \sqrt n}$, which gives the size of the best error for the type $(n, n)$. At the right end the heights are $0.0056$ for $n = 50$, and $3.9 \cdot 10^{-5}$ and $2.3 \cdot 10^{-9}$ for $n = 49$.
:::

::: pitfall pit:chba-type-count (Compare the same number of coefficients)
A function of the type $(n, n)$ has $2n + 1$ free coefficients, and a polynomial of degree $n$ has $n + 1$. So the fair comparison for the type $(n, n)$ is with the degree $2n$. For $|x|$ this does not change much: $E_{2n}$ still falls like $\frac1n$. For $e^x$ it does. The best line has the error $0.278802$, the best type $(1, 1)$ has the error $0.0210$, and the best polynomial of degree 2 has the error $0.0450$. So the gain with three coefficients is a factor of about 2.
:::

::: check chk:chba-rational
1. Which types $(m, n)$ with smallest $m$ and $n$ do $\frac{x^2 - 1}{x^3 - x}$ and $\frac{x}{x^2 + 1}$ have? What is the defect of the second one in the type $(3, 3)$?
2. Why is $r(x)$ in @thm:chba-newman equal to $|x|$ at the points $\pm \xi^k$?
3. For which $n$ does @thm:chba-newman guarantee an error of at most $10^{-6}$?
:::
