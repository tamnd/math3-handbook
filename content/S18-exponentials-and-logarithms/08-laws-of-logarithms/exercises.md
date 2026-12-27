---
title: Exercises
---

::: exercise exr:logl-evaluate {level=1}
Compute without a calculator: $\log_2 40 - \log_2 5$, $\log_6 4 + \log_6 9$, $\log 25 + \log 4$, $\log_3 54 - \log_3 2$ and $\log_5 \sqrt[4]{125}$.
:::

::: exercise exr:logl-from-two {level=1}
Use $\log 2 \approx 0.3010$ and $\log 3 \approx 0.4771$, and no calculator, to compute $\log 6$, $\log 1.5$, $\log 0.25$, $\log 72$, $\log 5$ and $\log \sqrt{12}$.
:::

::: exercise exr:logl-expand {level=1}
Expand into sums and differences of logarithms. All the letters are positive numbers.

1. $\log(100 x^3)$
2. $\log_2 \frac{x}{4y}$
3. $\ln\left(e^2 \sqrt{x}\right)$
4. $\log_3 \frac{x^2 \sqrt[3]{y}}{9 z^4}$
:::

::: exercise exr:logl-combine {level=1}
Write as one logarithm. All the letters are positive numbers.

1. $\log x + 2 \log y - 3 \log z$
2. $\frac12 \log_3 x - \log_3 9$
3. $\ln a - \ln b + 1$
4. $3 \log 2 + \log 5 - 1$
:::

::: exercise exr:logl-calculator {level=1}
Use a calculator and the change of base to compute $\log_5 17$, $\log_{0.5} 10$ and $\log_{12} 1000$ to three decimals. Check each answer with the $x^y$ button.
:::

::: exercise exr:logl-swap {level=1}
Compute without a calculator: $\log_4 64 \cdot \log_{64} 4$, $\log_9 3$, $\log_{1/3} 81$ and $\log_{\sqrt{2}} 8$.
:::

::: exercise exr:logl-true-false {level=1}
True or false for every $x > 0$? Give a proof or a counterexample.

1. $\log(2x) = 2 \log x$
2. $\log \frac{x}{10} = \log x - 1$
3. $\log(x + 10) = \log x + 1$
4. $\frac12 \log x = \log \sqrt{x}$
5. $\log(x^3) = (\log x)^3$
:::

::: exercise exr:logl-count-digits {level=1}
Use $\log 2 \approx 0.30103$ and $\log 7 \approx 0.84510$ to find the number of digits of $7^{40}$ and of $2^{1000}$.
:::

::: exercise exr:logl-paper-rule {level=1}
Make a slide rule from two strips of graph paper. Use 10 cm for one unit of the common logarithm, and mark 1, 1.5, 2, 3, ..., 10 on each strip. Use the rule to compute $1.5 \cdot 4$, $2.5 \cdot 3$ and $\frac{8}{2.5}$.
:::

::: exercise exr:logl-chain {level=2}
Let $a$, $b$ and $c$ be positive numbers, all different from 1. Prove that $\log_a b \cdot \log_b c \cdot \log_c a = 1$.
:::

::: exercise exr:logl-power-base {level=2}
Let $b > 0$ with $b \ne 1$, $x > 0$ and $m \ne 0$. Prove that $\log_{b^m} x = \frac{1}{m} \log_b x$. Use it to compute $\log_8 32$ and $\log_{\sqrt{3}} 27$.
:::

::: exercise exr:logl-swap-powers {level=2}
Let $a$, $c$ and $b$ be positive numbers with $b \ne 1$. Prove that $a^{\log_b c} = c^{\log_b a}$. Check the rule with $a = 4$, $c = 8$ and $b = 2$.
:::

::: exercise exr:logl-quotient-again {level=2}
Prove the law of the quotient from the law of the product and @prop:logl-reciprocal, without the laws of exponents.
:::

::: exercise exr:logl-sum-true {level=2}
Find all pairs of positive numbers $a$ and $b$ with $\log(a + b) = \log a + \log b$. Show that $a > 1$ and $b > 1$ for each pair, and give two pairs.
:::

::: exercise exr:logl-bounds {level=2}
Use $2^{10} = 1024$ and $2^{13} = 8192$ to show that $0.3 < \log 2 < \frac{4}{13}$. Use the change of base to give bounds for $\log_2 10$.
:::

::: exercise exr:logl-not-fraction {level=3}
Prove that $\log_2 3$ is not a fraction $\frac{p}{q}$ of whole numbers. Then prove that $\log 2$ is not a fraction.
:::

::: exercise exr:logl-squares-scale {level=3}
Many slide rules have an A scale above the D scale. The A scale runs from 1 to 100 over the same length as the D scale runs from 1 to 10. Show that each mark $x$ of the D scale is below the mark $x^2$ of the A scale. Explain how to find $\sqrt{20}$ with the two scales, and why $\sqrt{2}$ and $\sqrt{20}$ are on different halves of the A scale.
:::

::: exercise exr:logl-product-base {level=3}
Let $a$, $b$ and $ab$ be positive numbers different from 1, and let $x > 0$ with $x \ne 1$. Prove that
$$ \frac{1}{\log_{ab} x} = \frac{1}{\log_a x} + \frac{1}{\log_b x}. $$
Use it to compute $\log_8 x$ from $\log_2 x = 6$ and $\log_4 x = 3$, and check the result with the value of $x$.
:::

## Talk about it

1. A friend says: "$\log(a + b) = \log a + \log b$, because the logarithm is like multiplying by a number." Explain the error, and give the true law that your friend has in mind.
2. Why did Briggs prefer the base 10 for his tables, and why do mathematicians prefer the base $e$ today?
3. A slide rule gives only three digits. Was this enough for an engineer who designed a bridge? Find out how engineers checked their results before calculators.
4. Project: make the slide rule of @exr:logl-paper-rule, and race a friend with pencil and paper on ten products. Who is faster, and who makes fewer errors?
