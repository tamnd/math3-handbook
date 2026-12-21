---
title: Notes
---

## History

W. Johnson and J. Lindenstrauss proved the lemma in 1984 as a step in a question about extending Lipschitz maps [@johnson1984]. Their map was the orthogonal projection onto a random subspace, scaled, and their constant was not explicit. P. Frankl and H. Maehara gave a shorter proof in 1988, with an explicit number of rows [@frankl1988]. The inequality of W. Hoeffding for bounded sums dates from 1963 [@hoeffding1963].

P. Indyk and R. Motwani used Gaussian matrices in 1998 and made the lemma a tool for searches of approximate nearest neighbours [@indyk1998]. S. Dasgupta and A. Gupta gave an elementary proof for a random subspace in 2003, with the constant of @thm:jll-lemma [@dasgupta2003]. The Gaussian proof of this chapter gives the same constant. In the same year D. Achlioptas showed that signs and sparse signs work as well [@achlioptas2003], and N. Ailon and B. Chazelle introduced the fast transform [@ailon2009].

T. Sarlós applied the lemma to whole subspaces in 2006, and he solved least squares and low-rank problems on sketches [@sarlos2006]. K. Larsen and J. Nelson showed in 2017 that the number of rows of the lemma is the least possible up to a constant factor, for every map, linear or not [@larsen2017].

## Where it goes

The chapter on kernel methods approximates a kernel by inner products of random features. The volume C26 Randomized Numerical Linear Algebra develops the sketches of @sec:jll-sketch: fast and sparse embeddings, sampling of rows, and sketches for low-rank approximation. The volume P3 Probability Theory treats the concentration of measure that the tail bounds of this chapter begin.

## Other books

R. Vershynin [@vershynin2018] builds the theory of sub-Gaussian variables, nets and random matrices, with the theorem of Gordon and many uses in data science. A. Blum, J. Hopcroft and R. Kannan [@blumhopcroftkannan2020] prove the lemma and the concentration of the length of a random vector in a short chapter on high dimensions. The survey of N. Halko, P. Martinsson and J. Tropp [@halko2011] is the standard reference for randomized low-rank approximation.
