---
title: Rounding and the standard model
---

The exact sum of $\operatorname{fl}(0.1)$ and $\operatorname{fl}(0.2)$ is
$$ 0.3000000000000000166533453693773481063544750213623046875 . $$
It lies exactly halfway between its two neighbours in double precision, $0.29999999999999998889\ldots$ and $0.30000000000000004440\ldots$, and the computer stores the upper one. Which one it keeps, and how far it can be from the true value, is the subject of this section.

## Rounding to nearest

Rounding to nearest maps a real $x$ in the range of $F$ to $\operatorname{fl}(x)$, the element of $F$ nearest to $x$. A tie goes to the neighbour whose last digit $d_{p - 1}$ is even. This rule, ties to even, is the default of the standard [@ieee2019], and it does not let the errors of ties drift in one direction. In @fig:flp-opening the tie $5.5$ goes to $6 = (1.10)_2 \cdot 2^2$, not to $5 = (1.01)_2 \cdot 2^2$. The sum above goes up for the same reason.

::: theorem thm:flp-rounding (The rounding error is relative)
Let $x$ be a real number with $\beta^{e_{\min}} \le \lvert x \rvert \le x_{\max}$, the largest number of $F$. Then
$$ \operatorname{fl}(x) = x (1 + \delta) , \qquad \lvert \delta \rvert \le u , $$ {#eq:flp-rounding}
and also $\operatorname{fl}(x) = x / (1 + \eta)$ with $\lvert \eta \rvert \le u$.
:::

::: proof
Let $x > 0$, since rounding is symmetric, and let $\beta^{e} \le x < \beta^{e + 1}$. Then $e \ge e_{\min}$, and $x$ lies between two elements of $F$ at the distance $\operatorname{ulp}(x) = \beta^{e - p + 1}$; for $e = e_{\max}$ this uses $x \le x_{\max}$. The nearer one is at most half this distance away, so
$$ \lvert \operatorname{fl}(x) - x \rvert \le \frac{1}{2} \beta^{e - p + 1} = \frac{1}{2} \beta^{1 - p} \beta^{e} \le u \lvert x \rvert . $$
Put $\delta = (\operatorname{fl}(x) - x)/x$. For the second form, $\operatorname{fl}(x) \ge \beta^{e}$, because $\beta^{e}$ is in $F$ and rounding keeps the order, so the same bound is at most $u \operatorname{fl}(x)$; put $\eta = (x - \operatorname{fl}(x))/\operatorname{fl}(x)$.
:::

::: lean thm:flp-rounding
:::

This is @prop:num-rounding of N1 for any system. For the tie $x = 1 + u$, $\lvert \delta \rvert = u/(1 + u)$, the worst case. @fig:flp-rounding shows the relative error for many real numbers.

::: figure fig:flp-rounding {fig=c1-flp-rounding width=0.9}
The relative rounding error $\lvert \operatorname{fl}(x) - x \rvert / (u x)$ in double precision for 2,000 random real numbers $x$ in $[1, 8]$ with 80 binary digits each. Every point lies below 1, the bound of @thm:flp-rounding. In $[2^{E}, 2^{E + 1})$ the absolute error is at most $2^{E} u$, so the points lie below the curve $2^{E}/x$ (accent).
:::

Below $\beta^{e_{\min}}$ the gap is fixed, and the relative error can be as large as 1. For every $x$ in range, $\operatorname{fl}(x) = x(1 + \delta) + \eta$ with $\lvert \delta \rvert \le u$, $\lvert \eta \rvert \le \frac{1}{2} \beta^{e_{\min} - p + 1}$ and $\delta \eta = 0$. This book seldom comes near that range, and we leave it out from now on.

## The standard model

The standard asks that $+$, $-$, $\times$, $/$ and $\sqrt{\phantom{x}}$ give the exact result rounded once (@rem:num-ieee). So @thm:flp-rounding gives a model for every operation, and the analysis of this chapter uses only this model.

::: definition def:flp-standard-model (Standard model)
Let $x$ and $y$ be numbers of $F$, and let $\operatorname{op}$ be one of $+$, $-$, $\times$, $/$. The **standard model of floating point arithmetic** says that the computed result satisfies
$$ \operatorname{fl}(x \operatorname{op} y) = (x \operatorname{op} y)(1 + \delta) , \qquad \lvert \delta \rvert \le u , $$ {#eq:flp-model}
and $\operatorname{fl}(\sqrt{x}) = \sqrt{x} (1 + \delta)$ with $\lvert \delta \rvert \le u$, as long as no result overflows or falls below $\beta^{e_{\min}}$ in size. The $\delta$ may be different for each operation.
:::

::: lean def:flp-standard-model
:::

By the second form of @thm:flp-rounding we may also use $\operatorname{fl}(x \operatorname{op} y) = (x \operatorname{op} y) / (1 + \eta)$ with $\lvert \eta \rvert \le u$. The model allows any error of size $u$, so its bounds hold on every computer that follows the standard. Some exact facts of the hardware do not follow from it, and a few algorithms use them. Here is the most useful one.

::: lemma lem:flp-sterbenz (Sterbenz's lemma)
Let $x$ and $y$ be numbers of $F$ with $\beta = 2$ and $y/2 \le x \le 2y$. Then $x - y$ is in $F$, so $\operatorname{fl}(x - y) = x - y$ exactly.
:::

::: proof
Both numbers are positive. Suppose $y \le x$; the other case is the same with $x$ and $y$ exchanged. Let $y = M_y 2^{e - p + 1}$ with $e$ the exponent of $y$ and an integer $0 < M_y < 2^{p}$. The exponent of $x$ is at least $e$, so $x = M_x 2^{e - p + 1}$ with an integer $M_x$. Then
$$ x - y = (M_x - M_y) \, 2^{e - p + 1} , \qquad 0 \le x - y \le 2y - y = y , $$
so $0 \le M_x - M_y \le M_y < 2^{p}$. Every $M 2^{e - p + 1}$ with an integer $0 \le M < 2^{p}$ and $e \ge e_{\min}$ is in $F$, so $x - y$ is in $F$.
:::

::: lean lem:flp-sterbenz
:::

So the subtraction of two close numbers makes no new error. But @sec:flp-cancellation shows the dark side: it keeps the old errors of $x$ and $y$, which become large compared with the result.

::: example ex:flp-model-chain (A chain of operations)
Compute $z = (x + y) \cdot w$ for numbers $x$, $y$, $w$ of $F$. By @eq:flp-model twice,
$$ \hat{z} = \bigl((x + y)(1 + \delta_1)\bigr) w (1 + \delta_2) = z (1 + \delta_1)(1 + \delta_2) , \qquad \lvert \delta_1 \rvert, \lvert \delta_2 \rvert \le u . $$
So $\hat{z} = z(1 + \theta)$ with $\lvert \theta \rvert \le 2u + u^2$. In general a product of $n$ factors $1 + \delta_i$ is $1 + \theta$ with $\lvert \theta \rvert \le \gamma_n = nu/(1 - nu)$ when $nu < 1$, by @lem:nla-gamma.
:::

Many processors have the fused multiply-add $\operatorname{fma}(x, y, z) = \operatorname{fl}(xy + z)$, which rounds once. It is faster and more accurate, but it changes the computed digits. Go may fuse `x*y + z` on some processors; the conversion `float64(x*y) + z` forbids this, and our programs use it where the digits matter.

::: pitfall pit:flp-model-range
The standard model holds only in the normal range. The product $10^{200} \cdot 10^{200}$ overflows to $+\infty$, and $10^{-200} \cdot 10^{-200}$ falls to $0$. Scale the data, or use logarithms, when numbers can leave the range.
:::

::: check chk:flp-rounding
1. Round $x = 2.6$ and $x = 4.5$ to $F(2, 3, -1, 2)$ of @fig:flp-opening.
2. In double precision, what is $\operatorname{fl}(1 + 3u)$? Is it a tie?
3. Do $x = 3$ and $y = 7$ satisfy the condition of @lem:flp-sterbenz? Is $\operatorname{fl}(7 - 3)$ exact anyway?
:::
