---
title: Notes
---

## History

Hamilton found the quaternions in 1843 and described them in 1844 [@hamilton1844]. Frobenius showed in 1878 that $\mathbb{R}$, $\mathbb{C}$ and $\mathbb{H}$ are the only real division algebras [@frobenius1878], which is @thm:csa-frobenius. Wedderburn proved @thm:csa-little-wedderburn in 1905 [@wedderburn1905]. Dickson gave a proof in the same year. The proof by the class equation in @sec:csa-little-wedderburn is Witt's of 1931 [@witt1931].

Skolem proved @thm:csa-skolem-noether in 1927 [@skolem1927], and Noether found it again in 1933, in her approach to algebras through modules [@noether1933]. Brauer defined the group of classes of algebras in 1929 [@brauer1929] and studied their splitting fields, as in @exr:csa-brauer1929. In 1932 Brauer, Hasse and Noether proved that each central division algebra over a number field is cyclic [@brauerhassenoether1932], and Albert found the same result in work with Hasse.

## Where it goes

A10 computes $\operatorname{Br}(L/k) \cong H^2(G, L^\times)$ of @sec:csa-link-a5 with Galois cohomology, and finds the Brauer groups of local and global fields. Over $\mathbb{Q}$ a central simple algebra is split exactly when $\mathbb{R}$ and each field $\mathbb{Q}_p$ of $p$-adic numbers split it. A8 uses @thm:csa-little-wedderburn and @thm:csa-skolem-noether for representations over fields that are not algebraically closed. Chapter 14 shows that Brauer equivalence is Morita equivalence: $A$ and $M_n(A)$ have the same modules.

In Mathlib [@mathlib2026], `QuaternionAlgebra R a b c` has $i^2 = a + bi$ and $j^2 = c$, so $(a, b)_k$ is `ℍ[k, a, 0, b]`, written `ℍ[k, a, b]`. `Quaternion R` is `ℍ[R, -1, 0, -1]`, `Quaternion.normSq` is the norm @eq:csa-norm, and `Quaternion.instDivisionRing` makes `ℍ[R]` a division ring over an ordered field. `Algebra.IsCentral` and `IsSimpleRing` give @def:csa-central-simple, and the instances `Algebra.IsCentral.matrix` and `IsSimpleRing.matrix` say that $M_n(k)$ is central simple. `Algebra.IsCentral.left_of_tensor` says that $A$ is central when $A \otimes B$ is, a converse to part 2 of @thm:csa-tensor. `Subalgebra.centralizer` is @def:csa-centralizer. `CSA K` is the type of central simple algebras over $K$, `IsBrauerEquivalent` is @def:csa-brauer-equivalence, and `BrauerGroup K` is the set of classes, still without the group law of @thm:csa-brauer-group. The instance `littleWedderburn` is @thm:csa-little-wedderburn. Not in Mathlib are @thm:csa-skolem-noether, @thm:csa-double-centralizer and @thm:csa-frobenius.

## Other books

[@lam2001] treats division rings in Chapter 5: Wedderburn's little theorem, quaternion and cyclic algebras, and maximal subfields with the Skolem-Noether and double centralizer theorems.
