---
title: Notes
---

## History

Poincaré's memoir on the three body problem [@poincare1890] introduced sections of flows, recurrence and homoclinic points. His last paper [@poincare1912] stated the fixed point theorem for twist maps of the annulus, which Birkhoff proved [@birkhoff1913a]; Birkhoff's book [@birkhoff1927] found periodic billiard orbits by maximizing the perimeter. Kolmogorov [@kolmogorov1954] announced the persistence of invariant tori, Arnold [@arnold1963] proved it for analytic Hamiltonians and Moser [@moser1962] for smooth twist maps. Hénon and Heiles [@henon1964] saw the breakup of the tori on a computer. Chirikov [@chirikov1979] studied the standard map and the overlap of resonances, and Greene [@greene1979] located the last golden circle. MacKay and Percival [@mackay1985] and Mather [@mather1984] proved bounds beyond which no invariant circle exists. Bunimovich [@bunimovich1979] proved the stadium ergodic. Meiss surveys the subject [@meiss1992].

## Where it goes

C20, Mathematics of the Earth and the Sky, applies the KAM theorem to the motion of the planets. Ergodic theory of the stadium and of hyperbolic billiards is part of N16.

## Other books

[@arnold1989] treats Hamiltonian mechanics, symplectic geometry and the KAM theorem. [@moser1973] proves the twist theorem with stable and random motions. [@katok1995] treats twist maps and billiards, [@tabachnikov2005] billiards, and [@guckenheimer1983] the Poincaré maps of forced oscillators.

In Mathlib [@mathlib2026], `Matrix.symplecticGroup` is the group of @def:apm-symplectic-matrix, with $J$ of the opposite sign. `SymplecticGroup.mem_iff'` gives the condition $M^{\mathsf T} J M = J$, and `SymplecticGroup.symplectic_det` says that $\det M$ is a unit. `Matrix.det_fin_two` and `Matrix.det_fin_two_of` compute $2 \times 2$ determinants (@exr:apm-lean). @thm:apm-recurrence is `MeasureTheory.MeasurePreserving.exists_mem_iterate_mem`, and its bound on $n$ is `MeasureTheory.MeasurePreserving.exists_mem_iterate_mem_of_measure_univ_lt_mul_measure`. @thm:apm-generating-function and @thm:apm-kam are not yet in Mathlib.
