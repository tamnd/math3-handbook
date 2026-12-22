---
title: Schubert varieties
---

## Pivots

Row reduction gives every subspace exactly one matrix in reduced echelon form. If we sort the subspaces by the places of the pivots, the Grassmannian falls into simple pieces.

Look at $\mathrm{Gr}(2, 4)$. The two pivots stand in two of the four columns, so there are six cases (@fig:grsm-cells). In each case the entries marked by a star are free. So the case with the pivots in the columns $0$ and $1$ has four parameters, and the case with the pivots in the columns $2$ and $3$ is one line.

::: figure fig:grsm-cells {fig=g7-grsm-cells width=0.95}
The six reduced echelon forms of $\mathrm{Gr}(2, 4)$ with the columns $0, 1, 2, 3$, sorted by the number of free entries. A segment goes from a form up to a form that can become it in the limit. The points of the lower cell are then in the closure of the higher one.
:::

The pivots have a meaning without matrices. Let $E_i = \langle e_i, \dots, e_{n - 1} \rangle$ be the space of the vectors in $k^n$ whose first $i$ entries are $0$. These subspaces form a flag
$$ k^n = E_0 \supset E_1 \supset \dots \supset E_{n - 1} \supset E_n = 0 , \qquad \dim E_i = n - i . $$ {#eq:grsm-flag}
We keep this flag fixed. For $W \in \mathrm{Gr}(r, n)$ the numbers $\dim (W \cap E_i)$ go from $r$ down to $0$. In each step they fall by $0$ or $1$. So there are exactly $r$ jumps.

::: definition def:grsm-schubert (Schubert cell)
Let $0 < r < n$, and let $I \subset \{ 0, \dots, n - 1 \}$ have $r$ elements. The **Schubert cell** $C_I$ is the set of all $W \in \mathrm{Gr}(r, n)$ for which the numbers $i$ with $W \cap E_i \ne W \cap E_{i + 1}$ are the elements of $I$. The closure $X_I$ of $C_I$ in $\mathrm{Gr}(r, n)$ is a **Schubert variety**.
:::

::: theorem thm:grsm-cells (Cells of the Grassmannian)
Let $0 < r < n$, and let $I = \{ i_1 < \dots < i_r \}$ be a subset of $\{ 0, \dots, n - 1 \}$.

1. $W \in C_I$ if and only if the pivots of the reduced echelon matrix of $W$ are in the columns $I$. The cell $C_I$ is a closed subset of the chart $G_I$. It is isomorphic to $\mathbb{A}^{d(I)}$, where $d(I)$ is the number of the pairs $(i, j)$ with $i \in I$, $j \notin I$ and $i < j$.
2. $\mathrm{Gr}(r, n)$ is the disjoint union of its $\binom{n}{r}$ Schubert cells.
3. Let $k$ be an algebraic closure of $\mathbb{F}_q$. The number of the points of $\mathrm{Gr}(r, n)$ with coordinates in $\mathbb{F}_q$ is
$$ \sum_I q^{d(I)} = \prod_{i = 0}^{r - 1} \frac{q^n - q^i}{q^r - q^i} . $$ {#eq:grsm-count}
:::

::: proof
1. Let $W \in C_I$. For each $l$ choose a vector $w_l \in W \cap E_{i_l}$ that is not in $E_{i_l + 1}$, and scale it so that its entry in the column $i_l$ is $1$. The entries of $w_l$ in earlier columns are $0$. So the matrix with the rows $w_1, \dots, w_r$ is an echelon matrix with the pivots in the columns $I$. Subtract multiples of lower rows from higher ones until the columns in $I$ form the unit matrix. We get the reduced echelon matrix $X$ of $W$.

   Conversely, let $X$ be a reduced echelon matrix with the pivots in $I$, and let $W$ be its row space. In a combination of the rows with some coefficient $\ne 0$, let $l$ be the first row with a coefficient $\ne 0$. The first entry $\ne 0$ of the combination is then in the column $i_l$. So the jumps of $W$ are the elements of $I$.

   The columns $I$ of $X$ form the unit matrix. So $W$ lies in the chart $G_I$, and $X$ is the matrix of @prop:grsm-charts. In the coordinates $x_{lj}$ of the chart, the cell is given by the equations $x_{lj} = 0$ for $j < i_l$. This is a linear subspace of $\mathbb{A}^{r(n - r)}$. Its free coordinates are the $x_{lj}$ with $j \notin I$ and $j > i_l$, so there are $d(I)$ of them.
2. Each $W$ has exactly one set of jumps.
3. *What we count.* Let $W$ have Plücker coordinates in $\mathbb{F}_q$, after multiplication by a common factor. In a chart $G_I$ that contains $W$, the entries of the matrix $X$ are $\pm p_J/p_I$ or $0$ or $1$. So $W$ has a basis in $\mathbb{F}_q^n$. Conversely, a subspace of $\mathbb{F}_q^n$ of dimension $r$ has a reduced echelon matrix over $\mathbb{F}_q$, and this matrix gives a point of $\mathrm{Gr}(r, n)$ with coordinates in $\mathbb{F}_q$. The reduced echelon matrix is determined by the subspace. So we count the $r$-dimensional subspaces of $\mathbb{F}_q^n$.

   *Two counts.* By part 1 there are $q^{d(I)}$ of them with the pivots in $I$. This gives the sum. For the product, count the lists of $r$ independent vectors in $\mathbb{F}_q^n$. After $i$ vectors, the next one must be outside a space with $q^i$ elements. So there are $\prod_{i = 0}^{r - 1} (q^n - q^i)$ lists. Each subspace has $\prod_{i = 0}^{r - 1} (q^r - q^i)$ such lists as bases.
:::

For $r = 1$ the cell $C_{\{ i \}}$ is the set of the points $[0 : \dots : 0 : 1 : x_{i + 1} : \dots : x_{n - 1}]$. So the theorem contains the decomposition of $\mathbb{P}^{n - 1}$ into affine spaces and the count of @prop:pvar-count-space.

::: example ex:grsm-count (Lines in space over a finite field)
We write $C_{01}$ for $C_{\{ 0, 1 \}}$, and so on. For $\mathrm{Gr}(2, 4)$ the numbers $d(I)$ are
$$ d(01) = 4 , \quad d(02) = 3 , \quad d(03) = d(12) = 2 , \quad d(13) = 1 , \quad d(23) = 0 . $$
So the number of the lines in $\mathbb{P}^3$ over $\mathbb{F}_q$ is
$$ q^4 + q^3 + 2q^2 + q + 1 = (q^2 + 1)(q^2 + q + 1) . $$ {#eq:grsm-lines-count}
The product formula gives the same: $(q^4 - 1)(q^4 - q)/((q^2 - 1)(q^2 - q)) = (q^2 + 1)(q^3 - 1)/(q - 1)$. For $q = 2, 3, 4, 5$ these are $35$, $130$, $357$ and $806$ lines (@fig:grsm-count). The program in `examples/G7/grassmannian` lists all pairs of points for $q = 2$ and $q = 3$, computes their Plücker coordinates and finds $35$ and $130$ different lines. We already know the number $35$ from @ex:grsm-flags.
:::

::: figure fig:grsm-count {fig=g7-grsm-count width=0.85}
The lines of $\mathbb{P}^3$ over $\mathbb{F}_q$, sorted by the Schubert cells. Each bar shows the shares of the cells, and the total number is on the right. The share of the open cell grows with $q$.
:::

## Six positions of a line

For the lines of $\mathbb{P}^3$ the flag @eq:grsm-flag consists of a point in a line in a plane:
$$ P = [e_3] , \qquad M = \{ x_0 = x_1 = 0 \} , \qquad H = \{ x_0 = 0 \} , \qquad P \in M \subset H . $$
The cell of a line $L$ says how $L$ lies with respect to this flag. For example, $L \in C_{12}$ means that $L$ is contained in $H = \mathbb{P}(E_1)$, meets $M = \mathbb{P}(E_2)$ in one point, and does not contain $P$. The Schubert varieties are given by weaker conditions.

| Cell | $d(I)$ | Lines $L$ in the cell $C_I$ | Lines $L$ in the closure $X_I$ |
| --- | --- | --- | --- |
| $C_{01}$ | $4$ | $L \cap M = \emptyset$ | all lines |
| $C_{02}$ | $3$ | $L$ meets $M$ in one point, not in $P$, and $L \not\subset H$ | $L$ meets $M$ |
| $C_{03}$ | $2$ | $P \in L$, $L \not\subset H$ | $P \in L$ |
| $C_{12}$ | $2$ | $L \subset H$, $P \notin L$ | $L \subset H$ |
| $C_{13}$ | $1$ | $P \in L \subset H$, $L \ne M$ | $P \in L \subset H$ |
| $C_{23}$ | $0$ | $L = M$ | $L = M$ |

For the last column we need the closures. Write $J \ge I$ if $j_l \ge i_l$ for all $l$, where the elements of both sets are in increasing order. For subsets with two elements of $\{ 0, 1, 2, 3 \}$ this is the order in @fig:grsm-cells, with the larger sets below.

::: proposition prop:grsm-closure (Closures of cells)
1. For every set $I$ the union of the cells $C_J$ with $J \ge I$ is closed in $\mathrm{Gr}(r, n)$. It consists of the points with $p_J = 0$ for all $J$ that do not satisfy $J \ge I$. It contains $X_I$.
2. For $\mathrm{Gr}(2, 4)$ this union is equal to $X_I$.
:::

::: proof
We prove part 1. Part 2 is @exr:grsm-closure.

Let $W \in C_I$ with the reduced echelon matrix $X$, and let $J$ be a set with $j_l < i_l$ for some $l$. In the rows $l, \dots, r$ of $X$ all entries in columns before $i_l$ are $0$. So in the $r \times r$ matrix with the columns $J$ these $r - l + 1$ rows are $0$ in the first $l$ columns. They have at most $r - l$ other columns, so they are dependent, and $p_J(W) = 0$. Hence $p_J \ne 0$ on $C_I$ is possible only for $J \ge I$. On the other hand $p_I(W) = 1$.

Let $Z_I$ be the closed set of the points with $p_J = 0$ for all $J \not\ge I$. A point $W$ of a cell $C_{I'}$ with $I' \ge I$ lies in $Z_I$: if $p_J(W) \ne 0$, then $J \ge I' \ge I$. A point $W$ of a cell $C_{I'}$ with $I' \not\ge I$ does not lie in $Z_I$, since $p_{I'}(W) \ne 0$. So $Z_I$ is the union in the proposition. It contains $C_I$, and it is closed, so it contains $X_I$.
:::

So $X_{02}$ is the hyperplane section $p_{01} = 0$ of the Klein quadric, the set of all lines that meet $M$. The varieties $X_{03} = \Pi_P$ and $X_{12} = \Pi_H$ are planes of the two families of @prop:grsm-klein, and $X_{13}$ is the pencil $(P, H)$. Every cell is smooth, since it is isomorphic to an affine space. But a Schubert variety can be singular: $X_{02}$ has a singular point at $M$ (@exr:grsm-cone).

::: check chk:grsm-schubert
1. In which cell is the line through $[0 : 1 : 1 : 0]$ and $[0 : 1 : 0 : 1]$? What is its reduced echelon matrix?
2. List the numbers $d(I)$ for $\mathrm{Gr}(2, 5)$, and find the number of the lines in $\mathbb{P}^4$ over $\mathbb{F}_2$ in two ways.
3. How many lines over $\mathbb{F}_q$ meet the fixed line $M$ in $\mathbb{P}^3$, with $M$ itself included? Use the cells.
:::
