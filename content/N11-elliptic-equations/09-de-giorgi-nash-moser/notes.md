---
title: Notes
---

## History

Hilbert's nineteenth problem is from 1900 [@hilbert1902b]. Bernstein proved in 1904 that solutions in the plane with three continuous derivatives are analytic [@bernstein1904]. In the next fifty years the assumption became weaker and weaker. In 1938 Morrey needed only finite energy, but only in the plane [@morrey1938].

De Giorgi closed the gap in all dimensions. His paper appeared in 1957 in the memoirs of the academy of Turin [@degiorgi1957], and few people outside Italy saw it at once. Nash worked in New York on the same question and solved it too, for the heat equation first [@nash1958]. He heard of De Giorgi's proof only after his own.

Moser gave the proof by powers in 1960 [@moser1960]. One year later he proved Harnack's inequality [@moser1961]. The lemma of John and Nirenberg, which @lem:ecz-exponential contains, is from the same time and place, and it gave him the bridge between negative and positive powers. Stampacchia worked out the theory for boundary values and for data in Lebesgue spaces [@stampacchia1965]. With Littman and Weinberger he found bounds for the Green's function and the regular boundary points [@littman1963]. Grüter and Widman extended these bounds in 1982 [@gruterwidman1982]. Aronson's bounds for the heat kernel are from 1967 [@aronson1967]. Piccinini and Spagnolo found the best exponents in the plane [@piccininispagnolo1972].

Keller proved a relation between the two mean conductivities of a mixture in the plane and of the mixture with the materials exchanged [@keller1964]. The value $\sqrt{ab}$ for the checkerboard is a special case. Homogenization with test functions that oscillate is due to Tartar in the 1970s.

## Where it goes

Chapter 10 proves the Hölder estimate for equations that are not in divergence form. There no test function helps, and the proof uses touching parabolas and cubes. Chapter 11 uses @thm:edg-holder and @lem:edg-caccioppoli for quasilinear equations: a bound for $\nabla u$ is then enough for smooth solutions. Chapter 12 shows that one equation is essential.

N17 continues with minimizers. N22 studies the same estimates for the heat equation, as Nash did.

## Other books

[@gilbargtrudinger2001, Chapter 8] has the bounds, the weak Harnack inequality and the estimate at the boundary, with all lower order terms. [@hanlin2011, Chapter 4] has both proofs side by side. [@giaquinta1983] treats minimizers and systems. [@evans2010, Section 8.3] has the first step of @thm:edg-smooth, the second derivatives of a minimizer.

Mathlib does not contain the theorem [@mathlib2026]. A preprint of April 7, 2026 by Armstrong and Kempe describes a proof in Lean of the local bound, both Harnack inequalities and the Hölder estimate inside the domain, for $n \ge 3$ [@armstrongkempe2026]. It is not refereed at the time of writing, and the code is not a part of Mathlib. @exr:edg-lean-sequence asks for the lemma on sequences only.
