---
title: "What is 2 to the power $\\sqrt{2}$? Real exponents"
---

What is $2^{\sqrt{2}}$? The power $2^3$ is $2 \cdot 2 \cdot 2$. The power $2^{1/2}$ is the number whose square is 2, and $2^{3/2}$ is its cube. But $\sqrt{2}$ is not a whole number and not a fraction, so none of these meanings works. We cannot multiply 2 by itself "$\sqrt{2}$ times".

Still, the question has a good answer. @fig:rexp-opening shows the points $(r, 2^r)$ for many fractions $r$. They seem to lie on a smooth curve, with a hole above every irrational number such as $\sqrt{2}$. In this chapter we fill the holes. We catch $2^{\sqrt{2}}$ between powers with fractions as exponents, closer and closer, and we prove that exactly one number is caught. After that, $b^x$ has a meaning for every base $b > 0$ and every real number $x$, and the laws of exponents still hold.

::: figure fig:rexp-opening {fig=s18-rexp-opening width=0.9}
The points $(r, 2^r)$ for the fractions $r = \frac{p}{q}$ between 0 and 2 with $q \le 6$. Above $\sqrt{2}$ there is no point yet. The values on both sides squeeze the height of the missing point.
:::

::: note {for=teachers}
Section 1 proves the rule of order for rational exponents, $r < s \Rightarrow b^r < b^s$ for $b > 1$, from the laws of Chapter 2. Everything else rests on it. Section 2 defines $b^x$ for real $x$ by a squeeze, and proves that the widths of the squeeze go to 0. The completeness of the real numbers is stated and taken on trust; the word "limit" does not appear. Section 3 proves the laws of exponents for real exponents with the same squeeze. Weaker students can read the statement and the examples and skip the proofs on a first reading. Section 4 explains why negative bases are excluded, and Section 5 compares powers with no calculator.
:::

## Goals

After this chapter you can:

1. compare two powers with the same base by their exponents, and two powers with the same exponent by their bases;
2. catch a power such as $2^{\sqrt{2}}$ or $3^{\pi}$ between powers with rational exponents, to any number of decimals;
3. explain what $b^x$ means for a real exponent $x$, and what the completeness of the real numbers adds;
4. use the laws of exponents with real exponents, as in $\left(2^{\sqrt{2}}\right)^{\sqrt{2}} = 4$;
5. say why the base of a power with a real exponent must be positive.

## What you need

From S15, Chapter 1, you need the [[laws-of-exponents]] for whole and negative exponents (@thm:exp-laws-integers). From S15, Chapter 2, you need square roots and the fact that $\sqrt{2}$ is not a fraction (@thm:surd-root2). From Chapter 2 of this book you need the [[nth-root|$n$-th roots]] and the powers $b^{m/n}$ with a [[rational-exponent]] for $b > 0$, with their laws. From S17, Chapter 6, you need [[increasing-function|increasing]] and [[decreasing-function|decreasing]] functions.
