---
title: "Power laws and log-log plots"
---

Back to the planets of the opening question. Their distances $a$ do not have equal steps, so differences and ratios of the table say little. The ratios $\frac{T}{a}$ are $0.62$, $0.85$, $1$, $1.23$, $2.28$ and $3.09$, so $T$ is not proportional to $a$. The rule appears when we take the logarithm of both quantities.

## Power models

::: definition def:fit-power-model (Power model)
A **power model** is a function
$$ y = a\,x^k \qquad \text{for } x > 0, $$
with constants $a > 0$ and $k$. The number $k$ is the *exponent* of the model, and it may be negative or a fraction.
:::

The power functions of @sec:twf-powers are power models with $a = 1$. The area of a square, $A = s^2$, and the volume of a ball, $V = \frac43\pi r^3$, are power models with $k = 2$ and $k = 3$. The time of a pendulum swing is a power model of the length with $k = \frac12$. The strength of light at the distance $r$ from a lamp is a power model of $r$ with $k = -2$, as @sec:fit-laws shows.

A power model has a test of its own. An exponential model multiplies $y$ by a fixed factor when we *add* a fixed amount to $x$. A power model multiplies $y$ by a fixed factor when we *multiply* $x$ by a fixed factor.

::: proposition prop:fit-scaling (Scaling in a power model)
Let $y = a\,x^k$ and $t > 0$. If $x$ is multiplied by $t$, then $y$ is multiplied by $t^k$, whatever the value of $x$. In particular, doubling $x$ multiplies $y$ by $2^k$.
:::

::: proof
$a\,(tx)^k = a\,t^k x^k = t^k \cdot a\,x^k$, by the laws of exponents.
:::

So in a table whose $x$ values form a geometric sequence, such as $1, 2, 4, 8$, the $y$ values of a power model form a geometric sequence too. For $y = 2x^3$ they are $2, 16, 128, 1024$: each doubling of $x$ multiplies $y$ by 8.

## The log-log plot

::: definition def:fit-loglog (Log-log plot)
Let $(x_1, y_1), \dots, (x_n, y_n)$ be data with every $x_i > 0$ and every $y_i > 0$. The **log-log plot** of the data is the plot of the points $(\log x_i, \log y_i)$. Both axes carry logarithms.
:::

::: theorem thm:fit-loglog (Power models are lines in a log-log plot)
Let $a > 0$. The points $(x, y)$ with $x > 0$ lie on the graph of the power model $y = a\,x^k$ exactly when the points $(\log x, \log y)$ lie on the line $Y = kX + c$ with $c = \log a$. Conversely, if they lie on the line $Y = kX + c$, then $y = 10^c\,x^k$.
:::

::: proof
By the laws of the product and of the power, $\log\left(a\,x^k\right) = \log a + k\log x$. So $y = a\,x^k$ gives $Y = kX + c$ with $X = \log x$, $Y = \log y$ and $c = \log a$. Conversely, if $\log y = k\log x + c$, then $y = 10^{k\log x + c} = 10^c \cdot \left(10^{\log x}\right)^k = 10^c\,x^k$.
:::

The slope of the line is the exponent $k$, and the height of the line at $X = 0$, which is at $x = 1$, is $\log a$. @fig:fit-powers shows five power functions. On ordinary axes they are curves through $(1, 1)$. In the log-log plot they are lines through the origin, and their slopes are their exponents.

::: figure fig:fit-powers {fig=s24-fit-powers width=0.9}
(a) The graphs of $x^{-1}$, $x^{1/2}$, $x$, $x^2$ and $x^3$ all pass through $(1, 1)$. (b) In the log-log plot each one is a line through the origin, with the slope $-1$, $\frac12$, 1, 2 or 3.
:::

## Kepler's third law

::: example ex:fit-kepler (The planets on a log-log plot)
The logarithms of the distances and periods of the six planets are as follows.

| planet | Mercury | Venus | Earth | Mars | Jupiter | Saturn |
|---|---|---|---|---|---|---|
| $\log a$ | $-0.412$ | $-0.141$ | 0 | 0.183 | 0.716 | 0.979 |
| $\log T$ | $-0.618$ | $-0.211$ | 0 | 0.274 | 1.074 | 1.469 |

The line through Mercury and Saturn has the slope
$$ k = \frac{1.469 - (-0.618)}{0.979 - (-0.412)} = \frac{2.087}{1.391} = 1.500. $$
The Earth lies at the origin, so the line passes through $(0, 0)$, and $c = 0$. By @thm:fit-loglog the model is $T = a^{3/2}$. Squaring both sides gives
$$ T^2 = a^3. $$
For each planet, $T^2$ and $a^3$ agree to within 0.3 per cent.
:::

This is Kepler's third law: the squares of the periods are in the same ratio as the cubes of the distances. He found it in 1618 and published it a year later [@oconnor1999ke]. @sec:fdx-orbits used it to find the period of Halley's comet. @fig:fit-kepler shows the six planets on their line, together with Uranus and Neptune, which were found much later. Uranus has $a = 19.19$, and the law predicts $19.19^{3/2} = 84.1$ years, while the measured period is $84.0$ years.

::: figure fig:fit-kepler {fig=s24-fit-kepler width=0.85}
The log-log plot of the planets. The six planets known to Kepler lie on the line of slope $\frac32$ through the origin, and so do Uranus and Neptune, drawn hollow.
:::

## Scaling in nature

Power models with simple fractions as exponents come from geometry. If a solid body is enlarged by the factor $t$ in every direction, each length is multiplied by $t$, each area by $t^2$ and the volume by $t^3$. So among bodies of the same shape, the surface area is a power model of the volume, $S = c\,V^{2/3}$.

::: example ex:fit-giant (Why giants would break)
Galileo asked why animals and trees cannot grow to any size with the same shape [@galilei1914]. A giant ten times as tall as a man, with the same shape, would weigh $10^3 = 1000$ times as much. His bones would be ten times as thick, with a cross-section $10^2 = 100$ times as large. Each square centimetre of bone would carry $\frac{1000}{100} = 10$ times the load, and the bones would break. Large animals have thicker bones for their size.
:::

The rate at which an animal uses energy at rest, its metabolic rate $P$, depends on its mass $m$. A body loses heat through its surface, so one might expect the power model $P = a\,m^{2/3}$. In 1932 Max Kleiber compared the data of animals from rats to steers on a log-log plot and found a slope close to $\frac34$ instead [@kleiber1932].

::: example ex:fit-kleiber (Mouse and elephant)
Kleiber's law is often written as $P \approx 70\,m^{3/4}$, with $m$ in kilograms and $P$ in kilocalories per day. For a mouse of $0.02$ kg it gives $70 \cdot 0.02^{3/4} \approx 3.7$ kilocalories per day, and for an elephant of 4000 kg it gives about $35\,000$. The elephant has $200\,000$ times the mass, but by @prop:fit-scaling it uses only $200\,000^{3/4} \approx 9500$ times the energy. Per kilogram, the mouse burns $200\,000^{1/4} \approx 21$ times as much as the elephant.
:::

::: pitfall pit:fit-straight-piece (A short straight piece proves little)
Over a short range of $x$, many curves look straight on a log-log plot, as they do on ordinary axes. Data that span a factor of 2 in $x$ hardly test a power model. Kepler's planets span a factor of 25 in distance, and Kleiber's animals a factor of more than $10\,000$ in mass. An exponential model, too, bends upwards in a log-log plot.
:::

## Which plot straightens which model

The three kinds of plot test three families. A line on ordinary axes means a linear model, a line in a semi-log plot means an exponential model, and a line in a log-log plot means a power model. A fourth case completes the pattern: a line in the plot of $y$ against $\log x$ means a model $y = c + k\log x$, a logarithmic model, where multiplying $x$ by a factor adds a fixed amount to $y$.

| change of $x$ | change of $y$ | model | straight plot |
|---|---|---|---|
| add $h$ | add $d$ | $y = mx + c$ | $y$ against $x$ |
| add $h$ | multiply by $r$ | $y = a\,b^x$ | $\log y$ against $x$ |
| multiply by $t$ | multiply by $t^k$ | $y = a\,x^k$ | $\log y$ against $\log x$ |
| multiply by $t$ | add $k\log t$ | $y = c + k\log x$ | $y$ against $\log x$ |

::: check chk:fit-power-laws
1. A log-log plot of some data lies on the line $\log y = 2\log x + 0.5$. Find the model.
2. For $y = 5x^3$, by which factor does $y$ change when $x$ doubles? When $x$ is multiplied by 10?
3. The table has $x = 1, 2, 4, 8$ and $y = 3, 12, 48, 192$. Is the model exponential or a power model? Find it.
4. A planet circles a star like the Sun at 4 times the distance of the Earth from the Sun. Find its period.
:::
