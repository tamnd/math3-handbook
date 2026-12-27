---
title: Notes
---

## History

The history in this part follows the survey of Merker and Porten [@merkerporten2006], where not said otherwise. Hurwitz showed in 1897 that a function on $\mathbb{C}^2 \setminus \{0\}$ extends to the origin. Hartogs generalized this in 1906, with Cauchy's formula on families of discs. His long paper of that year treats functions of several variables by power series in one of them [@hartogs1906].

Osgood stated the theorem on compact holes in 1924. His proof is correct for simple sets such as shells, but it is not complete in general. Fueter gave a full proof in the late 1930s with an integral formula in several variables, and Martinelli made it simpler in 1943. A paper of Bochner from the same year continues functions by Green's formula [@bochner1943].

Ehrenpreis found the short proof with the $\bar\partial$-equation in 1961 [@ehrenpreis1961]. It is the proof of @thm:hart-extension. Demailly names a note of Dolbeault from 1953 as the source of the lemma in Section 2.8 [@dolbeault1953; @demailly2012].

## Where it goes

Each holomorphic function on a Hartogs figure extends to a larger set. Chapter 3 studies the domains where some function has no extension. Chapter 4 looks at them near the boundary, and Hartogs figures return there.

Section 2.9 shows a domain on which the $\bar\partial$-equation is not always solvable. Chapters 5 and 6 solve it on all domains of holomorphy, first with estimates. Chapter 10 puts the solutions near each point together to groups that measure the failure, and @ex:hart-one-over-zw is the first example.

## Link: one complex dimension

The lemma of Section 2.8 solves $\bar\partial u = f$ on discs with no condition on $f$. On a compact surface there can be conditions: Section 4.5 of G6 finds them in @cor:hodg-dbar, and their number is the genus. So the equation can be solved near each point, but not always on the whole surface.

## Other books

The books of Hörmander [@hormander1990], Range [@range1986] and Krantz [@krantz2001] treat Hartogs' theorem and the $\bar\partial$-equation. The first chapter of Demailly's open book proves the theorem on compact holes with the $\bar\partial$-equation, as we do [@demailly2012].

## Lean

Mathlib has Cauchy's formula for a disc, for example as `DiffContOnCl.circleIntegral_sub_inv_smul`, and a formula of the kind of @thm:hart-pompeiu for rectangles, `Complex.integral_boundary_rect_of_hasFDerivAt_real_off_countable` [@mathlib2026]. We did not find the extension theorems of this chapter, Reinhardt domains or the Cauchy transform there. In @exr:hart-lean the Cauchy integral with a parameter is holomorphic. This is the first step of @thm:hart-figure.
