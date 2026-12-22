---
title: Notes
---

## History

Friedrichs proved in 1934 that a semibounded symmetric operator has a self-adjoint extension with the same lower bound, and he applied it to differential operators [@friedrichs1934]. His construction is the one of @exr:qfrm-friedrichs1934: complete the domain in the inner product $\langle u, S u \rangle$, show that the completion stays inside the Hilbert space, and invert. Stone's book of 1932 had developed the theory of unbounded self-adjoint operators on which this rests [@stone1932]. The language of closed forms, with the representation theorem of @thm:qfrm-representation and the form sum of @exr:qfrm-form-sum, is due to Kato, whose book of 1966 made it standard [@kato1966].

Krein described in 1947 all nonnegative self-adjoint extensions of a positive symmetric operator. They form an interval in the order of forms, with the Friedrichs extension at the top and the extension now named after him at the bottom [@krein1947]. Beurling and Deny studied Hilbert spaces of functions on which contractions of the values, such as $u \mapsto \min(u, 1)$ and $u \mapsto |u|$, do not increase the norm [@beurlingdeny1958]. Their Dirichlet spaces are the forms of @exr:qfrm-beurlingdeny1958, and the criterion of @thm:qfrm-beurling-deny grew out of them. Fox, Henrici and Moler computed the first eigenvalue $9.6397238440$ of the L-shape in 1967 with functions that carry the corner singularity [@foxhenricimoler1967]. The value became a standard test for numerical methods.

## Where it goes

Chapter 7 uses forms to add potentials to $-\Delta$: a potential that is small compared with the form of $-\Delta$ gives a closed form sum, and so a self-adjoint Schrödinger operator, even when the operator sum is not defined. Chapter 9 proves the min-max principle, which turns the infimum in part 1 of @thm:qfrm-representation into a formula for every eigenvalue below the essential spectrum, and it makes the monotonicity of @prop:qfrm-domain-inclusion and the upper bounds of @sec:qfrm-computing hold eigenvalue by eigenvalue. N11 studies the same spaces and weak solutions with the tools of partial differential equations, as the last section of this chapter explains. The finite element method of @sec:qfrm-computing is the Galerkin method of @prop:hilb-galerkin in N7 Chapter 2, applied to the form, and C10 develops it as a numerical method with error bounds.

## Other books

[@reedsimon1972, Section VIII.6] proves the representation theorem for forms and constructs the Friedrichs extension, and [@reedsimon1975, Section X.3] treats form sums and the KLMN theorem. [@kato1966, Chapter VI] is the classical account of sesquilinear forms, closable forms, the representation theorems and the Friedrichs extension. [@schmudgen2012, Chapter 10] treats semibounded forms and their operators, with the Dirichlet and Neumann Laplacians on domains, and [@schmudgen2012, Chapter 14] gives the theory of Krein, Vishik and Birman for all nonnegative extensions. [@teschl2014, Section 2.3] gives a short proof of the representation theorem and of the Friedrichs extension aimed at Schrödinger operators.

Mathlib has the theorem of Lax and Milgram for bounded coercive forms, `IsCoercive.continuousLinearEquivOfBilin`, which @exr:qfrm-lax-milgram uses, and Sobolev-type spaces only in special cases. It has no closed unbounded forms, no representation theorem for them and no Friedrichs extension [@mathlib2026].
