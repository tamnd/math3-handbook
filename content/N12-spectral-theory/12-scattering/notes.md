---
title: Notes
---

## History

Møller introduced the wave operators in 1945 and wrote the scattering matrix of Heisenberg through them [@moller1945]. Jost introduced the solutions $f_\pm$ in 1947 to explain the zeros of the scattering matrix that are not bound states [@jost1947]. Levinson found in 1949 the relation between the phase at $k = 0$ and the number of bound states for radial problems [@levinson1949b]. Cook's short paper of 1957 gave the method of @sec:scat-cook [@cook1957]. In the same year Kato and Rosenblum proved the trace class theorem [@kato1957; @rosenblum1957]. Agmon's estimates of the resolvent near the real axis gave completeness for a wide class of short range potentials [@agmon1975], and in 1978 Enss gave a proof that follows packets in time [@enss1978].

## Where it goes

C14 builds cross sections and partial waves on the wave operators and the scattering matrix. The dispersive estimate behind @thm:scat-short-range comes from N8 Chapter 12, and N13 returns to it in Chapters 10 and 11, with stationary phase and the restriction to the paraboloid. Resonances lead to the theory of Dyatlov and Zworski [@dyatlovzworski2019], with the resolvent continued as an operator.

## Other books

Reed and Simon [@reedsimon1979], Chapter XI, treat the wave operators, Cook's method, the Kato-Rosenblum theorem and Enss's method. Yafaev [@yafaev1992] gives the abstract theory in full. Teschl [@teschl2014] treats one dimension in Chapter 9 and scattering in Chapter 12. Dyatlov and Zworski [@dyatlovzworski2019], Chapter 2, treat resonances in one dimension, and Hislop and Sigal [@hislopsigal1996], Chapters 16 to 23, treat quantum resonances by spectral deformation.

## Mathlib

Mathlib [@mathlib2026] has the unitary elements of a star monoid, `unitary`, and `field_simp`, used in @exr:scat-lean. It has no wave operators, no scattering operator and no Jost solutions.
