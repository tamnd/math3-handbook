---
title: The laws of logarithms
---

Multiply 512 by 4096. With pencil and paper this takes some minutes. Now look at the table of powers of 2 in @fig:logl-opening. The number 512 is $2^9$, and 4096 is $2^{12}$. Add the exponents: $9 + 12 = 21$. In the table, $2^{21} = 2\,097\,152$. So $512 \cdot 4096 = 2\,097\,152$, and we did not multiply at all. We added two small numbers and read a table twice.

::: figure fig:logl-opening {fig=s18-logl-opening width=1}
Multiplying by adding. The top row gives the exponents $n$, and the bottom row gives the powers $2^n$. To multiply 512 by 4096, find their exponents 9 and 12, add them, and read the power under $9 + 12 = 21$.
:::

The trick works for the powers of 2. Can it work for every pair of numbers, such as $3.7 \cdot 52.9$? It can, if we know the exponent of every positive number, and that exponent is its logarithm. In this chapter we prove the three laws that turn products into sums, quotients into differences and powers into products. They are the laws of exponents read backwards. We change a logarithm from one base to another, and we list the errors that students often make. Last, we see how tables of logarithms and the slide rule did the arithmetic of science for 350 years.

::: note {for=teachers}
@sec:logl-product proves the law of the product from $b^x b^y = b^{x + y}$. @sec:logl-quotient-power proves the laws of the quotient and the power in the same way, and collects the three laws. @sec:logl-change-base proves the change of base and shows that all logarithm graphs are vertical stretches of one graph. @sec:logl-pitfalls is about errors: $\log(a + b)$, $(\log a)^2$ and $\frac{\log a}{\log b}$. Ask the students to test each claim with two numbers before they believe it. @sec:logl-tables is history and can be read by the students on their own, but the slide rule is worth a lesson: students can make one from two strips of graph paper.
:::

## Goals

After this chapter you can:

1. state and prove the laws of the product, the quotient and the power for logarithms;
2. expand a logarithm such as $\log_2 \frac{8x^3}{\sqrt{y}}$ into a sum, and combine a sum of logarithms into one logarithm;
3. change a logarithm from one base to another, and compute $\log_b x$ with a calculator for every base $b$;
4. find the error in a false rule such as $\log(a + b) = \log a + \log b$, with a counterexample;
5. explain how a table of logarithms and a slide rule multiply two numbers by adding.

## What you need

From Chapter 3 you need the laws of exponents for real exponents (@thm:rexp-laws). From Chapter 7 you need the [[logarithm]]: for $b > 0$ with $b \ne 1$ and $x > 0$, the number $\log_b x$ is the exponent $y$ with $b^y = x$. So
$$ b^{\log_b x} = x \quad \text{for } x > 0, \qquad \log_b b^y = y \quad \text{for every real } y. $$
You also need the [[common-logarithm|common logarithm]] $\log x = \log_{10} x$ and the [[natural-log|natural logarithm]] $\ln x = \log_e x$, and the fact that equal logarithms have equal arguments: if $\log_b x = \log_b y$, then $x = y$.
