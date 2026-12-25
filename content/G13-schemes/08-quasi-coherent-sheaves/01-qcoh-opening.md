---
title: A rank that jumps
---

## The ideal of a point

Let $k$ be a field, $A = k[x, y]$ and $\mathfrak{a} = (x, y)$. We look at the module $\mathfrak{a}$ near a point $P \in \operatorname{Spec} A$. "Near $P$" means: after we invert functions $f$ with $f(P) \ne 0$. In the limit we get the module $\mathfrak{a}_{\mathfrak{p}}$ over the local ring $A_{\mathfrak{p}}$, where $\mathfrak{p}$ is the prime ideal of $P$.

By Nakayama's lemma (@prop:lclz-generators) the least number of generators of $\mathfrak{a}_{\mathfrak{p}}$ is the dimension of a vector space:
$$ \dim_{\kappa(P)} \mathfrak{a} \otimes_A \kappa(P) = \dim_{\kappa(P)} \mathfrak{a}_{\mathfrak{p}} / \mathfrak{p}\mathfrak{a}_{\mathfrak{p}} . $$ {#eq:qcoh-opening-fibre}
Let us compute it. The two generators give an onto map $A^2 \to \mathfrak{a}$ with $(a, b) \mapsto ax + by$. If $ax + by = 0$, then $y$ divides $a$, because $x$ and $y$ are coprime. So $(a, b) = c\,(y, -x)$ for one $c \in A$. We have found an exact sequence
$$ A \xrightarrow{\ \binom{y}{-x}\ } A^2 \longrightarrow \mathfrak{a} \longrightarrow 0 . $$ {#eq:qcoh-opening-presentation}
The tensor product with $\kappa(P)$ is right exact (@thm:tnsm-right-exact). So $\mathfrak{a} \otimes \kappa(P)$ is the cokernel of the matrix $\binom{y(P)}{-x(P)}$. The matrix has rank $1$ if one of its entries is not $0$. It has rank $0$ exactly at the origin. So the dimension in @eq:qcoh-opening-fibre is $1$ outside of the origin and $2$ at the origin, as in @fig:qcoh-opening.

What happens around the origin? Outside of it, $\mathfrak{a}$ looks like the ring: on $D(x)$ we have $\mathfrak{a}_x = A_x$, with the generator $x$, and on $D(y)$ the element $y$ generates. But no neighbourhood of the origin has one generator. One generator of $\mathfrak{a}_f$, for some $f$ with $f(0, 0) \ne 0$, would give a fibre of dimension at most $1$ at the origin.

::: pitfall pit:qcoh-restriction
The vector space $\mathfrak{a} \otimes \kappa(P)$ is not the image of $\mathfrak{a}$ in $\kappa(P)$. All elements of $\mathfrak{a}$ vanish at the origin, so this image is $0$. But $\mathfrak{a} \otimes \kappa(0) = \mathfrak{a}/\mathfrak{a}^2$ has the basis $x, y$. The fibre belongs to the module $\mathfrak{a}$, and it does not know the inclusion $\mathfrak{a} \subset A$.
:::

In the same way each module $M$ over a ring has a fibre $M \otimes \kappa(\mathfrak{p})$ at each prime $\mathfrak{p}$. If the dimension does not jump, we expect a family of vector spaces that looks like a product near each point. On reduced schemes this is true for finitely generated modules (@thm:qcoh-constant-rank). To say this for a scheme that is not affine, we need the sheaf first.

::: check chk:qcoh-opening
1. Find the dimension of the fibres of the ideal $(x, y^2)$ of $k[x, y]$ at all points of the plane.
2. Find the dimension of the fibres of the ideal $(x, xy)$ of $k[x, y]$.
3. Give a finitely generated $\mathbb{Z}$-module whose fibre has dimension $3$ at $(2)$, dimension $1$ at $(5)$ and dimension $1$ at all other points.
4. Let $\mathfrak{a} \ne 0$ be an ideal of a domain. What is the dimension of its fibre at the generic point?
:::
