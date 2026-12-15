---
title: Choosing a method
---

The quadratic formula solves every quadratic equation. But it is not always the fastest way. For $x^2 - 9 = 0$, the formula gives $x = \frac{0 \pm \sqrt{36}}{2} = \pm 3$, after some work. The equation $x^2 = 9$ gives the same answer in one line. A good solver first looks at the equation, and then chooses.

## Look before you compute

Here are the questions to ask, in order (@fig:qf-methods).

1. Is $b = 0$? Then the equation is $ax^2 + c = 0$, that is, $x^2 = -\frac{c}{a}$. Take square roots, as in Chapter 2.
2. Is $c = 0$? Then the equation is $ax^2 + bx = 0$, that is, $x(ax + b) = 0$. The roots are $0$ and $-\frac{b}{a}$.
3. Does the left side factor quickly? Then use the zero-product property of Chapter 6.
4. Is $b$ even? Then use the reduced formula of Section 3.
5. In all other cases, use the quadratic formula.

Before you start, also divide by a common factor of $a$, $b$ and $c$, and multiply by $-1$ if $a$ is negative. Smaller numbers make fewer errors.

::: figure fig:qf-methods {fig=s15-qf-methods width=0.9}
A plan for solving $ax^2 + bx + c = 0$. Each question leads either to a fast method or to the next question. The formula at the end works in every case.
:::

::: example ex:qf-choose
Solve each equation with a fast method.

(a) $3x^2 - 27 = 0$. Here $b = 0$. So $x^2 = 9$, and $x = 3$ or $x = -3$.

(b) $5x^2 + 7x = 0$. Here $c = 0$. So $x(5x + 7) = 0$, and $x = 0$ or $x = -\frac{7}{5}$.

(c) $x^2 - x - 12 = 0$. The numbers $-4$ and $3$ have the product $-12$ and the sum $-1$. So $(x - 4)(x + 3) = 0$, and $x = 4$ or $x = -3$.

(d) $x^2 + 10x + 7 = 0$. Here $b = 10$ is even, with $b' = 5$. So $D' = 25 - 7 = 18$, and $x = -5 \pm \sqrt{18} = -5 \pm 3\sqrt{2}$.

(e) $-4x^2 + 10x - 2 = 0$. Divide by $-2$: $2x^2 - 5x + 1 = 0$. Now $D = 25 - 8 = 17$, and $x = \frac{5 \pm \sqrt{17}}{4}$.
:::

In (c) the formula would also work: $D = 1 + 48 = 49$ and $x = \frac{1 \pm 7}{2}$. The two methods agree, as they must. The factoring was faster, because we saw the pair $-4$, $3$ at once.

::: pitfall pit:qf-search-long
A search for a factorization can take long. If no pair of factors appears after a short try, stop and use the formula. The next part of this section shows that the discriminant tells in advance whether the search can succeed.
:::

## When are the roots fractions?

The roots in (c) are whole numbers, and the roots in (d) and (e) have square roots in them. What decides this? For equations with integer coefficients, the answer is the discriminant again.

A number is *rational* if it is a fraction $\frac{p}{q}$ of two integers with $q \ne 0$. A *perfect square* is the square of an integer: $0, 1, 4, 9, 16, \dots$. First we need a fact about square roots. It is @exr:surd-whole-or-surd of Chapter 2, and we give a short proof here.

::: lemma lem:qf-sqrt-rational
Let $n \ge 0$ be an integer. If $\sqrt{n}$ is rational, then $\sqrt{n}$ is an integer, and $n$ is a perfect square.
:::

::: proof
Suppose that $\sqrt{n}$ is rational but not an integer. Among all ways to write $\sqrt{n} = \frac{p}{q}$ with integers $p$ and $q > 0$, choose one with the smallest denominator $q$. Then $p^2 = nq^2$, so $p\sqrt{n} = \frac{p^2}{q} = nq$.

Let $k$ be the integer with $k < \sqrt{n} < k + 1$. Such a $k$ exists, because $\sqrt{n}$ is not an integer. Put $q' = p - kq$. It is an integer, and $q' = q\left(\sqrt{n} - k\right)$, so $0 < q' < q$.

Now $q'\sqrt{n} = p\sqrt{n} - kq\sqrt{n} = nq - kp$. This is an integer; call it $p'$. So $\sqrt{n} = \frac{p'}{q'}$ with the positive denominator $q' < q$. This contradicts the choice of $q$. So $\sqrt{n}$ is an integer $m$, and $n = m^2$ is a perfect square.
:::

For example, $\sqrt{2}$, $\sqrt{17}$ and $\sqrt{18}$ are not rational, because 2, 17 and 18 are not perfect squares. Chapter 2 proved this for $\sqrt{2}$ in another way (@thm:surd-root2).

::: proposition prop:qf-rational-roots (Rational roots)
Let $a$, $b$ and $c$ be integers with $a \ne 0$, and let $D = b^2 - 4ac \ge 0$. Then the roots of $ax^2 + bx + c = 0$ are rational exactly when $D$ is a perfect square.
:::

::: proof
If $D = m^2$ for an integer $m \ge 0$, then $\sqrt{D} = m$, and the roots $\frac{-b \pm m}{2a}$ are fractions of integers. So they are rational.

Conversely, let $r = \frac{-b + \sqrt{D}}{2a}$ be rational. Then $\sqrt{D} = 2ar + b$ is rational, as a product and sum of rational numbers. By @lem:qf-sqrt-rational, $D$ is a perfect square. The same argument works for the other root, with $\sqrt{D} = -(2ar + b)$.
:::

::: example ex:qf-rational
(a) $6x^2 - x - 2 = 0$. $D = 1 + 48 = 49 = 7^2$. The roots are rational: $x = \frac{1 \pm 7}{12}$, so $x = \frac{2}{3}$ or $x = -\frac{1}{2}$.

(b) $2x^2 + 3x - 1 = 0$. $D = 9 + 8 = 17$, not a perfect square. The roots $\frac{-3 \pm \sqrt{17}}{4}$ are not rational.

(c) $x^2 - 6x + 9 = 0$. $D = 0 = 0^2$. The double root 3 is rational.
:::

## The test for factoring

Chapter 5 searched for two whole numbers $m$ and $n$ with $m + n = b$ and $mn = ac$. When they exist, the trinomial splits and factors. The discriminant tells in advance whether the search can succeed.

::: proposition prop:qf-split-test (The discriminant and the split)
Let $a$, $b$ and $c$ be integers with $a \ne 0$. There are integers $m$ and $n$ with $m + n = b$ and $mn = ac$ exactly when $D = b^2 - 4ac$ is a perfect square.
:::

::: proof
Suppose that $m + n = b$ and $mn = ac$. Then
$$ D = b^2 - 4ac = (m + n)^2 - 4mn = m^2 - 2mn + n^2 = (m - n)^2. $$
So $D$ is a perfect square.

Conversely, let $D = d^2$ with an integer $d \ge 0$. The numbers $b^2$ and $d^2 = b^2 - 4ac$ differ by a multiple of 4, so they are both even or both odd. An even number has an even square, and an odd number has an odd square. So $b$ and $d$ are both even or both odd, and $b + d$ and $b - d$ are even. So
$$ m = \frac{b + d}{2} \quad\text{and}\quad n = \frac{b - d}{2} $$
are integers. Their sum is $b$, and their product is $\frac{b^2 - d^2}{4} = \frac{4ac}{4} = ac$.
:::

By @prop:fac-split-converse, every factorization $(px + q)(rx + s)$ with whole numbers gives such a pair. So if $D$ is not a perfect square, the trinomial does not factor with whole numbers. For $2x^2 + 3x - 1$, $D = 17$, and the search of Chapter 5 had to fail. When $D$ is a perfect square, the proof even gives the pair: $m$ and $n$ are $\frac{b \pm \sqrt{D}}{2}$.

::: example ex:qf-split-test
Factor $12x^2 + 7x - 12$.

$D = 49 + 576 = 625 = 25^2$. So the pair exists: $m = \frac{7 + 25}{2} = 16$ and $n = \frac{7 - 25}{2} = -9$. Check: $16 + (-9) = 7$ and $16 \cdot (-9) = -144 = 12 \cdot (-12)$. Split and group:
$$ 12x^2 + 16x - 9x - 12 = 4x(3x + 4) - 3(3x + 4) = (3x + 4)(4x - 3). $$
:::

The list of pairs with the product $-144$ has 15 pairs with a positive first number. The discriminant found the right one at once.

::: pitfall pit:qf-perfect-square-integer
The test is for integer coefficients. The equation $x^2 - \frac{1}{4} = 0$ has $D = 1$ and the rational roots $\pm\frac{1}{2}$. But $x^2 - 2\sqrt{2}\,x + 1 = 0$ has $D = 8 - 4 = 4 = 2^2$, and the roots $\sqrt{2} \pm 1$ are not rational. Before you use the test, make the coefficients integers.
:::

::: check chk:qf-choosing
1. Choose a method and solve: (a) $7x^2 - 28 = 0$ (b) $x^2 - 7x + 10 = 0$ (c) $x^2 - 4x - 1 = 0$ (d) $3x^2 + x - 1 = 0$.
2. Without solving, say which equations have rational roots: (a) $x^2 + x - 6 = 0$ (b) $2x^2 + 5x + 1 = 0$ (c) $4x^2 - 4x - 3 = 0$.
3. Use the discriminant to find the split pair for $10x^2 - 11x - 6$, and factor it.
:::
