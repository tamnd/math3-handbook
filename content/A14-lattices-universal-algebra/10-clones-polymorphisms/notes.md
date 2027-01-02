---
title: Notes
---

## History

Goldstern and Pinsker recall the first counts of clones [@goldsternpinsker2008, p. 3]. On a two-element set there are countably many clones, by the work of Post. On each finite set with at least three elements there are $2^{\aleph_0}$ of them, by a paper of Yanov and Muchnik. On an infinite set $X$ there are $2^{2^{|X|}}$. The same page records two results of Bulatov. For $|X| \geq 3$ the lattice of clones satisfies no nontrivial lattice identity. For $|X| \geq 4$ it satisfies no nontrivial quasi-identity. This book did not open the works of Post, of Yanov and Muchnik, and of Bulatov on clone lattices.

Taylor's paper of 1977 defines the idempotent reduct [@taylor1977, p. 499]. Its Corollaries 5.2 and 5.3 are on page 516. Taylor remarks that the identities of his Corollary 5.3 "fail to be a Malcev condition" [@taylor1977, p. 511]. The form of @thm:cln-taylor with height-one identities follows Barto, Opršal and Pinsker. They call the maps that keep height-one identities h1 clone homomorphisms [@bartooprsalpinsker2018, Definition 5.1, p. 13]. Barto and Kozik state Taylor's result with two-element projection algebras [@bartokozik2012, Theorem 1.2, p. 5].

Lehtonen and Szendrei credit @thm:cln-rosenberg to Rosenberg, and the count of $18$ maximal clones on three elements to Yablonsky [@lehtonenszendrei2010, pp. 3-4]. Goldstern and Pinsker credit @thm:cln-minimal-types to Rosenberg [@goldsternpinsker2008, Theorem 32, p. 18]. They also report that Pálfy found minimal operations of each arity $n$ with $1 \leq n \leq |X|$ on a finite set $X$ [@goldsternpinsker2008, p. 19]. The theorem of Goldstern and Shelah on sets without enough maximal clones is their Theorem 5 [@goldsternpinsker2008, p. 8]. This book did not open the papers of Rosenberg, Yablonsky, Pálfy, and Goldstern and Shelah.

Barto and Kozik state the conjecture of Feder and Vardi on the dichotomy of constraint problems [@bartokozik2012, p. 6]. Bulatov proved it [@bulatov2017, Theorem 1, p. 4], and so did Zhuk, with the criterion of weak near-unanimity operations [@zhuk2020, Theorem 1.4, p. 3]. This book did not open the paper of Feder and Vardi.

## Where it goes

The volume A22 Constraint Satisfaction uses the clones of this chapter as a main tool. There the polymorphisms of a finite structure decide the complexity of its constraint problem. Chapter 11 goes from operations to relations and back, with the Galois connection between $\operatorname{Pol}$ and $\operatorname{Inv}$. Chapter 12 uses the connection for all clones on $\{0, 1\}$, with Post's completeness criterion and the five maximal and seven minimal clones of @sec:cln-finite-sets.

The Mal'cev terms of Chapter 8 and the near-unanimity terms of Chapter 9 are Taylor terms (@prop:cln-taylor-sources). So each algebra with a term of one of these kinds has a Taylor term.

## Lean

The Lean claims of this chapter refer to Mathlib at commit fc4f59e577f of 16 November 2026 [@mathlib2026].

## Other books

Goldstern and Pinsker name three books on clones: the books of Pöschel and Kalužnin (1979), of Szendrei (1986) and of Lau (2006) [@goldsternpinsker2008, p. 3]. They deal mainly with clones on finite sets. This book did not open them. The survey of Goldstern and Pinsker treats clones on infinite sets [@goldsternpinsker2008]. The survey of Barto, Krokhin and Willard explains polymorphisms for constraint problems [@bartokrokhinwillard2017]. The paper of Lehtonen and Szendrei gives a short account of Rosenberg's theorem and of the clones on three elements [@lehtonenszendrei2010, pp. 3-5].
