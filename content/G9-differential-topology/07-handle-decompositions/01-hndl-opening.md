---
title: Building with bricks
---

At a critical point of index $\lambda$ a cell of dimension $\lambda$ comes in, up to homotopy (@thm:mrse-cell). A cell is thin and a manifold is thick. So we make the cell thick: the brick for the index $\lambda$ in dimension $n$ is the product $D^\lambda \times D^{n-\lambda}$, and it is glued along $S^{\lambda-1} \times D^{n-\lambda}$.

## Bricks for a surface

In dimension $2$ there are three bricks. A disc $D^0 \times D^2$ is put on the table. A strip $D^1 \times D^1$ is glued at its two ends $S^0 \times D^1$. A lid $D^2 \times D^0$ is glued along its whole edge $S^1$.

Take one disc, glue one strip to its edge, and close with lids. There are two ways to glue the strip, as with the paper strips of @fig:tubn-opening. If the strip is plain, disc and strip form an annulus, which has two edges. Two lids close it, and the result is the sphere $S^2$. If the strip has a half turn, disc and strip form a Möbius band, which has one edge. One lid closes it, and the result is the projective plane.

| Surface | Discs | Strips | Lids | $\chi$ |
| --- | --- | --- | --- | --- |
| sphere, built from a ball and a lid | $1$ | $0$ | $1$ | $2$ |
| sphere, built with a plain strip | $1$ | $1$ | $2$ | $2$ |
| projective plane | $1$ | $1$ | $1$ | $1$ |
| torus | $1$ | $2$ | $1$ | $0$ |

The Euler characteristic is the number of discs, minus the number of strips, plus the number of lids. The sphere has two lists in this table. The second list has one strip and one lid more, and these two bricks cancel each other.

## Questions for this chapter

1. What does the result of the gluing depend on? The edge of the brick has corners, and the strip can have turns. @sec:hndl-handles answers both points.
2. Which manifolds can be built? Each compact manifold can, since each has a Morse function. @sec:hndl-morse turns a critical point into a brick and a brick into a critical point.
3. Can we choose the order? We can glue all discs first, then all strips, and so on (@sec:hndl-order). Read from the top, a lid is a disc and a disc is a lid.
4. Which numbers describe the list? Each brick of index $\lambda + 1$ runs over each brick of index $\lambda$ a certain number of times. These numbers form matrices, and the matrices know the homology (@sec:hndl-complex).
5. Which changes of the list keep the manifold? One strip can slide over another one (@sec:hndl-slides). This is enough to find all closed surfaces (@sec:hndl-surfaces), and it is a good language in the dimensions $3$ and $4$ (@sec:hndl-low).

The picture of a strip on a disc hides two things: how the glued part $S^{\lambda-1} \times D^{n-\lambda}$ turns around the sphere $S^{\lambda-1}$, and that this sphere can be knotted.

::: check chk:hndl-opening
1. Two strips are glued to a disc, side by side, and both are plain. How many lids close the surface, and which surface is it?
2. Two plain strips are glued to a disc such that their ends alternate along the edge. How many edges does the result have?
3. What is $D^\lambda \times D^{n-\lambda}$ as a space? What is the difference between the bricks for two values of $\lambda$?
4. Build an annulus and a Möbius band without lids. What is $\chi$ in both cases?
:::
