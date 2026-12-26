---
title: The extreme value theorem
---

At school the largest value of $x(1 - x)$ on $[0, 1]$ is $\tfrac14$, at $x = \tfrac12$, and the method finds it by setting the derivative to zero. The method assumes that a largest value exists. @fig:int-evt-failures shows three functions on intervals where it does not. The function $1/x$ on $(0, 1]$ has no upper bound. The function $x$ on $(0, 1)$ has the supremum 1, but no point gives the value 1. The third function is defined on the closed interval $[0, 1]$, but it jumps at the point where its values come close to the supremum.

::: figure fig:int-evt-failures {fig=n1-evt-failures width=1}
Three functions without a largest value. (a) $1/x$ on $(0, 1]$ is continuous and unbounded. (b) $x$ on $(0, 1)$ is continuous and bounded, but the supremum 1 is missing from the values; the hollow dot marks the missing end. (c) The function with $f(x) = x$ for $x < 1$ and $f(1) = 0$ is defined on $[0, 1]$, and its supremum 1 is again not a value, because $f$ jumps at 1.
:::

::: definition def:int-extremum (Maximum and minimum)
Let $f : D \to \mathbb{R}$ and $c \in D$. The function $f$ has a **maximum** at $c$ when $f(x) \le f(c)$ for all $x \in D$, and a **minimum** at $c$ when $f(x) \ge f(c)$ for all $x \in D$. The number $f(c)$ is then the maximum value, or the minimum value, of $f$ on $D$.
:::

::: lean def:int-extremum
:::

The maximum value is the supremum of the set of values, when this supremum is a value. The theorem below says that a continuous function on a closed bounded interval avoids all three failures. The proof has two steps. The first excludes the failure of panel (a).

::: lemma lem:int-bounded (Continuous functions on closed intervals are bounded)
Let $f$ be continuous on $[a, b]$. Then there is a number $K$ with $|f(x)| \le K$ for all $x \in [a, b]$.
:::

::: proof
Suppose not. Then for each $n$ there is an $x_n \in [a, b]$ with $|f(x_n)| > n$. The sequence $(x_n)$ is bounded, so by @thm:bolzano-weierstrass it has a subsequence $(x_{n_k})$ with a limit $c$. Since $a \le x_{n_k} \le b$ for all $k$, @prop:limit-preserves-le gives $a \le c \le b$. By @cor:cont-sequential, $f(x_{n_k}) \to f(c)$. A convergent sequence is bounded (@prop:convergent-bounded), but $|f(x_{n_k})| > n_k \ge k$ for all $k$. This is a contradiction.
:::

::: lean lem:int-bounded
:::

The closed interval enters the proof at one point: the limit $c$ stays in $[a, b]$, where $f$ is continuous. For $1/x$ on $(0, 1]$ the points $x_n = 1/(n + 1)$ have the limit $0$, which is not in the domain.

::: theorem thm:extreme-value (Extreme value theorem)
Let $f$ be continuous on $[a, b]$. Then $f$ has a maximum and a minimum on $[a, b]$: there are $c, d \in [a, b]$ with $f(d) \le f(x) \le f(c)$ for all $x \in [a, b]$.
:::

::: proof
By @lem:int-bounded the set of values $\{f(x) : x \in [a, b]\}$ is bounded above, so it has a supremum $M$ (@def:reals-supremum). For each $n \ge 1$ the number $M - 1/n$ is not an upper bound (@prop:reals-sup-approx), so there is an $x_n \in [a, b]$ with
$$ M - \frac1n < f(x_n) \le M . $$
By @thm:bolzano-weierstrass a subsequence $(x_{n_k})$ has a limit $c$, and $c \in [a, b]$ as in the proof of the lemma. By @cor:cont-sequential, $f(x_{n_k}) \to f(c)$. The inequalities $M - 1/n_k < f(x_{n_k}) \le M$ and @prop:limit-preserves-le give $M \le f(c) \le M$. So $f(c) = M$, and $f$ has a maximum at $c$. For the minimum, apply this to $-f$.
:::

::: lean thm:extreme-value
:::

@fig:int-evt shows the two points of the theorem for a cubic polynomial. The theorem promises the points, and it does not say where they lie.

::: figure fig:int-evt {fig=n1-evt width=0.8}
The function $f(x) = 1.2 + 1.5x - 1.1x^2 + 0.2x^3$ on $[a, b] = [0, 3.3]$. It has its maximum value $M$ at $c \approx 0.905$ and its minimum value $m$ at $d \approx 2.761$. The dashed lines at the heights $M$ and $m$ enclose the whole graph.
:::

::: example ex:int-cubic-extremes (A maximum without derivatives)
Let $f(x) = x^3 - 3x$ on $[-2, 2]$. The theorem says that a maximum and a minimum exist. The factorizations
$$ 2 - f(x) = (2 - x)(x + 1)^2 , \qquad f(x) + 2 = (x + 2)(x - 1)^2 $$
show that $f(x) \le 2$ and $f(x) \ge -2$ for $x \in [-2, 2]$. The maximum value 2 is taken at $x = -1$ and at the end $x = 2$, and the minimum value $-2$ at $x = 1$ and at the end $x = -2$. A method that looks only at points where the derivative is zero finds $-1$ and $1$, and misses the ends. Here this is harmless, but for $f(x) = x$ on $[0, 1]$ the extremes are only at the ends.
:::

With @cor:int-image-interval the two theorems combine into one statement about images.

::: corollary cor:int-image-closed (The image of a closed interval)
Let $f$ be continuous on $[a, b]$, with minimum value $m$ and maximum value $M$. Then $f([a, b]) = [m, M]$.
:::

::: proof
The values lie in $[m, M]$ by the definition of $m$ and $M$. Both $m$ and $M$ are values, and by @thm:intermediate-value on the interval between the points $d$ and $c$, so is each number in between.
:::

::: lean cor:int-image-closed
:::

Each hypothesis of @thm:extreme-value is needed, and @fig:int-evt-failures shows what goes wrong without it. An unbounded interval also fails: $x$ on $[0, \infty)$ has no maximum, and $1/(1 + x^2)$ on $[0, \infty)$ has the maximum 1 at 0 but no minimum, since its values approach 0 and never reach it.

::: pitfall pit:int-evt-location
The theorem is an existence statement. It does not say that the maximum is at a point where a derivative is zero, and it does not give a method to find it. On $[a, b]$ the extremes can lie at the ends, as for $x$ on $[0, 1]$, or at points where $f$ has no derivative, as for $|x|$ on $[-1, 1]$, whose minimum is at 0. Chapter 8 lists the three kinds of candidates: ends, points with derivative zero, and points with no derivative.
:::

::: check chk:int-evt
1. Does $x^2$ have a maximum on $(-1, 2]$? A minimum? Does the theorem apply?
2. Give a continuous function on $(0, 1)$ with both a maximum and a minimum, and one with neither.
3. Where does the proof of @thm:extreme-value use that $f$ is continuous at the point $c$?
:::
