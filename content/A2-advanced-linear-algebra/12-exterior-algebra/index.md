---
title: Multilinear and exterior algebra
---

Two vectors $u$ and $v$ in the plane span a parallelogram, and $\det[u \; v]$ is its area with a sign. Two vectors in space also span a parallelogram, but no determinant of A1 gives its area. This chapter builds an object $u \wedge v$, the wedge of $u$ and $v$, that records the parallelogram: its plane, its area and its sense of turning. @fig:wedge-opening shows it in the plane, where $u \wedge v$ is the number $\det[u \; v]$ times one fixed element $e_1 \wedge e_2$.

::: figure fig:wedge-opening {fig=a2-wedge-opening width=0.95}
The wedge of two plane vectors. (a) $u = (2, 0.5)$ and $v = (0.7, 1.6)$ span a parallelogram of area $2.85$, and the turn from $u$ to $v$ is counterclockwise, so $u \wedge v = 2.85\, e_1 \wedge e_2$. (b) In the other order the turn is clockwise, and $v \wedge u = -u \wedge v$.
:::

The wedge obeys the rules of the determinant: it is multilinear and alternating. The exterior power $\Lambda^k V$ is to alternating maps what the tensor product of Chapter 11 is to bilinear maps. Its elements are sums of wedges $v_1 \wedge \dots \wedge v_k$, and it has dimension $\binom{n}{k}$ when $\dim V = n$.

For $k = n$ the space $\Lambda^n V$ is a line, and a linear map $T$ acts on it by the number $\det T$. This defines the determinant without coordinates. A $k$-dimensional subspace is described up to a factor by one element of $\Lambda^k V$, whose coordinates are the Plücker coordinates. An inner product on $V$ gives one on $\Lambda^k V$, in which the length of a wedge is a volume, and the Hodge star contains the cross product of A1. The last section builds the symmetric powers, whose elements are polynomials.

## Goals

After this chapter you can:

- work with multilinear alternating maps and with the universal property of $\Lambda^k V$;
- write $v_1 \wedge \dots \wedge v_k$ in the basis $e_S$ by the $k \times k$ minors of $[v_1 \; \cdots \; v_k]$;
- define the determinant of an operator by its action on $\Lambda^n V$, and prove the product rule and the Cauchy-Binet formula with it;
- test vectors for independence with one wedge, and test a 2-vector with the Plücker relations;
- compute $k$-dimensional volumes and the Hodge star in $\mathbb{R}^n$;
- form the symmetric powers of a space and find their dimensions.

## Prerequisites

From Chapter 11 you need the tensor product and its universal property (@def:tp-tensor-product, @thm:tp-universal) and its basis (@thm:tp-basis). From Chapter 2 you need the quotient space and its universal property (@def:quo-quotient-space, @thm:quo-universal), and from Chapter 3 the dual space (@def:dual-space). From Chapter 1 you need [[basis|bases]] and [[dimension]] over any [[field]], and the fact that a linear map can take any values on a basis (@thm:fld-free-on-basis).

From A1 you need the [[determinant]]: its rules (@def:determinant), the formula with permutations (@thm:det-formula) and the product rule (@thm:det-product). You also need the [[permutation-sign|sign of a permutation]] (@def:permutation-sign), the [[cross-product|cross product]] (@def:cross-product), the [[inner-product|inner product]] and [[orthonormal-basis|orthonormal bases]], and the volume from $A^{\mathsf T} A$ (@prop:lsq-gram-determinant).
