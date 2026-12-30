---
title: Peano curves and the invariance of domain
---

In 1890 Peano built a continuous map of the interval $I = [0, 1]$ onto the square $I^2$. The square is cut into nine squares, then into $81$, and the curve visits them in an order in which each square shares an edge with the next (@fig:pean-opening). The limit of these polygons passes through every point of the square.

::: figure fig:pean-opening {fig=g27-pean-opening width=0.95}
The first three polygons of Peano's curve. Each polygon joins the centres of the squares of side $3^{-n}$ in the order of the curve, for $n = 1, 2, 3$. Consecutive squares share an edge, so each step of the polygon has length $3^{-n}$.
:::

So a curve can fill a square, and the number of coordinates is not a topological invariant of a space in the naive sense. This chapter asks which spaces are continuous images of $I$, and finds the answer of Hahn and Mazurkiewicz: the compact, connected, locally connected metric spaces. On the way it shows that every compact metric space is an image of the Cantor set. It then proves Sperner's lemma, a counting fact about labelled triangles, and gets from it Brouwer's fixed point theorem and the invariance of domain without homology.

## Goals

After this chapter you can:

- define Hilbert's curve as the fixed point of a contraction, prove that it is onto and Hölder of exponent $\tfrac12$, and compute its values;
- map the Cantor set onto any nonempty compact metric space, through a retraction of the Cantor set onto a closed subset;
- prove that a Peano continuum is arcwise connected, and that a Hausdorff space is a continuous image of $I$ exactly when it is a Peano continuum;
- count fully labelled simplices by doors, and derive the KKM lemma and Brouwer's fixed point theorem from Sperner's lemma;
- prove the invariance of domain from Brouwer's theorem and the Tietze extension theorem;
- run the Go package `curves` to test the bounds on Hilbert's and Peano's curves and the parity in Sperner's lemma.

## Prerequisites

From N3 you need the [[cantor-set|Cantor set]] and its ternary digits (@def:cpt-cantor-set, @prop:cpt-cantor-digits), [[lebesgue-number|Lebesgue numbers]] (@thm:cpt-lebesgue-number) and [[epsilon-chain|ε-chains]] (@prop:mcon-epsilon-chain). You also need cut points (@prop:mcon-cut-points), the [[topologists-sine-curve|topologist's sine curve]] (@prop:mcon-sine-curve) and Banach's fixed point theorem (@thm:cmap-banach). The proofs use uniform limits (@thm:nsp-uniform-limit, @thm:nsp-ck-banach) and the approximation of continuous functions by Lipschitz functions (@ex:sw-lipschitz). From G1 you need compact Hausdorff spaces (@thm:tcpt-homeomorphism, @thm:sax-compact-normal), [[locally-connected|local connectedness]] (@def:tcon-locally-connected, @thm:tcon-open-path-connected) and quotient maps (@prop:spq-closed-surjection). You also need the Tietze extension theorem (@thm:ury-tietze) and the Urysohn metrization theorem (@thm:metz-urysohn). From G5 you need simplices and their barycentric subdivision (@def:exc-subdivision, @lem:exc-diameter), and for comparison Brouwer's theorem and the invariance of domain proved with homology (@cor:exc-brouwer, @thm:exc-invariance-domain). From F3 you need [[zorn-lemma|Zorn's lemma]].
