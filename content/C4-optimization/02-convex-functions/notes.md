---
title: Notes
---

## History

J. Jensen made convex functions a subject of their own in 1906, with the midpoint form of the definition and the inequality that has his name [@jensen1906]. W. Fenchel defined the conjugate of a convex function as a supremum of affine functions and proved that the conjugate of the conjugate gives the function back [@fenchel1949]. The Legendre transform of mechanics is the special case for smooth, strictly convex functions. J. Moreau and R. Rockafellar built the calculus of subdifferentials in the 1960s; Moreau's survey [@moreau1965] also gives the proximal map of Chapter 10. Rockafellar's book [@rockafellar1970] is the standard reference for this chapter. The book of J. Hiriart-Urruty and C. Lemaréchal [@hiriarturruty1993] treats the same theory with the algorithms in view. Y. Lucet gave the discrete Legendre transform in linear time [@lucet1997].

## Where it goes

The constants $\mu$ and $L$ of @sec:cvxf-strong-smooth give the rates of the gradient method in Chapter 6, and the descent lemma is the first step of each of its proofs. Chapter 3 writes the condition for a minimum over a convex set $C$ as $-\nabla f(x) \in N_C(x)$, which for a differentiable convex $f$ is $0 \in \partial f(x) + N_C(x)$. Chapter 4 builds the dual problem from conjugates, and the exchange of $\mu$ and $\frac1L$ by conjugation makes the dual of a strongly convex problem smooth. Chapter 10 uses subgradients in the subgradient method and in the proximal methods.

## Other books

R. Rockafellar [@rockafellar1970, Parts I, III and V] treats convex functions, conjugates and subdifferentials in full. S. Boyd and L. Vandenberghe [@boyd2004, Chapter 3] give many examples of convex, quasiconvex and log-concave functions and the rules for building them.
