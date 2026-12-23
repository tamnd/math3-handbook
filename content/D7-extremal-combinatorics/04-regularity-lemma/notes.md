---
title: Notes
---

## History

E. Szemerédi proved in 1975 that every set of positive integers with positive upper density contains arithmetic progressions of every length [@szemeredi1975]. A lemma on bipartite graphs in this proof was the first form of the regularity lemma. The form for all graphs, with the count of irregular pairs, appeared in a short paper of 1978 with the title "Regular partitions of graphs".

Quasirandom graphs come from A. Thomason, who called them jumbled graphs and gave bounds with explicit errors [@thomason1987], and from F. Chung, R. Graham and R. Wilson, who found the long list of equivalent properties [@chunggrahamwilson1989]. @thm:szrl-quasirandom is a part of their list. N. Alon, R. Duke, H. Lefmann, V. Rödl and R. Yuster made the regularity lemma an algorithm, with the test of common neighbors in @sec:szrl-computing [@alonduke1994]. They also proved that it is hard to decide whether one given pair is $\varepsilon$-regular.

For some time people hoped for a better bound than a tower. W. T. Gowers ended this hope in 1997 [@gowers1997]. A. Frieze and R. Kannan published the weak form in 1999 and used it for fast approximate algorithms, for example for the largest cut of a dense graph [@friezekannan1999]. G. Moshkovitz and A. Shapira gave a short proof of a lower bound of tower type [@moshkovitzshapira2016], and J. Fox and L. M. Lovász found the order of the height for one form of the lemma [@foxlovasz2017].

## Where it goes

Chapter 5 counts copies of a small graph in regular pairs and proves the removal lemma, the theorem of Ruzsa and Szemerédi, and Roth's theorem on progressions of length three. Chapter 11 looks at the lemma in another way: the space of the limits of graphs is compact, and the weak regularity lemma is a step of the proof. The numbers $\hom(H, G)$ return in Chapters 10 and 11 as densities. The volume D8 Additive Combinatorics has forms of the lemma for subsets of groups, where the parts are given by subgroups or by characters.

## Other books

[@zhao2023, Chapters 2 and 3] treats the regularity lemma and quasirandom graphs with many applications, and its proofs are close to ours. [@diestel2017, Chapter 7] proves the lemma in the form with an exceptional set: a small set of vertices is put aside, and all other parts have exactly the same size. [@lovasz2012, Chapter 9] explains the strong and the weak form from the point of view of graph limits. For a first research paper to read we recommend [@alonduke1994].

Mathlib has a proof of the regularity lemma, `szemeredi_regularity` [@mathlib2026]. It gives an equitable partition in which at most $\varepsilon k(k-1)$ ordered pairs of different parts are not uniform. A uniform pair, `SimpleGraph.IsUniform`, is our regular pair with the strict inequality $< \varepsilon$. The energy `Finpartition.energy` counts each pair of different parts with the weight $\frac{1}{k^2}$, and `Finpartition.energy_le_one` is its bound. The weak lemma and the theorem on quasirandom graphs are not in Mathlib, as far as we could find.
