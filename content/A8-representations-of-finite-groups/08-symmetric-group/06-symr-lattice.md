---
title: Young's lattice
---

The degrees of the tables so far have a pattern that the diagrams explain. Put all the partitions of all $n \ge 0$ together, with the empty partition $\emptyset$ for $n = 0$. Order them by the inclusion of their diagrams. A partition $\lambda$ of $n$ covers a partition $\mu$ of $n - 1$ when the diagram of $\lambda$ is the diagram of $\mu$ plus one box. This ordered set is Young's lattice, and @fig:symr-young-lattice shows it up to $n = 5$.

::: figure fig:symr-young-lattice {fig=a8-symr-young-lattice width=0.95}
Young's lattice from the empty diagram up to the seven partitions of $5$, one level for each $n$. An edge joins two diagrams that differ by one box. The number next to each diagram is $f^\lambda$, the number of paths up to it from the empty diagram, which is the sum of the numbers of the diagrams one level below it that it covers.
:::

Let $f^\lambda$ be the number of paths $\emptyset = \lambda^{(0)}, \lambda^{(1)}, \dots, \lambda^{(n)} = \lambda$ in which each diagram covers the one before. The last step of a path adds a box that ends both its row and its column in $\lambda$. So $f^\emptyset = 1$ and
$$ f^\lambda = \sum_{\mu} f^\mu , $$
with the sum over the $\mu$ that $\lambda$ covers. A path is the same as a filling of $\lambda$ with $1, \dots, n$ whose rows increase from left to right and whose columns increase from top to bottom. To get the filling, write $k$ in the box added at step $k$. Reflecting every diagram of a path in the diagonal gives a path to $\lambda'$, so $f^{\lambda'} = f^\lambda$.

The recurrence gives, for $n = 4$, the numbers $f^\lambda = 1, 3, 2, 3, 1$ for $(4), (3, 1), (2, 2), (2, 1, 1), (1^4)$. For $n = 5$ it gives $1, 4, 5, 6, 5, 4, 1$ for $(5), (4, 1), \dots, (1^5)$. These are the degrees of the tables of $S_4$ and $S_5$. For $n = 6$ the degrees that @alg:symr-gram-schmidt finds are again the $f^\lambda$, for instance $\chi^{(3, 2, 1)}(1) = f^{(3, 2, 1)} = 16$. Chapter 9 proves that $\chi^\lambda(1) = f^\lambda$ for all $\lambda$, and builds a basis of a module for $\chi^\lambda$ indexed by the paths to $\lambda$.

For example, the path $\emptyset, (1), (2), (2, 1), (3, 1), (3, 2)$ adds its boxes in the first row, the first row, the second row, the first row and the second row. It gives the filling with the rows $1, 2, 4$ and $3, 5$. Each row and each column of this filling increases, and each such filling of $(3, 2)$ comes from one path.

The edges of the lattice also appear in the tables. Restrict the characters of $S_4$ to the subgroup $S_3$ of the permutations that fix $4$. The classes of $1$, $(1\ 2)$ and $(1\ 2\ 3)$ of $S_3$ lie in the classes of the same names in $S_4$. So $\chi^{(3, 1)} = 3, 1, -1, 0, -1$ restricts to $3, 1, 0$, which is $\chi^{(3)} + \chi^{(2, 1)}$. In the same way, $\chi^{(2, 2)}$ restricts to $\chi^{(2, 1)}$, and $\chi^{(2, 1, 1)}$ restricts to $\chi^{(2, 1)} + \chi^{(1^3)}$. In each case, the constituents are the partitions that $\lambda$ covers, each once. Chapter 9 proves this rule for all $n$ in Section 9.5, and the recurrence for $f^\lambda$ then gives $\chi^\lambda(1) = f^\lambda$ by induction on $n$.

Two sums over the level $n$ of the lattice anticipate later results. First,
$$ \sum_\lambda (f^\lambda)^2 = n! . $$
For $n = 5$, this is $1 + 16 + 25 + 36 + 25 + 16 + 1 = 120$. Once $\chi^\lambda(1) = f^\lambda$ is known, it is @cor:chor-sum-squares, and Chapter 9 proves it in Section 9.5 also from the lattice. Second, the sums $\sum_\lambda f^\lambda$ are $1, 2, 4, 10, 26$ for $n = 1, \dots, 5$. These are the numbers of permutations $\sigma \in S_n$ with $\sigma^2 = 1$. For $n = 4$, there are the identity, $6$ transpositions and $3$ products of two disjoint transpositions, $10$ in all. Chapter 10 proves this in Section 10.4, with the fact from Chapter 9 that each irreducible representation of $S_n$ can be written with rational matrices.

::: check chk:symr-lattice
1. Compute $f^{(3, 2, 1)}$ from the recurrence and the numbers for $n = 5$.
2. List the five fillings of $(3, 2)$ with increasing rows and columns.
3. Check $\sum_\lambda f^\lambda = 26$ for $n = 5$ by counting the permutations of $\{1, \dots, 5\}$ with square $1$.
:::
