---
title: "Which power? Logarithms"
---

A culture of bacteria doubles every hour. After how many hours is it 10 times as large? After 3 hours it is 8 times as large, and after 4 hours it is 16 times as large. So the answer lies between 3 and 4. In symbols, we look for the number $x$ with $2^x = 10$. @fig:logd-opening shows the question on the graph of $y = 2^x$: where does the curve reach the height 10?

::: figure fig:logd-opening {fig=s18-logd-opening width=0.85}
Which power of 2 is 10? The curve $y = 2^x$ meets the line $y = 10$ at one point. Its first coordinate lies between 3 and 4, at about $3.32$. This number is the logarithm $\log_2 10$.
:::

The earlier chapters answered the question "what is $2^x$?" for a given exponent $x$. This chapter asks the question backwards: for a given result, which exponent gives it? The answer has a name, the logarithm, and the notation $\log_2 10$. We prove that the answer exists and is unique. Then we meet the two logarithms on every calculator, draw the graphs of logarithms, and estimate logarithms with no calculator.

::: note {for=teachers}
Section 1 recalls from Chapter 4 that $b^x = y$ has exactly one solution for $y > 0$. It finds the decimals of the solution by a search, and turns each step of the search into a comparison of whole numbers. Section 2 defines $\log_b y$ as an exponent. Insist on the sentence "a logarithm is an exponent": it makes all later rules easy. Section 3 gives the common and the natural logarithm, and proves the rule for the number of digits. Section 4 treats the logarithm as an inverse function, as in S17, Chapter 6. Section 5 estimates logarithms by hand and proves that $\log_2 3$ is irrational. The laws of logarithms come in Chapter 8, so this chapter avoids them on purpose.
:::

## Goals

After this chapter you can:

1. explain why the equation $b^x = y$ has exactly one solution for $b > 0$, $b \ne 1$ and $y > 0$, and none for $y \le 0$;
2. compute logarithms such as $\log_2 32$, $\log_3 \frac{1}{9}$ and $\log_{10} 0.001$ from the definition;
3. use the rules $b^{\log_b y} = y$ and $\log_b b^x = x$;
4. use the common and the natural logarithm on a calculator, and find the number of digits of a large power;
5. sketch the graph of a logarithmic function, with its domain, its range and its asymptote;
6. catch a logarithm between two fractions with no calculator, and prove that $\log_2 3$ is not a fraction.

## What you need

From Chapter 3 you need the [[real-exponent|real exponents]], the rule of order (@prop:rexp-order-real) and the laws of exponents (@thm:rexp-laws). From Chapter 4 you need the [[exp-function|exponential function]] and its range (@thm:expf-range). From Chapter 6 you need the [[number-e]] and the [[natural-exponential|natural exponential function]]. From S17, Chapter 6, you need the [[inverse-of-function|inverse]] of a [[one-to-one-function|one-to-one function]] and the mirror in the line $y = x$ (@thm:finv-mirror). From S15, Chapter 1, you need [[scientific-notation]].
