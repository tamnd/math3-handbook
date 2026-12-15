---
title: "The shape of the graph"
---

Every graph in @fig:expf-family rises from left to right, stays above the $x$-axis, and comes closer and closer to the axis on the left. In this section we prove these facts for every base $b > 1$. The bases between 0 and 1 follow by a mirror.

## Four properties

::: theorem thm:expf-shape (The graph of $b^x$ for $b > 1$)
Let $b > 1$ and $f(x) = b^x$. Then:

1. $f(x) > 0$ for every real number $x$;
2. $f$ is [[increasing-function|increasing]]: if $x < y$, then $b^x < b^y$;
3. $f$ is [[one-to-one-function|one-to-one]]: if $b^x = b^y$, then $x = y$;
4. $f(0) = 1$, $f(x) > 1$ for $x > 0$, and $0 < f(x) < 1$ for $x < 0$.
:::

::: proof
Part 1 is the last statement of @sec:rexp-bases. Part 2 is the rule of order for real exponents, @prop:rexp-order-real. For part 3, let $x \ne y$, say $x < y$. Then $b^x < b^y$ by part 2, so $b^x \ne b^y$. For part 4, $b^0 = 1$, and part 2 compares $b^x$ with $b^0$.
:::

An increasing function is one-to-one, as in S17 (@prop:finv-monotone). So every horizontal line meets the graph at most once. @fig:expf-hline shows that a line $y = c$ with $c > 0$ meets it exactly once, and a line with $c \le 0$ never meets it. The next two results prove this.

::: figure fig:expf-hline {fig=s18-expf-hline width=0.7}
Horizontal lines and the graph of $y = 2^x$. The lines $y = \frac{1}{2}$, $y = 3$ and $y = 6$ meet the graph exactly once. The line $y = -1$ does not meet it.
:::

## Close to the axis, but never on it

::: proposition prop:expf-left (Small on the left, large on the right)
Let $b > 1$, and let $n \ge 1$ be a whole number. Then
$$ b^{n} > n(b - 1) \qquad \text{and} \qquad 0 < b^{-n} < \frac{1}{n(b - 1)}. $$
:::

::: proof
Put $b = 1 + r$ with $r = b - 1 > 0$. The inequality of Bernoulli, @prop:dbl-bernoulli, gives $b^n \ge 1 + nr > nr = n(b - 1)$. Then $b^{-n} = \frac{1}{b^n} < \frac{1}{n(b - 1)}$, and $b^{-n} > 0$ by @thm:expf-shape.
:::

So $b^x$ grows beyond every number on the right. On the left it falls below every positive number, and it stays positive. In the language of S17 the $x$-axis is a [[horizontal-asymptote|horizontal asymptote]] of the graph at the left end (@def:rfn-horizontal).

::: example ex:expf-gap
How far to the left must we go so that $2^x < 0.01$? By @prop:expf-left with $b = 2$, we get $2^{-n} < \frac{1}{n}$, so $n = 100$ is enough: $2^x \le 2^{-100} < 0.01$ for every $x \le -100$. This bound is generous. Since $2^7 = 128 > 100$, already $2^{-7} < 0.01$, and so $2^x < 0.01$ for every $x \le -7$. @fig:expf-asymptote shows the graph inside a band of height $0.01$.
:::

::: figure fig:expf-asymptote {fig=s18-expf-asymptote width=0.85}
The left end of $y = 2^x$. (a) From $x = -8$ to $x = 1$ the curve runs closer and closer to the $x$-axis. (b) The heights near 0, for $-10 \le x \le -5$. For $x \le -7$ the curve stays inside the shaded band $0 < y < 0.01$, but it never meets the axis.
:::

For a general gap $\varepsilon > 0$, choose a whole number $n$ with $n > \frac{1}{\varepsilon(b - 1)}$. Then $b^x \le b^{-n} < \varepsilon$ for every $x \le -n$. This is the condition of the definition with $M = n$.

::: pitfall pit:expf-zero (The calculator says 0)
Kim computes $2^{-2000}$ on her calculator and gets 0. She concludes that the graph of $2^x$ meets the $x$-axis somewhere. But $2^{-2000} = \frac{1}{2^{2000}}$, a positive number with about 600 zeros after the decimal point. The calculator rounds it to 0, because its smallest positive number is far larger. The exact value is never 0, by @thm:expf-shape.
:::

## Every positive height

::: theorem thm:expf-range (The range of $b^x$)
Let $b > 0$ with $b \ne 1$. For every number $c > 0$ there is exactly one real number $x$ with $b^x = c$. So the [[function-range|range]] of $x \mapsto b^x$ is the set of all positive numbers.
:::

::: proof
There is at most one such $x$, because the function is one-to-one. We show that there is one for $b > 1$. For $0 < b < 1$, apply the result to the base $\frac{1}{b}$ and the exponent $-x$.

By @prop:expf-left there are whole numbers $m < n$ with $b^m \le c \le b^n$. We now halve the interval of exponents again and again. Start with $r_0 = m$ and $s_0 = n$. If $r_k$ and $s_k$ are known, let $u$ be their midpoint. If $b^u \le c$, put $r_{k+1} = u$ and $s_{k+1} = s_k$; otherwise put $r_{k+1} = r_k$ and $s_{k+1} = u$. At each stage $b^{r_k} \le c \le b^{s_k}$, and the width of the interval of exponents is $\frac{n - m}{2^k}$.

The intervals $[r_k, s_k]$ sit one inside the other, and their widths go down to 0. By the completeness of the real numbers (@rem:rexp-complete), one number $x$ lies in all of them. Both $b^x$ and $c$ lie between $b^{r_k}$ and $b^{s_k}$, by the rule of order. Put $B = b^{n - m}$. Then $b^{s_k - r_k} = B^{1/2^k}$, and @prop:rexp-root-bound gives
$$ b^{s_k} - b^{r_k} = b^{r_k}\left(B^{1/2^k} - 1\right) \le b^{n} \cdot \frac{B - 1}{2^k}. $$
This width becomes smaller than any positive number, and two numbers that lie in intervals of every small width are equal. So $b^x = c$.
:::

@fig:expf-bisection shows the first steps of the proof for $2^x = 5$. The search starts with $2^2 = 4 \le 5 \le 8 = 2^3$, and the midpoints catch $x$ between $2.3125$ and $2.375$ after four steps. Chapter 7 gives this number a name: it is the logarithm $\log_2 5 \approx 2.3219$.

::: figure fig:expf-bisection {fig=s18-expf-bisection width=0.85}
The proof of @thm:expf-range for $2^x = 5$. (a) The horizontal line $y = 5$ meets the curve above a point between 2 and 3. (b) Halving the interval four times gives $[2, 3]$, $[2, 2.5]$, $[2.25, 2.5]$, $[2.25, 2.375]$ and $[2.3125, 2.375]$, each drawn under the one before. The dotted line marks the solution, about $2.3219$.
:::

## Bases between 0 and 1

For $0 < b < 1$ the function $b^x = \left(\frac{1}{b}\right)^{-x}$ is the mirror image in the $y$-axis of an exponential function with a base above 1 (@def:rexp-small-base). So it is [[decreasing-function|decreasing]], it is one-to-one, and its range is again the set of all positive numbers. Its horizontal asymptote, the $x$-axis, is at the right end.

::: proposition prop:expf-summary (The table of properties)
Let $b > 0$ with $b \ne 1$, and let $f(x) = b^x$.

| | $b > 1$ | $0 < b < 1$ |
|---|---|---|
| domain | all real numbers | all real numbers |
| range | all $y > 0$ | all $y > 0$ |
| point on the $y$-axis | $(0, 1)$ | $(0, 1)$ |
| order | increasing | decreasing |
| asymptote $y = 0$ | at the left end | at the right end |
:::

::: proof
The column $b > 1$ is @thm:expf-shape, @prop:expf-left and @thm:expf-range. The column $0 < b < 1$ follows by the mirror in the $y$-axis, which keeps the heights and turns left into right.
:::

::: check chk:expf-properties
1. Find a whole number $n$ such that $3^x < 0.001$ for every $x \le -n$. Use @prop:expf-left, and then find a smaller $n$ with a table of powers of 3.
2. Explain why the equation $5^x = -2$ has no solution, and why $5^x = 2$ has exactly one.
3. Between which two whole numbers lies the solution of $3^x = 20$? Do one halving step.
4. For $b = 0.8$, is $f(x) = b^x$ increasing or decreasing? On which side is its asymptote?
:::
