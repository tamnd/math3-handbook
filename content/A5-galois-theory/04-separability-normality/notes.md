---
title: Notes
---

## History

The primitive element is older than the word field. Galois [@galois1846] began his memoir of 1830 with it. Given an equation with distinct roots $a, b, c, \dots$, he formed a function $V = Aa + Bb + Cc + \dots$ with integer coefficients chosen so that its values under the permutations of the roots are all distinct. Every root is then a rational function of $V$. This is @thm:sepn-primitive-element for the splitting field, with the same choice of coefficients that avoid finitely many collisions as in @fig:sepn-primitive. Galois assumed the roots distinct, and over $\mathbb{Q}$ this costs nothing.

Steinitz [@steinitz1910] wrote the first abstract theory of fields in 1910. He met fields of characteristic $p$ that are not perfect, such as $\mathbb{F}_p(t)$, and he introduced the separable and inseparable extensions that this chapter studies. He also proved that a finite extension is simple exactly when it has finitely many intermediate fields (@exr:sepn-steinitz).

Artin [@artin1944] rebuilt Galois theory around linear algebra in his Notre Dame lectures. Normal extensions in his sense are the splitting fields of separable polynomials. His proof of the primitive element theorem counts intermediate fields, as in @exr:sepn-artin, and the count of embeddings in @sec:sepn-embeddings follows his approach.

## Where it goes

Chapter 5 builds the finite fields, which are perfect and normal over $\mathbb{F}_p$, and shows that their extensions are simple, with a generator of the cyclic group as primitive element. Chapter 6 calls a finite extension that is normal and separable a Galois extension, and by @prop:sepn-aut-equality these are the extensions with exactly $[L : K]$ automorphisms. The fundamental theorem matches their intermediate fields with the subgroups of the Galois group, and @fig:sepn-primitive-lattice is a first look at that lattice. Chapter 10 uses the gcd with the derivative to test a polynomial for distinct roots before computing its Galois group.

The package `separable` imports `numfield` from Chapter 1. In Mathlib [@mathlib2026], `Polynomial.derivative` is the formal derivative, and `Polynomial.Separable f` says that $f$ and $f'$ are coprime, as in `Polynomial.separable_def`. `Polynomial.nodup_roots` turns separability into distinct roots, and `Irreducible.separable` is @thm:sepn-char-zero in characteristic 0. Perfect fields are `PerfectField`, with `PerfectField.ofFinite` for finite fields. Normal extensions are `Normal`, with `Normal.of_isSplittingField` for one direction of @thm:sepn-normal-splitting. The embeddings are `Field.Emb`, counted by `Field.finSepDegree`, and the theorem of this chapter's last section is `Field.exists_primitive_element`.

## Other books

[@dummitfoote2004, Section 13.5] treats separable and inseparable polynomials, with $x^p - t$ over $\mathbb{F}_p(t)$ and perfect fields. Normal extensions and the primitive element theorem come in Sections 14.2 and 14.4, where the proof uses the fundamental theorem to count intermediate fields.
