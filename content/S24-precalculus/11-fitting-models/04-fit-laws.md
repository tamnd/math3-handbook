---
title: "Models from laws"
---

So far the data came first, and we looked for a function that fits them. Often we know a law before we measure anything: the speed is constant, the money grows by a fixed percentage, the light spreads over a sphere. Then the law tells us the family of the model, and one or two measurements give its constants.

## Proportional reasoning

Many laws say that one quantity is proportional to a power of another. "The distance is proportional to the time" is the [[proportional-relationship|proportional relationship]] $d = kt$. "The area is proportional to the square of the length" says $A = kL^2$. "The force is inversely proportional to the square of the distance" says $F = \frac{k}{r^2}$, which extends the [[inverse-proportion|inverse proportion]] of S9. All three are power models with a known exponent.

::: proposition prop:fit-one-point (One measurement fixes the constant)
Let $y = k\,x^n$ with a known exponent $n$, and let one measurement give $y_1$ at $x_1 > 0$. Then $k = \frac{y_1}{x_1^n}$, and
$$ y = y_1 \left(\frac{x}{x_1}\right)^n \qquad \text{for every } x > 0. $$
:::

::: proof
The measurement gives $y_1 = k\,x_1^n$, so $k = \frac{y_1}{x_1^n}$. Then $y = \frac{y_1}{x_1^n}\,x^n = y_1\left(\frac{x}{x_1}\right)^n$.
:::

The second form is the one to use in practice. It needs no constant at all, only the ratio $\frac{x}{x_1}$ and the exponent.

::: example ex:fit-free-fall (Free fall)
Galileo found that a body falling from rest covers a distance proportional to the square of the time [@galilei1914]. So $d = kt^2$. A stone dropped from a bridge falls $19.6$ metres in 2 seconds. In 3 seconds it falls $19.6 \cdot \left(\frac32\right)^2 = 44.1$ metres. With $k = \frac{19.6}{4} = 4.9$, the stone falls $4.9$, $14.7$, $24.5$ and $34.3$ metres in the first four seconds, one by one. These are in the ratio $1 : 3 : 5 : 7$, as Galileo observed, and their differences are all $9.8$. So the table of $d$ has constant second differences, as @thm:fit-quadratic predicts.
:::

::: example ex:fit-inverse-square (The inverse square law)
A lamp sends out light equally in all directions. At the distance $r$ the light spreads over a sphere with the area $4\pi r^2$. The same amount of light crosses every such sphere, so its strength per square metre is
$$ I = \frac{P}{4\pi r^2}, $$
where $P$ is the power of the lamp. This is a power model of $r$ with $k = -2$. A lamp that gives 400 lux at $0.5$ metres gives $400 \cdot 3^{-2} \approx 44$ lux at $1.5$ metres, three times as far.
:::

## Growth and decay laws

A law that speaks of a fixed percentage gives an exponential model, as in the [[compound-interest|compound interest]] of S9 and the exponential models of S18.

::: proposition prop:fit-percent (Constant percentage change)
Let a quantity $Q$ change by the same percentage $p$ in each period of length $h$, so that $Q(t + h) = \left(1 + \frac{p}{100}\right) Q(t)$. Then at the times $t = 0, h, 2h, \dots$,
$$ Q(t) = Q(0) \cdot b^t \qquad \text{with } b = \left(1 + \frac{p}{100}\right)^{1/h}. $$
For a decrease, $p$ is negative.
:::

::: proof
The values $Q(0), Q(h), Q(2h), \dots$ form a geometric sequence with the ratio $r = 1 + \frac{p}{100}$, so $Q(jh) = Q(0)\,r^j$. With $t = jh$ we get $r^j = r^{t/h} = \left(r^{1/h}\right)^t = b^t$.
:::

Using $Q(0) \cdot b^t$ between whole periods too is a further assumption. It suits populations and radioactive atoms.

Isaac Newton stated a law of cooling in 1701: a hot body cools at a rate proportional to the excess of its temperature over that of its surroundings [@newton1701]. In terms of percentages, the excess loses the same fraction of itself in each minute.

::: proposition prop:fit-newton (Newton's law of cooling)
Let a body cool in a room at the temperature $R$, and let its excess $T - R$ shrink by the same factor $b$, with $0 < b < 1$, in each minute. Then at whole minutes $t$,
$$ T(t) = R + (T_0 - R)\,b^t, $$
where $T_0$ is the temperature at $t = 0$.
:::

::: proof
The excess $E(t) = T(t) - R$ satisfies $E(t + 1) = b\,E(t)$. So $E(0), E(1), E(2), \dots$ is a geometric sequence with the ratio $b$, and $E(t) = E(0)\,b^t = (T_0 - R)\,b^t$. Adding $R$ gives the formula.
:::

The model of the coffee in @ex:fit-cooling has this form, with $R = 20$, $T_0 = 90$ and $b = 0.968$. The law explains why we had to subtract the room temperature: the law speaks of the excess, not of the temperature.

## Checking units

The two sides of a model must have the same units, and so must the terms of a sum. In $d = 0.3v + 0.005v^2$, with $v$ in km/h, the number $0.3$ has the unit metres per km/h. In $a \cdot b^t$ the factor $b$ belongs to one period: 3 per cent a year is $b = 1.03$ per year, but $1.03^{1/12} \approx 1.0025$ per month. The input of $\sin$ and $\log$ must be a pure number. The units can even find a law.

::: example ex:fit-pendulum (A law from its units)
The time $T$ of a swing of a pendulum depends on its length $L$, in metres, and on the pull of gravity $g$, in metres per second squared, and on nothing else. Suppose that $T = C\,L^p\,g^q$ with a pure number $C$. The units give
$$ \text{s} = \text{m}^p \cdot \text{m}^q\,\text{s}^{-2q}. $$
The seconds give $1 = -2q$, and the metres give $0 = p + q$. So $q = -\frac12$ and $p = \frac12$, and $T = C\sqrt{\frac{L}{g}}$. So the units show that a pendulum four times as long swings twice as slowly. Physics finds $C = 2\pi$ for small swings.
:::

## Periodic models

Situations that repeat call for a [[sinusoid|sine wave]]. The hours of daylight, the height of the tide and the temperature over a year all rise and fall with a fixed period $P$. A sine model has the form
$$ y = D + A\sin\left(\frac{2\pi}{P}(t - t_0)\right), $$
with the midline $D$, the [[amplitude|amplitude]] $A > 0$, the period $P$ and the shift $t_0$, as in @sec:twf-waves.

::: proposition prop:fit-sine (Reading a sine model)
The sine model above has the largest value $D + A$ and the smallest value $D - A$. So
$$ D = \frac{\max + \min}{2}, \qquad A = \frac{\max - \min}{2}. $$
It crosses the midline upwards at $t = t_0$ and reaches its largest value a quarter period later.
:::

::: proof
The sine takes the values in $[-1, 1]$, so $y$ takes the values in $[D - A, D + A]$. Adding and subtracting $D + A = \max$ and $D - A = \min$ gives $D$ and $A$. At $t = t_0$ the input of the sine is 0, where the sine is 0 and rises, and at $t = t_0 + \frac{P}{4}$ the input is $\frac{\pi}{2}$, where the sine is 1.
:::

::: example ex:fit-daylight (Daylight in London)
In London the longest day has about $16.6$ hours of daylight and the shortest about $7.8$ hours. So $D = 12.2$ and $A = 4.4$. The period is $P = 365$ days. The day and the night have equal length at the spring equinox, about day 80 of the year, so $t_0 = 80$, and the hours of daylight on day $t$ are
$$ H(t) = 12.2 + 4.4\sin\left(\frac{2\pi}{365}(t - 80)\right). $$
On 1 May, day 121, the model gives $12.2 + 4.4\sin(0.706) \approx 15.1$ hours.
:::

@fig:fit-daylight shows the model over a year. Its largest value comes a quarter period after day 80, at about day 171, in late June.

::: figure fig:fit-daylight {fig=s24-fit-daylight width=0.85}
The sine model of @ex:fit-daylight for the hours of daylight in London. The midline is at $12.2$ hours, and the wave swings $4.4$ hours above and below it.
:::

## Choosing a model

The description of a situation often names the family of its model. A constant rate gives a line, and a constant rate of change of the rate, as in free fall, a quadratic. A constant percentage gives an exponential, and an excess over a level that shrinks by a constant percentage gives $L + (y_0 - L)\,b^t$. Scaling with a size gives a power model, and a situation that repeats gives a sine model. Growth that starts like an exponential and levels off below a ceiling calls for the [[logistic-function|logistic model]] of @def:twf-logistic.

::: pitfall pit:fit-same-start (The first values do not decide)
A town has 10 000 people. One plan says that it grows by 500 people a year, and another that it grows by 5 per cent a year. Both give 10 500 after one year. After 10 years they give 15 000 and about 16 300, and after 30 years 25 000 and about 43 200. A few values at the start cannot tell the two models apart, but the reason for the growth can. Ask what the law is before you trust the curve.
:::

::: check chk:fit-laws
1. The volume of a ball is proportional to the cube of its radius. A ball of radius 3 cm has the volume 113 cm³. Find the volume of a ball of radius 6 cm.
2. Name the family of a model for each quantity. (a) The water in a tank that fills at 12 litres per minute. (b) A debt that grows by 1 per cent a month. (c) The height of the tide. (d) A cup of tea that cools in a room.
3. A population grows by 4 per cent a year. Find its growth factor per month.
4. A sine model has the largest value 25, the smallest value 5 and the period 12 months. Find $D$ and $A$.
:::
