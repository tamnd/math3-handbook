---
title: Summary
---

- A module is Artinian when each descending chain of submodules stops (@def:flen-artinian-module). $\mathbb{Z}$ is Noetherian and not Artinian, and $\mathbb{Z}(p^\infty)$ is Artinian and not Noetherian (@prop:flen-prufer). Both conditions pass to submodules, quotients and extensions (@prop:flen-extension).
- A ring can be Noetherian on one side only (@prop:flen-left-not-right). Algebras of finite dimension over a field, and $M_n(D)$ over a division ring, are Noetherian and Artinian on both sides.
- Any two composition series of a module are equivalent (@thm:flen-jordan-holder). A module has finite length exactly when it is Noetherian and Artinian (@thm:flen-finite-length).
- Length is additive on short exact sequences (@thm:flen-length-additive). Over a principal ideal domain, $\ell(R/(a))$ for $a \neq 0$ is the number of prime factors of $a$, counted with multiplicity (@prop:flen-zn-length), and $\ell(D^n) = n$ over a division ring (@prop:flen-vector-space). @alg:flen-length computes the length of a finite abelian group.
- For an endomorphism $f$ of a module of finite length, $M = \ker f^n \oplus f^n(M)$ for large $n$ (@thm:flen-fitting), and @alg:flen-fitting finds the decomposition of a matrix by ranks. On an indecomposable module of finite length each endomorphism is nilpotent or invertible (@cor:flen-nilpotent-or-unit).
- A ring is local when its non-units are closed under addition (@def:flen-local-ring), and then they form the only maximal left ideal (@prop:flen-local-ideal). A module of finite length is indecomposable exactly when its endomorphism ring is local (@thm:flen-local-endomorphisms).
- A module of finite length is a direct sum of indecomposable modules, unique up to order and isomorphism (@thm:flen-krull-schmidt). Over $k[x]$ the summands are the $k[x]/(p^e)$ (@prop:flen-kx-indecomposable), which gives the uniqueness of the Jordan form. Without finite length the decomposition need not be unique: $I \oplus J \cong R \oplus R$ over $\mathbb{Z}[\sqrt{-5}]$ (@prop:flen-ks-fails).
