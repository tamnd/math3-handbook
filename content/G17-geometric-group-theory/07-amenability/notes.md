---
title: Notes
---

## History

Hausdorff [@hausdorff1914] and then Banach and Tarski [@banachtarski1924] cut a sphere and a ball into finitely many pieces and made two of them. Banach had shown that such a thing is impossible in the line and in the plane [@banach1923]. In 1929 von Neumann saw that the reason lies in the group of motions, and he studied the groups with an invariant measure [@vonneumann1929c]. Tarski proved that a paradox is the only obstacle [@tarski1938]. The marriage lemma goes back to Hall [@hall1935].

Følner characterized these groups by finite sets with a small boundary [@folner1955]. Day introduced the word *amenable* around 1950, and later the elementary amenable groups [@day1957]. Kesten proved his criterion in 1959, with the norm and with the return chances [@kesten1959], [@kesten1959b]. Chou showed that the elementary groups are smaller than the amenable groups if there is a torsion group that is amenable, finitely generated and infinite [@chou1980]. Grigorchuk found such a group [@grigorchuk1985]. The first groups that are not amenable and have no free subgroup of rank $2$ are due to Olshanskii [@olshanskii1980] and Adian [@adian1983].

## Where it goes

Chapter 8 treats groups with property (T), which are far from amenable: an amenable group with this property is finite. G30 uses amenable groups and groups with property (T) for the study of lattices.

N16 defines an amenable group as a countable group with finite sets $F_n$ such that $|gF_n \mathbin{\triangle} F_n| / |F_n| \to 0$ for each $g$. There the group multiplies from the left. For a finitely generated group this is our definition for the sets $F_n^{-1}$. A generator changes a set by at most twice its boundary, and a product of $k$ generators by at most $2k$ times its boundary. N51 treats locally compact groups, and P4 treats random walks.

## Other books

Druţu and Kapovich treat amenable groups and paradoxical decompositions in [@drutukapovich2018, Chapters 17 and 18], and Löh in [@loh2017, Chapter 9]. Tomkowicz and Wagon follow the history from the paradox to the groups [@tomkowiczwagon2016]. For locally compact groups and unitary representations see Bekka, de la Harpe and Valette [@bekka2008, Appendix G].

Mathlib has Følner filters as `IsFoelner`, and `IsFoelner.amenable` is one half of @thm:amen-measure [@mathlib2026]. The finite case of @lem:amen-marriage with one partner is `Finset.all_card_le_biUnion_card_iff_exists_injective`. We found no criterion of Kesten and no theorem of Tarski there.
