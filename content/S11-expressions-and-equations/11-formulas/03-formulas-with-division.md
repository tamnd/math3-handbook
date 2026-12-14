---
title: Formulas with division
---

A trip is $120$ km long. The time it takes depends on the speed. At $60$ km per hour it takes $2$ hours, and at $40$ km per hour it takes $3$ hours. @fig:for-speed-table lists more speeds.

::: figure fig:for-speed-table {fig=s11-for-speed-table width=0.85}
The time $t$ in hours for a trip of $120$ km at the speed $v$ in km per hour. In each column $v \cdot t = 120$. For $v = 0$ there is no time: the car never arrives.
:::

The speed is the distance divided by the time: $v = \frac{d}{t}$. In each column of the table, $v \cdot t = 120$. So the time is the distance divided by the speed: $t = \frac{120}{v}$. We now show this change of subject with letters.

::: example ex:for-time-subject (Make t the subject of v = d/t)
Change the subject of $v = \frac{d}{t}$ to $t$. Here $t > 0$ and $v > 0$.

$$
\begin{aligned} v&=\frac{d}{t}&& \text{start}\\ vt&=d&& \text{multiply by } t\\ t&=\frac{d}{v}&& \text{divide by } v \end{aligned}
$$

Test with the table: $d = 120$ and $v = 40$ give $t = \frac{120}{40} = 3$. Cover the right side and redo the steps.
:::

The letter $t$ was under the fraction bar. The first step brings it up: multiply both sides by $t$. Then $t$ is a factor, and a division by $v$ leaves it on its own.

::: proposition prop:for-divide-subject (Change the subject of v = d/t)
Let $d$, $v$, $t$ be numbers with $t \ne 0$ and $v \ne 0$. Then $v = \frac{d}{t}$ is true exactly when $t = \frac{d}{v}$ is true.
:::

::: proof
Suppose that $v = \frac{d}{t}$. Multiply both sides by $t$: $vt = d$. Divide both sides by $v$, which is allowed because $v \ne 0$: $t = \frac{d}{v}$. Now suppose that $t = \frac{d}{v}$. Multiply both sides by $v$: $tv = d$. Divide both sides by $t$, which is allowed because $t \ne 0$: $v = \frac{d}{t}$.
:::

::: lean prop:for-divide-subject
:::

## A memory aid

Many learners draw the triangle of @fig:for-triangle. Cover the letter that you want. The other two letters show the formula: side by side means multiply, one above the other means divide.

::: figure fig:for-triangle {fig=s11-for-triangle width=0.85}
(a) The triangle with $d$ on top and $v$, $t$ below. (b) Cover $d$: you see $vt$. (c) Cover $v$: you see $d$ over $t$. (d) Cover $t$: you see $d$ over $v$.
:::

The triangle helps you remember, but it is not the reason. The reason is the two moves of the proof: multiply both sides, divide both sides. The triangle works only for a formula with one product of two letters, such as $d = vt$ or $A = lw$. It does not work for $F = 1.8C + 32$, because that formula also adds a number. The moves on both sides work for every formula.

::: pitfall pit:for-divide-zero (Do not divide by a letter that can be 0)
Look at the false argument: $0 \cdot 2 = 0 \cdot 5$, so divide both sides by $0$, and $2 = 5$. The division by $0$ is the wrong step. When you divide both sides by a letter, the letter must not be $0$. From $A = lw$ we get $w = \frac{A}{l}$ only for $l \ne 0$. For the trip, $t = \frac{120}{v}$ has no value at $v = 0$, as the last column of @fig:for-speed-table shows.
:::

::: pitfall pit:for-wrong-inverse (Use the right inverse operation)
From $v = \frac{d}{t}$ some learners write $t = dv$ or $t = \frac{v}{d}$. Test with $d = 120$, $t = 2$ and $v = 60$. Then $dv = 7200$ and $\frac{v}{d} = 0.5$, but $t = 2$. Only $t = \frac{d}{v} = \frac{120}{60} = 2$ passes the test. A test with numbers catches the error fast.
:::

::: example ex:for-mean (Make b the subject of a mean)
The mean of two marks $a$ and $b$ is $m = \frac{a + b}{2}$. Make $b$ the subject.

$$
\begin{aligned} m&=\frac{a+b}{2}&& \text{start}\\ 2m&=a+b&& \text{multiply by 2}\\ 2m-a&=b&& \text{take away } a\\ b&=2m-a&& \text{turn round} \end{aligned}
$$

Test: if $a = 12$ and you want the mean $m = 15$, you need $b = 30 - 12 = 18$. Check: $\frac{12 + 18}{2} = 15$.
:::

::: check chk:for-division
1. Make $d$ the subject of $v = \frac{d}{t}$.
2. A trip of $150$ km takes $t$ hours at $50$ km per hour. Find $t$ with a formula.
3. Make $l$ the subject of $A = lw$. For which value of $w$ is this not allowed?
4. A friend writes $t = \frac{v}{d}$ from $v = \frac{d}{t}$. Show with numbers that it is wrong.
:::
