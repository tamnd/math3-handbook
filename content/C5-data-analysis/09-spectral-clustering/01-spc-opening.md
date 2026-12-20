---
title: A club splits in two
---

From 1970 to 1972 W. Zachary watched a karate club at a university. He recorded which pairs of members met outside the lessons and the club meetings. During the study the instructor and the officer of the club disagreed about the price of lessons. The club split in two, and Zachary recorded which club each member joined [@zachary1977]. The file `karate-edges.csv` holds the 78 ties among the 34 members, and `karate-members.csv` holds the club of each member.

## The data as a graph

Number the members from 1 to 34, as in the paper. Member 1 is the instructor, with 16 ties, and member 34 is the officer, with 17 ties. After the split 17 members were in the club of the instructor and 17 in the club of the officer. The graph has one vertex for each member and one edge for each tie. It is connected.

The Laplacian of A1 is $L = D - A$, where $A$ is the adjacency matrix and $D$ the diagonal matrix of the degrees (@def:graph-laplacian). Its eigenvalues are $0 = \lambda_1 \le \lambda_2 \le \dots \le \lambda_{34}$. A unit eigenvector for $\lambda_2$ is a Fiedler vector, and $\lambda_2$ is the algebraic connectivity of D3 (@def:gmx-algebraic-connectivity). For the club $\lambda_2 = 0.4685$, $\lambda_3 = 0.9092$ and $\lambda_{34} = 18.1367$.

@fig:spc-fiedler shows the 34 entries of the Fiedler vector in increasing order. We fix its sign so that member 1 has a negative entry. The table counts the members by the sign of their entry and by the club they joined.

::: figure fig:spc-fiedler {fig=c5-spc-fiedler width=0.95}
The 34 entries of the Fiedler vector of the karate club, in increasing order, with discs for the instructor's club and squares for the officer's club. Fifteen entries are negative and 19 positive. The two entries marked by rings, of members 3 and 9, are positive but belong to the instructor's club. The smallest entry, $-0.4228$, belongs to member 17.
:::

| sign of the entry | instructor's club | officer's club |
| --- | --- | --- |
| negative | 15 | 0 |
| positive | 2 | 17 |

The sign misplaces two members, 3 and 9, and both have entries near 0. Member 3 has the entry 0.0232 and ties to six members of the instructor's club and four of the officer's club, among them member 9. Member 9 has the entry 0.0516 and ties to two members of the instructor's club and three of the officer's club. A member near 0 is a member between the groups, and the graph cannot place it with confidence.

## Why the sign of an eigenvector

The quadratic form of the Laplacian is $f^{\mathsf T} L f = \sum_{\{i, j\} \in E} (f_i - f_j)^2$ (@prop:laplacian-form). The constant vectors give 0, and the Fiedler vector gives the least value among the unit vectors orthogonal to them (@eq:gmx-fiedler-min). So it gives close values to the two ends of each edge, and it must still vary, since it has mean 0 and length 1. A graph with two dense groups and few edges between them gives this best: one value on each group, and a jump across the few edges between. The sign then reads off the groups.

@sec:spc-cuts makes this precise. The best split into two groups of a given balance is a hard combinatorial problem, and the Fiedler vector solves a relaxation of it. The split by the sign cuts 10 ties, while the split that the members chose cuts 11.

## From points to graphs

Most data come as points, not as graphs. Chapter 7 clustered points by their distances to centres, and @fig:kmc-rings showed two rings that k-means cannot separate. Each point of a ring is near other points of the same ring, and the rings are far apart. A graph that joins each point to its near neighbours has the two rings as its two connected components. The Laplacian sees these components in its null space (@thm:laplacian-components).

::: check chk:spc-opening
1. The graph of the club has 34 vertices and 78 edges. Find the sum of the degrees and the trace of $L$.
2. Why does the Fiedler vector of a connected graph have entries of both signs?
3. Change the sign of the Fiedler vector of the club. Which members does the sign then misplace?
:::
