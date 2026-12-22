---
title: "Link: what schemes add"
---

This section is for readers who go on to G13 Schemes. It has no proofs, and nothing else in the book depends on it.

## Three things that a variety does not see {#sec:vspc-g13-link link=G13}

The language of this chapter has two standard names. The rule that gives to each open set $U$ the ring $\mathcal{O}_X(U)$, with the conditions on restriction and on local pieces, is a [[sheaf]] of functions on $X$. F6 Category Theory defines sheaves in general, and their elements need not be functions. A *scheme*, the subject of G13, is a space with a sheaf of rings that is glued from affine pieces. The pieces are the spectra $\operatorname{Spec} A$ of rings, with the topology that we know from A7 (@def:prsp-spectrum). There are three differences from a variety.

*More points.* The points of $\operatorname{Spec} A$ are all prime ideals of $A$. The points of a variety are the maximal ones (@prop:avar-closed-points). A curve in a surface is then a point of the surface as well, and an irreducible variety has one point whose closure is the whole variety.

*More functions.* The ring $A$ may have nilpotent elements. Let $\operatorname{char} k \ne 2$, and take the map $\varphi : \mathbb{A}^1 \to \mathbb{A}^1$, $x \mapsto x^2$. Its fibre over $a$ has the equation $x^2 = a$, and the natural ring for it is $k[x]/(x^2 - a)$, of dimension $2$ over $k$. For $a \ne 0$ this is the ring $k \times k$ of two points. For $a = 0$ it is $k[x]/(x^2)$. As a variety the fibre over $0$ is one point with the ring $k$, and the number $2$ is lost. As a scheme it is one point with the ring $k[x]/(x^2)$, a point with multiplicity $2$ (@fig:vspc-scheme). The function $x$ on it has the value $0$ at the only point, but it is not the function $0$. A function is no longer determined by its values.

*More base rings.* Any commutative ring is allowed in the place of $k[X]$. The space $\operatorname{Spec} \mathbb{Z}$ has a point for each prime number and one point for the ideal $0$, and a number $n$ is a function on it, with the value $n \bmod p$ at $p$. An equation with integer coefficients, such as $y^2 = x^3 - x$, gives a space over $\operatorname{Spec} \mathbb{Z}$. Its parts over the points $p$ are the curves modulo $p$.

::: figure fig:vspc-scheme {fig=g7-vspc-scheme width=0.95}
The parabola $a = x^2$ and its fibres. Over $a \ne 0$ there are two points. Over $a = 0$ a variety sees one point with the ring $k$, and a scheme sees one point with the ring $k[x]/(x^2)$ of dimension $2$. The arrow stands for the function $x$ with $x^2 = 0$.
:::

What stays is the method. A scheme is glued as in @thm:vspc-gluing. A map to an affine scheme is a homomorphism of rings, as in @prop:vspc-to-affine. Separated schemes have a closed diagonal, and the theorem that projective spaces are complete holds again.
