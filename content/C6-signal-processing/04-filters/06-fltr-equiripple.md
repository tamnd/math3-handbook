---
title: The smallest largest error
---

The amplitude of a type I filter is a polynomial in $x = \cos \omega$. So our question is a question about polynomials. How close can a polynomial of degree $K$ come to $1$ on one interval and to $0$ on another one?

For $K = 1$ we can do it by hand. Take the bands $[0, \frac{\pi}{3}]$ and $[\frac{2\pi}{3}, \pi]$. In the variable $x$ they are $[\frac12, 1]$, where we want $1$, and $[-1, -\frac12]$, where we want $0$. By symmetry we try $p(x) = \frac12 + ax$. The errors at $x = 1$ and $x = \frac12$ are $\frac12 - a$ and $\frac12 - \frac a2$. A larger $a$ makes the second one smaller, and the first one becomes negative. The largest error is smallest when they have equal size and opposite signs: $a - \frac12 = \frac12 - \frac a2$, so $a = \frac23$, and the largest error is $\frac16$. In this section we prove that no polynomial of degree 1 does better, and we find the best one for every $K$.

## Alternation on a compact set

C1 proved for one interval that the best polynomial has an error with alternating signs (@thm:bap-equioscillation). We have two intervals with a gap, and a weight. The theorem holds for every compact set.

Let $r \ge 1$, and let $X \subset \mathbb{R}$ be compact with at least $r + 1$ points. Let $f$ and $W$ be real continuous functions on $X$ with $W > 0$. For a polynomial $p$ of degree at most $r - 1$, which has $r$ coefficients, put
$$ e(x) = W(x) \big( f(x) - p(x) \big), \qquad \lVert e \rVert = \max_{x \in X} \lvert e(x) \rvert , \qquad E = \min_p \lVert e \rVert . $$ {#eq:fltr-error}
The minimum exists by @thm:bap-existence, applied to the continuous functions on $X$ with the norm $\max_X W \lvert g \rvert$. We say that $e$ *alternates* at the points $x_0 < x_1 < \dots < x_r$ of $X$ if $e(x_0), \dots, e(x_r)$ have the size $\lVert e \rVert$ and alternating signs. If $e = 0$ on $X$, every set of $r + 1$ points counts.

::: proposition prop:fltr-lower-bound (Lower bound)
Let $p$ have degree at most $r - 1$, and let $e(x_0), \dots, e(x_r)$ be nonzero with alternating signs at points $x_0 < \dots < x_r$ of $X$. Then $\min_i \lvert e(x_i) \rvert \le E$.
:::

This extends @prop:bap-de-la-vallee-poussin, and you prove it in @exr:fltr-lower-bound. The points may lie in different intervals of $X$. A polynomial is defined in the gaps too, so between two of its values with opposite signs there is a zero.

::: theorem thm:fltr-alternation (Alternation theorem on a compact set)
Let $r$, $X$, $f$ and $W$ be as above. A polynomial $p$ of degree at most $r - 1$ has the smallest error $\lVert e \rVert = E$ if and only if $e$ alternates at $r + 1$ points of $X$. There is exactly one such polynomial.
:::

We call this the **alternation theorem on a compact set**.

::: proof
*Alternation is sufficient.* If $e = 0$, then $E = 0$ and $p$ is best. Otherwise @prop:fltr-lower-bound gives $\lVert e \rVert = \min_i \lvert e(x_i) \rvert \le E$, and $E \le \lVert e \rVert$ by definition.

*Alternation is necessary.* Let $p$ be best. If $E = 0$, there is nothing to prove, so let $E > 0$. The sets $X_+ = \{ e = E \}$ and $X_- = \{ e = -E \}$ are compact and disjoint, and at least one of them is not empty. Go through $X_+ \cup X_-$ from left to right and cut it into runs, so that a new run begins where the sign changes. The two sets have a positive distance, so the number $k$ of runs is finite. If $k \ge r + 1$, one point from each of $r + 1$ consecutive runs gives the alternation.

Suppose that $k \le r$. Choose numbers $z_1 < \dots < z_{k-1}$, one strictly between any two neighboring runs. The polynomial
$$ q(x) = \pm (z_1 - x)(z_2 - x) \cdots (z_{k-1} - x) $$
has degree $k - 1 \le r - 1$. It changes its sign exactly between the runs, so with the right sign in front we have $e(x)\, q(x) > 0$ on $X_+ \cup X_-$. We show that $p + \varepsilon q$ is better than $p$ for small $\varepsilon > 0$. Its error is $e - \varepsilon W q$.

The set $X_0 = \{ x \in X : e(x)\, q(x) \le 0 \}$ is compact, and $\lvert e \rvert < E$ on it. So $\lvert e \rvert \le E'$ on $X_0$ with some $E' < E$. Choose $\varepsilon$ so small that $\varepsilon W \lvert q \rvert < E - E'$ on $X$. Then $\lvert e - \varepsilon W q \rvert < E$ on $X_0$. At the other points of $X$ the numbers $e$ and $\varepsilon W q$ have the same sign and are not $0$. So
$$ \lvert e - \varepsilon W q \rvert < \max( \lvert e \rvert, \varepsilon W \lvert q \rvert ) \le E . $$
Hence $\lvert e - \varepsilon Wq \rvert < E$ everywhere on the compact set $X$, and its maximum is smaller than $E$. This contradicts the choice of $p$.

*Uniqueness.* Let $p_1$ and $p_2$ be best, with the errors $e_1$ and $e_2$. The mean $\frac12 (p_1 + p_2)$ has the error $\frac12 (e_1 + e_2)$, so it is best too. At its $r + 1$ alternation points $\frac12 (e_1 + e_2) = \pm E$. Because $\lvert e_1 \rvert, \lvert e_2 \rvert \le E$, both are equal to $\pm E$ with the same sign, and $p_1 = p_2$ at $r + 1$ points. A nonzero polynomial of degree at most $r - 1$ has at most $r - 1$ zeros, so $p_1 = p_2$. If $E = 0$, then $p_1 = f = p_2$ on $X$, and the same count applies.
:::

::: example ex:fltr-two-intervals (The filter with three taps)
We check $p(x) = \frac12 + \frac23 x$ on $X = [-1, -\frac12] \cup [\frac12, 1]$ with $W = 1$. The error $e = f - p$ is linear on each interval, so it is largest at the ends:

| $x$ | $-1$ | $-\frac12$ | $\frac12$ | $1$ |
| --- | --- | --- | --- | --- |
| $f(x)$ | $0$ | $0$ | $1$ | $1$ |
| $p(x)$ | $-\frac16$ | $\frac16$ | $\frac56$ | $\frac76$ |
| $e(x)$ | $\frac16$ | $-\frac16$ | $\frac16$ | $-\frac16$ |

The error alternates at four points. Degree 1 means $r = 2$, and three points are enough. So $p$ is the best polynomial of degree 1, and also the best one of degree 2. By @eq:fltr-type-one the taps are $(\frac13, \frac12, \frac13)$. The cut ideal filter $(\frac1\pi, \frac12, \frac1\pi)$ has the larger error $\frac12 - \frac1\pi = 0.182$.
:::

For a low-pass filter $X = [-1, \cos \omega_s] \cup [\cos \omega_p, 1]$ and $r = K + 1$. The best error has at least $K + 2$ extreme points of the same height. Such a filter is an **equiripple filter**. A constant weight on each band sets the ratio of the two errors: with $W = 1$ on the passband and $W = \frac{\delta_p}{\delta_s}$ on the stopband, the largest errors have the ratio $\delta_p : \delta_s$.

## The exchange method

How do we find the best polynomial? The [[remez-algorithm]] of C1 looks for the alternation points. We run it on a finite set $X$ of many frequencies in the bands. Such a set is compact, so @thm:fltr-alternation applies to it.

::: algorithm alg:fltr-exchange (Exchange method)
**Input:** a finite set $X$ with the values $f(x)$ and $W(x)$, and the number $r$ of coefficients.

1. choose $r + 1$ points $x_0 < \dots < x_r$ of $X$, the reference
2. find $p$ of degree at most $r - 1$ and a number $\delta$ with $W(x_i) \big( f(x_i) - p(x_i) \big) = (-1)^i \delta$ for $i = 0, \dots, r$
3. compute $e = W(f - p)$ on $X$; stop if $\lVert e \rVert = \lvert \delta \rvert$ up to a tolerance
4. keep the points of $X$ with $\lvert e \rvert \ge \lvert \delta \rvert$. Group neighbors with the same sign of $e$ into runs, and take the point with the largest $\lvert e \rvert$ from each run
5. while there are more than $r + 1$ points, drop the first or the last one, whichever has the smaller $\lvert e \rvert$; go to step 2 with the points that are left

**Output:** $p$ and the level $\lvert \delta \rvert$ of the error.
:::

For step 2 we do not need to solve a large system. Put $\mu_i = \prod_{j \ne i} \frac{1}{x_i - x_j}$. Lagrange's formula for the interpolation at $x_0, \dots, x_r$ shows that $\sum_i \mu_i\, p(x_i)$ is the coefficient of $x^r$, so it is $0$ for a polynomial of degree at most $r - 1$. This removes $p$ from the equations:
$$ \delta = \frac{\sum_i \mu_i\, f(x_i)}{\sum_i (-1)^i \mu_i / W(x_i)} . $$ {#eq:fltr-level}
The signs of the $\mu_i$ alternate, so all terms of the denominator have the same sign and it is not $0$. When $\delta$ is known, $p$ follows by interpolation.

```go file=examples/C6/filters/exchange.go region=level
m := len(idx)
mu, y := make([]float64, m), make([]float64, m)
num, den, s := 0.0, 0.0, 1.0
for i, a := range idx {
	mu[i] = 1
	for j, b := range idx {
		if j != i {
			mu[i] /= 2 * (x[a] - x[b])
		}
	}
	num += mu[i] * f[a]
	den += mu[i] * s / v[a]
	s = -s
}
d = num / den
```

The factor $2$ in the loop multiplies all $\mu_i$ by the same number and keeps them in a good range. The slice `v` has the weights.

**Why the method stops.** Let $\delta \ne 0$, and suppose that step 3 does not stop. The old reference points have $\lvert e \rvert = \lvert \delta \rvert$ and alternating signs. So there are at least $r + 1$ runs, and step 5 ends with $r + 1$ points $x_i'$ with alternating signs. One of them has $\lvert e(x_i') \rvert = \lVert e \rVert > \lvert \delta \rvert$, because a largest value is never dropped while a smaller end is there. Let $\delta'$ be the next level and $\mu_i'$ the new products. In @eq:fltr-level we may replace $f$ by $f - p$, which does not change the sum in the numerator. So
$$ \lvert \delta' \rvert = \frac{\sum_i \lvert \mu_i' \rvert\, \lvert e(x_i') \rvert / W(x_i')}{\sum_i \lvert \mu_i' \rvert / W(x_i')} . $$ {#eq:fltr-level-grows}
This is a weighted mean of numbers that are at least $\lvert \delta \rvert$, and one of them is larger. The level grows in every step, so no reference comes back. A finite set has finitely many references, and the method stops. At the end $e$ alternates at the reference, and $p$ is the best polynomial on $X$ by @thm:fltr-alternation. If the first reference gives $\delta = 0$, choose another one.

The set $X$ is a part of the bands. So $\lvert \delta \rvert$ is a lower bound for the smallest error on the whole bands, and the largest error of $p$ on the whole bands is an upper bound. With 40 grid points for each coefficient the two bounds differ very little.

::: example ex:fltr-equiripple (33 and 67 taps)
For the bands of @ex:fltr-kaiser and 33 taps we have $K = 16$ and $r = 17$. After a few steps the level is $0.02128$, which is $-33.44$ dB. The error has 18 alternating extrema (@fig:fltr-equiripple). Four of them are the ends of the bands.

The bands lie symmetrically about $\frac{\pi}{2}$. So with $p(x)$ also $1 - p(-x)$ is a best polynomial, and uniqueness gives $p(x) + p(-x) = 1$. All even powers of $p$ except the constant $\frac12$ vanish, and so does the coefficient $a_{16}$. The two end taps are $0$, and 31 taps do the same.

With 67 taps the level is $-60.99$ dB, enough for our specification. The next smaller odd numbers, 65 and 63, give $-58.01$ dB.
:::

::: figure fig:fltr-equiripple {fig=c6-fltr-equiripple width=1}
The best filter with 33 taps for the bands up to $0.45\pi$ and from $0.55\pi$. (a) The amplitude. (b) The error $1 - A$ on the passband and $-A$ on the stopband. All 18 extrema have the height $0.0213$.
:::

::: example ex:fltr-three-methods (Three methods, one specification)
How many taps does an attenuation of 60 dB need? We count odd numbers of taps only. The exchange method needs 67, the window 75 and least squares 83 (@fig:fltr-lengths). By @thm:fltr-alternation no type I filter with 65 taps can do it.

For the telephone the difference is similar. The window needed 99 taps for 40 dB, and the exchange method needs 87. The shorter filter also has the shorter delay, $43$ samples or $5.4$ milliseconds.
:::

::: figure fig:fltr-lengths {fig=c6-fltr-lengths width=0.72}
The attenuation of the three designs for the bands up to $0.45\pi$ and from $0.55\pi$, against the number of taps. The shape of each window comes from Kaiser's rule for its length. The thin line is at 60 dB.
:::

The three rows of points are nearly straight lines with nearly the same slope. For every method each further decibel costs about the same number of taps. The window is popular because it needs only one formula, and here it loses 8 taps.

::: check chk:fltr-equiripple
1. Find the best constant for $f(x) = x$ on $X = [0, 1] \cup [2, 3]$ with $W = 1$. Where does the error alternate?
2. A weighted error for a filter with $K = 3$ has the values $0.2, -0.1, 0.3, -0.2, 0.15$ at five increasing points of $X$. What follows for the smallest error $E$?
3. Why does @thm:fltr-alternation need the condition that $X$ has at least $r + 1$ points?
:::
