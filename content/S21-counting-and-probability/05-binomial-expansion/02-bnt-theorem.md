---
title: "The binomial theorem"
---

A sum of two terms, such as $a + b$, $x + 2$ or $2x - 3$, is called a binomial. This section gives all the terms of a power of a binomial at once.

## The statement

By @prop:bnt-strings, the coefficient of $a^{n-k} b^k$ in $(a + b)^n$ is the number of strings of length $n$ with exactly $k$ letters b. Such a string is fixed when we know which $k$ of the $n$ places hold a letter b, and Chapter 3 counts these choices: there are $\binom{n}{k}$ of them.

::: theorem thm:bnt-binomial (The binomial theorem)
For every whole number $n \ge 0$ and all numbers $a$ and $b$,
$$ (a + b)^n = \sum_{k=0}^{n} \binom{n}{k} a^{n-k} b^k = a^n + \binom{n}{1} a^{n-1} b + \binom{n}{2} a^{n-2} b^2 + \dots + \binom{n}{n-1} a b^{n-1} + b^n. $$
:::

This statement is the **binomial theorem**. The sum has $n + 1$ terms. As $k$ goes from 0 to $n$, the power of $a$ goes down from $n$ to 0 and the power of $b$ goes up from 0 to $n$. In each term the two powers add up to $n$. The coefficients are row $n$ of Pascal's triangle. Here $a^0 = b^0 = 1$, also when $a$ or $b$ is 0.

::: proof
For $n = 0$ both sides are 1. Let $n \ge 1$. By @prop:bnt-strings, the coefficient of $a^{n-k} b^k$ is the number of strings of length $n$ with exactly $k$ letters b. To make such a string, choose the $k$ places of the letters b among the $n$ places, and put the letter a in the other places. Each choice of $k$ places gives exactly one string, and different choices give different strings. So there are $\binom{n}{k}$ such strings, and the coefficient is $\binom{n}{k}$.
:::

## A second proof, by induction

The first proof counts. The second proof uses only Pascal's rule (@thm:pas-rule) and the induction of S20. It explains why the coefficients of each power come from the coefficients of the power before, as in the rows of Pascal's triangle.

::: proof
We prove the statement by induction on $n$. For $n = 0$ both sides are 1.

Suppose that the statement is true for some $n \ge 0$. Then
$$ (a + b)^{n+1} = a(a + b)^n + b(a + b)^n = \sum_{k=0}^{n} \binom{n}{k} a^{n+1-k} b^k + \sum_{k=0}^{n} \binom{n}{k} a^{n-k} b^{k+1}. $$
In the second sum, write $j$ for $k + 1$. Then it is $\sum_{j=1}^{n+1} \binom{n}{j-1} a^{n+1-j} b^j$. Now collect the terms with $a^{n+1-j} b^j$:

- for $j = 0$, only the first sum gives a term, with the coefficient $\binom{n}{0} = 1 = \binom{n+1}{0}$;
- for $1 \le j \le n$, both sums give a term, and the coefficient is $\binom{n}{j} + \binom{n}{j-1} = \binom{n+1}{j}$ by Pascal's rule;
- for $j = n + 1$, only the second sum gives a term, with the coefficient $\binom{n}{n} = 1 = \binom{n+1}{n+1}$.

So $(a + b)^{n+1} = \sum_{j=0}^{n+1} \binom{n+1}{j} a^{n+1-j} b^j$, which is the statement for $n + 1$. By induction, the statement is true for every $n \ge 0$.
:::

## Using the theorem

::: example ex:bnt-x-plus-two (Expand $(x + 2)^5$)
Row 5 of Pascal's triangle is 1, 5, 10, 10, 5, 1. Put $a = x$ and $b = 2$:
$$ (x + 2)^5 = x^5 + 5 \cdot 2x^4 + 10 \cdot 4x^3 + 10 \cdot 8x^2 + 5 \cdot 16x + 32 = x^5 + 10x^4 + 40x^3 + 80x^2 + 80x + 32. $$
To test the result, put $x = 1$. The left side is $3^5 = 243$, and the right side is $1 + 10 + 40 + 80 + 80 + 32 = 243$.
:::

When the binomial has a minus sign, put the sign into $b$. Then the powers of a negative $b$ change sign: the terms with an odd $k$ are negative.

::: example ex:bnt-minus (Expand $(2x - 3)^4$)
Put $a = 2x$ and $b = -3$, and use row 4, which is 1, 4, 6, 4, 1:
$$ (2x - 3)^4 = (2x)^4 + 4(2x)^3(-3) + 6(2x)^2(-3)^2 + 4(2x)(-3)^3 + (-3)^4 = 16x^4 - 96x^3 + 216x^2 - 216x + 81. $$
Test with $x = 1$: the left side is $(-1)^4 = 1$, and the right side is $16 - 96 + 216 - 216 + 81 = 1$.
:::

Two special cases are used so often that we write them out.

::: corollary cor:bnt-special (Two special cases)
For every whole number $n \ge 0$ and all numbers $a$, $b$ and $x$,
$$ (1 + x)^n = \sum_{k=0}^{n} \binom{n}{k} x^k \quad \text{and} \quad (a - b)^n = \sum_{k=0}^{n} (-1)^k \binom{n}{k} a^{n-k} b^k. $$
:::

::: proof
Put $a = 1$ and $b = x$ in @thm:bnt-binomial, and use $1^{n-k} = 1$. For the second formula, put $-b$ in place of $b$, and use $(-b)^k = (-1)^k b^k$.
:::

::: pitfall pit:bnt-whole-power (Raise the whole term to the power)
In $(2x - 3)^4$ the term with $k = 1$ is $4(2x)^3(-3)$, and $(2x)^3 = 8x^3$, not $2x^3$. Also $(-3)^3 = -27$, not 27 and not $-9$. Put each part of the binomial in brackets, with its number and its sign, before you raise it to a power. Then test the whole expansion with $x = 1$.
:::

::: check chk:bnt-theorem
1. Expand $(x + 1)^6$ with row 6 of Pascal's triangle.
2. Expand $(x - 2)^3$ and $(3 + y)^4$.
3. In the induction proof, which two terms of $(a + b)^3$ add up to the term $6a^2 b^2$ of $(a + b)^4$?
4. Test your answer to question 2 with $x = 1$ and $y = 1$.
:::
