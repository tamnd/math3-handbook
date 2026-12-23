---
title: Notes
---

## History

Handles came first in dimension $3$. In his thesis of 1898, which appeared in French in 1916, Heegaard cuts a 3-manifold into two bodies with handles [@heegaard1916]. Poincaré used such a splitting of genus $2$ in 1904 to describe a manifold that has the homology of $S^3$ and is not $S^3$ [@poincare1904]. Dehn took a solid torus around a knot out of the sphere and glued it back in another way, and so found many manifolds of this kind [@dehn1910]. That is a surgery on a knot. In 1933 Reidemeister and Singer proved that two splittings of the same manifold become equivalent after we add standard pairs to both [@reidemeister1933; @singer1933].

In 1960 and 1961 surgery became a method for all dimensions, in the work of Wallace [@wallace1960], who speaks of spherical modifications, and of Milnor [@milnor1961]. In the same years Smale ordered the critical points of a function by their indices and removed pairs of them. This gave the Poincaré conjecture for dimension $5$ and higher [@smale1961]. His paper of 1962 builds manifolds from handles, and slides change the matrices [@smale1962]. Milnor's lectures prove the same results with functions and gradient-like fields [@milnor1965b].

Lickorish and Wallace showed that surgery on links in the sphere gives each closed oriented 3-manifold, with two different proofs [@lickorish1962; @wallace1960]. Kirby found the moves between the links in 1978 [@kirby1978].

## Where it goes

Chapter 8 uses surgery and its trace. Two manifolds are cobordant exactly if surgeries connect them, and with orientations the signature is an obstruction. Chapter 9 asks when the matrices of @sec:hndl-complex are enough to remove handles. Let $W$ be a simply connected cobordism of dimension $n \geq 6$ with simply connected ends, and let $2 \leq \lambda \leq n - 4$. Then a $\lambda$-handle and a $(\lambda+1)$-handle with the entry $\pm 1$ can be removed, and not only the standard pair of @prop:hndl-standard-pair. Chapter 10 builds a manifold like the one of @ex:hndl-e8 in dimension $8$. Its boundary is a sphere with another smooth structure.

Mathlib [@mathlib2026] has determinants and the Smith normal form over a principal ideal domain. It has the Cartan matrix of $E_8$ with its determinant. It has no gluing of manifolds along a boundary, so no statement on handles can be written there. The solution of @exr:hndl-lean-matrices proves two facts on matrices from this chapter.

## Other books

Kosinski [@kosinski1993, Chapters 6 and 7] treats handles, their order and cancellation in all dimensions, with care for the corners. Milnor [@milnor1965b, Sections 4 to 6] works with functions: Section 4 puts the critical points in order, and Sections 5 and 6 remove pairs of them. Our proof of @thm:hndl-rearrangement is close to his. Matsumoto [@matsumoto2002] draws many handles and slides, also in dimension $4$. Gompf and Stipsicz [@gompfstipsicz1999, Chapters 4 and 5] is the book for pictures of 4-manifolds.
