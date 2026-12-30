---
title: What comes next
---

Every method of this chapter drew its points from $\pi$, or from pieces $\pi_k$ of $\pi$ with known weights. Antithetic pairs and Latin hypercubes changed how the points depend on each other, strata changed where they fall, and controls and conditioning changed the function that we average. None of them helps much with a rare event, where $f$ is 0 at almost every sample.

Chapter 4 changes the law itself. Importance sampling draws the samples from a new law $q$ and corrects each value of $f$ by the weight $\pi/q$. With a good $q$ the rare event becomes common, and the tail $\mathbb{P}(Z > 5)$ of @sec:mcin-cost costs a few thousand samples. Chapter 4 also shows that a bad $q$ can make the variance infinite. Chapter 5 returns to the strata of this chapter and replaces random points by points that spread out evenly in all coordinates at once.

::: check chk:vred-next

1. Which method of this chapter draws points from a law other than $\pi$, and how does it correct for this?
2. A rare event lies in a known small region. How can stratification help? Why does it not help when the region is unknown?
:::
