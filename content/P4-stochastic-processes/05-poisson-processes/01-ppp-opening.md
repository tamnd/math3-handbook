---
title: Bombs on London and earthquakes
---

Suppose that $537$ bombs fall at independent points, each uniform on Clarke's area. The number of hits in a fixed square is then $\operatorname{Bin}(537, 1/576)$, which is close to $\operatorname{Poisson}(0.9323)$ (P1, @thm:poisson-limit). This explains the table, but the model has a flaw. The counts in two disjoint regions are not independent: if all $537$ bombs fall in the west, none falls in the east. For regions with the shares $p$ and $q$ of the area, the covariance of the two counts is $-537 pq$.

The dependence comes from the fixed total. Let the total be random too, with a Poisson law. The Go function `Sample` draws a number $\kappa$ of points from $\operatorname{Poisson}(50)$ and puts $\kappa$ independent uniform points in the unit square. In $10^4$ runs with seed $1$ the number of points has the mean $49.96$ and the variance $49.58$. The covariance of the counts in the strip $x < 0.3$ and in the rest is $0.06$. With exactly $50$ points it would be $-50 \cdot 0.3 \cdot 0.7 = -10.5$. So a Poisson total appears to make the counts independent. @sec:ppp-poisson proves it, and @fig:ppp-plane shows one run.

## Points in time

The catalogue of the United States Geological Survey has $457$ earthquakes of magnitude $7$ or more in the years from $1990$ to $2019$ [@usgs2026]. That is $457/30 \approx 15.23$ a year. @fig:ppp-earthquakes shows them on a time line, with the counts of the years, which run from $7$ in $2017$ to $24$ in $2010$.

::: figure fig:ppp-earthquakes {fig=p4-ppp-earthquakes width=1.0 panels=2}
The $457$ earthquakes of magnitude $7$ or more in the years from $1990$ to $2019$. (a) Each earthquake is a tick at its time. (b) The number in each year, with the mean $15.23$ dashed.
:::

::: example ex:ppp-quiet-months (Months without a large earthquake)
Model the times as a Poisson process of rate $15.23$ a year (@def:mkv-poisson-process). A month is a twelfth of a year, so the number of earthquakes in it has the mean $457/360 \approx 1.269$. The probability of a quiet month is $e^{-1.269} = 0.2810$. Among the $360$ months we expect $360 \cdot 0.2810 = 101.2$ quiet ones, and the catalogue has $108$.

The number of quiet months in the model is binomial with the standard deviation $\sqrt{360 \cdot 0.281 \cdot 0.719} = 8.5$, more than the difference $6.8$. The rate came from the same data, so this agreement is weak evidence. The last section gives a formal test.
:::

The bombs are points in the plane and the earthquakes are points in time. An earthquake also has a place on the sphere and a magnitude, so it is a point of a larger space. A single definition should cover all these cases. @fig:ppp-map shows the plan of the chapter.

::: figure fig:ppp-map {fig=p4-ppp-map width=1.0}
The sections of the chapter. An arrow shows a main use of one section in another, and not every use.
:::

::: check chk:ppp-opening
1. For $n$ independent uniform points, let $N(A)$ and $N(B)$ be the counts in two disjoint regions with the shares $p$ and $q$. Show that $\operatorname{Cov}(N(A), N(B)) = -npq$.
2. In the model of @ex:ppp-quiet-months, what is the probability of at least two earthquakes in a month?
3. Clarke's $576$ squares have the mean count $0.9323$. What mean does the model give for the hits in a region of one square kilometre?
:::
