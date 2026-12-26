---
title: Approximation by polynomials
---

Polynomials are the functions a computer can evaluate with additions and multiplications only. So we ask: can each continuous function on $[a, b]$ be approximated uniformly by polynomials, to any accuracy? Taylor polynomials, the subject of Chapter 9, need derivatives, and $|x - \tfrac12|$ has no derivative at $\tfrac12$. But @sec:fs-continuity found polynomials $p_n(t^2)$ that tend to $|t|$ uniformly. In 1912 Sergei Bernstein gave a formula that works for every continuous function.

::: definition def:bernstein-polynomial (Bernstein polynomial)
Let $f : [0, 1] \to \mathbb{R}$ and $n \ge 1$. The **Bernstein polynomial** of degree $n$ of $f$ is
$$ B_n f(x) = \sum_{k=0}^n f\!\left(\frac kn\right) b_{n,k}(x) , \qquad b_{n,k}(x) = \binom nk x^k (1 - x)^{n-k} . $$
:::

::: lean def:bernstein-polynomial
:::

$B_n f$ uses only the $n + 1$ values $f(0), f(\tfrac1n), \dots, f(1)$, and it is a polynomial of degree at most $n$. For $x \in [0, 1]$ the weights $b_{n,k}(x)$ are at least 0. If you know some probability: $b_{n,k}(x)$ is the probability of exactly $k$ heads in $n$ tosses of a coin that shows heads with probability $x$. The number of heads is then near $nx$, so $k/n$ is near $x$, and $B_n f(x)$ is an average of values $f(k/n)$ at points near $x$. The next lemma makes "near" precise.

::: lemma lem:fs-bernstein-moments (Three sums)
For $n \ge 1$ and all $x$,
$$ \sum_{k=0}^n b_{n,k}(x) = 1 , \qquad \sum_{k=0}^n \frac kn\, b_{n,k}(x) = x , \qquad \sum_{k=0}^n \left( \frac kn - x \right)^2 b_{n,k}(x) = \frac{x(1 - x)}{n} . $$ {#eq:fs-moments}
:::

::: proof
The first sum is $(x + (1 - x))^n = 1$ by the binomial theorem. For the others we use $k\binom nk = n\binom{n-1}{k-1}$ and $k(k - 1)\binom nk = n(n - 1)\binom{n-2}{k-2}$. With them, and the binomial theorem for $n - 1$ and $n - 2$,
$$ \sum_{k=0}^n k\, b_{n,k}(x) = nx \sum_{j=0}^{n-1} b_{n-1,j}(x) = nx , \qquad \sum_{k=0}^n k(k-1)\, b_{n,k}(x) = n(n-1)x^2 . $$
Dividing the first by $n$ gives the second sum. For the third, $\sum k^2 b_{n,k} = n(n-1)x^2 + nx$, so
$$ \sum_{k=0}^n (k - nx)^2 b_{n,k}(x) = n(n-1)x^2 + nx - 2nx \cdot nx + n^2x^2 = nx(1 - x) , $$
and we divide by $n^2$.
:::

::: lean lem:fs-bernstein-moments
:::

::: example ex:fs-bernstein-small (Bernstein polynomials of simple functions)
1. By @eq:fs-moments, $B_n 1 = 1$ and $B_n x = x$, so $B_n f = f$ for each linear $f$.
2. For $f(x) = x^2$, expand $(k/n)^2 = (k/n - x)^2 + 2x(k/n) - x^2$. Then @eq:fs-moments gives $B_n f(x) = x^2 + x(1 - x)/n$. The error is $x(1 - x)/n$, largest at $x = \tfrac12$, so $\lVert B_n f - f \rVert = 1/(4n)$.
3. For $f(x) = |x - \tfrac12|$ and $n = 2$, $B_2 f(x) = \tfrac12(1 - x)^2 + 0 + \tfrac12 x^2$, and $B_2 f(\tfrac12) = \tfrac14$.
:::

The second example is also a non-example of a different kind: $B_n$ does not reproduce polynomials of degree 2, and the error $1/(4n)$ is slow. Bernstein polynomials are a tool for proofs and for drawing curves, not the best approximation of a given degree. @fig:fs-bernstein shows them for $|x - \tfrac12|$.

::: figure fig:fs-bernstein {fig=n1-bernstein width=1}
(a) $f(x) = |x - \tfrac12|$ (grey) and $B_n f$ for $n = 5$ (dotted), $20$ (dashed) and $80$ (solid). Each $B_n f$ lies above $f$. (b) The errors $B_n f - f$. Each is largest at $x = \tfrac12$, with the values $0.1875$, $0.0881$ and $0.0445$. Four times the degree halves the error.
:::

::: theorem thm:weierstrass-approximation (Weierstrass approximation theorem)
Let $f$ be continuous on $[a, b]$. For each $\varepsilon > 0$ there is a polynomial $p$ with $\lVert f - p \rVert_{[a, b]} < \varepsilon$. On $[0, 1]$, $B_n f \to f$ uniformly.
:::

::: proof
First let $[a, b] = [0, 1]$. By @lem:int-bounded there is an $M$ with $|f| \le M$ on $[0, 1]$. Let $\varepsilon > 0$. By @thm:heine-cantor there is a $\delta > 0$ with $|f(x) - f(y)| < \varepsilon/2$ whenever $|x - y| < \delta$. Fix $x \in [0, 1]$. By the first sum of @eq:fs-moments,
$$ f(x) - B_n f(x) = \sum_{k=0}^n \left( f(x) - f\!\left(\frac kn\right) \right) b_{n,k}(x) . $$
Split the indices $k$ into two groups. For $|k/n - x| < \delta$ the factor $f(x) - f(k/n)$ has absolute value below $\varepsilon/2$, and these weights add up to at most 1, so this group contributes at most $\varepsilon/2$. For $|k/n - x| \ge \delta$ we have $1 \le (k/n - x)^2/\delta^2$, so
$$ \left| f(x) - f\!\left(\frac kn\right) \right| \le 2M \le \frac{2M}{\delta^2} \left( \frac kn - x \right)^2 , $$
and by the third sum of @eq:fs-moments this group contributes at most $\dfrac{2M}{\delta^2} \cdot \dfrac{x(1 - x)}{n} \le \dfrac{M}{2n\delta^2}$. So
$$ \lVert f - B_n f \rVert_{[0, 1]} \le \frac\varepsilon2 + \frac{M}{2n\delta^2} , $$ {#eq:fs-bernstein-bound}
and this is below $\varepsilon$ for all $n > M/(\varepsilon\delta^2)$. The bound does not depend on $x$, so $B_n f \to f$ uniformly.

For a general $[a, b]$, put $g(t) = f(a + t(b - a))$ for $t \in [0, 1]$. Then $g$ is continuous, and the first part gives a polynomial $q$ with $\lVert g - q \rVert_{[0, 1]} < \varepsilon$. The function $p(x) = q\big((x - a)/(b - a)\big)$ is a polynomial, and for $x \in [a, b]$ the number $t = (x - a)/(b - a)$ lies in $[0, 1]$, so $|f(x) - p(x)| = |g(t) - q(t)| < \varepsilon$.
:::

::: lean thm:weierstrass-approximation
:::

To evaluate $B_n f(x)$ we need not expand the binomial coefficients. Paul de Casteljau, an engineer at the car maker Citroën, found in 1959 a scheme of repeated averages. It is the standard way to draw Bézier curves in computer graphics.

::: algorithm alg:bernstein (de Casteljau's algorithm for $B_n f(x)$)
1. given the values $c_k = f(k/n)$ for $k = 0, \dots, n$, and $x \in [0, 1]$
2. for $r = 1, 2, \dots, n$
3. | for $k = 0, 1, \dots, n - r$
4. | | set $c_k = (1 - x)c_k + x c_{k+1}$
5. return $c_0$
:::

::: lean alg:bernstein
:::

::: proposition prop:fs-de-casteljau (de Casteljau's algorithm is correct)
After round $r$ of @alg:bernstein, $c_k = \sum_{j=0}^r f\big(\tfrac{k+j}n\big) b_{r,j}(x)$ for $k = 0, \dots, n - r$. In particular the algorithm returns $B_n f(x)$.
:::

::: proof
For $r = 0$ the formula is $c_k = f(k/n)$, the input. Put $b_{r,j} = 0$ for $j < 0$ and $j > r$. Assume the formula after round $r$. Round $r + 1$ gives
$$ (1 - x)c_k + x c_{k+1} = \sum_{j=0}^{r+1} f\!\left(\frac{k + j}n\right) \big( (1 - x) b_{r,j}(x) + x\, b_{r,j-1}(x) \big) . $$
By Pascal's rule $\binom{r+1}{j} = \binom rj + \binom r{j-1}$, the bracket is $\big(\binom rj + \binom r{j-1}\big) x^j (1 - x)^{r+1-j} = b_{r+1,j}(x)$. After round $n$ the formula for $k = 0$ is the definition of $B_n f(x)$.
:::

::: lean prop:fs-de-casteljau
:::

The algorithm takes $n(n+1)/2$ steps, each with two multiplications. For $x \in [0, 1]$ each step replaces two numbers by a weighted mean of them, so all intermediate values lie between the smallest and the largest $f(k/n)$, and no large numbers cancel. The Go version follows @alg:bernstein line by line.

```go file=examples/N1/bernstein/bernstein.go region=casteljau
b := make([]float64, len(c))
copy(b, c)
n := len(b) - 1
for r := 1; r <= n; r++ {
    for k := 0; k <= n-r; k++ {
        b[k] = (1-x)*b[k] + x*b[k+1] // weighted mean of two neighbours
    }
}
return b[0] // after n rounds one value is left: B_n f(x)
```

The tests compare the result with the sum of @def:bernstein-polynomial, check $B_n x^2 - x^2 = x(1 - x)/n$ at 201 points, and measure the error for $|x - \tfrac12|$ on a grid of 2001 points. The run on our test machine printed:

```text
    n        error         at x 1/sqrt(2pi n)
    5    0.1875000       0.5000    0.1784124
   20    0.0880985       0.5000    0.0892062
   80    0.0444639       0.5000    0.0446031
  320    0.0222841       0.5000    0.0223016
```

The error behaves like $1/\sqrt{2\pi n}$: to halve it, multiply the degree by 4. @exr:fs-bernstein-lipschitz proves the bound $1/(2\sqrt n)$ for this $f$.

::: pitfall pit:fs-weierstrass-domain
The theorem needs a closed bounded interval. On $(0, 1]$ the function $1/x$ is continuous, but no polynomial is within 1 of it: a polynomial $p$ is bounded on $[0, 1]$, say by $K$, and then $1/x > K + 1$ for $0 < x < 1/(K + 1)$ gives $|1/x - p(x)| > 1$. Also, the theorem does not give one power series: the polynomials $B_n f$ for different $n$ have different coefficients, and they are not the partial sums of one series. Chapter 15 shows that the sums of power series form a much smaller class.
:::

::: check chk:fs-approximation
1. Compute $B_2 f$ and $B_3 f$ at $x = \tfrac12$ for $f(x) = |x - \tfrac12|$.
2. Run @alg:bernstein by hand for $n = 2$, $(c_0, c_1, c_2) = (\tfrac12, 0, \tfrac12)$ and $x = \tfrac12$.
3. Use @eq:fs-moments to find $B_n f$ for $f(x) = 3 - 2x$.
:::
