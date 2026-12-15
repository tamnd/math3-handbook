---
title: Finding the percent change
---

A sunflower was 40 cm tall on Monday. A week later it is 52 cm tall. By what percent did it grow? Here you know the old value and the new value, and you look for the percent. @fig:pch-find shows the two heights.

::: figure fig:pch-find {fig=s9-pch-find width=1}
A sunflower grows from 40 cm to 52 cm. The change is $52 - 40 = 12$ cm. The percent change compares the change, 12 cm, with the old height, 40 cm.
:::

## Change over the old value

::: definition def:pch-change (Percent change) {lean="none: the name of a number; the proposition of this section states how to find it"}
The **percent change** from an old value to a new value is the change, written as a percent of the old value. It is an increase when the new value is larger, and a decrease when the new value is smaller.
:::

The change is the part, and the old value is the whole. So the percent change is the percent that one quantity is of another, as in @prop:pct-what.

::: proposition prop:pch-change (The percent change)
A quantity changes from an old value $x$ to a new value $y$, and $x$ is not 0. Then the percent change is $\tfrac{y - x}{x} \times 100$ %. It is also $\left(\tfrac{y}{x} - 1\right) \times 100$ %, with the multiplier $\tfrac{y}{x}$.
:::

::: proof
The change $y - x$ is a part of the whole $x$. By @prop:pct-what, it is $\tfrac{y - x}{x} \times 100$ % of $x$. And $\tfrac{y - x}{x} = \tfrac{y}{x} - \tfrac{x}{x} = \tfrac{y}{x} - 1$. A negative result is a decrease: the change $y - x$ is negative when $y$ is smaller than $x$.
:::

For the sunflower, the change is 12 cm, and $\tfrac{12}{40} = 0.3$. So the sunflower grew by 30 %. With the multiplier: $\tfrac{52}{40} = 1.3$, and $1.3 - 1 = 0.3$, which is 30 %.

::: example ex:pch-fall (A price that falls)
A phone cost 250 last year. Now it costs 200. What is the percent change?

The change is $200 - 250 = -50$. And $\tfrac{-50}{250} = -0.2$, which is $-20$ %. The price went down by 20 %. With the multiplier: $\tfrac{200}{250} = 0.8$, and $0.8 - 1 = -0.2$.
:::

::: example ex:pch-class (Two classes)
Class A grew from 20 to 25 learners. Class B grew from 32 to 38 learners. Which class grew by the larger percent?

Class A: the change is 5, and $\tfrac{5}{20} = 0.25$, so 25 %. Class B: the change is 6, and $\tfrac{6}{32} = 0.1875$, so 18.75 %. Class B gained more learners, but class A grew by the larger percent, because its old size was smaller.
:::

A percent change compares changes in quantities of different sizes. A change of 5 learners is a large change for a class of 20, and a small change for a school of 600.

::: pitfall pit:pch-wrong-whole (Divide by the old value)
A price goes from 40 to 50. Leo divides the change by the new price: $\tfrac{10}{50} = 0.2$, so 20 %. But the whole of a change is the old value. The right answer is $\tfrac{10}{40} = 0.25$, so 25 %. Ask: "a change from what?" The value after "from" is the whole.
:::

::: pitfall pit:pch-points (Percent and percentage points)
A bank paid 2 % a year last year and pays 3 % a year this year. The rate went up by 1 percentage point, because $3 - 2 = 1$. But the percent change of the rate is $\tfrac{1}{2} \times 100 = 50$ %. A percentage point is a difference of two percents. A percent change is a [[ratio]] to the old value.
:::

::: check chk:pch-change
1. A plant grows from 25 cm to 33 cm. Find the percent change.
2. A car cost 9000 and now costs 7200. Find the percent change.
3. Find the multiplier and the percent change for a change from 80 to 140.
:::
