---
title: "Scales that multiply: decibels, pH and earthquake magnitudes"
---

The quietest sound that a young ear can hear carries about $10^{-12}$ watts through each square metre. A jet engine 30 m away carries about 10 watts through each square metre. The second number is ten million million times the first. Yet the ear hears both sounds, and nobody says "the jet is ten million million times as loud". People say that the jet has about 130 decibels and that a whisper has about 30. @fig:lsc-opening shows the sounds of daily life on this scale.

::: figure fig:lsc-opening {fig=s18-lsc-opening width=1}
A ladder of sounds. Above the line, the sound level in decibels. Below it, the intensity in watts per square metre. Each step of 10 dB multiplies the intensity by 10, so the 130 dB of a jet are $10^{13}$ times the intensity at the threshold of hearing.
:::

Why do the numbers 0 to 130 describe a range of 13 powers of 10? The answer is the [[common-logarithm|common logarithm]]. The decibel counts the factors of 10 in a ratio, and so do the scale of acidity, the magnitude of an earthquake and the magnitude of a star. In each of these scales, adding a fixed number multiplies the quantity by a fixed factor. In this chapter we study these scales that multiply. We read them, we compute with them, and we learn the errors that people make when they forget that the scale is logarithmic.

::: note {for=teachers}
@sec:lsc-orders defines the order of magnitude and the logarithmic scale, and proves that the middle of two numbers on a logarithmic scale is their geometric mean. @sec:lsc-decibels, @sec:lsc-ph and @sec:lsc-earthquakes treat three scales with real data. Each uses the laws of logarithms from Chapter 8 in the same way, so students can compare them. @sec:lsc-stars-music adds the magnitudes of stars, where the scale runs backwards, and the semitones of music, where the base is 2. Plan one lesson for each section. A sound meter app on a phone, or a set of pH strips, makes good class work.
:::

## Goals

After this chapter you can:

1. find the order of magnitude of a number, and place numbers on a logarithmic scale;
2. convert a ratio of powers into decibels and back, and find the level of two sources together;
3. compute the pH of a solution from its concentration of hydrogen ions, and back;
4. compare two earthquakes by the amplitude and by the energy of their waves;
5. compare the brightness of two stars from their magnitudes, and count the semitones between two notes.

## What you need

From Chapter 7 you need the [[common-logarithm|common logarithm]]: $\log x = \log_{10} x$ is the exponent $y$ with $10^y = x$. Also $10^{\log x} = x$ and $\log 10^y = y$ (@prop:logd-cancel), and the [[log-function|logarithmic function]] increases (@thm:logd-inverse). From Chapter 8 you need the [[laws-of-logarithms|laws of logarithms]], in particular $\log(xy) = \log x + \log y$, $\log \frac{x}{y} = \log x - \log y$ and $\log x^r = r \log x$, and the [[change-of-base|change of base]] for $\log_2$. You also need [[scientific-notation|scientific notation]], such as $3.2 \cdot 10^5$, from S15.
