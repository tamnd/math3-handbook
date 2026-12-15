---
title: Changing the base
---

A scientific calculator has two logarithm buttons: $\log$ for the base 10 and $\ln$ for the base $e$. How do we compute $\log_2 10$ or $\log_3 50$ with it? We change the base.

## The formula

Suppose that $y = \log_2 10$. Then $2^y = 10$. Take the common logarithm of both sides, and use the law of the power on the left: $y \log 2 = \log 10 = 1$. So $y = \frac{1}{\log 2} \approx 3.3219$. The same steps work for every pair of bases. A **change of base** writes a logarithm to one base with logarithms to another base.

::: theorem thm:logl-change (The change of base)
Let $a$ and $b$ be positive numbers, both different from 1, and let $x > 0$. Then
$$ \log_b x = \frac{\log_a x}{\log_a b}. $$
:::

::: proof
Put $y = \log_b x$, so $b^y = x$. Both sides are positive, so we can take their logarithms to the base $a$. Equal numbers have equal logarithms, and the law of the power (@thm:logl-power) gives
$$ y \log_a b = \log_a x. $$
Since $b \ne 1$, $\log_a b \ne 0$: the only number with the logarithm 0 is 1. So we can divide by $\log_a b$, and $y = \dfrac{\log_a x}{\log_a b}$.
:::

With $a = 10$ or $a = e$, the formula gives every logarithm from the buttons of a calculator:
$$ \log_b x = \frac{\log x}{\log b} = \frac{\ln x}{\ln b}. $$

::: example ex:logl-calculator (Logarithms with a calculator)
Compute $\log_3 50$ and $\log_{1.05} 2$ to three decimals.

$\log_3 50 = \frac{\ln 50}{\ln 3} \approx \frac{3.9120}{1.0986} \approx 3.561$. Check: $3^{3.561} \approx 50.0$. Next, $\log_{1.05} 2 = \frac{\log 2}{\log 1.05} \approx \frac{0.30103}{0.021189} \approx 14.207$. So a sum that grows by 5 % a year doubles in a little more than 14 years. Chapter 10 returns to this question.
:::

## Two bases that swap

Take $x = a$ in the change of base. Since $\log_a a = 1$, we get a short rule.

::: proposition prop:logl-swap (Swapping the base and the number)
Let $a$ and $b$ be positive numbers, both different from 1. Then
$$ \log_b a = \frac{1}{\log_a b}, \qquad \text{so} \qquad \log_a b \cdot \log_b a = 1. $$
:::

::: proof
By @thm:logl-change with $x = a$, $\log_b a = \frac{\log_a a}{\log_a b} = \frac{1}{\log_a b}$. Multiply both sides by $\log_a b$ for the second form.
:::

For example, $\log_8 2 = \frac{1}{\log_2 8} = \frac13$. This agrees with $8^{1/3} = 2$.

::: example ex:logl-four-nine (Two logarithms that look different)
Show that $\log_4 9 = \log_2 3$.

Change to the base 2: $\log_4 9 = \frac{\log_2 9}{\log_2 4} = \frac{2 \log_2 3}{2} = \log_2 3$. Here $\log_2 9 = \log_2 3^2 = 2\log_2 3$ by the law of the power.
:::

## All logarithm graphs are one graph

Fix the base $a$. For every other base $b$, the change of base says
$$ \log_b x = c \cdot \log_a x, \qquad \text{with the constant } c = \frac{1}{\log_a b}. $$
So the graph of $y = \log_b x$ is the graph of $y = \log_a x$ stretched upright by the factor $c$. If $b$ is between 0 and 1, then $\log_a b < 0$ for $a > 1$, and the factor $c$ is negative: the stretch comes with a mirror image in the $x$-axis. @fig:logl-bases shows four bases.

::: figure fig:logl-bases {fig=s18-logl-bases width=0.75}
The graphs of $y = \log_2 x$, $y = \ln x$, $y = \log x$ and $y = \log_{1/2} x$. All of them pass through $(1, 0)$. Each graph is the graph of $y = \log x$ stretched upright: by the factors $3.32$, $2.30$, 1 and $-3.32$.
:::

@fig:logl-ratio shows the constant ratio. For this reason a scientist who works with one base can always move to another base with one multiplication. Computer scientists often use the base 2, engineers the base 10, and mathematicians the base $e$.

::: figure fig:logl-ratio {fig=s18-logl-ratio width=0.85}
The ratio $\frac{\log_2 x}{\log x}$ at the points $x = 0.25, 0.5, 2, 4, 8$ and 16. The heights change, but the ratio is always $\frac{1}{\log 2} \approx 3.32$. At $x = 1$ both heights are 0.
:::

::: proposition prop:logl-flip (The base and its reciprocal)
Let $b > 0$ with $b \ne 1$, and let $x > 0$. Then $\log_{1/b} x = -\log_b x$.
:::

::: proof
By the change of base to the base $b$ and @prop:logl-reciprocal,
$$ \log_{1/b} x = \frac{\log_b x}{\log_b \frac{1}{b}} = \frac{\log_b x}{-1} = -\log_b x. $$
:::

So the graph of $y = \log_{1/2} x$ is the mirror image of the graph of $y = \log_2 x$ in the $x$-axis, as @fig:logl-bases shows.

::: check chk:logl-change-base
1. Compute $\log_7 100$ to three decimals with a calculator, and check the answer with the $x^y$ button.
2. Compute $\log_{27} 3$ and $\log_9 27$ without a calculator.
3. Show that $\log_{25} x = \frac12 \log_5 x$ for every $x > 0$.
4. Simplify $\log_2 5 \cdot \log_5 8$.
:::
