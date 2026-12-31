---
title: "The ends of the graph"
---

Far from the origin, the graph of a polynomial looks like the graph of its leading term. In this section we make this precise. We find a number beyond which the other terms cannot change the sign, and we read the two ends of the graph from the degree and the sign of the leading coefficient.

## Large inputs

Take $p(x) = x^3 - 4x^2 + x + 6$. For $x = 10$ the terms are $1000$, $-400$, $10$ and $6$. For $x = 100$ they are $1\,000\,000$, $-40\,000$, $100$ and $6$. The cube wins: the sum divided by the cube is $0.616$ for $x = 10$ and about $0.96$ for $x = 100$, and it comes closer to 1 as $x$ grows. The next lemma says by how much the leading term wins.

::: lemma lem:pgr-tail (The leading term wins)
Let $p(x) = a_n x^n + a_{n - 1} x^{n - 1} + \dots + a_1 x + a_0$ with $n \ge 1$ and $a_n \ne 0$. Let $C$ be the largest of the numbers $\left|\frac{a_k}{a_n}\right|$ for $k = 0, 1, \dots, n - 1$, and let $R$ be the larger of 1 and $2nC$. Then for every $x$ with $|x| \ge R$,
$$ p(x) = a_n x^n \big(1 + r(x)\big) \quad \text{with} \quad |r(x)| \le \tfrac12. $$
So $p(x)$ has the sign of $a_n x^n$, and $|p(x)| \ge \frac12 |a_n| \, |x|^n$.
:::

::: proof
Let $|x| \ge R$. Then $x \ne 0$, and we can take out the factor $a_n x^n$:
$$ p(x) = a_n x^n \left(1 + \frac{a_{n - 1}}{a_n} \cdot \frac1x + \frac{a_{n - 2}}{a_n} \cdot \frac1{x^2} + \dots + \frac{a_0}{a_n} \cdot \frac1{x^n}\right). $$
Call the sum after the 1 by the name $r(x)$. It has $n$ terms of the form $\frac{a_k}{a_n} \cdot \frac{1}{x^{n - k}}$ with $n - k \ge 1$. Since $|x| \ge 1$, we have $|x|^{n - k} \ge |x|$, so each term has absolute value at most $\frac{C}{|x|}$. By the triangle inequality, $|r(x)| \le \frac{nC}{|x|}$. Since $|x| \ge 2nC$, this is at most $\frac12$. Then $1 + r(x)$ lies between $\frac12$ and $\frac32$. It is positive, so $p(x)$ has the sign of $a_n x^n$, and $|p(x)| = |a_n x^n| \, |1 + r(x)| \ge \frac12 |a_n| \, |x|^n$.
:::

For $p(x) = x^3 - 4x^2 + x + 6$ we get $C = 6$ and $R = 2 \cdot 3 \cdot 6 = 36$. The bound is generous: $p$ is positive already for $x > 3$. But it works for every polynomial, and it needs no picture.

## End behaviour

We say that $p(x)$ tends to infinity as $x$ tends to infinity when $p(x)$ becomes larger than any given number for all large enough $x$. In symbols, $p(x) \to \infty$ as $x \to \infty$. In the same way $p(x) \to -\infty$ means that $p(x)$ becomes smaller than any given negative number.

::: definition def:pgr-end-behaviour (End behaviour)
The end behaviour of a function $f$ describes its values for large positive $x$ and for large negative $x$. For a polynomial it says, at each end, whether $f(x) \to \infty$ or $f(x) \to -\infty$.
:::

The **end behaviour** is a statement about the two ends of the graph: at the right end the graph goes up or down, and at the left end it goes up or down.

::: theorem thm:pgr-ends (The ends of a polynomial)
Let $p$ have degree $n \ge 1$ and the leading coefficient $a_n$.

1. If $a_n > 0$, then $p(x) \to \infty$ as $x \to \infty$. If $a_n < 0$, then $p(x) \to -\infty$ as $x \to \infty$.
2. If $n$ is even, the left end goes the same way as the right end. If $n$ is odd, the left end goes the opposite way.
:::

::: proof
Let $R$ be the number of @lem:pgr-tail. For $x \ge R$ the number $x^n$ is positive, so $p(x)$ has the sign of $a_n$. Also $|p(x)| \ge \frac12 |a_n| x^n \ge \frac12 |a_n| x$, since $x \ge 1$. Given any number $M > 0$, this is larger than $M$ for every $x$ larger than both $R$ and $\frac{2M}{|a_n|}$. This proves part 1.

For $x \le -R$, the sign of $x^n$ is $+$ for even $n$ and $-$ for odd $n$. So $p(x)$ has the sign of $a_n$ for even $n$, and the opposite sign for odd $n$. The bound $|p(x)| \ge \frac12 |a_n| \, |x|$ again makes $|p(x)|$ as large as we like. This proves part 2.
:::

@fig:pgr-ends shows the four cases. A polynomial of odd degree goes up at one end and down at the other. A polynomial of even degree goes the same way at both ends.

::: figure fig:pgr-ends {fig=s17-pgr-ends width=1}
The four kinds of end behaviour. (a) Even degree, positive leading coefficient: up at both ends. (b) Even degree, negative leading coefficient: down at both ends. (c) Odd degree, positive leading coefficient: down at the left, up at the right. (d) Odd degree, negative leading coefficient: up at the left, down at the right.
:::

::: corollary cor:pgr-odd-root (Odd degree gives a sign change)
A polynomial of odd degree takes a positive value and a negative value.
:::

::: proof
By @thm:pgr-ends, the values at the two ends have opposite signs for large $|x|$.
:::

In Section 3 we see that a sign change gives a root. So every polynomial of odd degree has a real root. A polynomial of even degree need not have one: $x^2 + 1$ has none.

## Leading terms of products

Often a polynomial comes as a product of factors. We do not need to expand it to find its end behaviour.

::: proposition prop:pgr-leading-product (The leading term of a product)
The leading term of a product of nonzero polynomials is the product of their leading terms.
:::

::: proof
Let $p = a x^m + (\text{lower terms})$ and $q = b x^k + (\text{lower terms})$ with $a \ne 0$ and $b \ne 0$. When we multiply out, the term $ab x^{m + k}$ comes from the two leading terms. Every other product of a term of $p$ and a term of $q$ has a degree less than $m + k$. Since $ab \ne 0$, the leading term of $pq$ is $ab x^{m + k}$. For more factors, use this step again and again.
:::

::: example ex:pgr-ends-examples (Reading the ends)
(a) $p(x) = -2x^3 + x^2 + 5$. The degree is 3 and $a_3 = -2 < 0$. So $p(x) \to -\infty$ as $x \to \infty$ and $p(x) \to \infty$ as $x \to -\infty$: up at the left, down at the right.

(b) $q(x) = (1 - x)(x + 2)^2$. The leading terms of the factors are $-x$ and $x^2$, so the leading term of $q$ is $-x^3$. The ends are as in (a).

(c) $r(x) = x^2(3 - x)(2x - 1)^3$. The leading term is $x^2 \cdot (-x) \cdot (2x)^3 = -8x^6$. The degree is even and the leading coefficient negative: down at both ends.
:::

## The view from far away

@fig:pgr-zoom shows $p(x) = x^3 - 4x^2 + x + 6 = (x + 1)(x - 2)(x - 3)$ and the cube $y = x^3$ in two windows. Near the origin they differ much: $p$ has three roots and two turns. In a much larger window, the two graphs almost agree. @lem:pgr-tail gives the reason: there $p(x)$ lies between $\frac12 x^3$ and $\frac32 x^3$, and in fact much closer to $x^3$.

::: figure fig:pgr-zoom {fig=s17-pgr-zoom width=1}
(a) Near the origin, $y = (x + 1)(x - 2)(x - 3)$ (solid) and $y = x^3$ (dashed) look different. (b) In the window from $-40$ to $40$, with the values in thousands, the two graphs are almost the same curve.
:::

::: pitfall pit:pgr-ends-middle (The ends do not tell the middle)
The end behaviour says nothing about the middle of the graph. The polynomials $x^4$ and $x^4 - 10x^2 + 9 = (x^2 - 1)(x^2 - 9)$ have the same ends: up at both ends. The first one has one root, at 0. The second one has four roots, $\pm 1$ and $\pm 3$, and it dips below the $x$-axis twice. To draw the middle we need the roots, and the next sections.
:::

::: check chk:pgr-ends
1. Give the end behaviour of $5 - 3x + x^4$, of $7x - 2x^5$ and of $(2 - x)^3 (x + 1)$.
2. For $p(x) = 2x^3 - 6x^2 + 4$, find the numbers $C$ and $R$ of @lem:pgr-tail. What does the lemma say about the sign of $p(-7)$?
3. A polynomial goes up at both ends. Can its degree be 5? Can it have no real root? Give an example or a reason.
:::
