---
title: Notes
---

## History

Freudenthal proved the theorem for maps of spheres in 1938 [@freudenthal1938]. According to the notes of [@hottbook2013, Chapter 8], Lumsdaine proved the theorem in type theory, and Licata and Lumsdaine formalized the proof. The proof in @sec:freu-codes and @sec:freu-proof follows the plan of that proof, with codes over the paths from the north pole and the wedge connectivity lemma. The same notes record a calculation of $\pi_n(S^n)$ by Licata with the theorem, and a calculation of $\pi_4(S^3)$ by Brunerie. Licata and Finster used the theorem to build Eilenberg-MacLane spaces in type theory [@licatafinster2014].

## Where it goes

Hou (Favonia), Finster, Licata and Lumsdaine proved the theorem of Blakers and Massey in type theory, and it contains @thm:freu-freudenthal as the case of a suspension [@favoniaetal2016]. Brunerie's thesis computes $\pi_4(S^3) \cong \mathbb{Z}/2$, the first group of the stem $s = 1$ in the stable range [@brunerie2016]. Ljungström and Mörtberg formalized a shorter proof in Cubical Agda [@ljungstrommortberg2023]. The classical stable stems are known far beyond the table. Wang and Xu showed that the $2$-primary part of the stem $61$ is zero [@wangxu2017]. Isaksen, Wang and Xu give the stems up to $90$, with the uncertainties that they list [@isaksenwangxu2023].

Chapter 11 leaves the homotopy groups and uses univalence for structures: isomorphic groups are equal as elements of the type of groups, and the same holds for orders and other structures.

## Other books

[@hottbook2013, Section 8.6] proves the theorem with the wedge connectivity lemma, and its Table 8.1 lists the groups of @fig:freu-table. [@hatcher2002, Section 4.2] proves the classical theorem for CW complexes with excision of homotopy groups. Toda computed the groups of spheres in a large range by composition methods [@toda1962].
