---
title: q-integers and q-factorials
---

Many counts in combinatorics are values of polynomials at $q = 1$. The number $n!$ of permutations of $[n]$ is the value at $q = 1$ of the inversion polynomial of Chapter 3. That polynomial carries more information than $n!$: its coefficients give the number of permutations with each number of inversions. This section names the building blocks of such polynomials.

## q-analogues

A **q-analogue** of a number, a formula or a theorem is a statement about polynomials or power series in a variable $q$ that gives the original at $q = 1$. There is no single rule that produces the $q$-analogue of a given statement. A good $q$-analogue has a meaning of its own: its coefficients count something, or its value at a prime counts objects over a finite field. The $q$-analogues of this chapter have both meanings.

The first example is the $q$-analogue of a whole number.

::: definition def:qan-q-integer (q-integer)
For an integer $n \ge 0$, the **q-integer** $[n]_q$ is the polynomial
$$ [n]_q = 1 + q + q^2 + \dots + q^{n-1} , $$ {#eq:qan-q-integer}
with $[0]_q = 0$.
:::

::: lean def:qan-q-integer
:::

So $[1]_q = 1$, $[2]_q = 1 + q$ and $[3]_q = 1 + q + q^2$. At $q = 1$ each of the $n$ terms is 1, so $[n]_1 = n$. For $q \ne 1$ the sum of the geometric progression gives
$$ [n]_q = \frac{1 - q^n}{1 - q} = \frac{q^n - 1}{q - 1} . $$ {#eq:qan-q-integer-quotient}
The quotient has the form $0/0$ at $q = 1$, and the sum @eq:qan-q-integer has no problem there. That is why we define $[n]_q$ by the sum and use the quotient for $q \ne 1$.

The $q$-integers do not add like integers. The rule $m + n = (m + n)$ becomes
$$ [m + n]_q = [m]_q + q^m [n]_q , $$ {#eq:qan-q-add}
since the first $m$ terms of $[m + n]_q$ form $[m]_q$ and the last $n$ terms are $q^m (1 + q + \dots + q^{n-1})$. We use this rule many times. A product rule holds too: $[mn]_q = [m]_q \, [n]_{q^m}$, by @exr:qan-small-factorials.

At $q = 2$ the quotient @eq:qan-q-integer-quotient is $2^n - 1$, and at a prime $p$ it is $(p^n - 1)/(p - 1)$. @sec:qan-subspaces shows that this is the number of lines through the origin in a space of dimension $n$ over the field of $p$ elements.

## q-factorials

::: definition def:qan-q-factorial (q-factorial)
For an integer $n \ge 0$, the **q-factorial** is the product
$$ [n]_q! = [1]_q \, [2]_q \cdots [n]_q , $$ {#eq:qan-q-factorial}
with $[0]_q! = 1$.
:::

::: lean def:qan-q-factorial
:::

The first values are
$$ [2]_q! = 1 + q, \qquad [3]_q! = (1 + q)(1 + q + q^2) = 1 + 2q + 2q^2 + q^3 , $$
and $[4]_q! = 1 + 3q + 5q^2 + 6q^3 + 5q^4 + 3q^5 + q^6$. At $q = 1$ each factor $[j]_1$ is $j$, so $[n]_1! = n!$. The degree of $[n]_q!$ is $0 + 1 + \dots + (n - 1) = \binom{n}{2}$, and its coefficients add up to $n!$.

These are the polynomials of @thm:pst-inversion-gf. Its product $(1)(1 + q) \cdots (1 + q + \dots + q^{n-1})$ is $[n]_q!$ by definition, so
$$ [n]_q! = \sum_{w \in S_n} q^{\operatorname{inv}(w)} . $$ {#eq:qan-factorial-inversions}
The coefficient of $q^i$ in $[n]_q!$ is the number of permutations of $[n]$ with $i$ inversions. For $n = 4$ the coefficients $1, 3, 5, 6, 5, 3, 1$ are the sizes of the rows of @fig:pst-opening. The factorial counts orderings, and the $q$-factorial counts orderings by their number of inversions.

The quotient form @eq:qan-q-integer-quotient gives a second formula for $q \ne 1$:
$$ [n]_q! = \frac{(1 - q)(1 - q^2) \cdots (1 - q^n)}{(1 - q)^n} . $$ {#eq:qan-factorial-quotient}
The numerator appears in the generating functions of partitions of D1 Chapter 7. @sec:qan-binomial-theorem uses this link.

## The value at q = 1

Each $q$-analogue in this chapter is a polynomial in $q$ with integer coefficients. Its value at $q = 1$ is the sum of its coefficients. So a statement that the coefficients count a family of objects by some weight gives, at $q = 1$, a statement that the whole family has a given size. You can see each theorem of the chapter as a refinement of a classical count: the classical count adds up the coefficients, and the $q$-analogue keeps them apart.

The value at $q = 1$ of a quotient needs care. The formula $[n]_q! / [k]_q!$ is a polynomial in $q$, the product $[k + 1]_q \cdots [n]_q$, and its value at $q = 1$ is $n!/k!$. But the expression @eq:qan-factorial-quotient is $0/0$ at $q = 1$. We always work with the polynomial and put $q = 1$ into it, never into a quotient of two polynomials that both vanish at $q = 1$.

::: check chk:qan-integers
1. Expand $[5]_q!$ and check that its coefficients add up to $120$.
2. Check @eq:qan-q-add for $m = 2$ and $n = 3$.
3. Compute $[3]_q$ at $q = 2$, $3$ and $5$.
:::
