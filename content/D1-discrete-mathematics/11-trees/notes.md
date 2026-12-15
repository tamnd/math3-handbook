---
title: Notes
---

## History

Kirchhoff counted the spanning trees of an electrical network by a determinant in 1847 [@kirchhoff1847], before the word tree was used in this sense. Cayley named trees in 1857, when he counted them in a study of differential operators, and later he counted chemical molecules with them. In 1889 he stated that there are $n^{n-2}$ trees on $n$ labelled vertices [@cayley1889]. Borchardt had found this number in 1860 with determinants [@borchardt1860], and Cayley refers to his paper. The proof by codes is from Prüfer in 1918 [@pruefer1918].

The first algorithm for the minimum spanning tree is from Borůvka in 1926, who planned an electrical network for southern Moravia [@boruvka1926]. Jarník described the algorithm that grows one tree in 1930, in a paper written as a letter to Borůvka [@jarnik1930]. Kruskal gave his algorithm in 1956 [@kruskal1956], and Prim found the algorithm of Jarník again in 1957, for telephone networks [@prim1957]. Galler and Fischer described the forest of union-find in 1964 [@galler1964]. Tarjan proved in 1975 that union by size with path compression takes time proportional to $m \, \alpha(n)$ for $m$ operations on $n$ elements [@tarjan1975]. Schrijver tells the early history of the minimum spanning tree with quotations from the sources [@schrijver2005].

## Where it goes

Chapter 12 finds matchings with paths that alternate between two kinds of edges, and its search grows trees. Chapter 13 colours graphs, and a tree needs only two colours. The rooted trees of this chapter are the binary search trees and heaps of a later volume on algorithms, where the minimum spanning tree also comes back with shortest paths and network flows. The matrix-tree theorem belongs to algebraic graph theory, which studies graphs through the eigenvalues of their matrices. Random trees and the number of trees up to isomorphism are subjects of analytic combinatorics.

## Other books

[@west2001, Sections 2.1 to 2.3] covers the descriptions of trees, Prüfer codes, the matrix-tree theorem and the algorithms of Kruskal and Prim, with many exercises. [@bondy2008, Chapter 4] treats trees and spanning trees with care. [@diestel2017, Section 1.5] is short and dense. [@lovasz2003, Chapters 8 and 9] counts trees in several ways and discusses greedy algorithms.
