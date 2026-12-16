---
title: "The binomial theorem"
---

Compute $11^2 = 121$, $11^3 = 1331$ and $11^4 = 14641$. The digits are the numbers in the rows of Pascal's triangle from Chapter 4. Does the pattern go on, so that $11^5$ is "1 5 10 10 5 1"? It cannot be, because 10 is not a digit. In fact $11^5 = 161051$. Why do the rows of the triangle appear in the powers of 11, and why does the pattern seem to break at the fifth power?

::: figure fig:bnt-opening {fig=s21-bnt-opening width=0.9}
Rows 0 to 5 of Pascal's triangle and the powers $11^0$ to $11^5$. Up to $11^4$ the digits of the power are the numbers of the row. In row 5 two numbers have two digits, and the pattern seems to break.
:::

The answer is in @fig:bnt-opening and in one formula. Write $11 = 10 + 1$. Then $11^n = (10 + 1)^n$, and the binomial theorem of this chapter says how to multiply out $(a + b)^n$ for every whole number $n$. The numbers in front of the terms are the binomial coefficients of Chapter 3, which make the rows of Pascal's triangle. So the theorem joins the counting of Chapters 1 to 4 with the algebra of S15.

::: note {for=teachers}
@sec:bnt-expand multiplies out $(a + b)^n$ for small $n$ and shows that each product before we collect the terms is a string of letters a and b. @sec:bnt-theorem proves the binomial theorem twice: by counting the strings, and by induction with Pascal's rule. @sec:bnt-terms finds one term of an expansion without the others, and uses the first terms to estimate powers such as $1.02^{10}$. @sec:bnt-sums puts special values into the theorem and gets sums of binomial coefficients, with proofs by counting as well. The usual mistakes are $(a + b)^n = a^n + b^n$, a lost sign or a lost power in a term such as $(-2x)^3$, and an error of one when a question asks for the fourth term. Ask students to write the general term before each computation.
:::

## Goals

After this chapter you can:

1. explain why the coefficient of $a^{n-k} b^k$ in $(a + b)^n$ is $\binom{n}{k}$, with strings of letters;
2. state the binomial theorem and prove it by counting and by induction;
3. expand a power such as $(2x - 3)^5$ in full;
4. find one term of an expansion, such as the coefficient of $x^5$ or the term with no $x$;
5. estimate a power such as $1.02^{10}$ with the first terms of an expansion;
6. find sums of binomial coefficients with the theorem and with a count.

## What you need

From S15 you need to expand brackets and the [[square-of-sum|square of a sum]] $(a + b)^2 = a^2 + 2ab + b^2$, and the laws of exponents. From S20 you need the [[sigma-notation|sigma sign]] for sums and [[mathematical-induction>|proof by induction]]. From @sec:multiplication-principle you need [[letter-string|strings]] of letters and the count $2^n$ of the subsets of a set with $n$ elements. From @sec:choosing-subsets you need the [[binomial-coefficient-school|binomial coefficients]] $\binom{n}{k} = \frac{n!}{k!\,(n - k)!}$ and their symmetry $\binom{n}{k} = \binom{n}{n - k}$. From @sec:pascals-triangle you need Pascal's rule (@thm:pas-rule) $\binom{n}{k} = \binom{n - 1}{k - 1} + \binom{n - 1}{k}$.
