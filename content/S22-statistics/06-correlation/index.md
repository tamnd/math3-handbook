---
title: "Correlation"
---

A shop sells cold drinks. On hot days it sells more of them. How strong is this link between the temperature and the sales? @fig:crr-opening shows 12 days of invented data. Each day is one point: the highest temperature across and the number of drinks sold up.

::: figure fig:crr-opening {fig=s22-crr-opening width=0.6}
The highest temperature and the number of cold drinks sold on 12 invented days. The points rise from left to right and lie close to a line.
:::

The points rise from left to right, and they lie close to a line. A second shop may also sell more drinks on hot days, but its points may lie far from any line. We need one number that says how close the points are to a line, and whether the line goes up or down. This chapter builds that number, the correlation coefficient $r$, from the z-scores of Chapter 5. For the 12 days in the figure, $r = 0.97$.

::: note {for=teachers}
Section 1 describes the shape of a scatter plot in words: the direction, the form and the strength. Section 2 defines $r$ as the mean of the products of the z-scores and gives a second formula for hand computation. Section 3 proves that $-1 \le r \le 1$, that $r = \pm 1$ exactly when the points lie on a line, and that a change of units does not change $r$. Section 4 shows what $r$ does not see: curves, single far points and averages of groups. Section 5 discusses why a correlation does not prove a cause. Students often read $r = 0.5$ as "half the points are on the line". Ask them to draw a cloud with $r = 0.5$ and compare it with @fig:crr-strength.
:::

## Goals

After this chapter you can:

1. describe a scatter plot by its direction, its form and its strength;
2. compute the correlation coefficient $r$ of a short list of pairs with the z-scores or with the second formula;
3. prove that $r$ lies between $-1$ and 1, that $r = \pm 1$ exactly when the points lie on a line, and that a change of units does not change $r$;
4. explain why $r$ measures only the closeness to a line, and find the effect of a single far point;
5. tell a correlation of group averages from a correlation of persons;
6. explain why a correlation in an observational study does not prove a cause, and name possible confounding variables.

## What you need

From Chapter 3 you need the mean $\bar{x}$ and the standard deviation $\sigma$ of a list, with the divisor $n$. From Chapter 5 you need the z-score (@def:zsc-score), its mean and standard deviation (@prop:zsc-mean-sd), and the effect of a change of units (@prop:zsc-change). From Chapter 1 you need [[observational-study|observational studies]], [[confounding-variable|confounding variables]] and [[randomized-controlled-experiment|randomized controlled experiments]]. From S14 you need [[scatter-plot|scatter plots]] and [[trend-line|trend lines]], and from S20 the rules for sums (@prop:sig-constant, @prop:sig-factor, @prop:sig-add).
