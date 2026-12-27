---
title: Two colors for the rows
---

Take some of the hours of the shop, for example the hours 1, 3, 4, 6 and 7. Can you split them into a shaded class and a white class such that each shift has almost as many shaded hours as white ones? "Almost" means that the numbers differ by at most 1. In @fig:tuni-two-colors the colors alternate: shaded for 1, 4, 7 and white for 3, 6. Shift A has the shaded hours 1 and 4 and the white hour 3. The difference is 1. For the shifts A to F the differences are $1, -1, 0, 1, 1, 0$.

::: figure fig:tuni-two-colors {fig=c7-tuni-two-colors width=0.8}
Five hours of the shop with alternating signs, and the six shifts. The rows with a plus are shaded. The number at each shift is the sum of the signs of its chosen hours. It is always 0, 1 or $-1$.
:::

This works for each choice of the hours. A shift covers hours that follow each other, so it meets the chosen hours in a run, and in a run with alternating colors the numbers differ by at most 1.

Now take the triangle of @ex:tuni-triangle-matrix with its three vertices as rows. Each edge joins two vertices, so its two ends must have different colors. With two colors for three vertices this is impossible. So the triangle fails the coloring test, and its matrix has the determinant $-2$. The theorem of Ghouila-Houri says that this is no accident [@ghouilahouri1962].

## The theorem

::: theorem thm:tuni-ghouila-houri (Ghouila-Houri) {lean="none: not in Mathlib; the proof needs integral polyhedra"}
Let $A$ be an $m \times n$ matrix with entries $0$, $1$, $-1$. Then $A$ is totally unimodular if and only if each set $R$ of rows is the union of two disjoint sets $R_1$ and $R_2$ such that the row
$$ \sum_{i \in R_1} a_i - \sum_{i \in R_2} a_i $$
has only the entries $0$, $1$ and $-1$.
:::

One of the classes may be empty. For $R = \emptyset$ the row is 0. We call such a pair of classes a *good coloring* of $R$. We write it as a row vector $y$ with $y_i = 1$ for $i \in R_1$, $y_i = -1$ for $i \in R_2$ and $y_i = 0$ for $i \notin R$. The condition is that $yA$ has only entries $0, 1, -1$.

What is the idea? For the first direction, half of each row of $R$ is a "fractional coloring" with the difference 0: we put one half of each row into each class. Total unimodularity turns the halves into whole numbers. For the second direction, a coloring gives a combination of rows in which almost everything cancels, and this makes a determinant small.

::: proof
*A totally unimodular matrix has good colorings.* Let $R$ be a set of rows, $\chi$ its incidence vector as a row (@def:pldy-incidence-vector), and $v = \chi A$ the sum of the rows of $R$. Consider the polyhedron
$$ Q = \Bigl\{ y : 0 \le y \le \chi, \ \Bigl\lfloor \frac{v_j}{2} \Bigr\rfloor \le yA_j \le \Bigl\lceil \frac{v_j}{2} \Bigr\rceil \text{ for all } j \Bigr\} . $$
The point $\frac12 \chi$ is in $Q$, so $Q$ is not empty. The rows of the system are unit vectors, columns of $A$ and their negatives, so its matrix is totally unimodular by @lem:tuni-operations. The right sides are integers. So $Q$ is integral by @lem:tuni-integral, and it contains an integer point $p$, since it has a minimal face. The entries of $p$ are 0 or 1, and $p_i = 0$ for $i \notin R$. Put $y = \chi - 2p$. Then $y_i = \pm 1$ for $i \in R$ and $y_i = 0$ otherwise. Moreover $yA_j = v_j - 2pA_j$. If $v_j$ is even, then $pA_j = v_j / 2$, and $yA_j = 0$. If $v_j$ is odd, then $pA_j = (v_j \pm 1) / 2$, and $yA_j = \mp 1$. So $y$ is a good coloring of $R$.

*A matrix with good colorings is totally unimodular.* We show by induction on $k$ that each $k \times k$ submatrix has the determinant $0$, $1$ or $-1$. For $k = 1$ this is the condition on the entries. Let $k \ge 2$, and let $B$ be a $k \times k$ submatrix with the determinant $\pm d$, where $d \ge 1$ is an integer. We must show that $d = 1$.

By @prop:adjugate the entries of $dB^{-1}$ are, up to sign, determinants of $(k-1) \times (k-1)$ submatrices of $B$. By induction they are $0$, $1$ or $-1$. Let $q$ be the first row of $dB^{-1}$. It is not 0, since $B^{-1}$ is invertible, and
$$ qB = d\, e_1 = (d, 0, \dots, 0) . $$
Let $R$ be the set of the rows $i$ of $B$ with $q_i \neq 0$. The rows of $A$ that belong to $R$ have a good coloring. Let $y$ be its part on the rows of $B$. Then $yB$ has only entries $0, 1, -1$. The vectors $y$ and $q$ have entries $\pm 1$ at the same places and 0 elsewhere. So $y - q$ has only even entries, and so has $yB - qB$. For $j \ge 2$ the entry $(qB)_j$ is 0, so $(yB)_j$ is even, and hence it is 0. So $yB = \varepsilon e_1$ with $\varepsilon \in \{0, 1, -1\}$. Since $y \neq 0$ and $B$ is invertible, $\varepsilon \neq 0$. Now
$$ y = \varepsilon e_1 B^{-1} = \frac{\varepsilon}{d}\, q . $$
Both $y$ and $q$ have an entry $\pm 1$ at the same place, so $d = 1$.
:::

::: example ex:tuni-coloring-triangle (The proof looks at the triangle)
For the matrix $B$ of the triangle we have $d = 2$, and $2B^{-1}$ has the first row $q = (1, 1, -1)$. Indeed $qB = (2, 0, 0)$. All three rows are in $R$. If a coloring $y$ of these rows were good, the proof would give $y = \pm \frac12 q$, and this is no coloring. So no coloring of $R$ is good, as we saw.
:::

## Two families at once

::: corollary cor:tuni-interval (Interval matrices) {lean="none: a short consequence of the theorem"}
Let $A$ be a matrix with entries 0 and 1 in which the ones of each column stand in consecutive rows. Then $A$ is totally unimodular.
:::

::: proof
Let $R$ be a set of rows, in the order of the matrix. Give the first row of $R$ the sign 1, the second one $-1$, the third one 1, and so on. The ones of a column in the rows of $R$ are in consecutive rows of $R$. The sum of consecutive alternating signs is $0$, $1$ or $-1$. So the coloring is good, and we use @thm:tuni-ghouila-houri.
:::

This explains the shop of Section 7.1. With whole needs and any pay the program @eq:tuni-staff has a whole optimal plan and whole prices (@cor:tuni-both-integer).

::: corollary cor:tuni-incidence-colors (Graphs without odd cycles, and directed graphs) {lean="none: a short consequence of the theorem"}
1. Let $G$ be a bipartite graph. Its matrix with a row for each vertex, a column for each edge, and two ones in each column at the ends of the edge is totally unimodular.
2. Let $D$ be a directed graph. Its matrix with a row for each vertex, a column for each arc, with $-1$ at the tail, $1$ at the head and a zero column for each loop is totally unimodular.
:::

::: proof
Let $R$ be a set of rows, that is, of vertices. In part 1 give the vertices of $R$ on one side of $G$ the sign 1 and those on the other side the sign $-1$. A column has at most two ones in $R$, and if it has two, they have different signs. So the sums are $0$, $1$ or $-1$. In part 2 give all vertices of $R$ the sign 1. A column has at most one entry $1$ and one entry $-1$ in $R$, so its sum is $0$, $1$ or $-1$.
:::

Parallel edges give equal columns, and the proof does not mind them. For directed graphs one color is enough, because the signs are already in the matrix. Section 7.5 finds a common source of all these families.

## The theorem as a test

The coloring test for one set $R$ tries the signs one after the other:

```go file=examples/C7/integer/matrix.go region=coloring
for s := uint(0); s < 1<<len(R); s++ {
    sum, good := make([]int, len(a[0])), true
    sign := make([]int, len(R))
    for i, r := range R {
        sign[i] = 1 - 2*int(s>>i&1) // 1 for the first class, −1 for the second class
        for j, x := range a[r] {
            sum[j] += sign[i] * x
        }
    }
    for _, x := range sum {
        good = good && -1 <= x && x <= 1
    }
    if good {
        return sign
    }
}
return nil
```

There are $2^m$ sets of rows and at most $2^{\lvert R \rvert}$ colorings for each of them. By the binomial theorem this makes at most $3^m$ colorings, and each one costs at most $mn$ additions. So this is not a fast test either. But the theorem gives short proofs. To show that a matrix is *not* totally unimodular, one submatrix with the determinant 2 is enough. To show that a whole family of matrices *is* totally unimodular, one rule for the colors is enough.

We compared the two tests on 1000 random $4 \times 4$ matrices with the entries $0, 1, -1$. They agreed on all of them, and 117 of the matrices were totally unimodular. Larger random matrices almost never are.

::: pitfall pit:tuni-one-coloring (Every set of rows needs its own coloring)
A good coloring of all rows is not enough. The three rows of the triangle together with a fourth row equal to $(1, 1, 1)$ have a good coloring: $(1, 1, 0) + (0, 1, 1) - (1, 0, 1) - (1, 1, 1) = (-1, 1, -1)$. But the first three rows have none, so the matrix is not totally unimodular. The sets of the theorem cannot borrow rows from outside.
:::

By @lem:tuni-operations the property is the same for the transpose. So we may color the columns instead of the rows. This helps if a matrix has few columns or if its columns have the simpler structure.

::: check chk:tuni-two-colors
1. Find a good coloring of the rows 1, 2, 5, 8 of the matrix @eq:tuni-shifts.
2. Which coloring of all rows of the incidence matrix of a path is good? Which one of a cycle with four vertices?
3. The rows of a matrix are $(1, 1, 0, 0)$, $(0, 1, 1, 0)$, $(0, 0, 1, 1)$, $(1, 0, 0, 1)$. Is it totally unimodular?
4. Where does the second part of the proof use that $B$ is invertible?
:::
