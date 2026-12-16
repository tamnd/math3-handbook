---
title: "Which function fits? Models from data and from laws"
---

In 1600 astronomers knew six planets. For each one they knew its mean distance $a$ from the Sun, measured with the distance of the Earth as the unit, and the time $T$ of one orbit in years. Mercury has $a = 0.387$ and $T = 0.241$, Mars has $a = 1.524$ and $T = 1.881$, Jupiter has $a = 5.203$ and $T = 11.862$, and Saturn has $a = 9.537$ and $T = 29.457$. Saturn is 9.5 times as far out as the Earth, but its year is 29.5 times as long. Is there a rule that links $T$ to $a$? Johannes Kepler looked for one for many years.

::: figure fig:fit-opening {fig=s24-fit-opening width=0.85}
The six planets known in 1600, with the distance $a$ from the Sun in units of the distance of the Earth across, and the period $T$ in years up. The points lie on a curve that bends upwards. Which function is it?
:::

@fig:fit-opening shows the six points. They lie on a smooth curve, but a parabola, an exponential and many other functions bend upwards too. This chapter is about the choice of a function for data or for a situation. We learn to read the family of a model from a table: from its differences, from its ratios, and from two plots with logarithmic scales that turn the right family into a straight line. Then we build models from laws instead of data, and we measure how well a model fits. In @sec:fit-power-laws the planets give up their rule.

::: note {for=teachers}
@sec:fit-differences to @sec:fit-power-laws read the family of a model from a table: differences for lines and parabolas, ratios and the semi-log plot for exponentials, and the log-log plot for power models. @sec:fit-laws builds models from laws and checks their units, and @sec:fit-residuals judges a fit with residuals and shows the idea of least squares. Students often take differences of a table whose steps are not equal, or the logarithm of a temperature instead of its excess over the room. They also trust a model far outside its data. A spreadsheet saves time, but students should compute one table of each kind by hand.
:::

## Goals

After this chapter you can:

1. decide from the differences of a table with equal steps whether a linear or a quadratic model fits, and find the model;
2. decide from the ratios whether an exponential model fits, draw a semi-log plot, and read the growth factor, the starting value and the doubling time or the half-life from its line;
3. draw a log-log plot, recognise a power model as a line in it, and read the exponent from the slope;
4. build a model from a description or a law, check its units, and choose among linear, quadratic, exponential, power, periodic and logistic models;
5. compute residuals, fit a line by hand through the point of the means, read a residual plot, explain the danger of extrapolation, and say what least squares means.

## What you need

From S9 you need [[proportional-relationship|proportional relationships]] and [[inverse-proportion|inverse proportion]]. From S14 you need the [[slope-of-line|slope of a line]], [[scatter-plot|scatter plots]], [[trend-line|trend lines]] with the line of two groups @prop:trd-groups, and the [[linear-model|linear model]]. From S15 you need the [[quadratic-function|quadratic function]]. From S18 you need the [[exponential-model|exponential model]], the [[logarithm|logarithm]] with the laws @thm:logl-product and @thm:logl-power, the [[doubling-time|doubling time]], the [[half-life|half-life]], the [[semi-log-graph|semi-log graph]] and the [[logarithmic-scale|logarithmic scale]]. From S19 you need the [[sinusoid|sine wave]] with its [[amplitude|amplitude]] and period. From S20 you need [[difference-sequence|differences]], [[second-differences|second differences]] with @thm:npt-second, and [[geometric-sequence|geometric sequences]]. From this book you need the twelve functions of @sec:twelve-functions, the logistic function @def:twf-logistic, and Kepler's orbits from @sec:fdx-orbits.
