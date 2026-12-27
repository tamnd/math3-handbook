---
title: "Link: Grothendieck's inequality and wider programs"
---

Three other volumes use vectors in the place of signs. The later chapters do not depend on this section.

## Vectors and signs in P8, D14 and C32 {#sec:sdpr-link-grothendieck link=P8,D14,C32}

In Section 11.6 the matrix had to be positive semidefinite. Take now any real matrix with $m$ rows and $n$ columns, and choose signs $x_i$ for the rows and $y_j$ for the columns. The inequality of Grothendieck says that there is one constant $K$, the same for all sizes and all matrices, with
$$ \max_{\lVert u_i \rVert = \lVert v_j \rVert = 1} \sum_{i,j} a_{ij} \, u_i \cdot v_j \le K \max_{x_i, y_j = \pm 1} \sum_{i,j} a_{ij} \, x_i y_j . $$
In one proof the vectors are changed before the random plane, so that the arcsine in @eq:sdpr-arcsine becomes linear. This gives an algorithm for the cut norm of a matrix [@alonnaor2006]. The inequality belongs to the volume on high-dimensional probability (P8).

The volume on computational complexity (D14) explains the other side: why a problem can be hard to solve within some factor, and what the unique games conjecture says exactly.

One can also demand that products of four signs behave as they should, or of six, and each step gives a larger semidefinite program with a better bound. These are the sums of squares. Another program with vectors gives the theta number, a bound for independent sets and colorings that is exact for perfect graphs. The volume on semidefinite programs (C32) goes on from here.
