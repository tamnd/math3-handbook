---
title: Adaptive quadrature
---

The function $f(x) = 1/((x - 0.3)^{2} + 10^{-4})$ on $[0, 1]$ has a peak of height $10^{4}$ and width about $0.01$ at $x = 0.3$, and it is smooth and small everywhere else. Its integral is $I \approx 309.4$. Composite Simpson with $n = 256$ intervals has the relative error $1.8 \cdot 10^{-4}$, and it needs $n = 512$ to reach $2.2 \cdot 10^{-8}$. Most of those values are spent where $f$ is nearly constant. A good program finds the peak from the values of $f$ and puts small intervals only there.

## Two rules give an error estimate

Let $S_1$ be Simpson's rule on an interval $[a, b]$ of width $H$, and let $S_2$ be the sum of Simpson's rule on the two halves. By @prop:qdr-interpolatory and the Peano kernel of Simpson's rule in @sec:qdr-peano,
$$ I - S_1 = -\frac{H^{5}}{2880} f''''(\xi_1) , \qquad I - S_2 = -\frac{H^{5}}{2 \cdot 16 \cdot 2880} \bigl( f''''(\xi_2) + f''''(\xi_3) \bigr) . $$
If $f''''$ is nearly constant on $[a, b]$, the second error is about $\frac{1}{16}$ of the first. Then $S_2 - S_1 = (I - S_1) - (I - S_2) \approx 15 (I - S_2)$, so
$$ I - S_2 \approx \frac{S_2 - S_1}{15} . $$ {#eq:qdr-adaptive-estimate}
The difference of two computed numbers estimates the error of the better one. Adding the estimate to $S_2$ is one step of Richardson extrapolation, and the result $S_2 + (S_2 - S_1)/15$ is Boole's rule on the five points, with degree of exactness 5.

::: definition def:qdr-adaptive (Adaptive quadrature)
**Adaptive quadrature** is a method that computes $\int_a^b f$ to a given tolerance by applying a basic rule and an error estimate on subintervals, and dividing only the subintervals whose estimate is too large. The subintervals are chosen from the values of $f$ during the computation.
:::

::: lean def:qdr-adaptive
:::

The simplest form divides by recursion. Each half gets half the tolerance.

::: algorithm alg:qdr-adaptive-simpson (Adaptive Simpson)
1. procedure $\mathrm{AS}(a, b, \mathit{tol})$
2. | $m \leftarrow (a + b)/2$, $S_1 \leftarrow$ Simpson on $[a, b]$, $S_2 \leftarrow$ Simpson on $[a, m]$ plus Simpson on $[m, b]$
3. | $\delta \leftarrow S_2 - S_1$
4. | if $\lvert \delta \rvert \le 15 \, \mathit{tol}$
5. | | return $S_2 + \delta/15$
6. | else
7. | | return $\mathrm{AS}(a, m, \mathit{tol}/2) + \mathrm{AS}(m, b, \mathit{tol}/2)$
:::

The Go version passes down the values of $f$ at the ends and the middle, so each call computes only the two new values at the quarter points. A depth limit of 50 stops the recursion for functions that are not integrable.

```go file=examples/C1/quad/quad.go region=adaptive-simpson
m := (a + b) / 2
lm, rm := f((a+m)/2), f((m+b)/2)
*calls += 2
left := (m - a) / 6 * (fa + 4*lm + fm)
right := (b - m) / 6 * (fm + 4*rm + fb)
diff := left + right - whole // about 15 times the error of left + right
if depth <= 0 || math.Abs(diff) <= 15*tol {
    return left + right + diff/15
}
return simpson(f, a, m, fa, lm, fm, left, tol/2, depth-1, calls) +
    simpson(f, m, b, fm, rm, fb, right, tol/2, depth-1, calls)
```

At depth $k$ the interval has the width $(b - a)/2^{k}$ and the tolerance $\mathit{tol}/2^{k}$, so each accepted interval $J$ has the tolerance $\mathit{tol} \, \lvert J \rvert / (b - a)$. If every estimate @eq:qdr-adaptive-estimate is correct, the errors of the accepted intervals add up to at most $\mathit{tol}$. The Go test checks this on five integrals.

Example: for the peak above with $\mathit{tol} = 10^{-6} I$, the program uses 337 values of $f$ on 84 intervals and returns the relative error $6.5 \cdot 10^{-8}$. @fig:qdr-adaptive shows the intervals. The widest is 512 times the narrowest.

::: figure fig:qdr-adaptive {fig=c1-qdr-adaptive width=0.9}
Adaptive Simpson on $f(x) = 1/((x - 0.3)^{2} + 10^{-4})$ over $[0, 1]$ with the tolerance $10^{-6} I$. The curve is $f$ on a log scale, and the ticks below it are the ends of the 84 accepted intervals. They crowd near the peak at $0.3$ and are far apart near the ends.
:::

Example: for $f(x) = \sqrt{x}$ on $[0, 1]$, composite Simpson converges only like $n^{-3/2}$, with the error $3.9 \cdot 10^{-8}$ for $n = 16384$. Adaptive Simpson with $\mathit{tol} = 10^{-6}$ has the error $2.0 \cdot 10^{-8}$ with 105 values, and with $\mathit{tol} = 10^{-10}$ the error $2.8 \cdot 10^{-14}$ with 985 values. On $[0, h]$ the estimate @eq:qdr-adaptive-estimate is too small by a fixed factor (@exr:qdr-adaptive-hand), but the intervals there become so short that the tolerance is still met.

## Where it fails

The estimate @eq:qdr-adaptive-estimate assumes that $f''''$ is nearly constant on the interval. On a large interval this can be wrong, and then the program stops too early.

Non-example: take $f(x) = e^{-10^{4}(x - 0.3)^{2}}$ on $[0, 1]$. Its integral is $\sqrt{\pi}/100 \approx 0.0177$. The first call looks at the five points $0, \frac{1}{4}, \frac{1}{2}, \frac{3}{4}, 1$, as in @fig:qdr-spike-miss. The largest value there is $f(\frac{1}{4}) = e^{-25} \approx 1.4 \cdot 10^{-11}$, so $S_1$ and $S_2$ are both tiny and agree. The test passes at once, and the program returns $4.9 \cdot 10^{-12}$ after 5 values, for any tolerance down to $10^{-10}$. The answer is wrong in every digit.

::: figure fig:qdr-spike-miss {fig=c1-qdr-spike-miss width=0.8}
The function $e^{-10^{4}(x - 0.3)^{2}}$ on $[0, 1]$ and the five points where adaptive Simpson looks first. None of them is near the spike, so the program sees a function that is zero.
:::

No program that uses only finitely many values of $f$ can avoid this. Given the points that a rule uses on some $f$, add to $f$ a narrow spike between two of them; the rule sees the same values and returns the same number. The program must stop on evidence that can be false. Good programs lower the risk with more starting points and a global test [@gander2000].

::: pitfall pit:qdr-adaptive-trust
The error estimate of an adaptive program is an estimate, not a bound. A returned error below the tolerance means only that the rules agreed on the points they saw. Test the program on the class of integrands that you need, and split the interval at known peaks, kinks and singular points.
:::

## Gauss-Kronrod rules

Library programs use Gauss rules in place of Simpson, but two Gauss rules share no nodes, so the error estimate would cost twice the values. Kronrod's idea is to add $n + 1$ nodes to the $n$ Gauss nodes and to choose them, with all $2n + 1$ weights, for the highest degree. The new rule has the degree at least $3n + 1$, and the difference of the two rules estimates the error of the Gauss rule. The QUADPACK library uses the pair with 7 and 15 nodes and keeps a list of intervals. It divides the interval with the largest estimate next and stops when the sum of the estimates is below the tolerance [@piessens1983].

## Singular integrands

An integrable singularity at an end slows every rule of this chapter. Adaptive programs divide near it, as for $\sqrt{x}$ above, but a change of variable is cheaper when the type of singularity is known, as @fig:qdr-singular showed. With $x = t^{2}$ the integral of $\sqrt{x}$ becomes $\int_0^1 2t^{2} \, dt$, and Simpson is exact on it.

## Many dimensions

A double integral over a square can be computed by a product rule: if $\sum_i w_i g(x_i)$ is a rule with $m$ nodes on $[0, 1]$, then
$$ \int_0^1 \!\! \int_0^1 f(x, y) \, dx \, dy \approx \sum_{i = 1}^{m} \sum_{j = 1}^{m} w_i w_j f(x_i, y_j) $$
uses $m^{2}$ values. In dimension $d$ the product rule uses $m^{d}$ values. For $e^{x_1 + \dots + x_d}$ on the unit cube, product Gauss with $m = 5$ has the relative error below $10^{-11}$ for $d \le 10$, with about $10^{7}$ values in dimension 10 (@fig:qdr-dimension).

::: figure fig:qdr-dimension {fig=c1-qdr-dimension width=0.85}
The number $m^{d}$ of nodes of a product rule with $m = 3, 5, 10$ nodes in each direction against the dimension $d$, on a log scale. The dashed line at $10^{9}$ is about the number of values that one computer gives in a few seconds.
:::

This is the curse of dimension. With $N$ values in total, a rule with the error $O(m^{-p})$ in one dimension has $m = N^{1/d}$, and its error is $O(N^{-p/d})$. Monte Carlo methods average $f$ at $N$ random points, and their error falls like $N^{-1/2}$ in every dimension. They are the topic of the volume C13, Monte Carlo Methods.

::: check chk:qdr-adaptive
1. Simpson on $[0, 1]$ gives $S_1 = 0.75$ and the two halves give $S_2 = 0.74$. Estimate the error of $S_2$ and give the improved value.
2. Why does @alg:qdr-adaptive-simpson pass $\mathit{tol}/2$ to each half?
3. Give a function on $[0, 1]$, not zero, for which the first call of adaptive Simpson sees only zeros.
4. A product Gauss rule with 5 nodes per direction is used in dimension 12. How many values of $f$ does it need?
:::
