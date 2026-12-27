---
title: The Archimedean property and the density of the rationals
---

The first consequence of completeness looks too plain to need a proof: the natural numbers are not bounded above in $\mathbb{R}$. But the axioms of an ordered field do not give it by themselves. There are ordered fields with an element larger than every natural number (@rem:reals-non-archimedean), and in such a field the sequence $1, \tfrac12, \tfrac13, \dots$ does not shrink to 0. The proof in $\mathbb{R}$ uses the supremum.

::: theorem thm:reals-archimedean (Archimedean property)
For each real number $x$ there is a natural number $n$ with $n > x$.
:::

::: proof
Suppose that some $x$ is not passed, so that $n \le x$ for every $n \in \mathbb{N}$. Then $\mathbb{N}$ is nonempty and bounded above, and by completeness it has a supremum $s$. The number $s - 1$ is less than $s$, so it is not an upper bound of $\mathbb{N}$, and some $n \in \mathbb{N}$ has $n > s - 1$. Then $n + 1 > s$, and $n + 1$ is a natural number. This contradicts the choice of $s$ as an upper bound of $\mathbb{N}$.
:::

::: lean thm:reals-archimedean
:::

This is the **Archimedean property** of $\mathbb{R}$. Its usual form compares two lengths. Let $a > 0$ and $b$ be real. The theorem applied to $x = b / a$ gives an $n$ with $n > b/a$, so $na > b$. However short a step $a$ is and however far $b$ is, enough steps of length $a$ pass $b$. Archimedes used this rule for lengths and areas, and @fig:reals-archimedes draws it.

::: figure fig:reals-archimedes {fig=n1-archimedes width=1}
The Archimedean property. Steps of length $a = 0.7$ laid end to end from 0 pass the point $b = 4.5$: after six steps they reach $4.2 < b$, and the seventh step reaches $4.9 > b$.
:::

The form that analysis uses most is the one for $a = \varepsilon$ and $b = 1$.

::: corollary cor:reals-one-over-n (Small reciprocals)
For each $\varepsilon > 0$ there is a natural number $n \ge 1$ with $1/n < \varepsilon$. Then $1/m < \varepsilon$ for every $m \ge n$ as well.
:::

::: proof
@thm:reals-archimedean gives $n$ with $n > 1/\varepsilon$, and $n \ge 1$ because $1/\varepsilon > 0$. Part 5 of @prop:reals-order-rules turns $n > 1/\varepsilon$ into $1/n < \varepsilon$. For $m \ge n$ we have $1/m \le 1/n < \varepsilon$.
:::

::: lean cor:reals-one-over-n
:::

For $\varepsilon = 0.003$ we need $n > 1/0.003 = 333.3$, so $n = 334$ works, and so does each larger $n$. This corollary finishes item 2 of @ex:reals-sup-examples: $\sup \{1 - 1/n\} = 1$.

## Integer parts

::: definition def:reals-integer-part (Integer part)
The **integer part** of a real number $x$ is the largest integer $k$ with $k \le x$. We write it $\lfloor x \rfloor$. It is the unique integer with
$$ \lfloor x \rfloor \le x < \lfloor x \rfloor + 1 . $$
:::

::: lean def:reals-integer-part
:::

So $\lfloor 2.7 \rfloor = 2$, $\lfloor 5 \rfloor = 5$ and $\lfloor -2.7 \rfloor = -3$. On the number line, $\lfloor x \rfloor$ is the integer at the left end of the unit interval that contains $x$.

The definition needs a proof that such a largest integer exists. The set $K = \{ k \in \mathbb{Z} : k \le x \}$ is bounded above by $x$. It is nonempty: by @thm:reals-archimedean some $m \in \mathbb{N}$ has $m > -x$, and then $-m \in K$. A nonempty set of integers that is bounded above has a largest element; this follows from the well-ordering of $\mathbb{N}$ in F1, Chapter 7. Let $k$ be the largest element of $K$. Then $k \le x$, and $k + 1 \notin K$, so $x < k + 1$. Two integers $k$ and $k'$ with this property satisfy $\lvert k - k' \rvert < 1$, so they are equal.

## Rationals between reals

The rationals have gaps, but they are everywhere in $\mathbb{R}$: each interval of positive length, however short, contains a rational.

::: definition def:reals-dense (Dense set)
A subset $D$ of $\mathbb{R}$ is **dense** in $\mathbb{R}$ if for all real $x < y$ there is a $d \in D$ with $x < d < y$.
:::

::: lean def:reals-dense
:::

::: theorem thm:reals-rationals-dense (Density of the rationals)
The set $\mathbb{Q}$ is dense in $\mathbb{R}$: for all real $x < y$ there is a rational $q$ with $x < q < y$.
:::

::: proof
The idea is a grid of step $1/n$ that is finer than the gap $y - x$. By @cor:reals-one-over-n there is an $n \ge 1$ with $1/n < y - x$, that is $nx + 1 < ny$. Let $m = \lfloor nx \rfloor + 1$. Then $m - 1 \le nx < m$, so
$$ nx < m \le nx + 1 < ny . $$
Divide by $n$: $x < m/n < y$. So $q = m/n$ works.
:::

::: lean thm:reals-rationals-dense
:::

@fig:reals-rational-between draws the proof. The grid points $m/n$ are $1/n$ apart, the gap from $x$ to $y$ is longer than $1/n$, so a grid point cannot jump over it.

::: figure fig:reals-rational-between {fig=n1-rational-between width=1}
A rational between $x = 0.41$ and $y = 0.58$. The gap is $0.17 > 1/6$, so the grid of step $1/6$ has a point in it. The first grid point to the right of $x$ is $m/n = 3/6 = 1/2$.
:::

::: example ex:reals-rational-between (A rational in a short interval)
Let $x = 0.71$ and $y = 0.74$. The gap is $0.03$, and $1/34 \approx 0.0294 < 0.03$, so $n = 34$ works. Then $nx = 24.14$, $m = \lfloor 24.14 \rfloor + 1 = 25$, and $q = 25/34 \approx 0.7353$, which lies between $0.71$ and $0.74$. A smaller denominator may also work (here $3/4$ does not, but $5/7 \approx 0.714$ does); the proof gives one rational, not the simplest one.
:::

Apply the theorem again to $x < q$ and to $q < y$. This gives two more rationals, and so on, so each interval of positive length contains infinitely many rationals. @exr:reals-irrationals-dense shows that the irrationals are dense as well.

::: remark rem:reals-non-archimedean (An ordered field that is not Archimedean)
Let $F$ be the set of fractions $p(t)/q(t)$ of polynomials with real coefficients, $q \neq 0$. Call such a fraction positive when the leading coefficients of $p$ and $q$ have the same sign. With this order, $F$ is an ordered field, and $t - n$ is positive for every $n \in \mathbb{N}$, so $t > n$ for all $n$. In $F$ the natural numbers are bounded above by $t$, and $1/t$ is a positive element smaller than every $1/n$. So $F$ is an ordered field where @thm:reals-archimedean fails, and by the proof above it is not complete. @exr:reals-rational-functions checks the details.
:::

::: check chk:archimedean
1. Find the least $n$ with $1/n < 0.0007$.
2. Compute $\lfloor -0.5 \rfloor$, $\lfloor 7 \rfloor$ and $\lfloor 10/3 \rfloor$.
3. Follow the proof of @thm:reals-rationals-dense for $x = 0.2$ and $y = 0.25$. Which $n$ and $m$ does it give?
:::
