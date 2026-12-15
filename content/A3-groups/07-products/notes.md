---
title: Notes
---

## History

Semidirect products appear early in the work on groups of small order. [Otto Hölder]{.idx} determined in 1893 all groups whose orders have the forms $p^3$, $pq^2$, $pqr$ and $p^4$ for primes $p$, $q$ and $r$ [@holder1893]. The groups of order $pq$ in @sec:sdp-classify are the simplest case of such a list, and most groups in these lists are built from cyclic groups by semidirect products.

The theorem of @thm:sdp-schur-zassenhaus has two names. [Issai Schur]{.idx} studied the projective representations of finite groups in 1904 [@schur1904], and his results give a complement in the case where $N$ lies in the center of $G$. [Hans Zassenhaus]{.idx} stated the general theorem in his textbook of 1937, with credit to Schur [@zassenhaus1937]. He also proved that any two complements are conjugate when $N$ or $G/N$ is solvable. Since $|N|$ and $|G/N|$ are coprime, one of them is odd. The odd order theorem of Feit and Thompson, proved in 1963, says that a group of odd order is solvable, so the complements are always conjugate.

Lev Kaloujnine described the Sylow $p$-subgroups of the symmetric groups in 1948 [@kaloujnine1948]. His description is the iterated wreath product of @exr:sdp-sylow-iterated, written with polynomials over $\mathbb{Z}/p$. The description of Rubik's cube by wreath products in @sec:sdp-wreath is the one of Joyner's book [@joyner2008], which proves the three invariants and the converse by hand. The order of the cube group can also be found by a computer, as in Chapter 6 [@gap-rubik].

## Where it goes

Chapter 8 writes every finitely generated abelian group as a direct product of cyclic groups. It starts from the splitting of @exr:sdp-coprime-split and the Chinese remainder theorem of @thm:sdp-crt. Chapter 9 cuts every finite group into simple pieces by a composition series, and the extension problem of @sec:sdp-extensions asks how to put the pieces together again. Chapter 10 builds the solvable groups from abelian pieces, and many of them, such as the affine groups of @ex:sdp-examples, are semidirect products. Volume G2 uses the semidirect product $\mathbb{R}^2 \rtimes \mathrm{O}(2)$ to describe the isometries of the plane, and the wreath products of this chapter describe the symmetries of cubes and of other polytopes.

## Other books

[@dummitfoote2004, Sections 5.4 and 5.5] treat direct and semidirect products, and use them to classify groups of small order, as in @exr:sdp-order-twelve. [@rotman1995, Chapters 6 and 7] treat direct products and extensions, with wreath products and a proof of the Schur-Zassenhaus theorem. [@joyner2008] uses wreath products to study Rubik's cube and other puzzles.
