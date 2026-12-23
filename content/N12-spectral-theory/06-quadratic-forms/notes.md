---
title: Notes
---

## History

Friedrichs proved in 1934 that a semibounded symmetric operator has a self-adjoint extension with the same lower bound [@friedrichs1934], by the construction of @exr:qfrm-friedrichs1934. It rests on Stone's theory of unbounded self-adjoint operators [@stone1932]. Kato's book of 1966 made the language of closed forms standard [@kato1966].

Krein described in 1947 all nonnegative self-adjoint extensions of a positive symmetric operator, an interval with the Friedrichs extension at the top and his own at the bottom [@krein1947]. Beurling and Deny studied spaces of functions on which contractions such as $u \mapsto |u|$ do not increase the norm [@beurlingdeny1958]; their criterion grew out of this. The value $9.6397238440$ of Fox, Henrici and Moler [@foxhenricimoler1967] became a standard test for numerical methods.

## Where it goes

Chapter 7 adds potentials to $-\Delta$ by form sums. Chapter 9 turns part 1 of @thm:qfrm-representation into the min-max principle, for every eigenvalue. The finite element method is the Galerkin method of @prop:hilb-galerkin applied to the form, and C10 develops it with error bounds.

## Other books

[@reedsimon1972, Section VIII.6] proves the representation theorem, and [@reedsimon1975, Section X.3] builds the Friedrichs extension; the KLMN theorem on form sums is Theorem X.17 there. [@kato1966, Chapter VI] is the classical account. [@schmudgen2012, Chapters 10 and 14] treats the Dirichlet and Neumann Laplacians on domains and the theory of Krein, Vishik and Birman. [@teschl2014, Section 2.3] gives a short account aimed at Schrödinger operators.

Mathlib has the theorem of Lax and Milgram for bounded coercive forms (@exr:qfrm-lax-milgram), but no closed unbounded forms and no Friedrichs extension [@mathlib2026].
