---
title: "Back in time"
---

A culture of bacteria has 1000 cells now, and it doubles every hour. In 3 hours it has $1000 \cdot 2^3 = 8000$ cells. How many cells did it have 3 hours ago?

## Negative steps

Going back one hour undoes one doubling, so it halves the count. One hour ago there were 500 cells, two hours ago 250, and three hours ago 125. With a [[negative-exponent]] from S15 (@def:exp-negative), the count three hours ago is
$$ 1000 \cdot 2^{-3} = 1000 \cdot \frac18 = 125. $$
So the rule $1000 \cdot 2^t$ works for the past too, with negative $t$ (@fig:dbl-timeline).

::: figure fig:dbl-timeline {fig=s18-dbl-timeline width=0.95}
A time line in hours, with $t = 0$ now. Above each hour is the count $1000 \cdot 2^t$ of the culture: 125, 250, 500 in the past, 1000 now, and 2000, 4000, 8000 in the future. Each step to the right doubles the count, and each step to the left halves it.
:::

::: proposition prop:dbl-all-integers (Growth at every integer time)
Let $a > 0$ and $b > 0$, and put $Q(t) = a \cdot b^t$ for every integer $t$. Then:

1. $Q(t + 1) = b \cdot Q(t)$ for every integer $t$, positive, zero or negative;
2. $Q(s + t) = Q(s) \cdot b^t$ for all integers $s$ and $t$.
:::

::: proof
The laws of exponents hold for all integer exponents (@thm:exp-laws-integers). So $b^{t+1} = b^t \cdot b$, and $Q(t + 1) = a \cdot b^t \cdot b = b \cdot Q(t)$. In the same way, $b^{s+t} = b^s \cdot b^t$ gives $Q(s + t) = a \cdot b^s \cdot b^t = Q(s) \cdot b^t$.
:::

Part 2 says that the time when we start does not matter. From any time $s$, after $t$ more steps the quantity is multiplied by $b^t$. The law of exponents $b^{s+t} = b^s b^t$ is a law of growth: growing for $s$ steps and then for $t$ steps is growing for $s + t$ steps.

## Decay is growth run backwards

Halving is doubling run backwards. In symbols, $\left(\frac12\right)^t = \frac{1}{2^t} = 2^{-t}$. In general, $\left(\frac1b\right)^t = b^{-t}$ for every integer $t$. So the values of a decay with factor $\frac1b$ are the values of a growth with factor $b$, read from right to left (@fig:dbl-mirror).

::: figure fig:dbl-mirror {fig=s18-dbl-mirror width=0.8}
The points $(t, 2^t)$ and $\left(t, \left(\frac12\right)^t\right)$ for $t = -3, \dots, 3$. Each set of points is the mirror image of the other in the vertical axis, because $\left(\frac12\right)^t = 2^{-t}$. Both pass through $(0, 1)$.
:::

## Changing the step

A culture doubles every 20 minutes. In one hour there are three steps of 20 minutes, so the factor per hour is $2^3 = 8$. In a day of 24 hours there are 72 steps, so the factor per day is $2^{72} \approx 4.7 \times 10^{21}$. A longer step has the factor $b^k$, by the law $\left(b^k\right)^n = b^{kn}$ (@fig:dbl-steps).

::: figure fig:dbl-steps {fig=s18-dbl-steps width=0.9}
One hour as three steps of 20 minutes. Each short step multiplies by 2, so the hour multiplies by $2 \cdot 2 \cdot 2 = 8$. Below, the question for a step of 10 minutes: which factor, used twice, gives 2?
:::

::: example ex:dbl-decade
A town grows by 3 % a year. By which factor does it grow in 10 years? In 30 years?

The factor per year is $1.03$. The factor for 10 years is $1.03^{10} \approx 1.344$, a growth of about 34 %. The factor for 30 years is $1.03^{30} = \left(1.03^{10}\right)^3 \approx 1.344^3 \approx 2.43$. In 30 years the town more than doubles.
:::

Now go the other way. A culture grows by the factor 8 each hour. What is its factor per 20 minutes? It is a number $c$ with $c^3 = 8$, so $c = 2$. What is its factor per 10 minutes? A number $c$ with $c^6 = 8$, that is, $c^2 = 2$. So $c = \sqrt2 \approx 1.414$, the square root of S15. And its factor per minute? We need a number $c$ with $c^{60} = 8$, or $c^{20} = 2$. Chapter 2 gives this number a name, the root $\sqrt[20]{2}$, and writes it as a power: $2^{1/20}$.

::: pitfall pit:dbl-divide-factor (Do not divide the factor)
"The factor per hour is 8, so the factor per 20 minutes is $\frac83$." This is false: three steps with the factor $\frac83$ give $\left(\frac83\right)^3 \approx 19$, not 8. Factors of steps multiply, so a step of one third of an hour has a factor whose cube is 8. Dividing the time divides the exponent, not the factor.
:::

::: check chk:dbl-back-in-time
1. A quantity is 640 now and doubles each year. What was it 4 years ago?
2. Write $\left(\frac13\right)^{-2}$ and $3^{-2}$ as fractions or whole numbers.
3. A price grows by 2 % a month. Write its factor for a year of 12 months, and compute it to three decimal places.
4. A culture triples every 30 minutes. What is its factor per 2 hours? Per 15 minutes?
:::
