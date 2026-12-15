---
title: "A formula for the n-th term"
---

Lan has 5 coins and adds 3 coins each week. The step rule "start at 5 and add 3" gives 5, 8, 11, 14, ... To find the term for week 100, the step rule needs 99 additions. A formula gives it in one line.

## Formulas

A formula that gives the term $a_n$ from its index $n$ is a formula for the **n-th term**. For Lan's coins, $a_n = 3n + 2$. Each step adds 3, and $3 \cdot 1 + 2 = 5$ is the first term. So $a_{100} = 302$, with no earlier terms.

A formula is a [[general-rule]] of S8, written with the index $n$. Here are some formulas and their first terms.

| formula | $a_1$ | $a_2$ | $a_3$ | $a_4$ | $a_5$ |
|---|---|---|---|---|---|
| $a_n = 2n - 1$ | 1 | 3 | 5 | 7 | 9 |
| $a_n = n^2$ | 1 | 4 | 9 | 16 | 25 |
| $a_n = \frac1n$ | 1 | $\frac12$ | $\frac13$ | $\frac14$ | $\frac15$ |
| $a_n = (-1)^n$ | $-1$ | 1 | $-1$ | 1 | $-1$ |
| $a_n = \frac{n}{n + 1}$ | $\frac12$ | $\frac23$ | $\frac34$ | $\frac45$ | $\frac56$ |

The power $(-1)^n$ is 1 for even $n$ and $-1$ for odd $n$. It is a useful tool for signs that change at each step.

::: example ex:npt-guess (From terms to a formula)
Find a formula for the $n$-th term of each sequence.

(a) $4, 7, 10, 13, \dots$ (b) $1, -\frac12, \frac13, -\frac14, \dots$ (c) $2, 6, 12, 20, 30, \dots$

(a) Each term is 3 more than the term before it. So $a_n$ is $3n$ plus a fixed number, and $a_1 = 4$ gives $a_n = 3n + 1$.

(b) Without the signs, the terms are $\frac1n$. The sign is $+$ for odd $n$ and $-$ for even $n$, and $(-1)^{n+1}$ does this. So $a_n = \frac{(-1)^{n+1}}{n}$.

(c) The terms are $1 \cdot 2$, $2 \cdot 3$, $3 \cdot 4$, $4 \cdot 5$ and $5 \cdot 6$. So $a_n = n(n + 1)$.
:::

Each answer of @ex:npt-guess fits the terms that we see. It is a good guess, but it is not the only possible rule. @sec:npt-many-rules comes back to this question.

## The graph of a sequence

A sequence is a function, so it has a graph. The graph of $(a_n)$ is the set of the points $(n, a_n)$. For each whole number $n$ there is one point, so the graph is a row of separate dots, not a line or a curve.

::: example ex:npt-dots
Draw the sequence $a_n = n^2 - 6n + 10$ for $n = 1, \dots, 7$.

The terms are $a_1 = 1 - 6 + 10 = 5$, $a_2 = 2$, $a_3 = 1$, $a_4 = 2$, $a_5 = 5$, $a_6 = 10$ and $a_7 = 17$. @fig:npt-dots shows the seven points.
:::

::: figure fig:npt-dots {fig=s20-npt-dots width=0.6}
The sequence $a_n = n^2 - 6n + 10$ as seven dots. The dashed parabola $y = x^2 - 6x + 10$ goes through them, but only the dots belong to the sequence.
:::

The parabola of S15 is the graph of a function on all real numbers. The sequence uses only its values at $1, 2, 3, \dots$ The point $(2.5, 1.25)$ is on the parabola, but it is not a point of the sequence, since 2.5 is not a position.

## Is a number a term?

A formula also answers the opposite question: given a number, is it a term of the sequence? The number $c$ is a term when the equation $a_n = c$ has a solution $n$ that is a whole number $1, 2, 3, \dots$

::: example ex:npt-is-term-linear
Are 100 and 101 terms of the sequence $a_n = 3n + 2$?

The equation $3n + 2 = 100$ gives $n = \frac{98}{3}$, which is not a whole number. So 100 is not a term. The equation $3n + 2 = 101$ gives $n = 33$, so $101 = a_{33}$. @fig:npt-term-test shows the terms near 100: the number 100 falls between $a_{32} = 98$ and $a_{33} = 101$.
:::

::: figure fig:npt-term-test {fig=s20-npt-term-test width=0.9}
The terms $a_n = 3n + 2$ from $a_{28} = 86$ to $a_{34} = 104$ on a number line. They are 3 apart. The open dot at 100 lies between two terms, so 100 is not a term.
:::

For a quadratic formula, the equation is a [[quadratic-equation]] in $n$. It can have two solutions, and only a solution that is a whole number $n \ge 1$ is a position.

::: example ex:npt-is-term-quad
Are 132 and 100 terms of the sequence $a_n = n^2 + n$?

For 132 we solve $n^2 + n - 132 = 0$. It factors as $(n - 11)(n + 12) = 0$, so $n = 11$ or $n = -12$ (@thm:zp-zero-product). Only $n = 11$ is a position, so $132 = a_{11}$.

For 100 we solve $n^2 + n - 100 = 0$. The quadratic formula gives $n = \frac{-1 \pm \sqrt{401}}{2}$ (@thm:qf-formula). Since $20^2 = 400 < 401 < 441 = 21^2$, the number $\sqrt{401}$ is not a whole number, and neither solution is a whole number. So 100 is not a term. We can also see this from the terms: $a_9 = 90$ and $a_{10} = 110$, and the terms grow, so no term is 100.
:::

::: pitfall pit:npt-shift (The next term is not the term plus 1)
For $a_n = n^2$, Kenji writes $a_{n+1} = n^2 + 1$. This is wrong. The symbol $a_{n+1}$ means: put $n + 1$ in the place of $n$ in the formula. So $a_{n+1} = (n + 1)^2 = n^2 + 2n + 1$. In the same way $a_{2n} = (2n)^2 = 4n^2$, and not $2n^2$. Put brackets around the new index first, and then compute.
:::

::: check chk:npt-formulas
1. Write the first four terms of $a_n = 5n - 3$ and of $b_n = \frac{(-1)^n}{n^2}$.
2. Find a formula for the $n$-th term of $6, 11, 16, 21, \dots$ and of $\frac12, \frac14, \frac18, \frac1{16}, \dots$
3. Is 200 a term of $a_n = 4n - 3$? Is 201?
4. Let $a_n = n^2 - n$. Write $a_{n+1}$ and $a_{2n}$ as formulas in $n$.
:::
