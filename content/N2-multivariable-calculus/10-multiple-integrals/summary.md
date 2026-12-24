---
title: Summary
---

- A box in $\mathbb{R}^n$ is a product of $n$ closed intervals, with the volume $v(Q)$, the product of the side lengths (@def:box). A partition of a box cuts each side, and the sub-boxes have volumes that add up to $v(Q)$ (@def:box-partition, @lem:mult-volume-sum).
- The lower and upper sums, the lower and upper integral, and Riemann's criterion carry over from N1 word for word (@def:riemann-integral-box, @prop:mult-riemann-criterion). A continuous function on a box is integrable, and its Riemann sums converge to the integral as the sub-boxes shrink (@thm:continuous-integrable-box).
- A set has content zero if finitely many boxes of total volume as small as we like cover it (@def:content-zero). Graphs of continuous functions have content zero (@prop:content-zero-graph). A bounded function whose discontinuities lie in a set of content zero is integrable (@thm:mult-integrable-content-zero).
- A bounded set is Jordan measurable if its boundary has content zero (@def:jordan-measurable). The integral over such a region $D$ is the integral over a box of the function that is 0 outside $D$ (@def:integral-over-region), and the volume of $D$ is the integral of 1.
- Fubini's theorem computes a multiple integral as an iterated integral, one variable at a time, in either order when $f$ is continuous (@thm:fubini-box). Over a region between two graphs, the bounds of the inner integral are the two graphs (@thm:fubini-region). Changing the order of integration can turn an impossible integral into an easy one, and it needs a new description of the region (@pit:mult-order-bounds).
- For unbounded functions the iterated integrals can differ (@pit:mult-fubini-unbounded).
- The centre of mass and the moment of inertia of a body are integrals of the coordinates and of the squared distance to an axis, weighted by the density (@def:centre-of-mass, @def:moment-of-inertia).
- A product rule on a box uses $k^n$ points, and the midpoint rule has an error of order $k^{-2} = N^{-2/n}$ with $N$ points (@alg:cubature, @prop:mult-midpoint-error). Monte Carlo has the error $\sigma \, v(Q)/\sqrt N$ in each dimension (@alg:monte-carlo-integral), so it wins in high dimension.
- Improper integrals of functions that are not negative are limits over growing regions, and any family of regions that fills the plane gives the same limit. The plane integral of $e^{-x^2 - y^2}$ is $\pi$ (@ex:mult-gaussian). For functions of both signs, the limit and the order of integration can matter (@pit:mult-improper-sign). The integral of Lebesgue removes most of these limits (@rem:mult-lebesgue).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $v(Q)$ | the volume of a box $Q$, the product of its side lengths; for a Jordan measurable set $D$, its volume | @sec:mult-boxes |
| $\int_Q f$ | the integral of $f$ over a box or a Jordan measurable set $Q$ of $\mathbb{R}^n$ | @sec:mult-boxes |
| $\iint_D f \, dA$ | the double integral of $f$ over a set $D$ of the plane | @sec:mult-boxes |
| $\iiint_D f \, dV$ | the triple integral of $f$ over a set $D$ of space | @sec:mult-boxes |
| $\bar{\mathbf{x}}$ | the centre of mass of a body | @sec:mult-mass |
| $I$ | the moment of inertia of a body about an axis | @sec:mult-mass |
