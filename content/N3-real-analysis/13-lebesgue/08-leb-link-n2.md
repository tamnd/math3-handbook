---
title: "Link: content zero and measure zero"
---

This section compares the sets of measure zero with the sets of content zero of N2. The later chapters do not depend on it.

## Content zero and measure zero {#sec:leb-content-zero link=N2}

N2 integrates over regions in $\mathbb{R}^n$ with sets of [[content-zero]] (@def:content-zero): sets that finitely many boxes of small total volume can cover. On the line the boxes are closed intervals. A set of content zero has measure zero: enlarge each of the finitely many closed intervals to an open interval of twice its length. The difference between the two notions is the difference between finite and countable covers. N2 gave the example of the rationals of $[0, 1]$, which have measure zero and do not have content zero (@rem:mult-measure-zero). For compact sets the two notions agree: a cover of a compact set by open intervals has a finite subcover (@thm:cpt-heine-borel), with an even smaller total length.

The N2 theorem on functions with jumps (@thm:mult-integrable-content-zero) asks that the discontinuities form a set of content zero. @thm:leb-criterion asks only for measure zero, and it gives the converse too. Thomae's function shows the difference. Its discontinuities are the rationals of $[0, 1]$, which do not have content zero, so the N2 theorem does not apply. The criterion shows that the function is integrable. The proof of @thm:leb-criterion works in a box of $\mathbb{R}^n$ without change, with boxes in place of intervals.

N2 calls a bounded set $A$ [[jordan-measurable]] when its boundary has content zero (@def:jordan-measurable). The indicator function $\mathbf 1_A$ is discontinuous exactly at the points of $\partial A$: near such a point there are points of $A$ and points outside $A$. The boundary is closed and bounded, so it is compact, and it has content zero exactly when it has measure zero. With @thm:leb-criterion this gives a short proof that $A$ is Jordan measurable if and only if $\mathbf 1_A$ is Riemann integrable on a box that contains $A$.

The fat Cantor set $S$ is closed and has no interior points, so $\partial S = S$. It does not have measure zero (@prop:leb-fat-cantor), so it is not Jordan measurable, although it is a closed subset of $[0, 1]$. Its complement $G$ in $[0, 1]$ is open and is a union of countably many disjoint open intervals of total length $\frac12$. Its boundary also contains $S$, so it is not Jordan measurable either. Like the set of points with rational coordinates in @pit:mult-not-jordan, these sets have no length in the sense of N2. They have the Lebesgue measures $\lambda(S) = \lambda(G) = \frac12$.
