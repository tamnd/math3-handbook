---
title: The intermediate value theorem
---

Take $f(x) = x^3 - x - 1$ on $[1, 2]$. Then $f(1) = -1$ and $f(2) = 5$. The midpoint gives $f(1.5) = 0.875 > 0$, so the sign changes on $[1, 1.5]$. The next midpoint gives $f(1.25) = -0.296875 < 0$, so the sign changes on $[1.25, 1.5]$. Each step halves the interval and keeps a change of sign inside it. The intervals shrink to one point $c$, and the question is whether $f(c) = 0$.

Over the rational numbers the answer can be no. The polynomial $g(x) = x^2 - 2$ is continuous on $\mathbb{Q}$, with $g(1) = -1 < 0 < 2 = g(2)$, and the bisection intervals for $g$ are the intervals of the table in Chapter 1. They shrink to $\sqrt 2$, which is not in $\mathbb{Q}$, and no rational $x$ has $g(x) = 0$. So the theorem below needs the completeness of $\mathbb{R}$, through the nested interval property.

::: theorem thm:intermediate-value (Intermediate value theorem)
Let $f$ be continuous on $[a, b]$, and let $y$ be a number between $f(a)$ and $f(b)$. Then there is a $c \in [a, b]$ with $f(c) = y$.
:::

::: proof
If $y = f(a)$ or $y = f(b)$, take $c = a$ or $c = b$. Otherwise $y$ lies strictly between $f(a)$ and $f(b)$. The function $g(x) = f(x) - y$ is continuous by @thm:continuity-algebra, and a zero of $g$ is a point with $f(c) = y$. If $g(a) > 0$, replace $g$ by $-g$. So we may assume that $g(a) < 0 < g(b)$.

Put $a_0 = a$ and $b_0 = b$. Given $[a_k, b_k]$ with $g(a_k) < 0 \le g(b_k)$, let $m = (a_k + b_k)/2$. If $g(m) < 0$, put $[a_{k+1}, b_{k+1}] = [m, b_k]$; otherwise put $[a_{k+1}, b_{k+1}] = [a_k, m]$. In both cases $g(a_{k+1}) < 0 \le g(b_{k+1})$, the new interval lies in the old one, and $b_k - a_k = (b - a)/2^k$.

The intervals are nested, and since $2^k > k$, their lengths become smaller than any $\varepsilon > 0$ by @cor:reals-one-over-n. By @prop:reals-nested-intervals they have exactly one common point $c$, and $c \in [a, b]$.

Suppose $g(c) < 0$. By @prop:cont-sign there is a $\delta > 0$ with $g(x) < 0$ for all $x \in [a, b]$ with $|x - c| < \delta$. Take $k$ with $(b - a)/2^k < \delta$. Since $c \in [a_k, b_k]$, we get $|b_k - c| < \delta$, so $g(b_k) < 0$, which is false. Suppose $g(c) > 0$. The same argument with $a_k$ gives $g(a_k) > 0$, which is false. So $g(c) = 0$.
:::

::: lean thm:intermediate-value
:::

The proof is a construction: each step computes one value of $g$ and keeps the half with the change of sign. @fig:int-bisection draws the steps for $x^3 - x - 1$, and the table lists them, with $m_k$ the midpoint of $[a_k, b_k]$.

::: figure fig:int-bisection {fig=n1-ivt-bisection width=1}
Bisection for $f(x) = x^3 - x - 1$ on $[1, 2]$. (a) The graph near the root, with the first three midpoints $1.5$, $1.25$ and $1.375$ and the sign of $f$ at each of them. (b) The intervals $[a_k, b_k]$ for $k = 0$ to 6. Each is one half of the interval above it, and the dashed line at the root $1.3247\dots$ meets all of them.
:::

| $k$ | $a_k$ | $b_k$ | $m_k$ | $f(m_k)$ |
| --- | --- | --- | --- | --- |
| 0 | $1$ | $2$ | $1.5$ | $0.875$ |
| 1 | $1$ | $1.5$ | $1.25$ | $-0.296875$ |
| 2 | $1.25$ | $1.5$ | $1.375$ | $0.224609\dots$ |
| 3 | $1.25$ | $1.375$ | $1.3125$ | $-0.051513\dots$ |
| 4 | $1.3125$ | $1.375$ | $1.34375$ | $0.082611\dots$ |
| 5 | $1.3125$ | $1.34375$ | $1.328125$ | $0.014575\dots$ |

After 6 steps the root lies in $[1.3125, 1.328125]$, an interval of length $1/64$. Its midpoint $1.3203125$ is within $1/128 < 0.008$ of the root. The rule is general. It is the **bisection method**, and we write it as an algorithm for a computer.

::: algorithm alg:bisection (Bisection)
1. given $f$ continuous on $[a, b]$ with $f(a) < 0 < f(b)$, and a tolerance $\tau > 0$
2. while $b - a > \tau$
3. | set $m = (a + b)/2$
4. | if $f(m) < 0$ then set $a = m$, else set $b = m$
5. return $[a, b]$ and its midpoint
:::

The loop keeps the rule $f(a) < 0 \le f(b)$, so by the proof of @thm:intermediate-value the final interval contains a zero $c$ of $f$. The midpoint $\tilde c$ of the final interval then satisfies $|\tilde c - c| \le \tau/2$. After $n$ steps the length is $(b - a)/2^n$, so the loop stops after the least $n$ with
$$ \frac{b - a}{2^n} \le \tau , \qquad\text{that is}\qquad n \ge \log_2 \frac{b - a}{\tau} . $$ {#eq:int-bisection-steps}
For $[1, 2]$ and $\tau = 10^{-6}$ this gives $n = 20$, since $2^{20} = 1048576$. Each step costs one value of $f$, and each step gains one binary digit of the root, so about 3.3 steps gain one decimal digit. For $f(a) > 0 > f(b)$, run the algorithm on $-f$.

The Go program below is the loop of @alg:bisection in `float64`. It has one more stopping rule: when the midpoint is no longer strictly between $a$ and $b$, the two ends are neighbours among the `float64` numbers, and no further halving is possible.

```go file=examples/N1/bisection/bisect_float.go region=findroot
lo, hi = a, b
for hi-lo > tol {
    m := lo + (hi-lo)/2
    if m <= lo || m >= hi {
        break // lo and hi are neighbours in float64
    }
    fm := f(m)
    steps++
    if fm == 0 {
        return m, m, steps, nil
    }
    if (fm < 0) == (fa < 0) {
        lo = m // f(m) has the sign of f(a): keep the right half
    } else {
        hi = m // f(m) has the sign of f(b): keep the left half
    }
}
return lo, hi, steps, nil
```

With $f(x) = x^3 - x - 1$ on $[1, 2]$ and `tol` $= 10^{-6}$, the program stops after 20 steps, as @eq:int-bisection-steps predicts, with an interval around $1.3247180$. With $x^2 - 2$ and a tolerance below the spacing of `float64` numbers, it stops after 52 steps at two neighbouring numbers, and one of them is the `float64` value of $\sqrt 2$. One caution: near the root, the computed value of $f(m)$ has rounding errors, and its sign can be wrong when $|f(m)|$ is smaller than these errors. The error bound then holds for a root of the computed function, which lies near the root of $f$. Chapter 13 makes this precise.

The theorem has a form without end points. Call a set $S \subseteq \mathbb{R}$ convex when $x < z < y$ with $x, y \in S$ always gives $z \in S$. Each interval of @def:reals-interval is convex, including the rays, $\mathbb{R}$ and the single points $[a, a]$. Conversely, a nonempty convex set $S$ is an interval. Let $s$ be its infimum, or $-\infty$ if $S$ is not bounded below, and $t$ its supremum, or $\infty$. Each $z$ with $s < z < t$ lies between two points of $S$ by @prop:reals-sup-approx, so $z \in S$, and $S$ is the interval with ends $s$ and $t$.

::: corollary cor:int-image-interval (Continuous images of intervals)
Let $f$ be continuous on an interval $I$. Then the image $f(I) = \{f(x) : x \in I\}$ is an interval.
:::

::: proof
Let $u < w < v$ with $u = f(x)$ and $v = f(y)$ for some $x, y \in I$. The closed interval between $x$ and $y$ lies in $I$, and @thm:intermediate-value on it gives a point $z$ with $f(z) = w$. So $f(I)$ is convex, and a nonempty convex set is an interval.
:::

::: lean cor:int-image-interval
:::

The image can be an interval of another kind than $I$. For $x^2$ on $(-1, 1)$ it is $[0, 1)$, and @exr:int-images finds more cases. Both hypotheses of the theorem are needed. Continuity: the function $H$ with $H(x) = -1$ for $x < 0$ and $H(x) = 1$ for $x \ge 0$ has $H(-1) < 0 < H(1)$ and no zero. An interval: the function $1/x$ on $[-1, 0) \cup (0, 1]$ is continuous at each point of its domain, with $1/x = -1$ at $-1$ and $1$ at $1$, and it is never 0. The example of $x^2 - 2$ on $\mathbb{Q}$ shows that the domain must be an interval of real numbers.

::: example ex:int-roots (Locating roots)
1. The equation $x^5 - 3x + 1 = 0$. The values of $p(x) = x^5 - 3x + 1$ at $-2, -1, 0, 1, 2$ are $-25, 3, 1, -1, 27$. The sign changes on $[-2, -1]$, on $[0, 1]$ and on $[1, 2]$, so $p$ has at least three real roots.
2. The equation $x = 1/(1 + x^2)$ on $[0, 1]$. Put $g(x) = x - 1/(1 + x^2)$. Then $g(0) = -1$ and $g(1) = 1/2$, so a root lies in $(0, 1)$. With $g(0.5) = -0.3$ and $g(0.75) = 0.11$ it lies in $(0.5, 0.75)$.
3. With $\cos$ from Chapter 16: the function $\cos x - x$ is $1$ at $0$ and $\cos 1 - 1 < 0$ at $1$, so $\cos x = x$ has a root in $(0, 1)$.
:::

::: pitfall pit:int-same-sign
The theorem says nothing when $f(a)$ and $f(b)$ have the same sign. The function $x^2 - \tfrac14$ is positive at $-1$ and at $1$, but it has the two roots $\pm\tfrac12$ in between. Bisection started on $[-1, 1]$ has no change of sign to keep, so it cannot start. Evaluate $f$ at more points first.
:::

::: check chk:int-ivt
1. Show that $x^3 + 2x = 5$ has a root in $[1, 2]$, and give the first two bisection intervals.
2. How many bisection steps on $[0, 4]$ are needed for an interval of length at most $10^{-3}$?
3. Does $f(x) = 1/x$ on $[-1, 1] \setminus \{0\}$ contradict the theorem? Explain.
:::
