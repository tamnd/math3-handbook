---
title: The geodesics of G3
---

G3 met geodesics without mechanics, as the curves on a surface with no acceleration along the surface. This section shows that they are the free motions of @sec:varp-geodesics.

## Geodesics on surfaces {#sec:varp-link-g3-geodesics link=G3}

For G3 a [[surface-geodesic|geodesic]] on a surface $S \subseteq \mathbb{R}^3$ is a curve whose velocity is a parallel field (@def:geo-geodesic). This means that its acceleration is normal to $S$. A free motion on $S$ has the same property: only the force of the surface acts on it. In a chart, both satisfy the same equations, @eq:varp-geodesic-equation and @prop:geo-equations. Part 1 of @prop:varp-free-motion is @prop:geo-constant-speed, and @ex:varp-great-circles is @prop:geo-sphere.

The energy of a curve in @def:geo-energy is our action with $U = 0$. The first variation of length (@thm:geo-first-variation) is the case $L = \lvert v \rvert_g$ of @thm:varp-first-variation, written with the covariant derivative. G3 proved more than that the curves are stationary. Shortest curves are geodesics (@prop:geo-shortest-is-geodesic), and a short piece of a geodesic is the shortest curve between its ends (@thm:geo-locally-shortest). This is the analogue of part 1 of @prop:varp-short-minimum, where the oscillator has the least action for short times.

The [[exponential-map|exponential map]] of @def:geo-exponential-map sends a velocity $\mathbf{w}$ at $\mathbf{p}$ to the position of the free motion at the time $1$. On the unit sphere all geodesics from $\mathbf{p}$ meet again at $-\mathbf{p}$ after the length $\pi$, as all motions of the oscillator from $0$ meet at $0$ after the time $\pi$. G8 calls such points conjugate points. It proves that a geodesic is not a shortest curve after its first conjugate point, on Riemannian manifolds of any dimension.
