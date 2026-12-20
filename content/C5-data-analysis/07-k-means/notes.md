---
title: Notes
---

## History

H. Steinhaus posed the k-means problem in 1956 for a body with a given density. He asked for $k$ parts with the least sum of moments of inertia about their centres, and he proposed to alternate between the parts and the centres [@steinhaus1956]. S. Lloyd found the same alternation in 1957 for the levels of a quantizer in pulse code modulation. His memorandum at Bell Laboratories was published only in 1982 [@lloyd1982]. J. MacQueen named the method k-means in 1967, in a form that updates a mean after each point [@macqueen1967].

J. Ward proposed in 1963 to merge at each step the two groups with the least loss of an objective, with the error sum of squares as his main example [@ward1963]. G. Lance and W. Williams gave the update formula for the common linkages in 1967 [@lance1967]. J. Gower and G. Ross showed in 1969 that single linkage is the minimum spanning tree [@gower1969], whose greedy construction J. Kruskal had proved in 1956 [@kruskal1956].

P. Rousseeuw introduced the silhouettes in 1987 [@rousseeuw1987], and L. Hubert and P. Arabie corrected the Rand index for chance in 1985 [@hubert1985]. R. Tibshirani, G. Walther and T. Hastie proposed the gap statistic in 2001 [@tibshirani2001]. J. Kleinberg proved his impossibility theorem in 2002 [@kleinberg2002]. S. Dasgupta showed in 2008 that the problem is NP-hard for two clusters in high dimension [@dasgupta2008], and D. Aloise and his coauthors gave a short proof in 2009 that replaced an earlier one that was not valid [@aloise2009]. D. Arthur and S. Vassilvitskii proposed k-means++ in 2007, with the bound of @thm:kmc-plusplus [@arthur2007].

## Where it goes

Chapters 8 and 9 of this volume drop the round clusters of @sec:kmc-limits, with mixtures of normal distributions and with the eigenvectors of a graph. The volume C12 Mathematics of Machine Learning treats clustering as a part of unsupervised learning.

## Other books

T. Hastie, R. Tibshirani and J. Friedman [@hastie2009, Chapter 14] treat k-means, hierarchical clustering and the gap statistic, with many examples. C. Bishop [@bishop2006, Chapter 9] derives k-means as a limit of the EM algorithm for mixtures. J. Kleinberg and É. Tardos [@kleinberg2006, Section 4.7] prove that single linkage maximizes the spacing, with the minimum spanning tree.
