---
title: Notes
---

## History

Milnor built a universal bundle for every topological group in 1956, in a paper on universal bundles in two parts [@milnor1956b]. Hatcher states the result in the form of @thm:clsp-milnor and attributes it to Milnor [@hatcher2002, Section 4.3, p. 409]. For the orthogonal and unitary groups the frames of @prop:clsp-frames give such a bundle directly, and this is the route of the chapter.

## Where it goes

Chapter 2 constructs the Stiefel-Whitney classes and computes the cohomology of $\operatorname{Gr}_k(\mathbb{R}^\infty)$ with coefficients in $\mathbb{Z}/2$. There the Schubert cells of @thm:clsp-schubert and the count of @cor:clsp-cell-count give the size of each group, and @prop:clsp-classes-yoneda turns each class of the Grassmannian into a characteristic class. Chapter 4 does the same for complex bundles and $\operatorname{Gr}_k(\mathbb{C}^\infty)$. Chapter 7 uses the Thom spaces of the bundles $\gamma_k$. Chapter 8 builds K-theory from the sets $\operatorname{Vect}_k(X)$, and over a CW complex of small dimension @prop:clsp-stable-range compares bundles of one rank with stable classes. Bott periodicity in Chapter 9 uses clutching as in @thm:clsp-clutching.

G10 will treat homotopy groups and fibrations in general, with the classifying spaces of discrete groups.

Mathlib [@mathlib2026] has fibre bundles and vector bundles with local trivializations, in `FiberBundle`, `VectorBundle` and `Bundle.Trivialization`, and the pullback `Bundle.Pullback`. It has `HomotopyGroup` and CW complexes as `Topology.CWComplex`. Its `Module.Grassmannian` is a set of submodules without a topology, so it has no tautological bundle and no classification. The solution of @exr:clsp-lean proves the simplest case of a pullback.

## Other books

Hatcher [@hatcher2017, Section 1.2] proves the classification with pullbacks and clutching functions, and he gives the cells of the Grassmannians. His appendix proves that CW complexes are paracompact. His book on algebraic topology [@hatcher2002, Section 4.2] treats fibre bundles, the exact sequence of homotopy groups and the spaces of frames.
