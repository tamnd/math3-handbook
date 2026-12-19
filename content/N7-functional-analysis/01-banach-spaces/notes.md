---
title: Notes
---

## History

Maurice Fréchet's thesis of 1906 defined a distance on an abstract set by its properties, and studied spaces of functions with such distances [@frechet1906]. Frigyes Riesz introduced the spaces $L^p$ in 1910 [@riesz1910].

Stefan Banach's thesis of 1922 took the axioms of a complete normed space as its starting point [@banach1922]. Hans Hahn and Norbert Wiener gave similar definitions at about the same time [@pietsch2007]. Banach's book of 1932 [@banach1932] collected the spaces of sequences and of functions of this chapter. It asked whether each separable Banach space has a basis, and which spaces are isomorphic.

Juliusz Schauder defined bases in 1927, and showed that the hats of @sec:bsp-bases form one for $C[0, 1]$ [@schauder1927]. James Clarkson defined uniformly convex spaces in 1936 and proved his inequalities for $L^p$ [@clarkson1936]. Pascual Jordan and John von Neumann proved in 1935 that a norm comes from an inner product exactly when it satisfies the parallelogram law [@jordanvonneumann1935]; Chapter 2 uses this. Per Enflo built a separable Banach space without the approximation property in 1973, and so without a basis [@enflo1973]. Pietsch's book tells the whole story [@pietsch2007].

## Where it goes

Chapter 2 studies the spaces whose norm comes from an inner product, where @thm:bsp-nearest-point becomes the projection theorem. Chapter 3 studies bounded operators between the spaces of this chapter and their duals, and Chapter 4 extends functionals by the Hahn-Banach theorem. Chapter 5 applies the Baire category theorem to Banach spaces, and Section 5.6 returns to complemented subspaces. Section 7.7 studies extreme points, and shows that $c_0$ is not isometric to a dual space.

## Other books

[@folland1999, Chapter 5] is a short introduction to normed spaces and bounded operators. [@brezis2011, Chapters 3 and 4] proves the uniform convexity of $L^p$ and uses it for reflexivity. [@albiackalton2016, Chapters 1 and 2] studies Schauder bases, and then the spaces $c_0$ and $\ell^p$ through their bases.

In Mathlib [@mathlib2026], the space $\ell^p$ is `lp`, complete by `lp.completeSpace`, and $c_0$ is the space `ZeroAtInftyContinuousMap` on $\mathbb{N}$. The quotient norm is `Submodule.Quotient.normedAddCommGroup`, with `quotient_norm_mk_eq` for the norm of a class, and `Submodule.Quotient.completeSpace` gives @thm:bsp-quotient-banach. The completion is `UniformSpace.Completion`, with its `NormedSpace` instance. Strictly and uniformly convex spaces are `StrictConvexSpace` and `UniformConvexSpace`, complemented subspaces are `Submodule.ClosedComplemented`, Schauder bases are `SchauderBasis`, and isomorphisms are `ContinuousLinearEquiv`. Mathlib has no Faber-Schauder system yet.
