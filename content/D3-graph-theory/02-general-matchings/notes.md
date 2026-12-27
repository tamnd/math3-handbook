---
title: Notes
---

## History

J. Petersen proved in 1891 that a cubic graph without bridges has a perfect matching. W. T. Tutte found the condition for all graphs in 1947, with a proof by Pfaffians [@tutte1947]. C. Berge proved the theorem on augmenting paths in 1957 [@berge1957] and the formula for $\nu(G)$ in 1958 [@berge1958]. T. Gallai proved the identities of @sec:gmat-gallai-identities in 1959 [@gallai1959]. In 1963 and 1964 he proved his lemma and the structure theorem [@gallai1964]. J. Edmonds found the same structure from the other side in 1965, with his algorithm [@edmonds1965]. That paper also proposed that a good algorithm is one whose time is bounded by a polynomial in the size of the input.

I. Anderson gave the proof of Tutte's theorem by Hall's theorem in 1971 [@anderson1971]. L. Lovász proved the ear theorem for factor-critical graphs in 1972 [@lovasz1972], and the proof of Tutte's theorem in @sec:gmat-tutte is also his. S. Micali and V. V. Vazirani found an algorithm with time proportional to $\sqrt{n}\, m$ in 1980 [@micali1980]. L. Lovász and M. D. Plummer collected the theory in their book of 1986 [@lovasz1986].

## Where it goes

Chapter 3 uses Tutte's theorem for $f$-factors and regular graphs. Chapter 10 returns to the Tutte matrix of @exr:gmat-tutte-matrix. D12 Algorithms, Chapter 9 finds matchings in bipartite graphs with flows in networks. C7 Combinatorial Optimization treats weighted matchings and the matching polytope, where blossoms appear as inequalities.

## Other books

[@diestel2017, Chapter 2] proves Tutte's theorem, the Gallai-Edmonds theorem and the ear theorem in a short form. [@west2001, Chapter 3] is slower, with the blossom algorithm in detail and many exercises. [@lovasz1986] is the standard book on matchings. [@schrijver2005, Chapters 24 and 25] covers the algorithms and the polyhedral view.
