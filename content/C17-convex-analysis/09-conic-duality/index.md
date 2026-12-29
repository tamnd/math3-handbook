---
title: "Conic duality and facial reduction"
---

A [[linear-program|linear program]] with feasible points on both sides has no [[duality-gap|duality gap]], and both values are attained. A conic program over the cone of positive semidefinite matrices can have two different values, both attained (@fig:cdfr-gap). This chapter explains where the gap comes from and how to remove it. Two tools do the work. The first is the [[relative-interior|relative interior]] of the cone, which gives the duality theorem when a strict point exists. The second is the set of faces of the cone. When no strict point exists, all feasible points lie in a smaller face, and an exposing vector finds that face. After a finite number of such steps, a strict point exists in the face, and the duality theorem applies there.

::: figure fig:cdfr-gap {fig=c17-cdfr-gap width=0.65}
The dual side of the program of @sec:cdfr-opening, in the plane of $y = (y_1, y_2)$. The feasible set of (D) is the thick ray $y_1 = 0$, $y_2 \ge 0$, so the dual value $d = 0$ is attained, and it is less than $p = 1$. After one step of facial reduction the feasible set is the shaded half plane $y_1 \ge -1$, and the dual value moves to $1$.
:::

The same tools describe the programs without feasible points. Some of them have a certificate, and some come arbitrarily close to feasibility. For $\mathbb{S}^n_+$, facial reduction becomes one semidefinite program of polynomial size, the dual of Ramana. The programs are in `examples/C17/facial/`. They run facial reduction with exact rational numbers, and they check each exposing vector as a certificate.

## Goals

After this chapter you can:

- prove the conic duality theorem from a strict feasible point, and use complementary slackness;
- sort conic programs into four kinds, with certificates for strong infeasibility;
- decide when the linear image of a closed cone is closed, and relate this to the gap;
- find the faces of $\mathbb{S}^n_+$, of the Lorentz cone and of the exponential cone;
- run facial reduction by hand, and find the singularity degree of small systems;
- write the dual of Ramana for a semidefinite program;
- explain why exact semidefinite feasibility is hard to decide.

## Prerequisites

From Chapter 8 you need conic programs and their weak duality (@def:cprg-conic-program, @eq:cprg-pair, @prop:cprg-weak-duality), faces of spectrahedra (@prop:cprg-faces-exposed) and the exponential cone with its dual (@prop:cprg-dual-exponential). From Chapter 1 you need Farkas's lemma with a closure (@thm:csep-farkas), and images of closed cones (@cor:csep-closed-image, @ex:csep-image-not-closed). From Chapter 4 you need the duality theorem with relative interiors (@prop:frdl-relative-interior). From C4 you need dual cones (@def:cvxs-dual-cone, @prop:cvxs-bidual-cone), relative interiors (@def:cvxs-relative-interior, @lem:cvxs-segment), supporting hyperplanes (@thm:cvxs-supporting) and semidefinite programs (@def:ipm-sdp, @thm:ipm-sdp-duality).

In this chapter $E$ and $F$ are Euclidean spaces, $K \subseteq E$ is a closed convex cone, $A \colon E \to F$ is linear with adjoint $A^*$, $b \in F$ and $c \in E$. The pair (P) and (D) is that of @eq:cprg-pair, with values $p$ and $d$, and with $\inf \emptyset = +\infty$ and $\sup \emptyset = -\infty$. For a set $S \subseteq E$, $S^\perp = \{ z : \langle z, x \rangle = 0 \text{ for all } x \in S \}$, and $z^\perp = \{ z \}^\perp$. On $\mathbb{S}^n$ the inner product is $\langle X, Y \rangle = \operatorname{tr}(X Y)$, and $E_{ij}$ is the matrix with entry $1$ at $(i, j)$ and $0$ elsewhere.
