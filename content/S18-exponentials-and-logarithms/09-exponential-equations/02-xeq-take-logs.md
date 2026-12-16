---
title: "Taking logarithms"
---

Most exponential equations do not let us write both sides with one base. In $3 \cdot 2^x = 50$ the number $\frac{50}{3}$ is no power of 2 that we can write down. Chapter 7 gave a name to the exponent that we need, and Chapter 8 gave the rules to calculate it. In this section we use them to solve every equation of the form $a \cdot b^x = c$.

## The tools from Chapters 7 and 8

We recall three facts. Let $b > 0$ with $b \ne 1$.

1. For $y > 0$, the [[logarithm]] $\log_b y$ is the one number $x$ with $b^x = y$ (@def:logd-log). So $b^{\log_b y} = y$ and $\log_b \left(b^x\right) = x$. For $y \le 0$ the logarithm is not defined (@prop:logd-cancel and @thm:logd-exists).
2. The [[laws-of-logarithms|laws of logarithms]] (@thm:logl-product, @thm:logl-quotient and @thm:logl-power): for $y, z > 0$ and every real $t$, $\log_b (yz) = \log_b y + \log_b z$, $\log_b \frac{y}{z} = \log_b y - \log_b z$ and $\log_b \left(y^t\right) = t \log_b y$.
3. The [[change-of-base|change of base]] (@thm:logl-change): $\log_b y = \frac{\log y}{\log b} = \frac{\ln y}{\ln b}$, where $\log$ is the [[common-logarithm|common logarithm]] to base 10 and $\ln$ is the [[natural-log|natural logarithm]] to base $e$.

The first fact turns an exponential equation into an answer. The third fact turns the answer into a decimal on a calculator, which has keys only for $\log$ and $\ln$.

## The main theorem

::: theorem thm:xeq-solve (Solving $a \cdot b^x = c$)
Let $a \ne 0$ and $c$ be numbers, and let $b > 0$ with $b \ne 1$. If $\frac{c}{a} > 0$, the equation $a \cdot b^x = c$ has exactly one solution,
$$ x = \log_b \frac{c}{a} = \frac{\log \frac{c}{a}}{\log b}. $$
If $\frac{c}{a} \le 0$, the equation has no solution.
:::

::: proof
Divide both sides by $a \ne 0$. This gives the equivalent equation $b^x = \frac{c}{a}$. By @thm:expf-range, every value of $b^x$ is positive, and every positive number is a value of $b^x$ exactly once. So if $\frac{c}{a} \le 0$ there is no solution. If $\frac{c}{a} > 0$ there is exactly one, and by the definition of the logarithm it is $\log_b \frac{c}{a}$. The change of base gives the second form.
:::

@fig:xeq-undo shows the theorem as a machine and its reverse. To compute $a \cdot b^x$ from $x$, we raise $b$ to the power $x$ and then multiply by $a$. To solve, we undo the steps in the opposite order: divide by $a$, then take the logarithm to base $b$.

::: figure fig:xeq-undo {fig=s18-xeq-undo width=0.9}
The upper row computes $y = a \cdot b^x$ from $x$. The lower row undoes the two steps in the opposite order and gives $x = \log_b \frac{y}{a}$.
:::

::: example ex:xeq-bacteria
Solve $3 \cdot 2^x = 50$, the opening question.

Divide by 3: $2^x = \frac{50}{3}$. The theorem gives
$$ x = \log_2 \frac{50}{3} = \frac{\log \frac{50}{3}}{\log 2} \approx \frac{1.2218}{0.30103} \approx 4.059. $$
The culture reaches 50 thousand cells after about 4.06 hours. This agrees with @fig:xeq-opening: $3 \cdot 2^4 = 48$ is a little less than 50.
:::

We write the exact answer first and the decimal second. The exact answer $\log_2 \frac{50}{3}$ is the solution. The decimal $4.059$ is an approximation, which is good for a check and for the question in the real world.

::: example ex:xeq-savings
At 8 % interest a year, a deposit of 5 grows to $5 \cdot 1.08^t$ after $t$ years. When is it 20?

The equation $5 \cdot 1.08^t = 20$ gives $1.08^t = 4$, so
$$ t = \log_{1.08} 4 = \frac{\log 4}{\log 1.08} \approx \frac{0.60206}{0.033424} \approx 18.01. $$
The deposit grows four times in about 18 years, as @fig:xeq-savings shows. The same answer holds for every deposit, because the deposit cancels in the first step.
:::

::: figure fig:xeq-savings {fig=s18-xeq-savings width=0.65}
The deposit $5 \cdot 1.08^t$ reaches the line at 20 after $t = \log_{1.08} 4 \approx 18.01$ years.
:::

When the base is $e$, the natural logarithm is the shortest tool.

::: example ex:xeq-natural
A population grows as $P(t) = 800 \cdot e^{0.05t}$, with $t$ in years. When is it 2000?

From $800 \cdot e^{0.05t} = 2000$ we get $e^{0.05t} = 2.5$, so $0.05t = \ln 2.5$ and $t = 20 \ln 2.5 \approx 18.33$ years.
:::

## Taking logarithms of both sides

The theorem needs one power. When there are two powers with different bases, we take the logarithm of both sides. Since $\log$ is defined only for positive numbers, we do this only when both sides are positive. Since $y = z$ gives $\log y = \log z$, and $\log y = \log z$ gives $y = 10^{\log y} = 10^{\log z} = z$, the step gives an equivalent equation.

::: example ex:xeq-two-bases
Solve $2^x = 3^{x - 1}$.

Both sides are positive. Take the common logarithm and use the third law:
$$ x \log 2 = (x - 1) \log 3. $$
This is a linear equation in $x$. Collect the terms with $x$: $x \left(\log 3 - \log 2\right) = \log 3$, so
$$ x = \frac{\log 3}{\log 3 - \log 2} = \frac{\log 3}{\log 1.5} \approx \frac{0.47712}{0.17609} \approx 2.710. $$
@fig:xeq-two-bases shows the crossing point.
:::

::: figure fig:xeq-two-bases {fig=s18-xeq-two-bases width=0.65}
The curves $y = 2^x$ and $y = 3^{x - 1}$ cross once, at $x \approx 2.710$, where both are about 6.54. To the right, $3^{x - 1}$ grows faster.
:::

::: example ex:xeq-ratio
Solve $2 \cdot 3^x = 5 \cdot 2^x$.

Divide both sides by $2 \cdot 2^x > 0$: $\frac{3^x}{2^x} = \left(\frac{3}{2}\right)^x = \frac{5}{2}$. Now the theorem applies to one power:
$$ x = \log_{1.5} 2.5 = \frac{\log 2.5}{\log 1.5} \approx 2.260. $$
:::

The method of @ex:xeq-ratio is often shorter: collect all the powers with $x$ on one side as one power, then use @thm:xeq-solve.

::: pitfall pit:xeq-multiply-bases (Joining $a$ and $b$)
Mai solves $3 \cdot 2^x = 50$ and writes $6^x = 50$. But $3 \cdot 2^x$ is not $6^x$. The exponent belongs only to the 2. For $x = 2$, $3 \cdot 2^2 = 12$ but $6^2 = 36$. Divide by $a$ first.
:::

::: pitfall pit:xeq-log-of-sum (The logarithm of a sum)
The equation $2^x + 2^x = 12$ does not become $x \log 2 + x \log 2 = \log 12$, because $\log (y + z)$ is not $\log y + \log z$. Collect first: $2 \cdot 2^x = 12$, so $2^x = 6$ and $x = \log_2 6 \approx 2.585$.
:::

::: check chk:xeq-take-logs
1. Solve $4 \cdot 3^x = 100$. Give the exact answer and a decimal.
2. Solve $7 \cdot 0.9^x = -14$.
3. Solve $5^x = 2^{x + 3}$.
4. A tea cools as $T(t) = 20 + 70 e^{-0.04t}$, with $t$ in minutes. When is the tea at 50 degrees Celsius?
:::
