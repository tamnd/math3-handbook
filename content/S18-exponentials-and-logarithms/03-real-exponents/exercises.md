---
title: Exercises
---

::: exercise exr:rexp-order-list {level=1}
Without a calculator, order the numbers from the smallest to the largest: $4^{0.3}$, $4^{1/4}$, $4^{1/3}$, $4^{-0.5}$.
:::

::: exercise exr:rexp-order-small {level=1}
Without a calculator, order the numbers from the smallest to the largest: $\left(\frac{2}{3}\right)^{1.5}$, $\left(\frac{2}{3}\right)^{-1}$, $\left(\frac{2}{3}\right)^{0.5}$, $\left(\frac{2}{3}\right)^{0}$.
:::

::: exercise exr:rexp-solve-rational {level=1}
Find the rational number $r$.

(a) $4^r = 8$ (b) $27^r = \frac{1}{3}$ (c) $\left(\frac{1}{2}\right)^r = 16$ (d) $100^r = 0.001$
:::

::: exercise exr:rexp-squeeze-three {level=1}
Use $1.7 < \sqrt{3} < 1.8$ and then $1.73 < \sqrt{3} < 1.74$ to catch $5^{\sqrt{3}}$ between two powers. Compute the bounds with a calculator, and give the width of each interval.
:::

::: exercise exr:rexp-simplify {level=1}
Simplify.

(a) $4^{\sqrt{2}} \cdot 4^{-\sqrt{2}}$ (b) $\left(3^{\sqrt{5}}\right)^{\sqrt{5}}$ (c) $\dfrac{6^{\pi}}{2^{\pi}}$ (d) $\left(2^{\sqrt{2} + 1}\right)^{\sqrt{2} - 1}$
:::

::: exercise exr:rexp-graph-points {level=1}
Which of the points $(-1, 3)$, $\left(2, \frac{1}{9}\right)$, $(0, 0)$ and $\left(\frac{1}{2}, \frac{\sqrt{3}}{3}\right)$ lie on the graph of $y = \left(\frac{1}{3}\right)^x$?
:::

::: exercise exr:rexp-same-exponent {level=1}
Which number is larger? Give a reason.

(a) $3^{\sqrt{2}}$ or $4^{\sqrt{2}}$ (b) $0.7^{-\pi}$ or $0.8^{-\pi}$ (c) $5^{-0.3}$ or $5^{0.3}$
:::

::: exercise exr:rexp-races {level=2}
Compare without a calculator.

(a) $2^{300}$ and $3^{200}$ (b) $5^{40}$ and $3^{60}$ (c) $2^{\sqrt{8}}$ and $4^{\sqrt{2}}$
:::

::: exercise exr:rexp-roots-bases {level=2}
Which is larger, $\sqrt{2}^{\,\sqrt{3}}$ or $\sqrt{3}^{\,\sqrt{2}}$? Use @ex:rexp-roots-race.
:::

::: exercise exr:rexp-bound-check {level=2}
(a) Check @prop:rexp-root-bound for $b = 3$ and $n = 1, 2, 3, 4$ with a calculator.

(b) Use the proposition to show that $10^{1/100} \le 1.09$.
:::

::: exercise exr:rexp-width {level=2}
We squeeze $3^{\sqrt{2}}$ with the decimals of $\sqrt{2}$, as in @sec:rexp-squeeze. Show that the row with $k$ decimals has a width less than $\frac{11}{10^k}$. How many decimals are enough for a width less than 0.001?
:::

::: exercise exr:rexp-solve-real {level=2}
Solve for the real number $x$.

(a) $2^x = 4 \cdot 2^{\sqrt{3}}$ (b) $\left(\frac{1}{3}\right)^x = 9^{\sqrt{2}}$ (c) $5^{x^2} = 5^{4}$
:::

::: exercise exr:rexp-base-order {level=2}
Let $0 < u < v$, and let $q > 0$ be rational. Prove that $u^q < v^q$. Start with $q = \frac{1}{n}$.
:::

::: exercise exr:rexp-estimate-pi {level=2}
Show that $8 < 2^{\pi} < 12$ without a calculator. Then use $3.1 < \pi < 3.2$ and a calculator to find a closer pair of bounds.
:::

::: exercise exr:rexp-minus-27 {level=2}
(a) Compute $\sqrt[3]{-27}$ and $\left(\sqrt[3]{-27}\right)^2$.

(b) Compute $\sqrt[6]{(-27)^2}$, and explain why this shows that the symbol $(-27)^{1/3}$ would cause trouble.
:::

::: exercise exr:rexp-irrational-power {level=3}
Show that there are two irrational numbers $a$ and $b$ such that $a^b$ is rational. Look at $c = \sqrt{2}^{\,\sqrt{2}}$. You do not need to know whether $c$ is rational.
:::

::: exercise exr:rexp-product-bases {level=3}
Let $a > 1$ and $b > 1$, and let $x$ be a real number. Prove that $(ab)^x = a^x b^x$ with a squeeze, as in the proof of @thm:rexp-laws.
:::

::: exercise exr:rexp-near-zero {level=3}
Let $n \ge 1$ be a whole number, and let $-\frac{1}{n} \le x \le \frac{1}{n}$. Prove that $1 - \frac{1}{n} \le 2^x \le 1 + \frac{1}{n}$. So $2^x$ is close to 1 when $x$ is close to 0.
:::

## Talk about it

1. A friend says: "$2^{\sqrt{2}}$ means 2 times itself $\sqrt{2}$ times." What is wrong with this sentence, and how would you explain the meaning of $2^{\sqrt{2}}$ in two minutes?
2. The completeness of the real numbers is taken on trust in this chapter. Is it reasonable to accept a fact without a proof? Which other facts have you accepted in this way?
3. Why do calculators give an error for $(-8)^{0.5}$ but an answer for $(-8)^{3}$? Try several calculators and compare.
4. Project. Choose a number such as $3^{\sqrt{2}}$ or $2^{\pi}$. Build the table of its squeeze with a spreadsheet up to 6 decimals, and draw the first three intervals on a number line, as in @fig:rexp-nested.
