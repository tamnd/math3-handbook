---
title: Notes
---

## History

E. Sperner proved his theorem in 1928 [@sperner1928]. The inequality behind it was found several times: by K. Yamamoto in 1954 [@yamamoto1954], by L. D. Meshalkin in 1963 [@meshalkin1963], and by D. Lubell in 1966 [@lubell1966], who counted chains as we do. B. Bollobás had a more general inequality for pairs of sets in 1965 [@bollobas1965], and @sec:sset-sperner uses it for the second proof.

N. G. de Bruijn, C. van Ebbenhorst Tengbergen and D. Kruyswijk found symmetric chains in 1951, for the divisors of a number [@debruijntengbergen1951]. C. Greene and D. J. Kleitman gave a rule with parentheses that finds the chain of a set directly [@greenekleitman1976]. Erdős used Sperner's theorem for the problem of Littlewood and Offord in 1945 [@erdos1945]. Kleitman proved the theorem for vectors in all dimensions in 1970 [@kleitman1970].

The paper of P. Erdős, Chao Ko and R. Rado appeared in 1961 [@ekr1961]. It introduced the shifts. The proof with the circle is from 1972 [@katona1972]. A. J. W. Hilton and E. C. Milner found the best families without a common element in 1967 [@hiltonmilner1967], and our proof follows the short one by P. Frankl and Z. Füredi [@franklfuredi1986]. R. M. Wilson settled the range in which a common $t$-set is best, with eigenvalues [@wilson1984]. R. Ahlswede and L. H. Khachatrian solved the problem for all $n$, $k$ and $t$ [@ahlswedekhachatrian1997].

The theorem on shadows is due to J. B. Kruskal [@kruskal1963] and G. O. H. Katona [@katona1968]. The proof in @sec:sset-kruskal-katona follows a note of Frankl of 1984 [@frankl1984]. D. E. Daykin deduced the Erdős-Ko-Rado theorem from it in 1974 [@daykin1974]. The families with equality were studied by M. Mörs [@mors1985], and by Füredi and J. R. Griggs [@furedigriggs1986].

The theorem on shattered sets was found three times about 1970: by N. Sauer [@sauer1972], by S. Shelah in model theory [@shelah1972], and by V. N. Vapnik and A. Ya. Chervonenkis in probability [@vapnik1971]. L. H. Harper bounded the edges inside a set of vertices of the cube in 1964 [@harper1964], and S. Hart gave a later proof [@hart1976]. The bound for vertices is in a second paper of Harper [@harper1966].

## Where it goes

Chapter 7 studies sunflowers, and uses them for families in which every two members have at least $t$ common elements. Chapter 8 bounds families whose intersections have given sizes, with vector spaces and polynomials. The study of families of sets with one order, the inclusion, is a part of the theory of ordered sets, which D2 treats. Shattered sets are a basic notion of probability and learning theory. P8 Chapter 9 gives another proof of the lemma of Sauer and Shelah and uses it for uniform laws of large numbers. In learning theory a class of functions can be learned from examples if its dimension in the sense of @sec:sset-traces is finite.

## Other books

The book of Bollobás [@bollobas1986] covers most of this chapter and goes further. S. Jukna treats intersecting families, chains and shattered sets in Chapters 7, 8 and 10 of [@jukna2011], with many applications. M. Aigner and G. M. Ziegler give Sperner's theorem and the circle of Katona in Chapter 30 of [@aigner2018]. The book of K. Engel [@engel1997] is about Sperner's theorem in general ordered sets.

Mathlib has most of the results in the folder `Mathlib/Combinatorics/SetFamily` [@mathlib2026]. There you find `lubell_yamamoto_meshalkin_inequality_sum_card_div_choose` and `IsAntichain.sperner`, the theorem `kruskal_katona` and its form `kruskal_katona_lovasz_form`, and `erdos_ko_rado`, which has the bound without the case of equality. The first statement of @thm:sset-sauer-shelah is `card_le_card_shatterer`. @exr:sset-lean-sperner uses the second of these theorems.
