---
title: Notes
---

## History

[William Rowan Hamilton]{.idx} gave one of the first presentations of a group in 1856. His icosian calculus describes the rotation group of the icosahedron by two generators and relations of the kind $a^2 = b^3 = (ab)^5 = e$, the group $G_5$ of @exr:pres-von-dyck.

[Walther von Dyck]{.idx}, a student of Felix Klein, gave the first systematic study of groups defined by generators and relations in 1882 [@dyck1882]. He defined the group of a presentation as a quotient of a group without relations, and proved the theorem that carries his name.

[Max Dehn]{.idx} posed the word problem in 1911, with the conjugacy problem and the isomorphism problem, for the groups of surfaces and other spaces in topology [@dehn1911]. [Emil Artin]{.idx} introduced the braid groups in 1925 [@artin1925].

[Jakob Nielsen]{.idx} proved in 1921 that every finitely generated subgroup of a free group is free. [Otto Schreier]{.idx} proved in 1927 that every subgroup of a free group is free, with the method of @sec:pres-nielsen-schreier and the index formula [@schreier1927].

[J. A. Todd]{.idx} and [H. S. M. Coxeter]{.idx} published their method of coset enumeration in 1936 [@toddcoxeter1936].

[Pyotr Novikov]{.idx} in 1955 and [William Boone]{.idx} independently [@boone1959] found finitely presented groups with an unsolvable word problem. Sergei Adian in 1955 and Michael Rabin in 1958 showed that no algorithm decides whether a finite presentation gives the trivial group.

## Where it goes

The topology shelf meets presentations as fundamental groups. The fundamental group of a graph is free, and the Seifert-van Kampen theorem computes the fundamental group of a space from a presentation of its pieces. There the Schreier graph becomes a covering space of a bouquet of circles, and the Nielsen-Schreier theorem gets a second proof. The braid groups of @sec:pres-word-problem return as fundamental groups of configuration spaces.

The computation shelf develops coset enumeration and the other methods of computational group theory. Chapter 12 uses presentations to describe the groups of small order, and the Lean library Mathlib defines free groups as `FreeGroup` and presented groups as `PresentedGroup`.

## Other books

[@dummitfoote2004, Section 6.3] treats free groups and presentations. [@rotman1995, Chapters 11 and 12] treats free groups and free products, the Nielsen-Schreier theorem, and the word problem with the theorem of Novikov and Boone.
