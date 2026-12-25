---
title: Notes
---

## History

Leray invented sheaves and spectral sequences together, at the end of the Second World War, to study the cohomology of a continuous map. He announced them in notes of 1946, of which the first [@leray1946] introduces sheaves and the next one the spectral sequence. In the same year Lyndon found the main features independently, in his thesis on the cohomology of a group with a normal subgroup. Koszul saw in 1947, on a suggestion of Cartan, that the algebra needs only a filtered complex. Serre's thesis of 1951, on the homology of fiber spaces, showed how much the method can do. We follow [@weibel1999] for these facts. The name also settled slowly. Koszul wrote of a sequence of homologies, and the name *suite spectrale* is that of Serre [@mccleary1999]. A paper of Leray of 1950 still has *anneau spectral* in its title.

Massey defined exact couples in 1952 [@massey1952]. Zeeman proved a comparison theorem [@zeeman1957]. Spectral sequences with infinitely many layers need care with limits. Boardman's paper on conditional convergence went around as a preprint from 1981 and appeared in 1999 [@boardman1999].

## Where it goes

Chapter 9 constructs the pages of a filtered complex directly, and shows that they agree with those of the couple. The two filtrations of a double complex then give two spectral sequences. If the double complex lies in the first quadrant, for example, they have the same limit. Chapter 10 has the spectral sequence of Grothendieck for the composite of two functors. The planned volume G10 (Homotopy Theory) uses the spectral sequence of Serre for a fibration, and there the products of @sec:spsq-extension help to find the differentials.

Mathlib [@mathlib2026] has the structure `CategoryTheory.SpectralSequence`, with a page for each $r \geq r_0$ and the isomorphisms @eq:spsq-next-page as data. `CohomologicalSpectralSequence` and `E₂CohomologicalSpectralSequence` fix the bidegrees @eq:spsq-bidegree. Mathlib constructs such sequences from its *spectral objects*, which contain the cohomology of all quotients $F^pC/F^{p'}C$. We found no exact couples there.

## Other books

[@weibel1994] has a chapter on spectral sequences with many exercises, and it treats the convergence of unbounded sequences. [@mccleary2001] is a whole book on the subject, with the spectral sequences of topology as its center. [@cartaneilenberg1956] founded homological algebra as a subject, and its last chapters treat spectral sequences.
