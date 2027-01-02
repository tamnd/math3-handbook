---
title: Notes
---

## History

Heinz Hopf (1894 to 1971) published a paper on the maps of the 3-sphere onto the 2-sphere in 1931 [@hopf1931]. The MacTutor biography says that Hopf defined what is now called the Hopf invariant in this year [@oconnor2000ho]. The map $\eta$ of @sec:hhgp-opening carries his name. @sec:hhgp-whitehead-product defines this invariant with cup products, as G5 does.

Witold Hurewicz (1904 to 1956) defined the homotopy groups of all dimensions in 1935 [@hurewicz1935]. The MacTutor biography names the higher homotopy groups of 1935 and 1936 as the work that he is best remembered for [@oconnor2014hu]. Hatcher's book [@hatcher2002, Section 4.1] gives the definitions of @sec:hhgp-groups to @sec:hhgp-relative. It has Proposition 4.1 for coverings, Proposition 4.2 for products, Theorem 4.3 for the exact sequence of a pair and Example 4.4 for the cone of @ex:hhgp-cone.

Eckmann and Hilton studied products and coproducts on the objects of a category in 1962 [@eckmannhilton1962], and the argument of @lem:hhgp-eckmann-hilton has its name from them. Hatcher's Section 4.H calls the principle that reverses all arrows in a construction Eckmann-Hilton duality [@hatcher2002, Section 4.H]. Under it, loop spaces and reduced suspensions are dual, as in @thm:hhgp-suspension-loop.

Adams proved in 1960 that a map $S^{2n-1} \to S^n$ of Hopf invariant one exists only for $n = 2, 4, 8$ [@adams1960]. Hatcher states this theorem and its consequences, such as that $S^n$ is an H-space only for $n = 0, 1, 3, 7$, and refers to another book for the proof [@hatcher2002, Section 4.B]. This volume does not prove it either. The spheres $S^1$, $S^3$ and $S^7$ of @exr:hhgp-whitehead-odd are the cases that the theorem allows.

## Where it goes

Chapter 2 builds fibrations and their long exact sequence of homotopy groups. The relative groups of @sec:hhgp-relative are the tool there, and the Hopf map becomes a fibre bundle with the fibre $S^1$. It gives $\pi_n(S^3) \cong \pi_n(S^2)$ for $n \ge 3$. Chapter 3 proves the theorems of Whitehead, Hurewicz and Freudenthal. It shows that the degree is an isomorphism $\pi_n(S^n) \to \mathbb{Z}$, so the homomorphism of @prop:hhgp-spheres is also injective, and that the map of @ex:hhgp-wedge-pi2 is an isomorphism. With Chapter 2 it also shows that the Hopf invariant is an isomorphism $\pi_3(S^2) \to \mathbb{Z}$, so that $[\iota_2, \iota_2] = \pm 2 \eta$. Chapter 7 uses Steenrod squares to show that a map of Hopf invariant one needs $n$ to be a power of $2$. Chapter 8 computes the first groups $\pi_{n+k}(S^n)$ beyond these.

The volume F11 on homotopy type theory defines the homotopy groups of a type as the set truncations of its iterated loop types, and it defines H-spaces of types. Its proofs are synthetic, and the ones of this chapter use points and maps of cubes.

In Mathlib [@mathlib2026], the maps of a cube $I^N$ that send the boundary to $x$ are `GenLoop`, with the notation `Ω^ N X x`. The homotopy group is `HomotopyGroup N X x`, and `HomotopyGroup.Pi n X x` is the case of the cube $I^n$, with the notation `π_ n X x`. The group law is the instance `HomotopyGroup.group`, and `HomotopyGroup.commGroup` proves that the group is abelian for $n \ge 2$ with `EckmannHilton.commGroup`, which is @lem:hhgp-eckmann-hilton. The sum along the $i$-th coordinate is `GenLoop.transAt`, and `HomotopyGroup.pi1EquivFundamentalGroup` compares $\pi_1$ with the fundamental group. The loop space is `LoopSpace X x`, the type of paths from $x$ to $x$. The class `HSpace` is @def:hhgp-h-space, and Mathlib gives instances for topological groups (`IsTopologicalGroup.hSpace`) and for the loops at a point. We found no relative homotopy groups, no smash products of spaces, no Whitehead products and no Hopf invariant in Mathlib.

## Other books

Hatcher [@hatcher2002, Section 4.1] is the closest account of Sections 1.2 to 1.5. Its Section 4.A treats the change of base point and free and based classes, as in @sec:hhgp-basepoint and @sec:hhgp-h-spaces. Its Section 4.B proves that the Hopf invariant is a homomorphism (Proposition 4B.1) and finds the summand $\mathbb{Z}$ of @cor:hhgp-z-summand (Corollary 4B.2). Its Example 4.52 computes $\pi_3$ of a wedge of 2-spheres, and then defines the Whitehead product with the attaching map of the top cell of $S^k \times S^l$, as @sec:hhgp-whitehead-product does.
