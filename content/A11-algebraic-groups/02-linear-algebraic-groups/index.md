---
title: Linear algebraic groups and their Lie algebras
---

Let $k$ be algebraically closed. The group $\mathrm{SL}_2$ moves each nonzero vector of $k^2$ to each other nonzero vector, and it fixes $0$. So $k^2$ falls into two orbits, the open set $k^2 \setminus \{0\}$ and the point $0$. The points $\operatorname{diag}(t, t^{-1})e_1 = (t, 0)$ of the large orbit fill the line $y = 0$ without its origin, so $0$ lies in the closure of the large orbit (@fig:lnag-opening).

::: figure fig:lnag-opening {fig=a11-lnag-opening width=0.6}
The two orbits of $\mathrm{SL}_2$ on $k^2$, drawn in the real plane: the shaded set $k^2 \setminus \{0\}$ and the point $0$. The dots are $\operatorname{diag}(t, t^{-1})e_1$ for $t = 1.5, 1, 0.5, 0.25$.
:::

This chapter studies such pictures for each group that polynomials define. A linear algebraic group is a variety with a group law given by polynomials, and it is a closed subgroup of some $\mathrm{GL}_n$. Its orbits are open in their closures, and the orbits of least dimension are closed. Its tangent space at $e$ is a Lie algebra with the same dimension as the group. In characteristic $p$ this tangent space can be too large for an intersection, and Section 2.8 uses group schemes to show why.

## Goals

After this chapter you can:

- embed an algebraic group in some $\mathrm{GL}_n$;
- find the identity component of a group, and prove that a group is connected;
- prove that the subgroup that curves through $e$ generate is closed;
- find the orbits of an action, with their closures and their dimensions;
- compute $\operatorname{Lie}(G)$ and $\operatorname{Ad}$ for the classical groups;
- use $\dim G = \dim \ker \varphi + \dim \varphi(G)$;
- say where characteristic $p$ changes the Lie algebra of an intersection.

## Prerequisites

From Chapter 1 you need @thm:agsc-points, @thm:agsc-lie-algebra, the [[smooth-group-scheme|smooth group schemes]] (@def:agsc-smooth) and Cartier's theorem (@thm:agsc-cartier). From G7 you need [[irreducible-variety|irreducible varieties]] and their components (@sec:avar-components), the [[dimension-of-variety|dimension]] and the [[fibre-dimension-theorem|theorem on the dimension of fibres]] (@sec:vdim-fibres), and [[constructible-set|constructible sets]]. You also need the [[zariski-tangent-space|tangent space]] (@sec:tspc-tangent), [[smooth-point-variety|smooth points]] (@sec:tspc-smooth) and the [[differential-of-morphism|differential]] (@sec:tspc-differential). From F14 you need [[comodule|comodules]] (@sec:tnag-representations) and the fundamental theorem of coalgebras (@thm:rphf-finiteness). From A9 you need the classical Lie algebras (@sec:lalg-classical) and the [[adjoint-representation|adjoint representation]] of a Lie algebra. From A3 you need [[group-action|group actions]], [[orbit|orbits]] and [[stabilizer|stabilizers]].

## Conventions

In this chapter $k$ is algebraically closed, and $p$ is its characteristic exponent, so $p = 1$ when $\operatorname{char} k = 0$. A variety is a quasi-projective variety of G7, and a morphism is a morphism of varieties. We write $k[X]$ for the coordinate ring of an affine variety $X$, and $k[G] = \mathcal{O}(G)$ as in Section 1.9. Matrices act on column vectors, $e_1, \dots, e_n$ is the standard basis of $k^n$, and $E_{ij}$ is the matrix with the entry $1$ at $(i, j)$ and $0$ elsewhere. For a closed subgroup $H$ of $G$ we write $J_H \subseteq k[G]$ for its ideal, and $I_G$ is the augmentation ideal of $k[G]$, as in Chapter 1. In $k[\varepsilon]$ we have $\varepsilon^2 = 0$.
