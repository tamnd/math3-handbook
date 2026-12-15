---
title: Decibels
---

The intensity of a sound is the power that it carries through one square metre, in watts per square metre ($\mathrm{W/m^2}$). The ear hears intensities from about $10^{-12}$ to about $10\ \mathrm{W/m^2}$, where sound starts to hurt. That is a range of 13 orders of magnitude. The ear does not judge the difference of two intensities. It judges their ratio: a step from $10^{-6}$ to $10^{-5}$ sounds about as large as a step from $10^{-5}$ to $10^{-4}$. So engineers measure sound on a logarithmic scale.

## The decibel

::: definition def:lsc-decibel (Decibel)
Let $P_1 > 0$ and $P_2 > 0$ be two powers, or two intensities. The power $P_1$ is
$$ L = 10 \log \frac{P_1}{P_2} $$
**decibels** above $P_2$. We write $L\ \mathrm{dB}$. The sound level of a sound of intensity $I$ is its level above the reference $I_0 = 10^{-12}\ \mathrm{W/m^2}$:
$$ L = 10 \log \frac{I}{I_0}\ \mathrm{dB}. $$
:::

The reference $I_0$ is close to the quietest sound of 1000 hertz that a young ear can hear, so this sound has the level $10 \log 1 = 0$ dB. Talk at one metre has about $10^{-6}\ \mathrm{W/m^2}$, so its level is $10 \log \frac{10^{-6}}{10^{-12}} = 10 \log 10^6 = 60$ dB. A level below 0 dB is possible: it means an intensity below $I_0$.

The first unit was the bel, $\log \frac{P_1}{P_2}$, named after Alexander Graham Bell. It was too large for daily use, so engineers took one tenth of it, the decibel. Ten times the logarithm is the same as ten decibels per factor of 10. To go back from decibels to ratios, we undo the logarithm (@prop:logd-cancel):
$$ \frac{P_1}{P_2} = 10^{L/10}. $$

## Rules for decibels

@fig:lsc-db-ruler shows ratios and their decibels on one scale. A factor of 10 is 10 dB, a factor of 100 is 20 dB, and a factor of 2 is about 3 dB.

::: figure fig:lsc-db-ruler {fig=s18-lsc-db-ruler width=1}
Ratios of powers (above) and their values in decibels (below). Each factor 10 adds 10 dB, and each factor 2 adds about 3 dB. A ratio below 1 has a negative value in decibels.
:::

::: proposition prop:lsc-db-rules (Rules for decibels)
1. A ratio $10^m$ is $10m$ dB, for every real $m$.
2. If the ratio $r$ is the product $r_1 r_2$ of two ratios, then the decibels of $r$ are the sum of the decibels of $r_1$ and $r_2$.
3. A factor 2 is $10 \log 2 \approx 3.01$ dB, and a factor $\frac12$ is about $-3.01$ dB.
:::

::: proof
1. $10 \log 10^m = 10m$, by @prop:logd-cancel.
2. $10 \log(r_1 r_2) = 10 \log r_1 + 10 \log r_2$, by the law of the product (@thm:logl-product).
3. $\log 2 \approx 0.30103$, and $10 \log \frac12 = -10 \log 2$ by @prop:logl-reciprocal.
:::

So $20 = 2 \cdot 10$ is $3 + 10 = 13$ dB, and $4 = 2 \cdot 2$ is about $3 + 3 = 6$ dB. With the rules, many ratios need no calculator.

::: example ex:lsc-street (From talk to a busy street)
Talk has 60 dB and a busy street has 80 dB. How many times the intensity of talk is the intensity of the street?

The difference is 20 dB, so the ratio is $10^{20/10} = 100$. The street carries 100 times the power of talk to each square metre of the ear.
:::

## Two sources together

Two sources of sound send their powers to the ear, and the powers add. The levels in decibels do not add.

::: example ex:lsc-two-equal (Two equal sources)
One machine gives 60 dB at the place of a worker. A second machine of the same kind is switched on. What is the level now?

One machine gives $I = 10^{-12} \cdot 10^{6} = 10^{-6}\ \mathrm{W/m^2}$. Two machines give $2 \cdot 10^{-6}\ \mathrm{W/m^2}$. The level is
$$ 10 \log \frac{2 \cdot 10^{-6}}{10^{-12}} = 10 \log 2 + 10 \log 10^6 \approx 3 + 60 = 63\ \mathrm{dB}. $$
:::

In the same way, $n$ equal sources give $10 \log n$ dB more than one source. Ten equal machines give $60 + 10 = 70$ dB.

::: pitfall pit:lsc-db-sum
A student says: "Two machines of 60 dB give 120 dB." But 120 dB is a factor $10^{6}$ above 60 dB, a million machines, not two. Decibels add when ratios multiply. When two powers add, convert the levels to intensities, add the intensities, and convert back.
:::

::: example ex:lsc-unequal (A loud and a quiet source)
A source of 70 dB and a source of 60 dB sound together. Find the level.

The intensities are $10^{-5}$ and $10^{-6}\ \mathrm{W/m^2}$. The sum is $1.1 \cdot 10^{-5}$, and its level is $10 \log(1.1 \cdot 10^{7}) = 70 + 10 \log 1.1 \approx 70.4$ dB.
:::

The louder source decides almost everything. @fig:lsc-two-sources shows the total level of a source of 60 dB and a second source of level $L$. The total is never more than 3 dB above the louder source, and it is close to the louder one when the two levels differ by 10 dB or more.

::: figure fig:lsc-two-sources {fig=s18-lsc-two-sources width=0.85}
The total level $T = 10 \log(10^6 + 10^{L/10})$ of a source of 60 dB and a source of $L$ dB. The dashed line is the louder of the two sources. The gap is largest, about 3 dB, when the two levels are equal.
:::

## Distance and safety

Far from a small source, its power spreads over a sphere. The area of a sphere grows as the square of its radius $r$, so the intensity is proportional to $\frac{1}{r^2}$. If we double the distance, the intensity falls by the factor 4, and the level falls by $10 \log 4 \approx 6$ dB. If we go 10 times as far, the level falls by $10 \log 100 = 20$ dB.

A sound of 85 dB heard for 8 hours a day for many years can harm the ear. The National Institute for Occupational Safety and Health in the United States recommends this limit for workers [@niosh1998]. Each 3 dB more doubles the intensity, so the safe time is halved. @fig:lsc-safe-time shows the times. At 100 dB, a level of loud headphones or a club, the safe time is about 15 minutes a day.

::: figure fig:lsc-safe-time {fig=s18-lsc-safe-time width=0.75}
Daily times of safe listening: 8 hours at 85 dB, and half the time for each 3 dB more. Equal steps in decibels give equal factors in time.
:::

::: check chk:lsc-decibels
1. Convert the ratios 1000, 50 and 0.001 to decibels.
2. A sound has 45 dB. What is its intensity?
3. Three equal fans give 55 dB together. What does one fan give?
4. A speaker gives 90 dB at 1 m. What is the level at 4 m?
:::
