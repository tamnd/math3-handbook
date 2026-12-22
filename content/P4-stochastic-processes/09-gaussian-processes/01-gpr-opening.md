---
title: Carbon dioxide at Mauna Loa
---

The file `co2_mm_mlo.txt` of NOAA holds one mean for each month, in ppm [@noaagml2026]. The first of its $814$ values is $315.71$, for March 1958, and the last is $427.49$, for December 2025. Two patterns are visible. The level rises, and faster now than in 1960. And each year has a season: in 2025 the highest value was $430.51$ in May and the lowest was $424.37$ in September.

A formula can copy both patterns. Take a parabola in time plus one constant for each of the twelve months, and fit it by least squares to the $694$ values up to December 2015. For the $120$ months from 2016 to 2025 its predictions are too low by $2.03$ ppm on average. The formula gives no warning of this. It has no place for the doubt that a curve can bend in ten years.

So we do not choose a formula. We take the values as one path of a process $(X_t)$ and describe how two of them are related. Values at times $s$ and $t$ close together are nearly equal. Values a whole number of years apart are at the same point of the season. Both statements are about $\operatorname{Cov}(X_s, X_t) = K(s, t)$, which should be large when $s - t$ is small, and larger at $s - t = 1$ year than at half a year.

If the process is Gaussian, then its mean and the function $K$ fix all its finite-dimensional distributions. The law of a future value given the past values is again normal, and its mean and its variance are found by solving one linear system. The variance gives the band. An honest band of $95$ percent contains about $95$ of $100$ later values, and only later values can test this.

This plan needs answers to three questions (@fig:gpr-map).

- Which functions $K$ are allowed? Section 9.2 gives the condition, and Section 9.3 describes all continuous ones that depend only on $s - t$.
- What do the paths look like, and which processes have a short memory? Sections 9.4 to 9.6 study the Ornstein-Uhlenbeck process, the Brownian bridge and fractional Brownian motion, and expand a path in a series.
- How do we condition on data and choose $K$? Section 9.7 does both for Mauna Loa, and Section 9.8 connects the result with C5.

::: figure fig:gpr-map {fig=p4-gpr-map width=1.0}
The chapter. An arrow goes from a result to one that uses it.
:::

::: check chk:gpr-opening
1. Somebody proposes $K(s, t) = 1$ for $|s - t| \le 1$ and $K(s, t) = 0$ otherwise. Take the times $0$, $1$, $2$ and find a contradiction.
2. Why is the fact that a model agrees with the data up to 2015 no reason to trust its band for 2025?
:::
