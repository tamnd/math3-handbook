---
title: Joint distributions
---

In 1889 Joseph Bertrand asked a simple question [@bertrand1889]. Draw a chord of a circle at random. What is the probability that the chord is longer than the side of the equilateral triangle inside the circle? He gave three answers, $\frac13$, $\frac12$ and $\frac14$, and each answer has a correct proof. @fig:jd-bertrand-chords shows the three ways to draw the chord.

::: figure fig:jd-bertrand-chords {fig=p1-bertrand-chords width=1}
Three ways to draw a random chord of the unit circle, with 40 chords each. A chord is drawn dark when it is longer than the side $\sqrt3$ of the inscribed triangle. (a) Two endpoints, each uniform on the circle: the long chords have the fraction $\frac13$. (b) A uniform direction and a distance from the centre that is uniform on $[0, 1]$: the fraction is $\frac12$. (c) A midpoint that is uniform in the disc: the fraction is $\frac14$.
:::

There is no error in the proofs. The words "at random" do not describe one experiment. Each method of the figure takes two random numbers: two angles, or an angle and a distance, or the two coordinates of a point. The answer depends on how the two numbers are distributed together, and the three methods use three different joint laws. To speak about a random chord, we must say which joint law we mean.

This chapter studies several random variables together. A pair $(X, Y)$ has a joint distribution, which is more than the distributions of $X$ and of $Y$. It can be given by a joint probability mass function or by a joint density, and from it we get back the laws of $X$ and $Y$, the marginals. When the joint law is the product of the marginals, the variables are independent. Then the law of the sum $X + Y$ is a convolution, the expectation of the product $XY$ is the product of the expectations, and the variances add. When the variables depend on each other, the covariance and the correlation measure how much they move together along a line. At the end we change variables in the plane, which settles Bertrand's three answers, and we meet the bivariate normal law, the most important joint law of two variables.

## Goals

After this chapter you can:

- describe a pair of random variables by its joint distribution function, its joint probability mass function or its joint density, and find the marginals;
- decide whether two random variables are independent, from a table or from a formula;
- compute the law of a sum of independent variables as a convolution, and prove that sums of independent Poisson variables are Poisson;
- compute covariances and correlations, prove that they measure linear dependence, and use them to find the variance of a sum;
- find the joint density of a function of two variables with the change of variables in the plane, for linear maps and polar coordinates;
- explain Bertrand's paradox, and check the three answers by simulation;
- work with the bivariate normal law: its density, its marginals and its level curves.

## Prerequisites

From Chapter 1 you need probability spaces, the Borel sets and the continuity of probability (@thm:continuity-of-probability). From Chapter 2 you need mutually independent events (@def:mutually-independent). From Chapter 3 you need random variables, distribution functions, probability mass functions and densities (@def:random-variable, @def:distribution-function, @def:pmf, @def:density). From Chapter 4 you need the expectation, linearity, the law of the unconscious statistician and the variance (@def:expectation-general, @thm:linearity-expectation, @thm:lotus, @def:variance). Chapters 5 and 6 give the named laws that we add up. From the calculus course you need the improper integral and double sums of nonnegative terms. Double integrals over rectangles and simple regions come from N2, Chapter 10, and we say each time what we use.
