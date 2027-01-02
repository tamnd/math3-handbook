---
title: Notes
---

## History

E. Noether and W. Schmeidler wrote in 1920 on modules that come from linear differential and difference expressions [@noetherschmeidler1920]. They treat the symbolic product of such expressions as the product in a ring of polynomials that do not commute. As in the commutative case, a basis theorem holds for its ideals. O. Ore defined polynomials over a skew field with the rule $x a = \bar a x + a'$ in 1933 [@ore1933]. He proved that one division with remainder always works and that the other works exactly when the map $a \mapsto \bar a$ is onto. He also built the Euclidean algorithm and factorization unique up to similarity. Yu. I. Manin wrote in 1987 on Koszul algebras and quantum groups [@manin1987]. In his paper the quantum plane and the quantum $2 \times 2$ matrices are rings of functions on a quantum space. He credits the description of the quantum matrices in his Proposition 4 to Yu. Kobozev.

## Where it goes

Chapter 11 studies modules over the Weyl algebras. Iterated extensions with automorphisms are Noetherian domains (@sec:skpl-next), so Goldie's theorem of Chapter 4 gives them a division ring of fractions.

## Other books

[@goodearlwarfield2004, Chapters 1 and 2] have the titles "A Few Noetherian Rings" and "Skew Polynomial Rings". [@kassel1995, Chapter IV] has the title "The Quantum Plane and Its Symmetries". Mathlib has `SkewPolynomial R` for an endomorphism given by an action of `Multiplicative ℕ`, without a derivation; its documentation points to Ore's more general rule with $\delta$ [@mathlib2026].
