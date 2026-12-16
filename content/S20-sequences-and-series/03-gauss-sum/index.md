---
title: "How did Gauss add 1 + 2 + ... + 100?"
---

A teacher asks a class to add all the whole numbers from 1 to 100. Most pupils start with $1 + 2 = 3$, then $3 + 3 = 6$, then $6 + 4 = 10$, and they need 99 additions. A story tells that one boy, Carl Friedrich Gauss, wrote the answer 5050 after a few seconds. How can you find the sum so fast?

::: figure fig:gau-opening {fig=s20-gau-opening width=1}
The numbers from 1 to 100 in a row. The first and the last number make a pair, the second and the second last make a pair, and so on. Each of the 50 pairs adds up to 101.
:::

The trick is in @fig:gau-opening. Do not add the numbers in their order. Add them in pairs from the two ends: $1 + 100 = 101$, $2 + 99 = 101$, $3 + 98 = 101$, and so on, up to $50 + 51 = 101$. There are 50 pairs, so the sum is $50 \cdot 101 = 5050$. In this chapter we make the trick work for every arithmetic sequence. We use it for seats in a theatre, for a falling stone and for handshakes, and we run it backwards to find how many terms give a sum.

::: note {for=teachers}
@sec:gau-story tells the school story of Gauss with its oldest source, and turns the pairing trick into the method of the two rows, which works for an odd number of terms too. @sec:gau-triangular proves the formula $\frac{n(n + 1)}{2}$ for the triangle numbers of S8 with algebra and with pictures. @sec:gau-arith-series defines the sum of the first $n$ terms of a sequence and proves the two formulas for an arithmetic series. It also shows that the sums of an arithmetic sequence follow a quadratic rule. @sec:gau-odd adds the odd numbers and the even numbers. @sec:gau-backwards finds the number of terms from the sum, with a quadratic equation. The usual mistake of the chapter is to count the terms wrongly by one: ask students to say the number of terms aloud before they use a formula.
:::

## Goals

After this chapter you can:

1. add the whole numbers from 1 to $n$, with a picture and with a formula;
2. find the sum of the first $n$ terms of an arithmetic sequence, from its first and last terms or from its first term and step;
3. count the terms of an arithmetic sequence without an error of one;
4. add the odd numbers and the even numbers, and explain the results with pictures;
5. find the number of terms that give a known sum, with a quadratic equation.

## What you need

From S8, Chapter 2, you need the [[triangle-number|triangle numbers]] and the [[square-number|square numbers]]. From S15 you need to solve a [[quadratic-equation]], with the [[quadratic-formula]] where it does not factor. From Chapter 2 you need [[arithmetic-sequence|arithmetic sequences]], their [[common-difference|common difference]] $d$ and the formula $a_n = a_1 + (n - 1)d$ for their terms.
