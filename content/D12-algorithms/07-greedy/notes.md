---
title: Notes
---

## History

O. Borůvka found the first algorithm for minimum spanning trees in 1926, for an electric network in Moravia [@boruvka1926]. V. Jarník gave the method that grows one tree in 1930 [@jarnik1930], and J. B. Kruskal and R. C. Prim found their algorithms again in 1956 and 1957 [@kruskal1956; @prim1957]. R. L. Graham and P. Hell tell this history [@graham1985]. H. Whitney defined matroids in 1935, from the independence of vectors and the forests of graphs [@whitney1935]. R. Rado proved in 1957 that choosing by decreasing weight is optimal in a matroid [@rado1957]. D. Gale proved the stronger form of @exr:grd-gale-paper in 1968 [@gale1968], and J. Edmonds proved the converse and the description of the polytope in 1971 [@edmonds1971].

C. E. Shannon founded information theory in 1948 and proved the bounds with the entropy [@shannon1948]. L. G. Kraft proved his inequality in a master's thesis in 1949 [@kraft1949]. D. A. Huffman found the optimal codes as a student at MIT and published them in 1952 [@huffman1952]. J. R. Jackson proved in 1955 that the earliest deadline first minimizes the largest lateness [@jackson1955], and W. E. Smith gave the rule of ratios in 1956 [@smith1956]. V. Chvátal proved the bound $H_n$ for greedy set cover with weights in 1979 [@chvatal1979]. J. Kleinberg and É. Tardos named the two methods of proof "greedy stays ahead" and "exchange argument" [@kleinberg2006]. D. R. Karger, P. N. Klein and R. E. Tarjan found the randomized algorithm in linear expected time in 1995 [@karger1995].

## Where it goes

Chapter 8 solves the coin problem and the 0-1 knapsack by dynamic programming. Chapter 9 adds paths one at a time to a flow, but undoes earlier choices along reverse edges. Chapter 11 shows that set cover and the 0-1 knapsack are NP-hard. D13 treats matroids in depth. C7 Combinatorial Optimization and D25 study the greedy algorithm as an approximation, for set cover and for submodular functions.

## Other books

J. Kleinberg and É. Tardos [@kleinberg2006, Chapter 4] treat interval scheduling, lateness, Huffman codes and minimum spanning trees with the two methods of proof of this chapter. T. H. Cormen, C. E. Leiserson, R. L. Rivest and C. Stein [@cormen2022, Chapters 15 and 21] give greedy algorithms, Huffman codes and minimum spanning trees. J. Oxley [@oxley2011] is the standard text on matroids, and A. Schrijver [@schrijver2005] tells the history of the greedy algorithm for spanning trees and other problems.
