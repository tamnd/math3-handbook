---
title: Slides
---

This section defines the two kinds of slides and proves that they give skew tableaux. It also proves that a reverse slide undoes a forward slide. We follow Fulton [@fulton1997, Chapter 1] and Sagan [@sagan2001, Chapter 3].

## Skew tableaux with an empty cell

By @def:ptab-skew-diagram, a skew diagram is a set of cells, and the same set can come from different pairs of partitions. For example, $(2, 1)/(2)$ and $(1, 1)/(1)$ are the same set. A slide needs the pair. So in this chapter a skew tableau $T$ of shape $\lambda/\mu$ comes with the two partitions $\mu \subseteq \lambda$. Its cells are the cells of $\lambda$ that are not in $\mu$. An inner corner of $T$ is a corner of $\mu$. An outer cell of $T$ is an addable cell of $\lambda$. A tableau has $\mu = \varnothing$, so it has no inner corner.

During a slide, one cell has no entry. Let $\nu \subseteq \kappa$ be partitions, and let $h$ be a cell of $\kappa/\nu$. A filling of $\kappa/\nu$ with the empty cell $h$ puts a positive integer into each cell of $\kappa/\nu$ other than $h$. We call these cells filled. We call such a filling $F$ ordered if it satisfies these two conditions:

1. if $(i, j)$ and $(i, j')$ are filled and $j < j'$, then $F(i, j) \le F(i, j')$;
2. if $(i, j)$ and $(i', j)$ are filled and $i < i'$, then $F(i, j) < F(i', j)$.

The conditions compare all pairs of filled cells in a row or a column, and not only neighbors. If no cell is empty, the rows and columns of $\kappa/\nu$ have no gaps. Then the conditions for neighbors imply the conditions for all pairs. So an ordered filling is the same as a skew tableau of shape $\kappa/\nu$.

## The two slides

::: definition def:jdtq-slide (Forward and reverse slides) {lean="none: Mathlib has skew diagrams but no slides on skew tableaux"}
Let $T$ be a skew tableau of shape $\lambda/\mu$.

1. Let $c$ be an inner corner of $T$, and let $\nu = \mu \setminus \{c\}$. The forward slide of $T$ into $c$ moves an empty cell $h$ in $\lambda/\nu$. At the start, $h = c$ and the other cells of $\lambda/\nu$ carry their entries in $T$. Let $h = (i, j)$. If neither $(i, j + 1)$ nor $(i + 1, j)$ is a cell of $\lambda$, the slide stops, and we remove $h$ from $\lambda$. Otherwise let $a$ be the entry of $(i, j + 1)$ and let $b$ be the entry of $(i + 1, j)$, if these cells are in $\lambda$. If $a$ exists, and $b$ does not exist or $a < b$, then $a$ moves into $h$, and its old cell becomes the new $h$. Else $b$ moves into $h$, and its old cell becomes the new $h$.
2. Let $d$ be an outer cell of $T$, and let $\lambda^{+} = \lambda \cup \{d\}$. The reverse slide of $T$ from $d$ moves an empty cell $h$ in $\lambda^{+}/\mu$. At the start, $h = d$ and the other cells carry their entries in $T$. Let $h = (i, j)$. If neither $(i, j - 1)$ nor $(i - 1, j)$ is a cell of $\lambda^{+}/\mu$, the slide stops, and we add $h$ to $\mu$. Otherwise let $l$ be the entry of $(i, j - 1)$ and let $t$ be the entry of $(i - 1, j)$, if these cells are in $\lambda^{+}/\mu$. If $l$ exists, and $t$ does not exist or $l > t$, then $l$ moves into $h$. Else $t$ moves into $h$. Its old cell becomes the new $h$.
:::

In words: the forward slide moves the smaller of the right and lower neighbors into the empty cell, and the lower one if they are equal. The reverse slide moves the greater of the left and upper neighbors, and the upper one if they are equal. So in both slides, a tie lets the entry move along its column.

In part 1 the neighbors $(i, j + 1)$ and $(i + 1, j)$ are never cells of $\nu$. Indeed, $h$ is not in $\nu$, and every cell above or left of a cell of $\nu$ is in $\nu$. So if a neighbor is in $\lambda$, it is a filled cell. The empty cell moves right or down at each step, so the forward slide stops after finitely many moves. In the same way the reverse slide moves the empty cell left or up, and it stops. If the forward slide stops at $h = (i, j)$, then no cell of $\lambda$ lies right of $h$ or below $h$. So $h$ is a corner of $\lambda$. If the reverse slide stops at $h$, then the cells left of $h$ and above $h$ are in $\mu$. So $h$ is an addable cell of $\mu$.

The slides on skew tableaux and their repetition are called **jeu de taquin**. This is the French name of the fifteen puzzle. Schützenberger introduced the game and its name [@schutzenberger1977].

## Slides give skew tableaux

::: proposition prop:jdtq-slide (Slides keep tableaux and undo each other) {lean="none: Mathlib has skew diagrams but no slides on skew tableaux"}
Let $T$ be a skew tableau of shape $\lambda/\mu$.

1. Let $c$ be an inner corner, and let the forward slide into $c$ stop at the cell $d$. The result $T'$ is a skew tableau of shape $(\lambda \setminus \{d\})/(\mu \setminus \{c\})$. It has the same entries as $T$.
2. Let $d$ be an outer cell, and let the reverse slide from $d$ stop at the cell $c$. The result is a skew tableau of shape $(\lambda \cup \{d\})/(\mu \cup \{c\})$. It has the same entries as $T$.
3. In part 1, $d$ is an outer cell of $T'$. The reverse slide of $T'$ from $d$ gives $T$, and it stops at $c$. In part 2, $c$ is an inner corner of the result, and the forward slide into $c$ gives $T$ and stops at $d$.
:::

::: proof
Part 1. Let $\nu = \mu \setminus \{c\}$. At the start the filling of $\lambda/\nu$ with the empty cell $c$ is ordered, since $T$ is a skew tableau. We show that each move keeps the filling ordered. Let $F$ be the filling before the move, with the empty cell $h = (i, j)$, and let $F'$ be the filling after it. A move changes only the cells $h$ and the new empty cell. So we check the pairs that contain $h$, which is filled in $F'$.

Suppose that $a = F(i, j + 1)$ moves left, so $a < b$ or $b$ does not exist. Since $F$ is ordered, the filled cells of row $i$ left of $h$ have entries at most $a$. Those right of $(i, j + 1)$ have entries at least $a$. In column $j$, let $(i', j)$ with $i' < i$ be filled. The cell $(i', j + 1)$ is in $\lambda$, since $(i, j + 1)$ is. It is not in $\nu$, since then $(i', j)$ would be in $\nu$. So it is filled, and $F(i', j) \le F(i', j + 1) < F(i, j + 1) = a$. If $(i', j)$ with $i' > i$ is filled, then $b$ exists and $F(i', j) \ge b > a$. So $F'$ is ordered.

Suppose that $b = F(i + 1, j)$ moves up, so $b \le a$ or $a$ does not exist. In column $j$, the filled cells above $h$ have entries less than $b$, and those below $(i + 1, j)$ have entries greater than $b$. In row $i$, let $(i, j')$ with $j' < j$ be filled. The cell $(i + 1, j')$ is in $\lambda$ and not in $\nu$, so $F(i, j') < F(i + 1, j') \le F(i + 1, j) = b$. If $(i, j')$ with $j' > j$ is filled, then $a$ exists and $F(i, j') \ge a \ge b$. So $F'$ is ordered.

At the end the empty cell is $d$, a corner of $\lambda$. Remove it. The filling of $(\lambda \setminus \{d\})/\nu$ is ordered and has no empty cell. So it is a skew tableau. The entries only move, so they stay the same.

Part 2. Take a rectangle $R$ with $r$ rows and $s$ columns that contains $\lambda \cup \{d\}$. Turn it by 180 degrees with the map $(i, j) \mapsto (r + 1 - i, s + 1 - j)$, and replace each entry $x$ by $-x$. The cells of $R$ outside $\lambda$ go to the cells of a partition $\lambda^{\circ}$. In the same way, the cells of $R$ outside $\mu$ go to the cells of a partition $\mu^{\circ}$. So $T$ becomes a filling of $\mu^{\circ}/\lambda^{\circ}$. It is a skew tableau, since both changes reverse the order in each row and in each column. The outer cell $d$ of $T$ goes to an inner corner of the new skew tableau, and the reverse slide becomes a forward slide. Indeed, left and upper neighbors become right and lower neighbors. The greater entry becomes the smaller one, and the upper entry becomes the lower one. So part 2 follows from part 1.

Part 3. Let $h_0 = c, h_1, \dots, h_r = d$ be the empty cells of the forward slide, and let $F_k$ be the filling with the empty cell $h_k$. The cell $d$ is a corner of $\lambda$, so it is an outer cell of $T'$. We show that the reverse slide from $h_k$ with the filling $F_k$ moves the empty cell to $h_{k - 1}$ and gives $F_{k - 1}$, for $k = r, \dots, 1$.

Suppose that the move from $h_{k - 1} = (i, j)$ to $h_k = (i, j + 1)$ was horizontal, so $a = F_{k - 1}(i, j + 1)$ moved left. In $F_k$ the left neighbor of $h_k$ holds $l = a$. If the upper neighbor $(i - 1, j + 1)$ is filled, its entry is $t = F_{k - 1}(i - 1, j + 1) < a$, since $F_{k - 1}$ is ordered. So $l$ moves right, and we get back $F_{k - 1}$.

Suppose that the move from $h_{k - 1} = (i, j)$ to $h_k = (i + 1, j)$ was vertical, so $b = F_{k - 1}(i + 1, j)$ moved up. In $F_k$ the upper neighbor of $h_k$ holds $t = b$. If the left neighbor $(i + 1, j - 1)$ is filled, its entry is $l = F_{k - 1}(i + 1, j - 1) \le b$, since $F_{k - 1}$ is ordered. So $t$ moves down, and we get back $F_{k - 1}$.

At $h_0 = c$ the reverse slide stops, since $c$ is a corner of $\mu$: the cells left of $c$ and above $c$ are in $\mu \setminus \{c\}$. So the reverse slide gives $T$ and stops at $c$. The statement on part 2 follows from this by the turn of the plane in the proof of part 2.
:::

## Ties

The rule for ties is not a matter of taste. Take $T = \cdot\,1 \mid 1\,2$, with the shape $(2, 2)/(1)$, and slide into $(1, 1)$. The two neighbors of the empty cell are both $1$. By the rule the lower $1$ moves up. Then the empty cell is $(2, 1)$, and the $2$ on its right moves left. The result is $1\,1 \mid 2$, a tableau. If the right $1$ moved left, the next move would bring the $2$ up, and we would get $1\,2 \mid 1$. Its first column holds $1$ above $1$, so it is not a tableau. In the proof, this is the case $a = b$. If $a$ moved left, then $a$ would stand above $b = a$.

A forward slide into a cell $c$ that is also a corner of $\lambda$ moves nothing. It removes $c$ from $\mu$ and from $\lambda$, and the set of cells does not change. This is one more reason to keep the pair $(\lambda, \mu)$ with $T$.

## The program

The package computes the slides in this way. A skew tableau is a list of rows, and a $0$ marks a cell of $\mu$ or the empty cell.

```go file=examples/D6/slides/slides.go region=forward-slide
for {
    right, below := 0, 0
    if j+1 < len(u[i]) {
        right = u[i][j+1]
    }
    if i+1 < len(u) && j < len(u[i+1]) {
        below = u[i+1][j]
    }
    if right == 0 && below == 0 {
        break // no neighbor is left: the hole is a corner of λ
    }
    if right != 0 && (below == 0 || right < below) {
        u[i][j], u[i][j+1] = right, 0 // the smaller one moves left
        j++
    } else {
        u[i][j], u[i+1][j] = below, 0 // ties: the one below moves up
        i++
    }
    if step != nil {
        step(u, Cell{i, j})
    }
}
```

Our test program did the forward slide into each inner corner of many skew tableaux. It took each skew shape $\lambda/\mu$ with $\lvert \lambda \rvert \le 10$ and at most $6$ cells in $\lambda/\mu$. It took each standard filling, and each semistandard filling with entries at most $3$. For each of these $85{,}302$ slides it checked that the result is a skew tableau. It also checked that the reverse slide gives back $T$ and stops at $c$. It also did the reverse slide from each outer cell, and checked that the forward slide undoes it.

::: check chk:jdtq-slides
1. Do the forward slide of $\cdot\,\cdot\,2 \mid \cdot\,3 \mid 1\,4$ into each of its two inner corners.
2. Do the reverse slide of $1\,2 \mid 3$ from the outer cell $(1, 3)$, and then from the outer cell $(2, 2)$ of the result.
3. Give a skew tableau with an inner corner $c$ such that the forward slide into $c$ moves no entry. What is the shape of the result?
:::
