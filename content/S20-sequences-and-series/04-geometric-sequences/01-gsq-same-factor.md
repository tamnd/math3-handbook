---
title: "Sequences with the same factor"
---

Look at these four sequences and at the ratios of neighbours, each term divided by the term before it.

| sequence | ratios |
|---|---|
| $3, 6, 12, 24, 48, \dots$ | $2, 2, 2, 2, \dots$ |
| $81, 27, 9, 3, 1, \dots$ | $\frac13, \frac13, \frac13, \frac13, \dots$ |
| $5, -10, 20, -40, \dots$ | $-2, -2, -2, \dots$ |
| $1, 2, 3, 4, 5, \dots$ | $2, \frac32, \frac43, \frac54, \dots$ |

In the first three sequences, each term is the term before times a fixed number: times 2, times $\frac13$, times $-2$. The last row has a fixed step, not a fixed factor. @fig:gsq-factors shows the first two rows.

::: figure fig:gsq-factors {fig=s20-gsq-factors width=0.85}
Two sequences with a fixed factor. (a) $3, 6, 12, 24, 48$: each arrow multiplies by 2. (b) $81, 27, 9, 3, 1$: each arrow multiplies by $\frac13$. The bars show the size of each term.
:::

## The definition

::: definition def:gsq-sequence (Geometric sequence)
A sequence $a_1, a_2, a_3, \dots$ is a **geometric sequence** if $a_1 \ne 0$ and there is a number $r \ne 0$ such that
$$ a_{n+1} = r \cdot a_n \quad \text{for every } n \ge 1. $$
The number $r$ is the **common ratio** of the sequence.
:::

We ask $a_1 \ne 0$ and $r \ne 0$ so that no term is 0. Then we can divide by any term, and $r = \frac{a_{n+1}}{a_n}$ for every $n$.

A geometric sequence is fixed by its first term $a_1$ and its common ratio $r$. S18 called a positive ratio a [[growth-factor|growth factor]]. Here the ratio can also be negative, and then the signs of the terms change at each step.

Chapter 2 tested arithmetic sequences with differences. The test for a geometric sequence uses quotients.

::: proposition prop:gsq-ratio-test (The ratio test)
A sequence of numbers that are not 0 is geometric exactly when the quotient $\frac{a_{n+1}}{a_n}$ is the same number for every $n \ge 1$. This number is the common ratio.
:::

::: proof
If the sequence is geometric with ratio $r$, then $a_{n+1} = r a_n$, and division by $a_n \ne 0$ gives $\frac{a_{n+1}}{a_n} = r$ for every $n$. Conversely, if $\frac{a_{n+1}}{a_n} = r$ for every $n$, then $a_{n+1} = r a_n$ for every $n$. Here $a_1 \ne 0$ by assumption, and $r = \frac{a_2}{a_1} \ne 0$ because $a_2 \ne 0$.
:::

As in Chapter 2, a test with a few terms can only show that a sequence is not geometric. To show that it is geometric, we compute $\frac{a_{n+1}}{a_n}$ with the letter $n$.

::: example ex:gsq-tests (Three tests)
Which of these sequences are geometric?

(a) $a_n = 5 \cdot 3^n$. (b) $a_n = (-1)^n \cdot 4$. (c) $a_n = n \cdot 2^n$.

(a) $\frac{a_{n+1}}{a_n} = \frac{5 \cdot 3^{n+1}}{5 \cdot 3^n} = 3$. It is geometric with $r = 3$ and $a_1 = 15$.

(b) $\frac{a_{n+1}}{a_n} = \frac{(-1)^{n+1} \cdot 4}{(-1)^n \cdot 4} = -1$. The sequence $-4, 4, -4, 4, \dots$ is geometric with $r = -1$.

(c) $\frac{a_{n+1}}{a_n} = \frac{(n + 1) 2^{n+1}}{n \cdot 2^n} = \frac{2(n + 1)}{n}$. This depends on $n$: it is 4 for $n = 1$ and 3 for $n = 2$. So the sequence $2, 8, 24, 64, \dots$ is not geometric.
:::

::: pitfall pit:gsq-ratio-order (Divide by the term before)
The common ratio is $\frac{a_{n+1}}{a_n}$, the later term over the earlier one. For $81, 27, 9, \dots$ the ratio is $\frac{27}{81} = \frac13$, not 3. If you divide the wrong way, the formula of the next section gives $81, 243, 729, \dots$, a sequence that grows instead of one that shrinks.
:::

## Squares inside squares

@fig:gsq-nested shows a square of side 1. Join the midpoints of its sides to get a smaller square, then do the same inside the new square, and so on.

::: figure fig:gsq-nested {fig=s20-gsq-nested width=0.42}
Squares inside squares. Each square joins the midpoints of the sides of the square before it. The areas are $1, \frac12, \frac14, \frac18, \frac1{16}$.
:::

::: example ex:gsq-nested (The areas of the squares)
Show that the areas of the squares form a geometric sequence.

In a square of side $s$, the new side is the hypotenuse of a right triangle with legs $\frac{s}{2}$ and $\frac{s}{2}$. Its length is $\sqrt{\frac{s^2}{4} + \frac{s^2}{4}} = \frac{s}{\sqrt2}$. So the sides form a geometric sequence with ratio $\frac{1}{\sqrt2}$, and the areas $1, \frac12, \frac14, \dots$ one with ratio $\left(\frac{1}{\sqrt2}\right)^2 = \frac12$.
:::

## New sequences from old ones

Chapter 2 showed that sums of arithmetic sequences are arithmetic. For geometric sequences, products take the place of sums.

::: proposition prop:gsq-combine (Products, quotients and multiples)
Let $a_n$ be a geometric sequence with ratio $r$, and let $b_n$ be a geometric sequence with ratio $s$. Let $c \ne 0$ be a number. Then $a_n b_n$ is geometric with ratio $rs$, $\frac{a_n}{b_n}$ is geometric with ratio $\frac{r}{s}$, and $c \, a_n$ is geometric with ratio $r$.
:::

::: proof
No term of $a_n$ or $b_n$ is 0, so no term of the new sequences is 0. For every $n$,
$$ \frac{a_{n+1} b_{n+1}}{a_n b_n} = \frac{a_{n+1}}{a_n} \cdot \frac{b_{n+1}}{b_n} = rs, \qquad \frac{a_{n+1} / b_{n+1}}{a_n / b_n} = \frac{a_{n+1}}{a_n} \cdot \frac{b_n}{b_{n+1}} = \frac{r}{s}, $$
and $\frac{c \, a_{n+1}}{c \, a_n} = r$. By @prop:gsq-ratio-test, the three sequences are geometric.
:::

A sum of two geometric sequences is usually not geometric. The sequences $1, 2, 4, 8, \dots$ and $1, 3, 9, 27, \dots$ add up to $2, 5, 13, 35, \dots$, with the ratios $\frac52$ and $\frac{13}{5}$, which differ.

The constant sequence $7, 7, 7, \dots$ is arithmetic with difference 0 and geometric with ratio 1. In the same way, every constant sequence except $0, 0, 0, \dots$ is both. There are no other examples.

::: proposition prop:gsq-both (Arithmetic and geometric)
A sequence that is both arithmetic and geometric is constant.
:::

::: proof
Let the sequence have common difference $d$ and common ratio $r$. Its first three terms are $a$, $a + d$, $a + 2d$, and also $a$, $ar$, $ar^2$. So $a + d = ar$ and $a + 2d = ar^2$. Then $(a + d)^2 = a^2 r^2 = a \cdot ar^2 = a(a + 2d)$. Expand: $a^2 + 2ad + d^2 = a^2 + 2ad$, so $d^2 = 0$ and $d = 0$. A sequence with common difference 0 is constant.
:::

::: check chk:gsq-same-factor
1. Which of these are geometric? Give $r$ where it exists. (a) $2, 10, 50, 250, \dots$ with $a_n = 2 \cdot 5^{n-1}$; (b) $1, 4, 9, 16, \dots$ with $a_n = n^2$; (c) $a_n = \frac{3}{(-4)^n}$.
2. Write the first five terms of the geometric sequence with $a_1 = 48$ and $r = -\frac12$.
3. A sequence starts $2, 4, 8$. Must its next term be 16? Give another rule that starts with these three terms.
4. Use @prop:gsq-combine: if $a_n$ is geometric with ratio 3, what is the ratio of $a_n^2$? And of $\frac{1}{a_n}$?
:::
