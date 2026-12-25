---
title: Brackets
---

Take $f(x) = x^3 - 2x - 5$ on $[2, 3]$. The values $f(2) = -1$ and $f(3) = 16$ tell us that the root is much closer to 2 than to 3. [[bisection-method|Bisection]] ignores this and takes the midpoint $2.5$. This section uses the values to choose the next point, and keeps a bracket, an interval with a change of sign, at every step.

## Bisection recalled

Bisection halves the bracket in each step, so by @prop:bisection-rate the midpoint after $n$ halvings is within $(b - a)/2^{n + 1}$ of a root. In floating point it reaches the root up to $\eta/\mu$, where $\eta$ bounds the error of the computed $f$ and $\mu$ bounds $\lvert f' \rvert$ from below (@prop:num-bisection-rounding). The Go function `Bisect` stops when the midpoint equals an end. On $[2, 3]$ it needs 52 midpoints and stops one unit in the last place from $p$; see the first line of the output below.

## Regula falsi

::: definition def:nle-regula-falsi (Regula falsi)
Let $f$ be continuous on $[a, b]$ with $f(a) f(b) < 0$. **Regula falsi** takes the zero of the chord through $(a, f(a))$ and $(b, f(b))$,
$$ x = b - f(b) \frac{b - a}{f(b) - f(a)} = \frac{a f(b) - b f(a)}{f(b) - f(a)} , $$ {#eq:nle-chord}
and replaces by $x$ the end at which $f$ has the sign of $f(x)$. It stops when $f(x) = 0$ or a test as below holds.
:::

::: lean def:nle-regula-falsi
:::

The new point lies in $(a, b)$, so the bracket stays a bracket. In Go:

```go file=examples/C1/roots/bracket.go region=regula-falsi
x := b - fb*(b-a)/(fb-fa) // the zero of the chord
fx := f(x)
```

On $x^3 - 2x - 5$ the first chord from $[2, 3]$ gives $x_1 = 2.0588235294117645$, and the second gives $x_2 = 2.0812636598450229$. Both lie left of $p$, and the right end $3$ is never replaced. @fig:nle-regula-falsi shows the chords.

::: figure fig:nle-regula-falsi {fig=c1-nle-regula-falsi width=0.85}
Regula falsi on $x^3 - 2x - 5$ from $[2, 3]$. The function is convex, so every chord starts at $(3, 16)$ and every point lies left of the root. The dashed chord of the Illinois method starts at $(3, 8)$ and cuts the axis at $2.0979$, right of the root.
:::

The fixed end makes regula falsi linear, as the next proposition shows.

::: proposition prop:nle-regula-falsi-linear (Regula falsi is linear) {lean="none: the proof needs the mean value theorem at each step and a limit of the error ratios, and it is long"}
Let $f$ be twice continuously differentiable on $[a, b]$ with $f'' > 0$ and $f(a) < 0 < f(b)$. Then $f$ has exactly one root $p$ in $(a, b)$. Regula falsi from $[a, b]$ keeps the end $b$, its points increase to $p$, and their errors $e_n = x_n - p$ satisfy
$$ \frac{e_{n + 1}}{e_n} \to 1 - \frac{f'(p) (b - p)}{f(b)} \in (0, 1) . $$ {#eq:nle-falsi-rate}
:::

::: proof
By @thm:intermediate-value $f$ has a root $p$. For $x > p$, write $p = \lambda a + (1 - \lambda) x$ with $\lambda \in (0, 1)$. Convexity gives $0 \le \lambda f(a) + (1 - \lambda) f(x)$, so $f(x) > 0$. In the same way $f < 0$ on $[a, p)$, and $p$ is the only root.

Let $f(x_n) < 0$. The chord from $(x_n, f(x_n))$ to $(b, f(b))$ lies above the graph on $(x_n, b)$, so at its zero $x_{n + 1}$ we get $f(x_{n + 1}) < 0$. By induction every point lies in $(a, p)$, the end $b$ is kept, and $x_{n + 1} > x_n$. The increasing sequence has a limit $L \le p$. Letting $n \to \infty$ in @eq:nle-chord gives $f(L)(b - L) = 0$, so $L = p$.

By the mean value theorem $f(x_n) = f'(\xi_n) e_n$ with $\xi_n$ between $x_n$ and $p$. Subtracting $p$ from @eq:nle-chord with $a = x_n$ gives
$$ e_{n + 1} = e_n \Bigl( 1 - \frac{f'(\xi_n)(b - x_n)}{f(b) - f(x_n)} \Bigr) , $$
and the bracket tends to the limit in @eq:nle-falsi-rate. Strict convexity gives $f(b) = f(b) - f(p) > f'(p)(b - p) > 0$, so the limit lies in $(0, 1)$.
:::

For $x^3 - 2x - 5$ we have $f'(p) = 11.1614$ and $b - p = 0.9054$, so the rate is $1 - 10.106/16 = 0.3684$. This is better than the $\tfrac12$ of bisection, and regula falsi needs 33 points instead of 52. But the bracket $[x_n, 3]$ never becomes shorter than $0.905$.

A non-example: regula falsi is not always faster than bisection. For $x^{10} - 1$ on $[0, 1.3]$ the rate @eq:nle-falsi-rate is $1 - 10 \cdot 0.3/12.79 = 0.765$, and $x_{41}$ is still $1.8 \cdot 10^{-4}$ from the root.

## The Illinois method

The cure is to stop the fixed end from pulling every chord to it. The Illinois method halves the stored value $f(b)$ when the end $b$ is kept for the second time in a row, and treats the end $a$ in the same way:

```go file=examples/C1/roots/bracket.go region=illinois
if (fx < 0) == (fa < 0) {
    a, fa = x, fx // b is kept
    if illinois && side == 1 {
        fb /= 2 // b was kept twice: halve its value
    }
    side = 1
} else {
    b, fb = x, fx // a is kept
    if illinois && side == -1 {
        fa /= 2
    }
    side = -1
}
```

In @fig:nle-regula-falsi the halved value $8$ moves the third point past the root, so the other end moves at last. The method keeps a bracket, and M. Dowell and P. Jarratt proved that its order is $3^{1/3} \approx 1.442$ [@dowell1971]. The Go example runs the three methods and prints the number of points, the last point, the rate of regula falsi and the errors of the Illinois method:

```text
bisection    52 2.094551481542327
regula falsi 33 2.0945514815423261 rate 0.3684
Illinois     8 2.0945514815423265
 -3.6e-02 -1.3e-02 3.3e-03 -2.5e-05 -4.6e-08 4.6e-08 -8.9e-16 0.0e+00
```

## Stopping tests

A method can stop on one of three tests, and each can mislead.

1. The step test $\lvert x_{n + 1} - x_n \rvert \le \tau$. For a linear method with rate $C$ the error is about $C/(1 - C)$ times the step, which is large when $C$ is near 1.
2. The residual test $\lvert f(x_n) \rvert \le \tau$. It depends on the scale of $f$: the error is about $\lvert f(x_n) \rvert / \lvert f'(p) \rvert$, which is large for a flat $f$.
3. The bracket test $b - a \le \tau$. It is safe, since the root lies in the bracket, but regula falsi never passes it.

A good program uses the bracket when it has one, a relative tolerance like $\tau = 4u \lvert x \rvert + t$, and a bound on the number of steps.

::: pitfall pit:nle-residual
A small residual does not mean a small error. For $f(x) = (x - 1)^{10}$ every $x$ with $\lvert x - 1 \rvert < 0.063$ has $\lvert f(x) \rvert < 10^{-12}$.
:::

::: check chk:nle-brackets
1. Do one step of regula falsi for $x^2 - 2$ from $[1, 2]$.
2. Why does regula falsi keep one end fixed for a convex increasing function?
3. Which of the three stopping tests can a bracket method always use, and why is it safe?
:::
