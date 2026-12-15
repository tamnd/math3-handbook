---
title: Stars and music
---

Two more scales that multiply are much older than the decibel. Astronomers have sorted the stars by brightness for about two thousand years, and musicians have built their scales from ratios of frequencies. Both use logarithms, and both show that the base of the logarithm and the direction of the scale are choices.

## The magnitudes of stars

Ancient astronomers sorted the stars that the eye can see into six classes. The brightest stars were of the first magnitude, and the faintest were of the sixth. The eye judges brightness by ratios, as the ear judges sound, so equal steps of magnitude were roughly equal factors of brightness. In 1856 Norman Pogson measured the stars with instruments and proposed an exact rule: five steps of magnitude are a factor of 100 in brightness [@pogson1856].

Let $F_1$ and $F_2$ be the brightness of two stars, measured as the power of their light that reaches one square metre on the Earth, and let $m_1$ and $m_2$ be their magnitudes. Pogson's rule is
$$ m_1 - m_2 = -2.5 \log \frac{F_1}{F_2}, \qquad \frac{F_1}{F_2} = 10^{-0.4 (m_1 - m_2)}. $$
The minus sign makes the scale run backwards: a brighter star has a smaller magnitude. For $m_1 - m_2 = -5$ the ratio is $10^{2} = 100$, as Pogson wanted.

::: proposition prop:lsc-pogson (Pogson's ratio)
A star that is one magnitude brighter than another sends $100^{1/5} = 10^{0.4} \approx 2.512$ times as much light.
:::

::: proof
Put $m_1 - m_2 = -1$ in the rule: $\frac{F_1}{F_2} = 10^{0.4} = (10^2)^{1/5} = 100^{1/5}$, by the laws of exponents. A calculator gives $10^{0.4} \approx 2.512$.
:::

So the chain from the sixth to the first magnitude is $1, 2.51, 6.31, 15.8, 39.8, 100$. The scale also goes past its ancient ends. The brightest objects in the sky have negative magnitudes, as @fig:lsc-stars shows.

::: figure fig:lsc-stars {fig=s18-lsc-stars width=1}
Rounded magnitudes of some objects in the sky, as seen from the Earth. Brighter objects are to the left. The faintest stars seen with the eye on a dark night have a magnitude of about 6.
:::

::: example ex:lsc-sun-moon (The Sun and the full Moon)
The Sun has the magnitude $-26.7$ and the full Moon has $-12.7$. How many times as bright as the full Moon is the Sun?

The difference is $m_1 - m_2 = -26.7 - (-12.7) = -14$. The ratio is $10^{0.4 \cdot 14} = 10^{5.6} \approx 400\,000$.
:::

::: pitfall pit:lsc-backwards
On the scale of stars, a larger number means a fainter star. Sirius, with $-1.5$, is brighter than Polaris, with $2.0$, by the factor $10^{0.4 \cdot 3.5} \approx 25$. If you forget the minus sign, you get the factor $\frac{1}{25}$, and Polaris looks like the brighter star.
:::

## Semitones and cents

A note of music is a vibration with a frequency $f$, in hertz (vibrations per second). The orchestra tunes to the note A4 with 440 Hz. The note one octave higher, A5, has twice the frequency, 880 Hz. Today's pianos divide the octave into 12 equal semitones. Equal means equal ratios, because the ear judges ratios of frequencies: each semitone multiplies the frequency by $2^{1/12} \approx 1.0595$. @fig:lsc-semitones shows the 13 notes from A4 to A5. Their steps in hertz grow from about 26 to about 49, but they sound equal.

::: figure fig:lsc-semitones {fig=s18-lsc-semitones width=0.85}
The frequency $f = 440 \cdot 2^{n/12}$ Hz of the note $n$ semitones above A4. Equal steps in $n$ multiply $f$ by $2^{1/12}$.
:::

So the number of semitones from a frequency $f_1$ up to a frequency $f_2$ is
$$ n = 12 \log_2 \frac{f_2}{f_1} = 12 \, \frac{\log(f_2/f_1)}{\log 2}, $$
by the [[change-of-base|change of base]]. Musicians split each semitone into 100 cents, so the octave has 1200 cents and the interval from $f_1$ to $f_2$ has $1200 \log_2 \frac{f_2}{f_1}$ cents. This is a scale like the decibel with the base 2: a factor 2 is 12 semitones, as a factor 10 is 10 dB.

::: example ex:lsc-piano (The range of a piano)
The lowest note of a piano has 27.5 Hz and the highest has about 4186 Hz. How many semitones and octaves are there between them?

We compute $12 \log_2 \frac{4186}{27.5} = 12 \cdot \frac{\log 152.2}{\log 2} \approx 12 \cdot 7.25 = 87$. So the range is 87 semitones, or about 7.25 octaves. The piano has $87 + 1 = 88$ notes.
:::

In Chapter 7 we proved that $\log_2 3$ is irrational (@prop:logd-irrational), so no number of equal semitones gives the pure fifth $\frac32$ exactly. In cents the pure fifth is $1200 \log_2 1.5 \approx 701.96$, and the piano's fifth is 700. The difference of about 2 cents is too small for most listeners to notice.

## One pattern

All the scales of this chapter measure a ratio by its logarithm. In each of them, adding a fixed number multiplies the quantity by a fixed factor. A step of 10 dB is a factor 10 in power, and one step of pH is a factor $\frac{1}{10}$ in the concentration. One step of an earthquake is a factor 10 in amplitude. One magnitude of a star is a factor $\frac{1}{2.512}$ in brightness, and one semitone is a factor $2^{1/12}$ in frequency. The zero of each scale is a chosen reference.

::: check chk:lsc-stars-music
1. Vega has the magnitude 0 and a star has the magnitude 5. Which is brighter, and by what factor?
2. Venus can reach $-4.6$. Compare it with Sirius at $-1.5$.
3. How many semitones are there from 440 Hz to 660 Hz?
4. What frequency is 3 semitones above 440 Hz?
:::
