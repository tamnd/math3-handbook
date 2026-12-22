---
title: Joint distributions
---

In 1889 Joseph Bertrand asked a simple question [@bertrand1889]. Draw a chord of a circle at random. What is the probability that the chord is longer than the side of the equilateral triangle inside the circle? He gave three answers, $\frac13$, $\frac12$ and $\frac14$, and each answer has a correct proof. @fig:jd-bertrand-chords shows the three ways to draw the chord.

::: figure fig:jd-bertrand-chords {fig=p1-bertrand-chords width=1}
Three ways to draw a random chord of the unit circle, with 40 chords each. A chord is drawn dark when it is longer than the side $\sqrt3$ of the inscribed triangle. (a) Two endpoints, each uniform on the circle: the long chords have the fraction $\frac13$. (b) A uniform direction and a distance from the centre that is uniform on $[0, 1]$: the fraction is $\frac12$. (c) A midpoint that is uniform in the disc: the fraction is $\frac14$.
:::

The words "at random" do not describe one experiment. Each method of the figure takes two random numbers: two angles, or an angle and a distance, or the two coordinates of a point. The answer depends on how the two numbers are distributed together, and the three methods use three different joint laws. To speak about a random chord, we must say which joint law we mean.

## Goals

After this chapter you can:

- describe a pair of random variables by a joint distribution function, pmf or density, find the marginals, and test independence;
- compute the law of a sum of independent variables as a convolution, and prove that sums of independent Poisson variables are Poisson;
- compute covariances and correlations, and use them to find the variance of a sum;
- change variables in the plane, explain Bertrand's paradox and check its three answers by simulation;
- work with the bivariate normal law: its density, its marginals and its level curves.

## Prerequisites

You need the continuity of probability (@thm:continuity-of-probability), mutually independent events (@def:mutually-independent), random variables with their distribution functions, pmfs and densities (@def:random-variable, @def:distribution-function, @def:pmf, @def:density), and the expectation with its rules (@def:expectation-general, @thm:linearity-expectation, @thm:lotus, @def:variance). Chapters 5 and 6 give the named laws. Two sections use results of N2, which is not a prerequisite of this book. @sec:jd-joint-densities introduces double integrals over simple regions, from N2, Chapter 10, and recalls all that the later sections need. @sec:jd-change-of-variables takes the change of variables formula from N2, Chapter 11.
