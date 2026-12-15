---
title: Notes
---

## History

Frobenius in 1912 and 1917, and Kőnig in 1915 and 1916, studied when some product in the expansion of a determinant is not zero. For a table of zeros and ones, this asks whether a bipartite graph has a perfect matching [@schrijver2005]. Kőnig proved in 1916 that a regular bipartite graph has a perfect matching, and that its edges split into perfect matchings [@konig1916]. In 1931 he proved the theorem on matchings and covers [@konig1931], and Egerváry gave a form with weights in the same year [@egervary1931]. Hall proved his theorem on distinct representatives in 1935 [@hall1935]. The short proof by induction of @sec:hall-theorem is the one that Halmos and Vaughan published in 1950, in a paper that told the theorem as a problem of marriages [@halmos1950].

Petersen proved in 1891 that a 3-regular graph without bridges has a perfect matching [@petersen1891], in a long paper on the factors of graphs. Tutte found the condition for all graphs in 1947 [@tutte1947], and Berge described maximum matchings by augmenting paths in 1957 [@berge1957]. Edmonds gave the first polynomial algorithm for maximum matchings in general graphs in 1965 [@edmonds1965]. His paper also argued that an algorithm is good when its time grows like a polynomial in the size of the input. Hopcroft and Karp made the bipartite search faster in 1973 [@hopcroft1973].

Gale and Shapley described stable matchings for marriages and for admissions to colleges in 1962 [@gale1962]. Birkhoff proved his theorem on doubly stochastic matrices in 1946 [@birkhoff1946], with a step that is Hall's theorem.

## Where it goes

Kőnig's theorem is a special case of the theorem on maximum flows and minimum cuts in networks, and both are cases of the duality of linear programming. A later volume on algorithms treats flows, weighted matchings and the Hungarian method, which finds a perfect matching of the smallest total weight. Chapter 13 colours the edges of a graph, and each colour class is a matching. Matchings in random graphs, and the number of perfect matchings, which is the permanent of a matrix, are subjects of probabilistic and algebraic combinatorics.

## Other books

[@west2001, Chapter 3] proves the theorems of Hall, Kőnig, Tutte and Petersen, treats the algorithms of this chapter, and has many exercises. [@bondy2008, Chapter 16] treats matchings with care, including Edmonds's algorithm. [@diestel2017, Chapter 2] is short and gives the proof of Tutte's theorem that this chapter leaves out. [@lovasz2003, Chapter 10] is a gentle introduction. Gusfield and Irving wrote a book on stable matchings [@gusfield1989].
