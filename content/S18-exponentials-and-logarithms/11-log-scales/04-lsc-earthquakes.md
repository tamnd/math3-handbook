---
title: The magnitude of an earthquake
---

A seismograph draws the shaking of the ground as a wavy line. A small earthquake moves the pen of the instrument by a fraction of a millimetre. A large one, at the same distance, moves it so far that the line leaves the paper. In 1935 Charles Richter, at the seismological laboratory in Pasadena, wanted one number for the size of each earthquake in southern California [@richter1935]. The amplitudes that he measured covered many orders of magnitude, so he used their logarithm.

## Richter's definition

Richter used one type of seismograph, and he corrected each reading to the distance of 100 km from the centre of the earthquake. We state his scale for this distance.

::: definition def:lsc-magnitude (Magnitude of an earthquake)
Let $A$ be the largest amplitude, in millimetres, drawn by a standard seismograph at 100 km from the centre of an earthquake. The **magnitude of an earthquake** is
$$ M = \log \frac{A}{A_0}, \qquad A_0 = 0.001\ \mathrm{mm}. $$
:::

An earthquake that moves the pen by 1 mm at 100 km has the magnitude $\log \frac{1}{0.001} = \log 1000 = 3$. One with 10 mm has the magnitude 4. @fig:lsc-seismogram shows the two records at one scale. For other distances the seismologist corrects $A$ with a table, because the waves become weaker on their way.

::: figure fig:lsc-seismogram {fig=s18-lsc-seismogram width=1}
Two records drawn at the same scale, 100 km from the centre. (a) The largest swing is 1 mm, so $M = 3$. (b) The largest swing is 10 mm, so $M = 4$.
:::

::: proposition prop:lsc-amplitude (One step is a factor 10 in amplitude)
Let two earthquakes have the magnitudes $M_1$ and $M_2$ and the amplitudes $A_1$ and $A_2$ at 100 km. Then
$$ M_1 - M_2 = \log \frac{A_1}{A_2}, \qquad \frac{A_1}{A_2} = 10^{M_1 - M_2}. $$
So each step of 1 in the magnitude multiplies the amplitude by 10.
:::

::: proof
By the law of the quotient (@thm:logl-quotient), $M_1 - M_2 = (\log A_1 - \log A_0) - (\log A_2 - \log A_0) = \log A_1 - \log A_2 = \log \frac{A_1}{A_2}$. The second formula follows by @prop:logd-cancel.
:::

The reference $A_0$ drops out of the difference. A magnitude can be negative: a tiny tremor with $A = 0.0001$ mm at 100 km has $M = -1$. A magnitude has no upper limit in the formula, but the rocks of the Earth set one. The largest earthquake ever recorded, in Chile in 1960, had a magnitude of about 9.5.

::: pitfall pit:lsc-twice
"An earthquake of magnitude 8 is twice as strong as one of magnitude 4." No. The difference is 4 steps, so the amplitude of the first is $10^4 = 10\,000$ times the amplitude of the second. A scale that multiplies does not support statements such as "twice the magnitude, twice the size".
:::

## The energy of an earthquake

The amplitude is not the whole story. A large earthquake also shakes for a longer time and over a larger area. In the 1950s, Beno Gutenberg and Richter related the magnitude to the energy $E$ of the waves [@gutenberg1956]. In joules, their relation is about
$$ \log E = 1.5 M + 4.8. $$

::: proposition prop:lsc-energy (One step is a factor 32 in energy)
If two earthquakes have the magnitudes $M_1$ and $M_2$, the ratio of their energies is
$$ \frac{E_1}{E_2} = 10^{1.5 (M_1 - M_2)}. $$
One step of magnitude multiplies the energy by $10^{1.5} \approx 31.6$, and two steps multiply it by $10^3 = 1000$.
:::

::: proof
Subtract the two relations: $\log E_1 - \log E_2 = 1.5 M_1 - 1.5 M_2$. By the law of the quotient, $\log \frac{E_1}{E_2} = 1.5 (M_1 - M_2)$, and @prop:logd-cancel gives the ratio. Finally $10^{1.5} = 10\sqrt{10} \approx 31.6$.
:::

So one step is about 32 times the energy, and two steps are about $32 \cdot 32 \approx 1000$ times. @fig:lsc-energy draws these factors as blocks.

::: figure fig:lsc-energy {fig=s18-lsc-energy width=0.7}
The energy of an earthquake as blocks. One block for the magnitude $M$, 32 blocks for $M + 1$, and $32 \cdot 32 = 1024$ blocks, about 1000, for $M + 2$.
:::

::: example ex:lsc-japan-haiti (Japan and Haiti)
The earthquake in Haiti in January 2010 had the magnitude 7.0. The earthquake off the coast of Japan in March 2011 was first reported with the magnitude 9.0. Compare them with these values. (The catalogue of the USGS now gives 9.1 for Japan [@usgs2026].)

The difference is 2. By @prop:lsc-amplitude the amplitude ratio is $10^2 = 100$, and by @prop:lsc-energy the energy ratio is $10^3 = 1000$. Some books say that the Japanese earthquake was "100 times stronger" [@abramson2021]. That is true for the amplitude, and the energy was about 1000 times as large. When you compare two earthquakes, say which ratio you mean.
:::

::: example ex:lsc-magnitude-6 (An earthquake of magnitude 6)
Find the energy of an earthquake of magnitude 6.

The relation gives $\log E = 1.5 \cdot 6 + 4.8 = 13.8$, so $E = 10^{13.8} \approx 6.3 \cdot 10^{13}$ joules. This is about the energy of the atomic bomb that destroyed Hiroshima in 1945, which was about 15 kilotons of explosive, or $6.3 \cdot 10^{13}$ joules [@malik1985]. An earthquake of magnitude 9 has $10^{4.5} \approx 32\,000$ times as much.
:::

The energy rule also tells us that doubling the energy adds only $\frac{\log 2}{1.5} \approx 0.2$ to the magnitude. So a news report that changes a magnitude from 6.8 to 7.0 says that the energy is about twice the first estimate.

## How often the Earth shakes

Small earthquakes are common and large ones are rare. @fig:lsc-count shows rounded counts for the whole Earth in one year. It is a [[semi-log-graph|semi-log graph]], as in Chapter 10: the vertical axis is a logarithmic scale. The points lie close to a line: each step of magnitude has about 10 times fewer earthquakes.

::: figure fig:lsc-count {fig=s18-lsc-count width=0.9}
Earthquakes per year on the whole Earth, rounded averages of the years 1990 to 2019 [@usgs2026]. About 1500 have a magnitude from 5 to 5.9 and about 140 from 6 to 6.9. About 14 have a magnitude from 7 to 7.9, and about 1 has 8 or more. The vertical axis is logarithmic.
:::

Richter's scale stops working for the largest earthquakes. Above a magnitude of about 7, its readings grow more slowly than the energy. In 1979 Thomas Hanks and Hiroo Kanamori defined the moment magnitude, which is computed from the size of the fault and the slip along it [@hanks1979]. It is again a logarithm, and it agrees with Richter's scale for middle sized earthquakes. The news reports this magnitude today.

::: check chk:lsc-earthquakes
1. A standard seismograph at 100 km draws an amplitude of 25 mm. Find the magnitude.
2. Compare an earthquake of magnitude 5.5 with one of magnitude 3.5 by amplitude and by energy.
3. How many earthquakes of magnitude 6 give the energy of one earthquake of magnitude 7?
4. By how much does the magnitude grow when the energy is multiplied by 10?
:::
