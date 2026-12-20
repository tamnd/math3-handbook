---
title: Exact sequences and excision
---

Chapter 6 defined singular homology and proved that it is a homotopy invariant, but it computed the groups of only a few spaces. The sphere $S^2$ is the union of two discs that meet in a band, and the discs have no homology at all. Where does the class of $H_2(S^2)$ come from? It comes from the band: a $2$-cycle of the sphere cut along the band leaves a $1$-cycle in the band (@fig:exc-opening). This chapter turns this cut into exact sequences, and with them it computes the homology of spheres, surfaces and many other spaces.

::: figure fig:exc-opening {fig=g5-exc-opening width=0.8}
The sphere as two caps. The cap $U$ above the circle $z = -\frac{1}{2}$ and the cap $V$ below the circle $z = \frac{1}{2}$ overlap in the band $U \cap V$. A $2$-cycle $z$ of the sphere splits as $u + v$ with $u$ in $U$ and $v$ in $V$, and $\partial u = -\partial v$ is a $1$-cycle in the band that runs once round it.
:::

Two tools do the work. The first is algebra: a short exact sequence of chain complexes gives a long exact sequence in homology. The second is geometry: the excision theorem, which says that relative homology does not change when a set well inside the subspace is cut out. Its proof cuts singular simplices into small pieces by barycentric subdivision. Together they give the Mayer-Vietoris sequence, the homology of spheres in all dimensions, and the classical theorems of Brouwer on fixed points, on dimension and on open sets.

Section 7.1 recalls exact sequences of abelian groups and computes the homology of $S^2$ by guesswork. Section 7.2 builds the long exact sequence, proves the five lemma, and defines relative homology. Section 7.3 proves excision, introduces good pairs, and proves that simplicial and singular homology agree, as Section 6.7 promised. Section 7.4 computes $\tilde{H}_k(S^n)$ and proves Brouwer's fixed point theorem and the invariance of dimension. Section 7.5 sets up the Mayer-Vietoris sequence and computes the homology of the surfaces, of wedge sums and of the four point circle. Section 7.6 introduces local homology and proves the Jordan-Brouwer separation theorem and the invariance of domain. Section 7.7 compares the long exact sequence with the snake lemma of A6.

## Goals

After this chapter you can:

- chase elements through a diagram of exact sequences, build the connecting homomorphism, and use the five lemma;
- write the long exact sequence of a pair and of a triple, and compute relative homology groups;
- state and use the excision theorem, and replace a good pair by its quotient;
- compute the homology of spheres, of suspensions and of wedge sums, and prove the theorems of Brouwer on retractions and fixed points;
- compute homology with the Mayer-Vietoris sequence, by hand for the torus, the Klein bottle and the surfaces $M_g$ and $N_h$, and with the Go package `mayervietoris` for simplicial complexes;
- use local homology to tell interior points from boundary points, and apply the Jordan-Brouwer theorem and the invariance of domain.

## Prerequisites

From Chapter 6 you need chain complexes, chain maps and chain homotopies (@def:shom-chain-complex, @def:shom-chain-map, @prop:shom-chain-homotopy). You also need singular and reduced homology (@def:shom-singular, @def:shom-reduced, @thm:shom-h0, @thm:shom-point), homotopy invariance with the prism operator (@prop:shom-prism, @thm:shom-homotopy-invariance), the Hurewicz theorem (@thm:shom-hurewicz) and Betti numbers (@def:shom-betti). From Chapter 1 you need [[deformation-retraction|deformation retractions]], homotopies on quotients (@cor:htpy-quotient-homotopy), the cone and the suspension (@prop:htpy-suspension-sphere), and the four point circle. From Chapter 3 you need the groups of the surfaces (@prop:svk-surfaces). From A2 and A4 you need [[exact-sequence|exact sequences]] and [[split-exact-sequence|split exact sequences]] (@def:quo-exact-sequence, @thm:modh-split). From N3 you need the [[lebesgue-number|Lebesgue number]] of an open cover (@thm:cpt-lebesgue-number).
