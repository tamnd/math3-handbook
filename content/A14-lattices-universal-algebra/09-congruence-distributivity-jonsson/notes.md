---
title: Notes
---

## History

Jónsson found his terms and proved his lemma in a paper of 1967 [@jonsson1967, Theorem 2.1, p. 111, and Lemma 3.1, p. 114]. The same paper derives the finite case [@jonsson1967, Corollary 3.4, p. 115] and the distributivity of the lattice of subvarieties [@jonsson1967, Corollary 4.2, p. 116]. Its Section 5 turns to lattice varieties [@jonsson1967, p. 117].

Burris and Sankappanavar name the arithmetical theorem after Pixley [@burrissankappanavar1981, Chapter II, Theorem 12.5, p. 80]. The references of their section list his paper of 1963 [@burrissankappanavar1981, Chapter II, §12, p. 82]. They name the interpolation lemma for a majority term after Baker and Pixley [@burrissankappanavar1981, Chapter IV, Lemma 10.4, p. 172], and list their paper of 1975 [@burrissankappanavar1981, Chapter IV, §10, p. 175]. They name the finite basis theorem after Baker and list his paper of 1977 on the same page [@burrissankappanavar1981, Chapter V, Theorem 4.18, p. 237]. This book did not open the papers of Pixley, of Baker and Pixley, and of Baker [@pixley1963; @bakerpixley1975; @baker1977].

## Where it goes

Chapter 10 studies clones. There the subalgebras of the powers $A^d$ of @thm:jns-baker-pixley become relations, and the operations that preserve them form the clone of $A$. Chapters 11 and 12 develop this link between operations and relations, and find all clones on $\{0, 1\}$. Volume A22 treats constraint satisfaction, where the subalgebras of powers are the constraint relations. Volume F8 treats ultraproducts in model theory.

## Lean

The Lean claims of this chapter refer to Mathlib at commit fc4f59e577f of 16 November 2026 [@mathlib2026].

## The plan

The chapter has no separate exercise on $\mathsf{HS}(\mathbf{2})$, because @ex:jns-two finds its members and its subdirectly irreducible members. It has no exercise on an ultrapower of one finite algebra, because @prop:jns-finite-ultraproduct with $\mathcal{K} = \{A\}$ says that such an ultrapower is isomorphic to $A$. It has no exercise that derives the Chinese remainder theorem of A4 from @prop:jns-crt, because @ex:jns-integers derives its existence part. The plan names Bergman's book of 2011 as a source, but this book did not open it, so the chapter does not cite it.

## Other books

Burris and Sankappanavar prove Jónsson's terms, Pixley's theorem and Jónsson's lemma [@burrissankappanavar1981, Chapter II, §12, and Chapter IV, §6]. Their Sections 9 and 10 of Chapter IV treat discriminator varieties and quasiprimal algebras [@burrissankappanavar1981, Chapter IV, pp. 164-175]. Kearnes and Kiss study the conditions of @fig:jns-hierarchy and many more through the shape of congruence lattices [@kearneskiss2013].
