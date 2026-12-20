---
title: Limits, integrals and derivatives
---

N1 proved that integrals of continuous functions pass to uniform limits (@thm:uniform-limit-integral), and that derivatives pass to the limit when the derivatives converge uniformly (@thm:uniform-limit-derivative). This section restates both facts in the language of normed spaces, and extends the first to Riemann-integrable functions. It also proves Dini's theorem on each compact metric space.

## Integrals

A uniform limit of integrable functions is integrable, and the integral is continuous for the sup norm.

::: proposition prop:nsp-integral-limit (Integrals of uniform limits)
Let $f_n$ be Riemann-integrable on $[a, b]$, and let $f_n \to f$ uniformly on $[a, b]$. Then $f$ is Riemann-integrable, and
$$ \left| \int_a^b f_n - \int_a^b f \right| \le (b - a) \, \lVert f_n - f \rVert_\infty . $$
:::

::: proof
Let $\delta_n = \lVert f_n - f \rVert_\infty$. The function $f$ is bounded, since $|f| \le |f_n| + \delta_n$. Let $P$ be a partition of $[a, b]$. On each interval of $P$, the sup of $f$ is at most the sup of $f_n$ plus $\delta_n$, and the inf of $f$ is at least the inf of $f_n$ minus $\delta_n$. The lengths of the intervals add up to $b - a$, so
$$ U(f, P) - L(f, P) \le U(f_n, P) - L(f_n, P) + 2 (b - a) \delta_n . $$
Let $\varepsilon > 0$. Choose $n$ with $2(b - a)\delta_n < \varepsilon/2$, and then use @thm:riemann-criterion to choose $P$ with $U(f_n, P) - L(f_n, P) < \varepsilon/2$. Then $U(f, P) - L(f, P) < \varepsilon$, and @thm:riemann-criterion shows that $f$ is integrable. The difference $f_n - f$ is integrable with values in $[-\delta_n, \delta_n]$, so by @thm:integral-properties its integral lies in $[-(b - a)\delta_n, (b - a)\delta_n]$.
:::

So the Riemann-integrable functions form a closed subspace $R[a, b]$ of the Banach space $B([a, b])$, and $R[a, b]$ is a Banach space with the sup norm. The integral $I(f) = \int_a^b f$ is a linear map on it with $|I(f)| \le (b - a) \lVert f \rVert_\infty$. By @prop:nsp-norm-metric, $|I(f) - I(g)| \le (b - a) \lVert f - g \rVert_\infty$, so $I$ is a Lipschitz map. @sec:nsp-operators studies linear maps with bounds of this form.

For pointwise limits all of this fails. Let $f_n(x) = n^2 x (1 - x)^n$ on $[0, 1]$. At each $x$ the values tend to $0$, but
$$ \int_0^1 f_n = \frac{n^2}{(n + 1)(n + 2)} \to 1 . $$
The graphs are bumps near $0$. The peak is at $x = 1/(n + 1)$, with the height $n \big( n/(n + 1) \big)^{n+1}$, which grows like $n/e$. So $\lVert f_n \rVert_\infty \to \infty$, and the convergence is not uniform.

## Derivatives

Uniform convergence of $f_n$ says nothing about the derivatives. The functions $\sin(nx)/n$ tend to $0$ uniformly, while their derivatives $\cos(nx)$ do not converge at most points. The sup norm does not see the derivative, and the norm $\lVert f \rVert_{C^1} = \lVert f \rVert_\infty + \lVert f' \rVert_\infty$ of @ex:nsp-normed-spaces does.

::: proposition prop:nsp-derivative-limit (The space $C^1[a, b]$ is complete)
The space $C^1[a, b]$ with the norm $\lVert f \rVert_{C^1} = \lVert f \rVert_\infty + \lVert f' \rVert_\infty$ is a Banach space. With the sup norm in place of this norm it is not complete.
:::

::: proof
Let $(f_n)$ be a Cauchy sequence for $\lVert \cdot \rVert_{C^1}$. Both $\lVert f_n - f_m \rVert_\infty$ and $\lVert f_n' - f_m' \rVert_\infty$ are at most $\lVert f_n - f_m \rVert_{C^1}$. So $(f_n)$ and $(f_n')$ are Cauchy sequences of the Banach space $C[a, b]$, with some limits $f$ and $g$. By @thm:uniform-limit-derivative, $f$ is differentiable with $f' = g$, and $g$ is continuous. So $f \in C^1[a, b]$, and
$$ \lVert f_n - f \rVert_{C^1} = \lVert f_n - f \rVert_\infty + \lVert f_n' - g \rVert_\infty \to 0 . $$
For the second claim, let $f_n(x) = \sqrt{x^2 + 1/n}$ on $[-1, 1]$. Each $f_n$ lies in $C^1[-1, 1]$, and
$$ 0 \le f_n(x) - |x| = \frac{1/n}{\sqrt{x^2 + 1/n} + |x|} \le \frac{1}{\sqrt n} . $$
So $f_n \to |x|$ in $C[-1, 1]$, and $(f_n)$ is a Cauchy sequence for the sup norm. Its limit is not differentiable at $0$. If $(f_n)$ had a limit $h$ in $C^1[-1, 1]$ for the sup norm, then $h = |x|$, a contradiction.
:::

## Dini's theorem

A monotone sequence of continuous functions with a continuous limit converges uniformly on a compact set. N1 proved this on $[a, b]$ with the Bolzano-Weierstrass theorem (@prop:fs-dini). With open covers the proof works on each compact metric space, and it becomes shorter.

::: proposition prop:nsp-dini (Dini's theorem)
Let $K$ be a compact metric space, and let $f_n, f \colon K \to \mathbb{R}$ be continuous. If $f_n(x) \le f_{n+1}(x)$ for all $n$ and $x$, and $f_n \to f$ pointwise, then $f_n \to f$ uniformly on $K$. The same holds when $f_n(x) \ge f_{n+1}(x)$ for all $n$ and $x$.
:::

::: proof
Let $g_n = f - f_n$. Each $g_n$ is continuous, $g_n \ge g_{n+1} \ge 0$, and $g_n(x) \to 0$ for each $x$. Let $\varepsilon > 0$, and let $U_n = \{ x \in K : g_n(x) < \varepsilon \}$. Each $U_n$ is open, as the preimage of an open set under a continuous map. Since $g_{n+1} \le g_n$, we have $U_n \subseteq U_{n+1}$. Each $x$ lies in some $U_n$, since $g_n(x) \to 0$. So the sets $U_n$ form an open cover of $K$, and finitely many of them cover $K$. These sets increase, so the largest of them, $U_N$, is all of $K$. For $n \ge N$ and all $x$ this gives $0 \le g_n(x) \le g_N(x) < \varepsilon$. For decreasing $f_n$, apply this to $-f_n$.
:::

::: lean prop:nsp-dini
:::

The proof needs all four hypotheses. On $[0, 1)$, which is not compact, the functions $x^n$ decrease to the continuous limit $0$, and the convergence is not uniform. On $[0, 1]$ they decrease to a limit that is not continuous. @exr:nsp-dini-fails asks for examples without the monotone condition.

::: example ex:nsp-dini-exp (An increasing sequence)
Let $f_n(x) = (1 + x/n)^n$ on $[0, 1]$. N1 shows that $f_n(x) \to e^x$ at each $x$. The sequence increases in $n$, by the inequality between the arithmetic and the geometric mean, applied to the $n + 1$ numbers $1, 1 + x/n, \dots, 1 + x/n$:
$$ \Big( 1 + \frac{x}{n} \Big)^n \le \Big( \frac{1 + n(1 + x/n)}{n + 1} \Big)^{n+1} = \Big( 1 + \frac{x}{n + 1} \Big)^{n+1} . $$
By Dini's theorem, $f_n \to e^x$ uniformly on $[0, 1]$. @fig:nsp-dini shows $f_1$, $f_2$, $f_4$ and $f_8$. The error $e^x - f_n(x)$ grows with $x$, and its maximum $e - (1 + 1/n)^n$ is about $0.718$, $0.468$, $0.277$ and $0.152$ for these $n$.
:::

::: figure fig:nsp-dini {fig=n3-nsp-dini width=0.6}
The functions $(1 + x/n)^n$ for $n = 1, 2, 4, 8$ increase to $e^x$, the thick curve, on $[0, 1]$. All are continuous, so Dini's theorem gives uniform convergence. The largest gap is at $x = 1$.
:::

## A certified sup norm

To check a uniform estimate on a computer we must bound $\lVert f \rVert_\infty$ for a given $f$ on $[a, b]$, for example $f = f_n - f$. The values of $f$ at finitely many points give a lower bound. They give no upper bound, since $f$ may have a high, thin peak between two points. A Lipschitz constant $L$ for $f$ excludes such peaks. Let $x < y$ be two neighbouring points of a grid with $|f(x)| = u$ and $|f(y)| = v$. Each $t$ between them has $|f(t)| \le u + L(t - x)$ and $|f(t)| \le v + L(y - t)$. The average of the two bounds gives
$$ |f(t)| \le \frac{u + v + L(y - x)}{2} \qquad (x \le t \le y) . $$

::: algorithm alg:nsp-certified-sup (A certified bound on a sup norm)
1. given $f$ on $[a, b]$ with a Lipschitz constant $L$, and a number $n \ge 1$ of cells
2. set $h = (b - a)/n$ and $x_i = a + ih$ for $i = 0, \dots, n$
3. set $m = \max_i |f(x_i)|$
4. set $M = \max_{i < n} \big( |f(x_i)| + |f(x_{i+1})| + Lh \big)/2$
5. return $m$ and $M$, with $m \le \lVert f \rVert_\infty \le M$
:::

On each cell the bound of step 4 exceeds the larger of the two values by at most $Lh/2$, so $M - m \le Lh/2$. The Go program makes one pass over the grid.

```go file=examples/N3/supnorm/supnorm.go region=grid
for i := 1; i <= n; i++ {
    x := a + float64(i)*h
    if i == n {
        x = b
    }
    v := math.Abs(f(x))
    r.Evals++
    if v > r.Lower {
        r.Lower, r.Arg = v, x
    }
    if c := (prev + v + lip*h) / 2; c > r.Upper {
        r.Upper = c
    }
    prev = v
}
```

A gap of $\tau$ needs about $L(b - a)/(2\tau)$ values. The package also has an adaptive version, which splits a cell in two only while its bound exceeds the best value found so far by more than $\tau$. For $x^{20}(1 - x)$ on $[0, 1]$, with $L = 41$ and $\tau = 10^{-6}$, the grid needs $2.05 \times 10^7$ values and the adaptive version uses $54441$. The tests also find the distance from the partial sum $s_n$ of @ex:nsp-cosine-series to its limit, and they confirm that it equals the tail $t_n$ of the M-test.

::: check chk:nsp-limits
1. Let $f_n(x) = x^n/n$ on $[0, 1]$. Does $f_n$ converge in $C[0, 1]$? In $C^1[0, 1]$ with $\lVert \cdot \rVert_{C^1}$?
2. Let $f_n(x) = n x^n (1 - x)$ on $[0, 1]$. Find the pointwise limit and $\lVert f_n \rVert_\infty$. Is the convergence uniform? Do the integrals converge to the integral of the limit?
3. Run @alg:nsp-certified-sup by hand for $f(x) = x(1 - x)$ on $[0, 1]$ with $L = 1$ and $n = 2$.
:::
