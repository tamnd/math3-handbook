---
title: "Solving exponential equations"
---

A culture of bacteria has 3 thousand cells at noon, and the number doubles every hour. After $x$ hours it has $3 \cdot 2^x$ thousand cells. When does it reach 50 thousand? We must solve the equation $3 \cdot 2^x = 50$. After 4 hours there are 48 thousand cells, and after 5 hours 96 thousand, so the answer lies between 4 and 5. But where exactly? And how do we find it with a pencil, a calculator and a reason for each step?

::: figure fig:xeq-opening {fig=s18-xeq-opening width=0.8}
The graph of $y = 3 \cdot 2^x$ and the line $y = 50$. They meet at one point, at $x = \log_2 \frac{50}{3} \approx 4.059$. The points at $x = 4$ and $x = 5$ lie below and above the line.
:::

An equation with the unknown in an exponent is an exponential equation. In this chapter we solve such equations in three ways. When both sides are powers of one base, we compare the exponents. When they are not, we take logarithms. When the equation hides a quadratic, we put $u = b^x$. Then we turn to equations with logarithms, where a false root can appear, and to inequalities, where the direction can turn.

::: note {for=teachers}
@sec:xeq-same-base solves equations with one base by comparing exponents; it needs only that $b^x$ is one-to-one. @sec:xeq-take-logs proves that $a \cdot b^x = c$ has exactly one solution when $\frac{c}{a} > 0$, and gives it as a logarithm; this is the milestone of the volume, so give it time. @sec:xeq-quadratic substitutes $u = b^x$ and rejects the roots $u \le 0$. @sec:xeq-log-equations solves equations with logarithms and shows why the laws of logarithms can bring in false roots: ask the students to write the domain first and to check each answer at the end. @sec:xeq-inequalities solves inequalities; the most common error is to divide by a negative logarithm such as $\log 0.8$ and keep the sign.
:::

## Goals

After this chapter you can:

1. solve an equation such as $4^{x + 1} = 8^x$ by writing both sides as powers of one base;
2. solve every equation $a \cdot b^x = c$, give the exact answer with a logarithm and a decimal answer, and say when there is no solution;
3. solve equations such as $4^x - 6 \cdot 2^x + 8 = 0$ with the substitution $u = 2^x$;
4. solve equations with logarithms, find their domain, and reject false roots;
5. solve inequalities such as $0.8^n < 0.01$, and turn the sign when the base is less than 1.

## What you need

From Chapter 4 you need the [[exp-function|exponential function]] and its shape: it is one-to-one and takes every positive value exactly once (@thm:expf-shape and @thm:expf-range). From Chapter 7 you need the [[logarithm]] (@def:logd-log), and from Chapter 8 the [[laws-of-logarithms|laws of logarithms]] and the [[change-of-base|change of base]]. From S15 you need the [[zero-product-property|zero product property]] and the [[quadratic-formula|quadratic formula]]. From S11 you need [[equivalent-equations]] and the rules for [[linear-inequality|linear inequalities]].
