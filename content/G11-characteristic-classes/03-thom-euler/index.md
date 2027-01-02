---
title: The Thom isomorphism and the Euler class
---

Each tangent vector field on $S^2$ has a zero, and G9 counts the zeros of a field with signs: the sum is the Euler characteristic. This chapter moves the count into cohomology. An oriented real bundle $E$ of rank $k$ over a base $B$ gets a class $e(E) \in H^k(B; \mathbb{Z})$, the Euler class. If $E$ has a section without zeros, then $e(E) = 0$. The zeros of a generic section form a submanifold whose dual class is $e(E)$, and for the tangent bundle of a closed oriented manifold $M$ the value of $e(TM)$ on $[M]$ is $\chi(M)$.

::: figure fig:thsm-fields {fig=g11-thsm-fields width=0.9}
Two tangent fields on $S^2$, from Section 3.1. Their indices add up to $\chi(S^2) = 2$. (a) The height field $v$ of @eq:thsm-height flows up the meridians from the source $S$ to the sink $N$. Each zero has the index $1$. (b) The field $w$ near its only zero $N$, in the chart $z$. Its flow lines are the images of the horizontal lines of the plane, and they are circles through $N$. The zero has the index $2$.
:::

The Euler class comes from the Thom class. The pair $(E, E_0)$, where $E_0$ is $E$ without its zero section, has one class that restricts to the orientation of each fibre. Its product with the classes of $B$ is the Thom isomorphism $H^i(B) \cong H^{i+k}(E, E_0)$, and the Euler class is its pullback by the zero section. The exact sequence of the pair then becomes the Gysin sequence, which compares the cohomology of the sphere bundle $S(E)$ with that of $B$. It gives the rings of the complex and the quaternionic projective spaces.

The last sections use the class. Modulo $2$ the Euler class is the top Stiefel-Whitney class, also without an orientation. Over a CW complex of dimension at most the rank, the Euler class is the one obstruction to a section without zeros. A short program computes the cohomology of sphere bundles over surfaces and over $\mathbb{C}P^2$ from the Gysin sequence.

If you read on your own, take Sections 3.2 to 3.4 in order, and read the proof of @thm:thsm-thom once for its plan only. Sections 3.5 and 3.6 give the main tools and examples. Sections 3.7 to 3.9 can be read in any order after them, but 3.9 uses @thm:thsm-obstruction.

## Goals

After this chapter you can:

- describe an orientation of a bundle by classes in the fibres;
- state the Thom isomorphism and build the Thom class of an oriented bundle;
- define the Euler class and compute it for sums, pullbacks and the tautological bundles;
- compute the cohomology of a sphere bundle with the Gysin sequence;
- find the Euler class from the zeros of a section, and prove $\langle e(TM), [M] \rangle = \chi(M)$;
- identify the top Stiefel-Whitney class with the Euler class modulo $2$;
- decide with the Euler class whether a bundle over a complex of low dimension has a section without zeros.

## Prerequisites

From Chapter 1 you need bundles over a base (@def:clsp-base), metrics (@prop:clsp-metric), bundles over contractible spaces (@cor:clsp-homotopy-equivalence) and the bundles over $S^2$ (@prop:clsp-over-s2). From Chapter 2 you need the relative theorem of Leray and Hirsch (@prop:swhc-relative) and the [[stiefel-whitney-class|Stiefel-Whitney classes]] (@thm:swhc-axioms). From G5 you need [[singular-cohomology|singular cohomology]] (@thm:coh-uct), [[cup-product|cup products]] and [[cap-product|cap products]] (@prop:pdual-cap-cup), and the [[fundamental-class|fundamental class]] (@thm:pdual-fundamental-class). From G9 you need the index of a zero (@def:oint-index), the theorem of Poincaré and Hopf (@thm:oint-poincare-hopf) and tubes (@thm:tubn-tubular).
