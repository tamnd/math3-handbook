---
title: Exercises
---

::: exercise exr:lmkh-two-by-two {level=1}
Let $A = \begin{pmatrix} 2 & 0 \\ 0 & 1 \end{pmatrix}$ and $B = \begin{pmatrix} 0 & 1 \\ 2 & 0 \end{pmatrix}$. List the five pairs of supports of equal size, test each one as in @alg:lmkh-support-enumeration, and find all equilibria.
:::

::: exercise exr:lmkh-labels-two-by-two {level=1}
Add $1$ to every entry of the game of @exr:lmkh-two-by-two. Draw $P$ and $Q$, list their vertices with their labels, and find the completely labeled pairs. Then run @alg:lmkh-lemke-howson with $k = 1$.
:::

::: exercise exr:lmkh-degenerate {level=1}
Let $A = \begin{pmatrix} 2 & 2 \\ 1 & 0 \end{pmatrix}$ and $B = \begin{pmatrix} 1 & 1 \\ 0 & 2 \end{pmatrix}$. Find all equilibria. Show that there are infinitely many, that some have supports of different sizes, and say which condition of @def:lmkh-nondegenerate fails.
:::

::: exercise exr:lmkh-eol-eight {level=1}
An instance of END-OF-LINE with $n = 3$ has the following circuits, given by their tables.

| $x$ | 000 | 001 | 010 | 011 | 100 | 101 | 110 | 111 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $\operatorname{succ}(x)$ | 011 | 001 | 111 | 101 | 100 | 100 | 001 | 010 |
| $\operatorname{pred}(x)$ | 000 | 110 | 111 | 000 | 100 | 011 | 110 | 010 |

Draw the graph, find all solutions, and run the walk of @prop:lmkh-end-of-line-total.
:::

::: exercise exr:lmkh-support-three {level=2}
Finish the support enumeration of @eq:lmkh-opening-game: for each of the $16$ pairs of supports that carry no equilibrium, name a test of @alg:lmkh-support-enumeration that fails.
:::

::: exercise exr:lmkh-by-hand {level=2}
Let $A = \begin{pmatrix} 3 & 1 \\ 4 & 3 \\ 2 & 5 \end{pmatrix}$ and $B = \begin{pmatrix} 1 & 4 \\ 1 & 2 \\ 3 & 2 \end{pmatrix}$. Find the vertices of $P$ and $Q$ with their labels, and run @alg:lmkh-lemke-howson for each $k = 1, \dots, 5$. Why does $Q$ have no vertex with the label $1$?
:::

::: exercise exr:lmkh-different-ends {level=2}
Let $A = \begin{pmatrix} 3 & 1 \\ 1 & 2 \end{pmatrix}$ and $B = \begin{pmatrix} 2 & 1 \\ 1 & 3 \end{pmatrix}$. Show that the dropped labels $1$ and $3$ lead to one pure equilibrium and the labels $2$ and $4$ to the other. Find the third equilibrium and the path of $G_1$ that ends there.
:::

::: exercise exr:lmkh-dominant {level=2}
Let $(A, B)$ be nondegenerate, and let row $1$ strictly dominate every other row: $A_{1j} > A_{ij}$ for all $i \ne 1$ and all $j$. Show that the game has exactly one equilibrium and that it is pure.
:::

::: exercise exr:lmkh-half-tight {level=2}
Let $A = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}$ and $B = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$. Show that the method of @prop:lmkh-half, from either row, gives a pair whose largest regret is exactly $\frac12$, although the game has an exact equilibrium.
:::

::: exercise exr:lmkh-late-support {level=2}
Let $A = \begin{pmatrix} 2 & 1 & 3 \\ 3 & 2 & 1 \\ 1 & 3 & 2 \end{pmatrix}$ and $B = A^{\mathsf T}$. Take as known that the game is nondegenerate. Show that its only equilibrium is $x = y = \frac13 \mathbf 1$, so that @alg:lmkh-support-enumeration tests all $19$ pairs before it finds it. Hint: the shift $i \mapsto i + 1 \bmod 3$ of the rows and the columns maps the game to itself.
:::

::: exercise exr:lmkh-random-games {level=2 compute=true}
Run the program with all $20$ labels on $1000$ random $10 \times 10$ games with integer entries from $1$ to $10^9$. Report how many distinct equilibria the $20$ paths find in each game, and the lengths of the paths. Compare the lengths with the bound of @thm:lmkh-savani-von-stengel.
:::

::: exercise exr:lmkh-lmm-constant {level=3}
In the proof of @thm:lmkh-lmm, show that every integer $k > 2 \ln(4n) / \varepsilon^2$ suffices. Deduce that for $n \ge 3$ the constant $12$ can be replaced by $6$. Compute the three bounds on $k$ for $n = 100$ and $\varepsilon = 0.1$.
:::

::: exercise exr:lmkh-sperner-eol {level=3}
Let $n = 2$, and let $\lambda$ be a Sperner labeling of $V_k$, given by a circuit, with exactly one door on the side $v_2 = 0$, as $\mu$ has in @alg:nfix-door-walk. Draw the grid with this side at the bottom and the point with the label $0$ of its door on the left. Cross each door so that its point with the label $0$ is on your left. Build an instance of END-OF-LINE whose nodes are the Kuhn cells and the outside, with the outside coded by the string of zeros, and show that each of its solutions is a fully labeled cell. Deduce that the fully labeled cells that end a line outnumber those that start one by exactly one.
:::

::: exercise exr:lmkh-symmetric {level=3}
Let $C > 0$ be an $n \times n$ matrix such that the symmetric game $(C, C^{\mathsf T})$ is nondegenerate. Let $S = \{ z \ge 0 : C z \le \mathbf 1 \}$, and give $z \in S$ the label $i$ if $z_i = 0$ or $(C z)_i = 1$. Show that a point $z \ne 0$ of $S$ with all $n$ labels gives a symmetric equilibrium $(\bar z, \bar z)$. Then show that the path of @thm:lmkh-lemke-howson on the vertices of $S$ only, from $0$ with a dropped label $k$, ends at such a point [@savanivonstengel2006, Section 2].
:::

::: exercise exr:lmkh-index {level=4 source=veghvonstengel2015}
Write each inequality of $P$ and $Q$ as $a^{\mathsf T} z \le b$, and view its normal $a$ as a vector of $\mathbb{R}^{m + n}$, with zeros in the coordinates of the other polytope. The sign of a completely labeled pair is the sign of the determinant of its $m + n$ normals, written in the order of their labels. Prove that the two ends of each path of $G_k$ have opposite signs. Deduce that the equilibria with the sign opposite to that of $(0, 0)$ outnumber the others by one.
:::

::: exercise exr:lmkh-lean-eol {level=2 lean=true}
On a finite type an injective map is surjective (`Finite.injective_iff_surjective`). Prove in Lean that a map $s$ of a finite type into itself that misses a point is not injective. Then explain why this gives a second proof that an instance of END-OF-LINE has a solution of the first kind.
:::

## Talk about it

1. The Lemke-Howson algorithm is fast on random games and slow on special ones. Which of the two facts should guide a user who needs an equilibrium?
2. If no fast method finds Nash equilibria, can real players find them? What does this say about the Nash equilibrium as a prediction?
3. An $\varepsilon$-equilibrium leaves each player a gain of at most $\varepsilon$. When is such a small gain worth ignoring?
