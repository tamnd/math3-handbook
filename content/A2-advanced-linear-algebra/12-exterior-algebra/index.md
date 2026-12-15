---
title: Multilinear and exterior algebra
---

Two vectors $u$ and $v$ in the plane span a parallelogram. The determinant $\det[u \; v]$ is its area with a sign: positive when the turn from $u$ to $v$ is counterclockwise, negative when it is clockwise. In space, three vectors span a box, and $\det[u \; v \; w]$ is its volume with a sign. But two vectors in space also span a parallelogram, and no determinant of A1 gives its area. This chapter builds an object $u \wedge v$, the wedge of $u$ and $v$, that records the parallelogram: its plane, its area and its sense of turning. @fig:wedge-opening shows it in the plane, where $u \wedge v$ is the number $\det[u \; v]$ times one fixed element $e_1 \wedge e_2$.

::: figure fig:wedge-opening {fig=a2-wedge-opening width=0.95}
The wedge of two plane vectors. (a) $u = (2, 0.5)$ and $v = (0.7, 1.6)$ span a parallelogram of area $2.85$, and the turn from $u$ to $v$ is counterclockwise, so $u \wedge v = 2.85\, e_1 \wedge e_2$. (b) In the other order the turn is clockwise, and $v \wedge u = -u \wedge v$.
:::

The rules of the wedge are the rules of the determinant in A1. It is linear in each vector when the others are fixed, it changes sign when two vectors change places, and it is zero when two vectors are equal. A map with these rules is a multilinear alternating map, and the first section studies such maps. The exterior power $\Lambda^k V$ is to alternating maps what the tensor product of Chapter 11 is to bilinear maps: one space and one map through which every alternating map passes. Its elements are sums of wedges $v_1 \wedge \dots \wedge v_k$, and if $V$ has dimension $n$, then $\Lambda^k V$ has dimension $\binom{n}{k}$.

Three uses of this construction fill the rest of the chapter. First, for $k = n$ the space $\Lambda^n V$ is a line, a linear map $T$ acts on it by a number, and that number is $\det T$. This gives a definition of the determinant without coordinates, and the product rule follows in one line. Second, a $k$-dimensional subspace of $V$ is described up to a factor by one element of $\Lambda^k V$, and the coordinates of that element are the Plücker coordinates. They turn the set of all subspaces into a set of solutions of quadratic equations. Third, an inner product on $V$ gives one on $\Lambda^k V$. The length of $v_1 \wedge \dots \wedge v_k$ is the $k$-dimensional volume of the box on the $v_i$. The Hodge star turns the cross product of A1 into a special case. The last section builds the symmetric powers, whose elements are polynomials.

## Goals

After this chapter you can:

- decide if a map of several vectors is multilinear and alternating, and use the rules for a swap of two arguments and for dependent arguments;
- state the universal property of $\Lambda^k V$, and compute with the basis $e_{s_1} \wedge \dots \wedge e_{s_k}$, $s_1 < \dots < s_k$;
- write $v_1 \wedge \dots \wedge v_k$ in this basis by the $k \times k$ minors of the matrix with the columns $v_i$;
- define the determinant of an operator by its action on $\Lambda^n V$, and prove the product rule and the Cauchy-Binet formula with it;
- test vectors for linear independence with one wedge, and test a 2-vector for being a wedge of two vectors with the Plücker relations;
- compute the $k$-dimensional volume of a box in $\mathbb{R}^n$ from its Gram matrix or from its Plücker coordinates;
- compute the Hodge star in an orthonormal basis, and recover the cross product of A1 from it;
- form the symmetric powers of a space and find their dimensions.

## Prerequisites

From Chapter 11 you need the tensor product and its universal property (@def:tp-tensor-product, @thm:tp-universal) and its basis (@thm:tp-basis). From Chapter 2 you need the quotient space and its universal property (@def:quo-quotient-space, @thm:quo-universal), and from Chapter 3 the dual space (@def:dual-space). From Chapter 1 you need [[basis|bases]] and [[dimension]] over any [[field]], and the fact that a linear map can take any values on a basis (@thm:fld-free-on-basis).

From A1 you need the [[determinant]] in all its forms: the three rules (@def:determinant), the uniqueness (@thm:det-unique), the formula with permutations (@thm:det-formula), the product rule (@thm:det-product) and the determinant as a volume (@thm:det-volume). You also need the [[permutation-sign|sign of a permutation]] (@def:permutation-sign), the [[cross-product|cross product]] (@def:cross-product), the [[inner-product|inner product]] and [[orthonormal-basis|orthonormal bases]], and the volume from $A^{\mathsf T} A$ (@prop:lsq-gram-determinant).
