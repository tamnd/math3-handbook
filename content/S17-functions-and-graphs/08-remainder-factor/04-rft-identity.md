---
title: Equal polynomials
---

In S15, Chapter 3 we asked a question. Two polynomials in standard form with the same coefficients have the same value at every number. If two polynomials have the same value at every number, do they have the same coefficients? S15 proved this for linear polynomials, and for quadratics with the help of Chapter 6 (@exr:poly-equal-quadratic). It stated that the answer is yes for all polynomials, but it did not prove the general case. Now we can prove it, and we need much less: equal values at a few numbers are enough.

## The identity theorem

::: theorem thm:rft-identity (Polynomials that agree at enough numbers)
Let $p$ and $q$ be polynomials, each 0 or of a degree at most $n$. Suppose that $p(a) = q(a)$ for $n + 1$ different numbers $a$. Then $p$ and $q$ have the same coefficients. In particular, two polynomials with the same value at every number have the same coefficients.
:::

::: proof
Let $d = p - q$. By @prop:poly-degree-sum, $d$ is 0 or has a degree at most $n$. At each of the $n + 1$ numbers $a$ we have $d(a) = p(a) - q(a) = 0$. So $d$ has $n + 1$ different roots, more than $n$. By @cor:rft-zero, $d$ is the zero polynomial. So each coefficient of $p$ minus the matching coefficient of $q$ is 0, and the coefficients are equal.

For the last sentence, let $n$ be the larger of the degrees, or 0 if both are 0. Equal values at every number give equal values at $n + 1$ different numbers, such as $0, 1, \ldots, n$.
:::

An equation such as $(x + 1)^2 = x^2 + 2x + 1$, true for every number $x$, is an *identity*. The theorem says that an identity between polynomials is the same thing as equal coefficients. So there is only one standard form of a polynomial: we cannot write the same function with two different lists of coefficients.

The number $n + 1$ cannot be smaller. Two polynomials of degree at most $n$ can agree at $n$ numbers and still be different.

::: example ex:rft-agree
This is a non-example. The polynomials $x^3$ and $x$ have the same values at $-1$, 0 and 1 (@fig:rft-agree). They have different coefficients. There is no contradiction: they have the degree at most 3, so the theorem needs four numbers, and at the fourth number 2 we get $8 \ne 2$. In the same way, $x^2$ and $3x - 2$ agree at 1 and 2, and they are different polynomials of degree at most 2.
:::

::: figure fig:rft-agree {fig=s17-rft-agree width=0.8}
The graphs of $y = x^3$ and $y = x$. They meet at three points, over $-1$, 0 and 1, and nowhere else. Two polynomials of degree at most 3 that agree at three numbers can be different.
:::

## Comparing coefficients

The theorem gives a method to find unknown numbers. Suppose that we want to write a polynomial in a given shape with unknown coefficients. We expand the shape, and the identity theorem says that the coefficients of each power of $x$ must agree. This gives one equation for each power.

::: definition def:rft-undetermined (The method of undetermined coefficients)
The **method of undetermined coefficients** finds unknown numbers in an identity between polynomials. Write both sides in standard form, and set the coefficients of each power of $x$ equal. Instead of a coefficient, we can also compare the values at chosen numbers.
:::

Both forms of the method rest on @thm:rft-identity. Equal coefficients give the same polynomial. Equal values at enough numbers also give the same polynomial.

::: example ex:rft-shift-form
Write $x^2 + 5x + 7$ in powers of $x + 1$, that is, as $a(x + 1)^2 + b(x + 1) + c$. Expand:
$$ a(x + 1)^2 + b(x + 1) + c = a\,x^2 + (2a + b)\,x + (a + b + c). $$
The coefficients must be those of $x^2 + 5x + 7$, so
$$ a = 1, \qquad 2a + b = 5, \qquad a + b + c = 7. $$
So $a = 1$, $b = 3$ and $c = 3$, and $x^2 + 5x + 7 = (x + 1)^2 + 3(x + 1) + 3$.
:::

A comparison of values is often faster. Here $x = -1$ makes two terms 0 and gives $c = (-1)^2 + 5(-1) + 7 = 3$ at once.

::: example ex:rft-partial
Find numbers $A$ and $B$ with
$$ \frac{1}{x(x + 1)} = \frac{A}{x} + \frac{B}{x + 1} \quad \text{for all } x \ne 0, -1. $$
Multiply by $x(x + 1)$: we need $1 = A(x + 1) + Bx$ for all $x \ne 0, -1$. Both sides are 0 or of a degree at most 1, and they agree at many numbers, so by @thm:rft-identity they are the same polynomial. Now they agree at every number, also at 0 and $-1$. At $x = 0$ we get $1 = A$. At $x = -1$ we get $1 = -B$, so $B = -1$. So
$$ \frac{1}{x(x + 1)} = \frac{1}{x} - \frac{1}{x + 1}. $$
:::

The step "now they agree at every number" needs the theorem. The equation $1 = A(x + 1) + Bx$ was true only for $x \ne 0, -1$ at the start. Without the identity theorem, we could not put $x = 0$ into it.

This form is useful for sums. For example,
$$ \frac{1}{1 \cdot 2} + \frac{1}{2 \cdot 3} + \cdots + \frac{1}{99 \cdot 100} = \left(1 - \frac{1}{2}\right) + \left(\frac{1}{2} - \frac{1}{3}\right) + \cdots + \left(\frac{1}{99} - \frac{1}{100}\right) = 1 - \frac{1}{100}. $$
All middle terms cancel, and the sum is $\frac{99}{100}$.

::: example ex:rft-cubic-form
Find numbers $a$, $b$, $c$ and $d$ with $x^3 = a(x - 1)^3 + b(x - 1)^2 + c(x - 1) + d$. Put $t = x - 1$, so $x = t + 1$:
$$ (t + 1)^3 = t^3 + 3t^2 + 3t + 1. $$
Both sides are polynomials in $t$, and the identity theorem gives $a = 1$, $b = 3$, $c = 3$ and $d = 1$. Check at $x = 2$: $1 + 3 + 3 + 1 = 8 = 2^3$.
:::

## Identities and equations

An identity is true at every number, and an equation is true at some numbers. The method compares coefficients only for an identity.

::: pitfall pit:rft-compare
The equation $x^2 = 3x - 2$ is true for $x = 1$ and $x = 2$. Do not compare coefficients here: $1 = 0$ for $x^2$ is false, but the equation still has roots. Compare coefficients only when the two sides must agree at every number, or at more numbers than the degree.
:::

::: check chk:rft-identity
1. Find $a$, $b$ and $c$ with $a(x - 2)^2 + b(x - 2) + c = x^2 - x + 1$ for every $x$.
2. Two polynomials of degree at most 4 agree at 0, 1, 2, 3 and 4. Are they equal? What if they agree only at 0, 1, 2 and 3?
3. Find $A$ and $B$ with $\frac{3}{x(x + 3)} = \frac{A}{x} + \frac{B}{x + 3}$.
:::
