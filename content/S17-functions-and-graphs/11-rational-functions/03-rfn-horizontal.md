---
title: "Horizontal asymptotes"
---

The concentration $c(t) = \frac{30t}{t + 20}$ of the opening comes close to 30 when $t$ is large. In this section we make "comes close" exact, and we find the number from the degrees and the leading coefficients of the numerator and the denominator.

## The definition

::: definition def:rfn-horizontal (Horizontal asymptote)
Let $f$ be a function that is defined at every $x > r$, for some number $r$. The line $y = c$ is a horizontal asymptote of the graph of $f$ at the right end when for every number $\varepsilon > 0$ there is a number $M$ such that
$$ |f(x) - c| < \varepsilon \quad \text{for every } x > M. $$
At the left end the definition is the same, with $x < -M$ in place of $x > M$.
:::

In words: the gap between $f(x)$ and $c$ is as small as we like for all $x$ far enough to the right. A **horizontal asymptote** is a line $y = c$ that is an asymptote at the right end, at the left end, or at both. The number $\varepsilon$ is the size of gap that we allow, and $M$ says how far to the right we must go.

::: example ex:rfn-tank (How long until the tank is close to 30)
Divide $30t$ by $t + 20$: $30t = 30(t + 20) - 600$, so
$$ c(t) = 30 - \frac{600}{t + 20}, \qquad 30 - c(t) = \frac{600}{t + 20}. $$
For $t > -20$ the gap is positive, so $c(t) < 30$: the graph lies below the line $c = 30$. The gap is less than 1 when $t + 20 > 600$, that is, when $t > 580$. It is less than $0.1$ when $t > 5980$. In general, for a gap $\varepsilon$ the number $M = \frac{600}{\varepsilon} - 20$ works. So $c = 30$ is a horizontal asymptote at the right end.
:::

After about 10 hours the concentration differs from 30 grams per litre by less than 1 gram per litre. After about 100 hours, the difference is less than 0.1 gram per litre.

## The three cases

::: theorem thm:rfn-horizontal (Horizontal asymptotes from the degrees)
Let $f(x) = \frac{p(x)}{q(x)}$, where $p$ has the degree $m$ and the leading coefficient $a$, and $q$ has the degree $n$ and the leading coefficient $b$.

1. If $m < n$, the line $y = 0$ is a horizontal asymptote at both ends.
2. If $m = n$, the line $y = \frac{a}{b}$ is a horizontal asymptote at both ends.
3. If $m > n$, then for every number $K > 0$ there is a number $M$ such that $|f(x)| > K$ for every $x$ with $|x| > M$. The graph has no horizontal asymptote.
:::

::: proof
By @prop:pdiv-fraction, $f(x) = s(x) + \frac{r(x)}{q(x)}$, where $s$ and $r$ are the quotient and the remainder of $p$ by $q$, and $\frac rq$ is proper. By @prop:pdiv-proper-small there are positive numbers $C$ and $M_0$ such that $q(x) \ne 0$ and $\left|\frac{r(x)}{q(x)}\right| \le \frac{C}{|x|}$ for $|x| \ge M_0$.

1. If $m < n$, then $s = 0$ by @prop:pdiv-quotient-degree, so $f(x) = \frac{r(x)}{q(x)}$. Given $\varepsilon > 0$, let $M$ be the larger of $M_0$ and $\frac{C}{\varepsilon}$. For $|x| > M$ we get $|f(x)| \le \frac{C}{|x|} < \frac{C}{C/\varepsilon} = \varepsilon$. This works at both ends.

2. If $m = n$, then $s$ has the degree 0 and the leading coefficient $\frac ab$, so $s$ is the number $\frac ab$. Then $f(x) - \frac ab = \frac{r(x)}{q(x)}$, and the same $M$ as in part 1 works.

3. If $m > n$, then $s$ has the degree $m - n \ge 1$ and the leading coefficient $\frac ab$. By @lem:pgr-tail there is an $R \ge 1$ such that $|s(x)| \ge \frac12 \left|\frac ab\right| |x|^{m - n} \ge \frac12 \left|\frac ab\right| |x|$ for $|x| \ge R$. For $|x| \ge C$ we also have $\frac{C}{|x|} \le 1$. So, for $|x|$ larger than $R$, $M_0$ and $C$,
$$ |f(x)| \ge |s(x)| - \left|\frac{r(x)}{q(x)}\right| \ge \tfrac12 \left|\tfrac ab\right| |x| - 1. $$
This is larger than $K$ when $|x| > \frac{2(K + 1)}{|a/b|}$. Let $M$ be the largest of these four numbers.

If $y = c$ were a horizontal asymptote at the right end, we could take $\varepsilon = 1$ and get $|f(x)| < |c| + 1$ for all large $x$. This is false for $K = |c| + 1$. The left end is the same.
:::

@fig:rfn-horizontal shows the three cases.

::: figure fig:rfn-horizontal {fig=s17-rfn-horizontal width=1}
(a) $y = \frac{2x}{x^2 + 1}$: the degree of the numerator is lower, and the graph comes close to the $x$-axis at both ends. (b) $y = \frac{2x^2}{x^2 + 1}$: equal degrees, and the graph comes close to the dotted line $y = 2$. (c) $y = \frac{x^3}{x^2 + 1}$: the degree of the numerator is higher, and the graph leaves every horizontal strip.
:::

::: example ex:rfn-horizontal-find (Reading the degrees)
(a) $\frac{3x^2 - 1}{2x^2 + x}$: equal degrees 2, so the horizontal asymptote is $y = \frac32$.

(b) $\frac{5x + 1}{x^3 - 2}$: the degrees are 1 and 3, so the asymptote is $y = 0$.

(c) $\frac{x^2 + 1}{x - 3}$: the degrees are 2 and 1, so there is no horizontal asymptote. Section 4 finds a slanted line instead.

(d) $\frac{(1 - 2x)^2}{(x + 1)(3 - x)}$: we do not need to multiply out. The leading terms are $(-2x)^2 = 4x^2$ and $x \cdot (-x) = -x^2$, so the asymptote is $y = \frac{4}{-1} = -4$.
:::

## Above or below the asymptote

In part 2 the gap is $f(x) - \frac ab = \frac{r(x)}{q(x)}$. Its sign tells us on which side of the asymptote the graph lies, and its roots tell us where the graph meets the asymptote.

::: proposition prop:rfn-side (The side of the asymptote)
Let $f = \frac pq$ with equal degrees, and let $f(x) = c + \frac{r(x)}{q(x)}$ with $c = \frac ab$ and $\frac rq$ proper. Then the graph of $f$ meets the line $y = c$ exactly at the numbers $x$ in the domain with $r(x) = 0$. The graph lies above the line where $\frac{r(x)}{q(x)} > 0$ and below it where $\frac{r(x)}{q(x)} < 0$. If $r \ne 0$, then for large $|x|$ this sign is the sign of the quotient of the leading terms of $r$ and $q$.
:::

::: proof
$f(x) = c$ exactly when $\frac{r(x)}{q(x)} = 0$, that is, when $r(x) = 0$. Let $r$ have the degree $k$ and the leading coefficient $e$. By @lem:pgr-tail, for large $|x|$ the polynomial $r(x)$ has the sign of $e x^k$ and $q(x)$ has the sign of $b x^n$. So $\frac{r(x)}{q(x)}$ has the sign of $\frac{e x^k}{b x^n}$.
:::

::: example ex:rfn-cross (A graph that crosses its asymptote)
Let $f(x) = \frac{2x^2 + x}{x^2 + 1}$. The degrees are equal, and $2x^2 + x = 2(x^2 + 1) + x - 2$. So
$$ f(x) = 2 + \frac{x - 2}{x^2 + 1}. $$
The line $y = 2$ is the horizontal asymptote. The graph meets it at $x = 2$, where $f(2) = \frac{10}{5} = 2$. For $x > 2$ the gap $\frac{x - 2}{x^2 + 1}$ is positive, so the graph lies above the line. For $x < 2$ the gap is negative, so the graph lies below the line, and on the far left it comes up to the line from below (@fig:rfn-cross).
:::

::: figure fig:rfn-cross {fig=s17-rfn-cross width=0.7}
The graph of $y = \frac{2x^2 + x}{x^2 + 1}$ and its horizontal asymptote $y = 2$, dotted. The graph crosses the asymptote at $(2, 2)$, lies above it on the right of 2, and comes close to it from above at the right end and from below at the left end.
:::

::: pitfall pit:rfn-never-cross (A graph can cross its asymptote)
An asymptote is not a fence. The definition only asks that the gap gets small far away; it says nothing about the middle of the graph. In @ex:rfn-cross the graph crosses its horizontal asymptote at $(2, 2)$. A graph cannot cross a vertical asymptote $x = a$, but only because $a$ is not in the domain.
:::

::: check chk:rfn-horizontal
1. Find the horizontal asymptotes of $\frac{4x - 3}{2x + 7}$, of $\frac{x^2 - 1}{x^3 + x}$ and of $\frac{x^3}{1 - x^2}$.
2. Where does the graph of $\frac{x^2 + 3x}{x^2 + 1}$ meet its horizontal asymptote? Is the graph above or below the asymptote for large positive $x$?
3. For which $t > 0$ is the concentration $c(t) = \frac{30t}{t + 20}$ at least 29 grams per litre?
:::
