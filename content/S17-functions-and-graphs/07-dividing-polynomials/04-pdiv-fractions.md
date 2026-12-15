---
title: A polynomial plus a proper fraction
---

The fraction $\frac{17}{5}$ is larger than 1. Since $17 = 5 \cdot 3 + 2$, we can write it as a whole number plus a fraction that is less than 1:
$$ \frac{17}{5} = \frac{5 \cdot 3 + 2}{5} = 3 + \frac{2}{5}. $$
A fraction of polynomials, such as $\frac{x^2 + 1}{x - 1}$, can be written in the same way. The division of $x^2 + 1$ by $x - 1$ gives $x^2 + 1 = (x - 1)(x + 1) + 2$, and so, for $x \ne 1$,
$$ \frac{x^2 + 1}{x - 1} = x + 1 + \frac{2}{x - 1}. $$
@fig:pdiv-mixed shows the two divisions side by side.

::: figure fig:pdiv-mixed {fig=s17-pdiv-mixed width=1}
(a) 17 unit squares: three rows of 5 and two more, so $17 = 5 \cdot 3 + 2$. (b) The same picture for $x^2 + 1$, drawn with $x = 4$: a rectangle with the sides $x - 1$ and $x + 1$, of area $x^2 - 1$, and two more unit squares.
:::

## Proper fractions of polynomials

A quotient $\frac{p}{d}$ of two polynomials, with $d \ne 0$, is an *algebraic fraction*. Its value at $x$ exists for each number $x$ with $d(x) \ne 0$. For numbers, a fraction is proper when its top is less than its bottom. For polynomials, we compare degrees.

::: definition def:pdiv-proper (Proper algebraic fraction)
A **proper algebraic fraction** is an algebraic fraction $\frac{r}{d}$ such that $r = 0$ or the degree of $r$ is less than the degree of $d$.
:::

So $\frac{2}{x - 1}$, $\frac{x}{x^2 + 1}$ and $\frac{5x - 1}{x^2 + x + 1}$ are proper algebraic fractions. The fraction $\frac{x^2 + 1}{x - 1}$ is not proper, since $2 > 1$. The fraction $\frac{2x + 3}{x + 1}$ is not proper either: the top and the bottom have the same degree 1.

::: proposition prop:pdiv-fraction (A polynomial plus a proper fraction)
Let $p$ and $d$ be polynomials with $d \ne 0$, and let $q$ and $r$ be the quotient and the remainder of $p$ by $d$. Then for every number $x$ with $d(x) \ne 0$,
$$ \frac{p(x)}{d(x)} = q(x) + \frac{r(x)}{d(x)}, $$
and $\frac{r}{d}$ is a proper algebraic fraction.
:::

::: proof
By @thm:pdiv-division, $p = d\,q + r$, so $p(x) = d(x)\,q(x) + r(x)$ for every number $x$. If $d(x) \ne 0$, we divide both sides by $d(x)$ and get $\frac{p(x)}{d(x)} = q(x) + \frac{r(x)}{d(x)}$. The fraction $\frac{r}{d}$ is proper, because $r = 0$ or the degree of $r$ is less than the degree of $d$.
:::

::: example ex:pdiv-fraction-examples
(a) $2x + 3 = 2(x + 1) + 1$, so $\dfrac{2x + 3}{x + 1} = 2 + \dfrac{1}{x + 1}$ for $x \ne -1$.

(b) In @ex:pdiv-long-examples[(b)] we found $2x^3 - 3x^2 + 4 = \left(x^2 + 1\right)(2x - 3) + 7 - 2x$. So
$$ \frac{2x^3 - 3x^2 + 4}{x^2 + 1} = 2x - 3 + \frac{7 - 2x}{x^2 + 1}. $$

(c) $4x^2 - 1 = (2x + 1)(2x - 1)$, so the remainder is 0, and $\dfrac{4x^2 - 1}{2x + 1} = 2x - 1$ for $x \ne -\frac{1}{2}$. At $x = -\frac{1}{2}$ the left side has no value, but the right side has the value $-2$.
:::

## Whole number values

The form "polynomial plus proper fraction" answers questions about whole numbers. For which integers $n$ is $\frac{n^2 + 1}{n - 1}$ an integer?

::: example ex:pdiv-integer-values
For $n \ne 1$,
$$ \frac{n^2 + 1}{n - 1} = n + 1 + \frac{2}{n - 1}. $$
For an integer $n$, the number $n + 1$ is an integer. So $\frac{n^2 + 1}{n - 1}$ is an integer exactly when $\frac{2}{n - 1}$ is an integer, that is, when $n - 1$ divides 2. The divisors of 2 are $1, -1, 2, -2$, so $n - 1 \in \{1, -1, 2, -2\}$ and $n \in \{2, 0, 3, -1\}$.
:::

## Large values of x

For large $x$, the proper part $\frac{2}{x - 1}$ of $\frac{x^2 + 1}{x - 1}$ is small: at $x = 101$ it is $0.02$, and at $x = 1001$ it is $0.002$. So for large $x$ the value of the fraction is close to $x + 1$, and its graph comes close to the line $y = x + 1$ (@fig:pdiv-fraction-graphs). The next proposition says that this happens for every proper algebraic fraction. You may leave its proof for a second reading.

::: figure fig:pdiv-fraction-graphs {fig=s17-pdiv-fraction-graphs width=1}
(a) The graph of $y = \frac{2x + 3}{x + 1}$ and the dashed line $y = 2$. (b) The graph of $y = \frac{x^2 + 1}{x - 1}$ and the dashed line $y = x + 1$. The gap between a curve and its dashed line is the proper part, $\frac{1}{x + 1}$ or $\frac{2}{x - 1}$. The dotted lines mark the numbers $-1$ and $1$, where the fractions have no value.
:::

::: proposition prop:pdiv-proper-small (A proper fraction gets small)
Let $\frac{r}{d}$ be a proper algebraic fraction. Then there are positive numbers $C$ and $M$ such that $d(x) \ne 0$ and
$$ \left|\frac{r(x)}{d(x)}\right| \le \frac{C}{|x|} $$
for every number $x$ with $|x| \ge M$.
:::

::: proof
First we find a number $M$ such that $d(x) \ne 0$ for $|x| \ge M$. If $r = 0$, the fraction is 0 at these $x$, and every $C$ works. Then we treat the case $r \ne 0$. We use the fact $|u + v| \le |u| + |v|$ for all numbers $u$ and $v$: if $u$ and $v$ have the same sign, the two sides are equal, and if not, the sum $u + v$ is smaller in size.

Let $d$ have the degree $n$ and the leading coefficient $b$, so $d(x) = bx^n + e(x)$, where $e$ is 0 or has a degree at most $n - 1$. Let $B$ be the sum of the sizes $|c|$ of the coefficients $c$ of $e$. For $|x| \ge 1$, each term $cx^i$ of $e$ has $i \le n - 1$, so $\left|cx^i\right| = |c|\,|x|^i \le |c|\,|x|^{n-1}$. Adding up, $|e(x)| \le B\,|x|^{n-1}$.

Since $bx^n = d(x) - e(x)$, we have $|b|\,|x|^n \le |d(x)| + |e(x)|$, so
$$ |d(x)| \ge |b|\,|x|^n - B\,|x|^{n-1} = |x|^{n-1}\left(|b|\,|x| - B\right). $$
Now let $M$ be the larger of the numbers 1 and $\frac{2B}{|b|}$, and let $|x| \ge M$. Then $B \le \frac{1}{2}|b|\,|x|$, so $|b|\,|x| - B \ge \frac{1}{2}|b|\,|x|$, and
$$ |d(x)| \ge \tfrac{1}{2}|b|\,|x|^n > 0. $$
In particular $d(x) \ne 0$.

Now let $r \ne 0$. The degree of $r$ is at most $n - 1$, because $\frac{r}{d}$ is proper. Let $R$ be the sum of the sizes of the coefficients of $r$. As for $e$, for $|x| \ge 1$ we get $|r(x)| \le R\,|x|^{n-1}$. So for $|x| \ge M$,
$$ \left|\frac{r(x)}{d(x)}\right| \le \frac{R\,|x|^{n-1}}{\frac{1}{2}|b|\,|x|^n} = \frac{2R}{|b|} \cdot \frac{1}{|x|}. $$
So the numbers $C = \frac{2R}{|b|}$ and $M$ work.
:::

Put @prop:pdiv-fraction and @prop:pdiv-proper-small together. For large $|x|$, the gap between $\frac{p(x)}{d(x)}$ and the quotient $q(x)$ is at most $\frac{C}{|x|}$, and this is as small as we like when $|x|$ is large. If $q$ has the degree 1, the graph of $\frac{p}{d}$ comes close to a slanted line, as in @fig:pdiv-fraction-graphs[(b)]. Chapter 11 calls such a line a slant asymptote, and finds it with long division.

::: pitfall pit:pdiv-cancel
Do not cancel terms in an algebraic fraction. The fraction $\frac{x^2 + 4}{x + 2}$ is not $x + 2$, and it is not $\frac{x^2}{x} + \frac{4}{2}$. Only a common factor of the whole top and the whole bottom can be cancelled. Long division gives $x^2 + 4 = (x + 2)(x - 2) + 8$, so $\frac{x^2 + 4}{x + 2} = x - 2 + \frac{8}{x + 2}$.
:::

::: check chk:pdiv-fractions
1. Which of these are proper algebraic fractions: $\frac{3}{x + 1}$, $\frac{x + 1}{x + 3}$, $\frac{x^2}{x^3 - 1}$, $\frac{5}{1}$?
2. Write $\frac{3x + 7}{x + 2}$ as a polynomial plus a proper fraction.
3. Write $\frac{x^3 + x}{x^2 + 1}$ as a polynomial plus a proper fraction.
4. For which integers $n$ is $\frac{2n + 3}{n + 1}$ an integer?
:::
