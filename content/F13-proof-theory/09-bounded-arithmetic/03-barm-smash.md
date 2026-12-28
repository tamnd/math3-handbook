---
title: The right speed
---

With $+$ and $\cdot$ the values of terms have a length of about a constant times the length of $x$. The function $2^x$ has values whose length is as large as $x$ itself. This section finds the middle: one new operation, whose iterates have as lengths the polynomials in the length of $x$.

## Why is a constant factor not enough?

Think of a program that gets $n$ digits and makes a table with $n$ rows and $n$ columns, as you do in a multiplication by hand. If we want to speak of the whole table as one number, this number has about $n \cdot n$ digits. No term with $+$ and $\cdot$ is so large, and so by the theorem of Parikh the theory $\mathsf{I}\Delta_0$ cannot prove that a table exists for each $x$. We need an operation that multiplies *lengths*.

## Lengths and the new operation

From now on digits are binary digits. For example, 5 is written 101 and 9 is written 1001.

::: definition def:barm-smash (Length and smash) {lean="none: the length is Nat.size in Mathlib, and the operation is not there"}
The *length* $|x|$ of a number $x$ is the number of its binary digits, and $|0| = 0$. The **smash function** is
$$ x \mathbin{\#} y = 2^{|x| \cdot |y|} . $$
:::

So $|x|$ is the least $n$ with $x < 2^n$. The number $2^n$ has $n + 1$ digits, a 1 and $n$ zeros. Hence
$$ |x \mathbin{\#} y| = |x| \cdot |y| + 1 . $$ {#eq:barm-smash-length}

::: example ex:barm-smash (Values)
We have $|5| = 3$ and $|9| = 4$. So $5 \mathbin{\#} 9 = 2^{3 \cdot 4} = 4096$, a number with 13 digits. Only the lengths count, so $4 \mathbin{\#} 15$ is 4096 as well. Two small cases: $x \mathbin{\#} 0 = 2^0 = 1$, and $x \mathbin{\#} 1 = 2^{|x|}$, the smallest power of two that is larger than $x$.

Now apply the operation again and again. For $x = 99999$ we have $|x| = 17$.

| Term | Length for $x = 99999$ | Length for $\lvert x \rvert = n$ |
| --- | --- | --- |
| $x$ | 17 | $n$ |
| $x \cdot x$ | 34 | at most $2n$ |
| $x \mathbin{\#} x$ | 290 | $n^2 + 1$ |
| $x \mathbin{\#} (x \mathbin{\#} x)$ | 4931 | $n^3 + n + 1$ |
| $x \mathbin{\#} (x \mathbin{\#} (x \mathbin{\#} x))$ | 83828 | $n^4 + n^2 + n + 1$ |
| $2^x$ | 100000 | at least $2^{n - 1} + 1$ |
:::

Each new sign $\#$ raises the power of $n$ by one. The next proposition says that we get all polynomials in this way, and nothing longer.

::: proposition prop:barm-growth (Terms and polynomials) {lean="none: planned for the Lean module of this chapter, and not yet done"}

1. For each term $t(\vec{x})$ with the signs $0, S, +, \cdot, \#$ there is a polynomial $p$ with coefficients in $\mathbb{N}$ such that $|t(\vec{x})| \le p(|x_1|, \dots, |x_k|)$ for all $\vec{x}$.
2. For each polynomial $p$ with coefficients in $\mathbb{N}$ there is such a term $t(\vec{x})$ with $p(|x_1|, \dots, |x_k|) < |t(\vec{x})|$ for all $\vec{x}$. So $t(\vec{x})$ is larger than each number that has at most $p(|x_1|, \dots, |x_k|)$ digits.
:::

::: proof

1. We use induction on the term. For 0 take the polynomial 0, and for $x_i$ take $|x_i|$. For the operations we have
$$ |S(x)| \le |x| + 1 , \quad |x + y| \le |x| + |y| + 1 , \quad |x \cdot y| \le |x| + |y| , \quad |x \mathbin{\#} y| = |x| \cdot |y| + 1 . $$
The third inequality holds since $x < 2^{|x|}$ and $y < 2^{|y|}$ give $x \cdot y < 2^{|x| + |y|}$. The first two are similar. If $p$ and $q$ belong to $t$ and $s$, then the polynomials $p + 1$, $p + q + 1$, $p + q$ and $p \cdot q + 1$ belong to $S(t)$, $t + s$, $t \cdot s$ and $t \mathbin{\#} s$. Here we use that polynomials with coefficients in $\mathbb{N}$ do not fall when their arguments grow.

2. A polynomial is made from constants and variables by sums and products, so we use induction on this construction. For a constant $c$ take a numeral with more than $c$ digits. For the variable $|x_i|$ take $x_i + x_i + \bar{1}$, which has $|x_i| + 1$ digits. Now let $p < |t|$ and $q < |s|$. Then $p + 1 \le |t|$ and $q + 1 \le |s|$, and so
$$ p + q < (p + 1) \cdot (q + 1) \le |t| \cdot |s| < |t \mathbin{\#} s| . $$
Also $p \cdot q < (p + 1) \cdot (q + 1)$. So the one term $t \mathbin{\#} s$ is good for the sum and for the product. For the last claim: a number with fewer digits than $t(\vec{x})$ is smaller than $t(\vec{x})$.
:::

For example, take the polynomial $n \cdot n + 3$, with $n = |x|$. The proof gives the term $\bigl( (x + x + 1) \mathbin{\#} (x + x + 1) \bigr) \mathbin{\#} 8$, since 8 has 4 digits. For $x = 5$ its length is $(4 \cdot 4 + 1) \cdot 4 + 1 = 69$, and the polynomial has the value 12. So the proof is generous, and this does no harm.

@fig:barm-smash compares the four lengths of the opening as functions of $n$.

::: figure fig:barm-smash {fig=f13-barm-smash width=0.95}
The length of four numbers, for the largest $x$ with $n$ digits. Both axes have a scale in which each step multiplies by a constant. In this scale a polynomial becomes nearly a straight line, and the length of $2^x$ bends upward and leaves each line behind.
:::

The sign $\#$ was introduced by E. Nelson [@buss1998fragments, Section 1.3.3]. In a theory that has only $+$ and $\cdot$ one can instead add the axiom that the number $x \mathbin{\#} y$ exists for all $x$ and $y$. J. Paris and A. Wilkie worked with an axiom of this kind [@buss1995a]. We take the sign, because then our terms have the right size from the start.

::: check chk:barm-smash

1. Compute $|12|$, $|16|$ and $12 \mathbin{\#} 16$.
2. Is $(x \mathbin{\#} y) \mathbin{\#} z$ equal to $x \mathbin{\#} (y \mathbin{\#} z)$ for all $x, y, z$?
3. Let a theory have the signs $0, S, +, \cdot, \#$ and suppose that the theorem of Parikh holds for it. Can it prove that $2^x$ exists for all $x$?
:::
