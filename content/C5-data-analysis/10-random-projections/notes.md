---
title: Notes
---

## History

W. Johnson and J. Lindenstrauss proved the lemma in 1984 as a step in a question about extending Lipschitz maps [@johnson1984]. Their map was the orthogonal projection onto a random subspace, scaled, and their constant was not explicit. P. Frankl and H. Maehara gave a shorter proof in 1988, with an explicit number of rows [@frankl1988]. W. Hoeffding had proved the inequality for sums of bounded variables in 1963 [@hoeffding1963], and the moment generating function method behind @thm:jll-chi-squared goes back to H. Chernoff.

P. Indyk and R. Motwani used Gaussian matrices in 1998 and made the lemma a tool for searches of approximate nearest neighbours [@indyk1998]. S. Dasgupta and A. Gupta gave the short proof with the chi-squared law and the constant of @thm:jll-lemma in 2003 [@dasgupta2003]. In the same year D. Achlioptas showed that signs and sparse signs work as well, which made the projections cheap inside databases [@achlioptas2003]. N. Ailon and B. Chazelle introduced the fast transform with a Hadamard matrix in 2006, published in 2009 [@ailon2009].

T. Sarlós applied the lemma to whole subspaces in 2006, and he solved least squares and low-rank problems on sketches [@sarlos2006]. N. Halko, P. Martinsson and J. Tropp surveyed the randomized SVD and its analysis in 2011 [@halko2011]. K. Larsen and J. Nelson showed in 2017 that the number of rows of the lemma is the least possible up to a constant factor, for every map, linear or not [@larsen2017].

## Where it goes

Section 11.7 of this volume, in the chapter on kernel methods, uses random features. They approximate a kernel by inner products of random maps, and Hoeffding's inequality bounds the error of one pair, as in this chapter. The volume C26 Randomized Numerical Linear Algebra develops the sketches of @sec:jll-sketch: fast and sparse embeddings, sampling of rows, and sketches for low-rank approximation. The volume P3 Probability Theory treats the concentration of measure that the tail bounds of this chapter begin.

## Other books

R. Vershynin [@vershynin2018] builds the theory of sub-Gaussian variables, nets and random matrices, with the theorem of Gordon and many uses in data science. A. Blum, J. Hopcroft and R. Kannan [@blumhopcroftkannan2020] prove the lemma and the concentration of the length of a random vector in a short chapter on high dimensions. The survey of N. Halko, P. Martinsson and J. Tropp [@halko2011] is the standard reference for randomized low-rank approximation.
