---
title: Zero and negative exponents
---

Look at the powers of 2 in a row, from right to left: $16, 8, 4, 2$. Each step to the left divides by 2. If we go on with the same rule, the next numbers are $1, \frac{1}{2}, \frac{1}{4}, \frac{1}{8}$. The exponents go down by 1 at each step: $4, 3, 2, 1$, and then $0, -1, -2, -3$ (@fig:exp-ladder). So the pattern suggests $2^0 = 1$, $2^{-1} = \frac{1}{2}$, $2^{-2} = \frac{1}{4}$ and $2^{-3} = \frac{1}{8}$.

::: figure fig:exp-ladder {fig=s15-exp-ladder width=1}
The powers of 2 from $2^{-3}$ to $2^4$. Each step to the right multiplies by 2 and adds 1 to the exponent. Each step to the left divides by 2 and takes 1 from the exponent. The step from $2^1$ to $2^0$ gives $2 \div 2 = 1$.
:::

But a pattern is not a proof. @def:exp-power does not give any meaning to $2^0$ or $2^{-3}$: we cannot multiply 0 factors, or $-3$ factors. So we are free to choose a meaning. We choose it so that the [[laws-of-exponents|laws of exponents]] stay true.

## Why $a^0$ must be 1

Suppose that $a \ne 0$, and that the product law $a^m a^n = a^{m+n}$ is to hold for $n = 0$ too. Then $a^1 \cdot a^0 = a^{1+0} = a^1$, so $a \cdot a^0 = a$. Divide both sides by $a$, which is allowed because $a \ne 0$. We get $a^0 = 1$. So there is only one choice that keeps the product law.

::: definition def:exp-zero (Zero exponent)
For each number $a \ne 0$, the power with the **zero exponent** is
$$ a^0 = 1. $$
:::

So $5^0 = 1$, $(-3)^0 = 1$ and $\left(\frac{2}{7}\right)^0 = 1$. The base must be different from 0; the expression $0^0$ is discussed in @rem:exp-zero-zero.

## Why $a^{-n}$ must be $\frac{1}{a^n}$

Again let $a \ne 0$, and let $n \ge 1$ be a whole number. If the product law is to hold for the exponents $n$ and $-n$, then $a^n \cdot a^{-n} = a^{n + (-n)} = a^0 = 1$. Divide by $a^n$, which is not 0. We get $a^{-n} = \frac{1}{a^n}$. Again there is only one choice.

::: definition def:exp-negative (Negative exponent)
Let $a \ne 0$ and let $n \ge 1$ be a whole number. The power with the **negative exponent** $-n$ is
$$ a^{-n} = \frac{1}{a^n}. $$
:::

So a negative exponent stands for the reciprocal of a power. The two rows of @fig:exp-halving show the same numbers as areas: a unit square halved once, twice and three times.

::: figure fig:exp-halving {fig=s15-exp-halving width=0.95}
A unit square halved again and again. The shaded parts have the areas $2^{-1} = \frac{1}{2}$, $2^{-2} = \frac{1}{4}$ and $2^{-3} = \frac{1}{8}$. The same thing happens to the top face of the folded paper in @fig:exp-opening.
:::

::: example ex:exp-negative
(a) $2^{-3} = \frac{1}{2^3} = \frac{1}{8}$.

(b) $10^{-2} = \frac{1}{100} = 0.01$.

(c) $(-4)^{-1} = \frac{1}{-4} = -\frac{1}{4}$.

(d) $\left(\frac{2}{3}\right)^{-2} = \frac{1}{\left(\frac{2}{3}\right)^2} = \frac{1}{\frac{4}{9}} = \frac{9}{4}$.

(e) $\frac{1}{x^{-5}} = \frac{1}{\frac{1}{x^5}} = x^5$ for $x \ne 0$.
:::

Part (d) shows a short cut: a fraction to a negative exponent is its reciprocal to the positive exponent, $\left(\frac{a}{b}\right)^{-n} = \left(\frac{b}{a}\right)^n$ for $a, b \ne 0$. Part (e) shows that a factor with a negative exponent can move from the denominator to the numerator, and the sign of the exponent changes.

::: pitfall pit:exp-negative-sign (Is $2^{-3}$ a negative number?)
No. The minus sign is in the exponent, not in front of the number. $2^{-3} = \frac{1}{8}$ is positive, and it is not $-8$ or $-6$. A positive base gives a positive power for every exponent.
:::

::: remark rem:exp-zero-zero (The powers of 0)
For $n \ge 1$, $0^n = 0$. But $0^{-1}$ would be $\frac{1}{0}$, which has no meaning, so 0 has no negative powers. For $0^0$, the argument above does not work: from $0 \cdot 0^0 = 0$ we cannot find $0^0$, since we cannot divide by 0. In this book we do not use $0^0$. Later books sometimes agree that $0^0 = 1$, because it keeps some formulas short. This agreement is a choice, not a fact that we prove.
:::

## The laws for all integer exponents

The definitions were chosen to keep the product law in two special cases. Now we prove that all five laws hold for all integer exponents. Recall that the integers are the numbers $\ldots, -2, -1, 0, 1, 2, \ldots$ (S10, Chapter 1).

First a small fact that we use in each case.

::: lemma lem:exp-reciprocal (The reciprocal of a power)
Let $a \ne 0$. Then $a^{-k} = \frac{1}{a^k}$ for every integer $k$.
:::

::: proof
There are three cases. If $k \ge 1$, this is @def:exp-negative. If $k = 0$, both sides are 1, by @def:exp-zero. If $k \le -1$, put $j = -k$, so $j \ge 1$. By @def:exp-negative, $a^{k} = a^{-j} = \frac{1}{a^j}$. So $a^j = \frac{1}{a^k}$, and $a^{-k} = a^{j} = \frac{1}{a^k}$.
:::

::: theorem thm:exp-laws-integers (The laws of exponents for integer exponents)
Let $a \ne 0$ and $b \ne 0$, and let $m$ and $n$ be integers. Then
$$ a^m a^n = a^{m+n}, \qquad \frac{a^m}{a^n} = a^{m-n}, \qquad \left(a^m\right)^n = a^{mn}, \qquad (ab)^n = a^n b^n, \qquad \left(\frac{a}{b}\right)^n = \frac{a^n}{b^n}. $$
:::

::: proof
We prove the laws one by one.

The product law. If $m \ge 1$ and $n \ge 1$, this is @prop:exp-product. If one of the exponents is 0, say $n = 0$, then $a^m a^0 = a^m \cdot 1 = a^m = a^{m+0}$. If both are negative, put $m = -p$ and $n = -q$ with $p, q \ge 1$. Then
$$ a^m a^n = \frac{1}{a^p} \cdot \frac{1}{a^q} = \frac{1}{a^p a^q} = \frac{1}{a^{p+q}} = a^{-(p+q)} = a^{m+n}. $$
The last case is one positive and one negative exponent, say $m = p \ge 1$ and $n = -q$ with $q \ge 1$. Then $a^m a^n = \frac{a^p}{a^q}$. If $p > q$, this is $a^{p-q}$ by @prop:exp-quotient. If $p = q$, it is $1 = a^0$. If $p < q$, then $\frac{a^q}{a^p} = a^{q-p}$ by @prop:exp-quotient, so $\frac{a^p}{a^q} = \frac{1}{a^{q-p}}$, and this is $a^{p-q}$ by @def:exp-negative. In each case we get $a^{p-q} = a^{m+n}$.

The quotient law. By @lem:exp-reciprocal, $\frac{1}{a^n} = a^{-n}$. So $\frac{a^m}{a^n} = a^m a^{-n} = a^{m + (-n)} = a^{m-n}$, by the product law.

The power of a power. If $n \ge 1$, then $\left(a^m\right)^n$ is a product of $n$ factors $a^m$, so by the product law (used $n - 1$ times) it is $a^{m + m + \ldots + m} = a^{mn}$. If $n = 0$, both sides are 1. If $n = -q$ with $q \ge 1$, then $\left(a^m\right)^{-q} = \frac{1}{\left(a^m\right)^q} = \frac{1}{a^{mq}} = a^{-mq} = a^{mn}$, by @lem:exp-reciprocal.

The power of a product. For $n \ge 1$ this is @prop:exp-product-base, and for $n = 0$ both sides are 1. For $n = -q$ with $q \ge 1$, $(ab)^{-q} = \frac{1}{(ab)^q} = \frac{1}{a^q b^q} = \frac{1}{a^q} \cdot \frac{1}{b^q} = a^{-q} b^{-q}$.

The power of a quotient. Write $\frac{a}{b} = a \cdot b^{-1}$. By the power of a product and the power of a power, $\left(a b^{-1}\right)^n = a^n \left(b^{-1}\right)^n = a^n b^{-n} = \frac{a^n}{b^n}$.
:::

The theorem has a useful consequence. In @prop:exp-quotient we needed $m > n$. Now this condition is gone: $\frac{a^3}{a^5} = a^{-2} = \frac{1}{a^2}$, and $\frac{a^4}{a^4} = a^0 = 1$. Both results agree with what we get when we cancel factors.

::: example ex:exp-integer-laws
Simplify, for $x, y \ne 0$, and write the result with positive exponents only.

(a) $x^{-3} \cdot x^5 = x^{2}$.

(b) $\left(x^{-2}\right)^3 = x^{-6} = \frac{1}{x^6}$.

(c) $\frac{x^2 y^{-1}}{x^{-3} y^2} = x^{2 - (-3)} y^{-1 - 2} = x^5 y^{-3} = \frac{x^5}{y^3}$.

(d) $\left(\frac{2x^{-1}}{y^2}\right)^{-2} = \frac{2^{-2} x^{2}}{y^{-4}} = \frac{x^2 y^4}{4}$.
:::

::: example ex:exp-compute-integer
Compute $\frac{6^{-2} \cdot 4^3}{2^5 \cdot 3^{-3}}$ without a calculator. Write each base as a product of primes: $6^{-2} = 2^{-2} 3^{-2}$ and $4^3 = \left(2^2\right)^3 = 2^6$. Then the expression is
$$ \frac{2^{-2} \cdot 3^{-2} \cdot 2^6}{2^5 \cdot 3^{-3}} = 2^{-2 + 6 - 5} \cdot 3^{-2 - (-3)} = 2^{-1} \cdot 3^{1} = \frac{3}{2}. $$
:::

::: check chk:exp-zero-negative
1. Compute $7^0$, $3^{-2}$, $(-2)^{-3}$ and $\left(\frac{1}{5}\right)^{-2}$.
2. Write with positive exponents only: $a^{-4} b^{2}$ and $\frac{1}{c^{-3}}$ (with $a, b, c \ne 0$).
3. Simplify $\frac{x^{-2} \cdot x^{7}}{x^{3}}$ for $x \ne 0$.
4. A student says: "$2^0 = 0$, because 0 factors give nothing." What would you answer?
:::
