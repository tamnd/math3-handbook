---
title: Notes
---

## History

Cameron sums up the history of the axioms in one sentence. "The axiomatisation of polar spaces was begun by Veldkamp, completed by Tits, and simplified by Buekenhout, Shult, Hanssens, and others" [@cameronpps, Chapter 7]. The axioms of Tits speak about subspaces of all dimensions. The axioms of Buekenhout and Shult speak only about points and lines, and they are the axioms of this chapter, with the small change that is explained at the end of @sec:shlt-axioms. Cameron calls the classification "a major result of Tits (building on earlier work of Veldkamp)" [@cameronpps, Section 7.3]. We did not open the papers of Veldkamp, of Tits and of Buekenhout and Shult, so we report them only through Cameron's notes.

The name of the Klein correspondence refers to Felix Klein, and the coordinates $x_{ij}$ have the name of Plücker. Moorhouse uses both names [@moorhouse2007, Section 25]. We opened no source on the early history of the line geometry, so we give no dates for it.

Cameron writes the numbers of @thm:shlt-counts with a parameter $\varepsilon$ in his Table 6.1 [@cameronpps, Section 6.5]. In rank $2$ he gives the orders $s = q$ and $t = q^{1 + \varepsilon}$, so a line has $q + 1$ points and a point lies on $q^{1 + \varepsilon} + 1$ lines [@cameronpps, Section 7.1]. His $\varepsilon$ and our $e$ satisfy $e = 1 + \varepsilon$. So his values $\varepsilon = -1, 0, 1, -\frac{1}{2}, \frac{1}{2}$ are our $e = 0, 1, 2, \frac{1}{2}, \frac{3}{2}$. Moorhouse writes the Plücker relation as his formula (25.1) [@moorhouse2007, Section 25]. In the copy that we opened, the last product there is printed as $\ell_{03} \ell_{02}$, and from his coordinates it should be $\ell_{03} \ell_{12}$. This agrees with @eq:shlt-klein after a change of the indices.

## Where it goes

Chapter 8 studies the polar spaces of rank $2$, the generalized quadrangles, and the other generalized polygons. @exr:shlt-three-points gives a first result of that kind. In Chapter 11 the maximal flags of singular subspaces of a polar space of rank $n \ge 2$ form a building of type $C_n$. A spread of $\mathbf{P}^3(\mathbb{F}_q)$ is a set of $q^2 + 1$ lines that cover each point once. Moorhouse uses the Klein correspondence to turn it into a set of $q^2 + 1$ points of the Klein quadric, with no two on a line of the quadric [@moorhouse2007, Section 25]. Such a set is called an ovoid, and it links this chapter with the spreads of Chapter 6.

Mathlib has reflexive and alternating sesquilinear maps (`LinearMap.IsRefl`, `LinearMap.IsAlt`), quadratic maps (`QuadraticMap`) and anisotropic quadratic maps (`QuadraticMap.Anisotropic`), nondegenerate bilinear forms (`LinearMap.BilinForm.Nondegenerate`), and the points of $\mathbf{P}(V)$ (`Projectivization`) [@mathlib2026]. On 2027-01-01 we found no definition of an axiomatic polar space in the version of Mathlib that the Lean exercises of this book use.

## Other books

Cameron's notes [@cameronpps] have a chapter on polar spaces of forms, a chapter on the axioms, with some proofs and many statements, and a chapter on the Klein quadric and triality. They are free to read. Moorhouse's notes [@moorhouse2007] treat the polar spaces of forms over finite fields with many examples and counts, and the Klein correspondence with exterior algebra.
