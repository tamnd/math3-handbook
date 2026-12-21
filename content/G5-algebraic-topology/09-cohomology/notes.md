---
title: Notes
---

## History

In 1935 and 1936 Alexander and Kolmogorov found, independently, groups of functions on the simplices with a coboundary that raises the degree [@alexander1936]. Alexander defined them for any space with functions on tuples of points (@exr:coh-alexander), and both saw that the new groups carry a product. Whitney defined the tensor product of abelian groups in 1938 [@whitney1938].

Eilenberg and Mac Lane studied the extensions of abelian groups in 1942, and they found the group $\operatorname{Ext}(A, G)$ in the cohomology of a space with coefficients in $G$ [@eilenbergmaclane1942]. Cartan and Eilenberg built homological algebra in 1956, with Ext and Tor as derived functors over any ring [@cartaneilenberg1956].

## Where it goes

Chapter 10 defines the cup product, which tells apart $\mathbb{C}P^2$ and $S^2 \vee S^4$ (@exr:coh-sphere-wedge). Chapter 11 proves Poincaré duality for closed manifolds, and it uses @thm:coh-uct to compare torsion in complementary degrees.

In Mathlib [@mathlib2026], the tensor product is `TensorProduct`, Ext is `CategoryTheory.Abelian.Ext`, Tor is `CategoryTheory.Tor`, and singular homology is `AlgebraicTopology.singularHomologyFunctor`. Singular cohomology, the universal coefficient theorem and the classification of maps to the circle are not in Mathlib.

## Other books

Hatcher [@hatcher2002, Sections 3.1 and 3.A] proves both universal coefficient theorems by the same split sequence. Massey [@massey1991] computes many examples with cellular cochains before the singular theory.
