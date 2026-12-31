---
title: Partitions and Young's lattice
---

This section fixes the language of the whole volume. Then it puts all partitions of all numbers into one ordered set and reads a standard tableau as a path in it.

## Diagrams

We write a [[integer-partition|partition]] as $\lambda = (\lambda_1, \lambda_2, \dots)$ with $\lambda_1 \geq \lambda_2 \geq \cdots$ and add zeros at the end when we need them, so $\lambda_i = 0$ for $i > \ell(\lambda)$. Here $\ell(\lambda)$ is the number of parts that are not $0$. The size is $\lvert \lambda \rvert = \lambda_1 + \lambda_2 + \cdots$, and $\lambda \vdash n$ means $\lvert \lambda \rvert = n$. The empty partition $\emptyset$ has the size $0$. A power stands for equal parts: $(3, 1^2) = (3, 1, 1)$.

The [[young-diagram|Young diagram]] of $\lambda$ (@def:symr-young-diagram) is the set of the cells $(i, j)$ with $i \geq 1$ and $1 \leq j \leq \lambda_i$. The first number is the row, and the rows go down the page, as in a matrix. A8 calls the cells boxes. We use one letter for a partition and its diagram, so $c \in \lambda$ says that $c$ is a cell of $\lambda$. A finite set of cells is a diagram exactly when it contains, with each cell $(i, j)$, all cells $(i', j')$ with $1 \leq i' \leq i$ and $1 \leq j' \leq j$. Reflection in the main diagonal gives the diagram of the [[conjugate-partition|conjugate]] $\lambda'$, and $\lambda'_j$ is the length of column $j$ of $\lambda$.

Each cell $c = (i, j)$ of $\lambda$ has two numbers. Its hook length (@def:ytab-hook) is

$$
h(c) = (\lambda_i - j) + (\lambda'_j - i) + 1 ,
$$ {#eq:ptab-hook}

and its content is $j - i$. The content is the same along each diagonal; Chapter 4 needs it. A cell of $\lambda$ is a corner if $\lambda$ without it is still a diagram. A cell outside $\lambda$ is addable if $\lambda$ together with it is a diagram.

## The order

::: definition def:ptab-young-lattice (Young's lattice) {lean="none: Mathlib has the order on YoungDiagram by containment, but no chains or ranks for it"}
**Young's lattice** $\mathbb{Y}$ is the set of all partitions, of all sizes $n \geq 0$, ordered by containment of diagrams. So $\mu \subseteq \lambda$ means $\mu_i \leq \lambda_i$ for all $i$. A saturated chain from $\mu$ to $\lambda$ is a sequence $\mu = \lambda^{(0)}, \lambda^{(1)}, \dots, \lambda^{(r)} = \lambda$ of partitions in which each covers the one before it. Its length is $r$.
:::

In A8 the same ordered set gave the degrees of the characters of $S_n$ (@sec:symr-lattice). There $\lambda$ covers $\mu$ when $\lambda$ has one cell more. This agrees with covers in the order of containment. Suppose $\mu \subset \lambda$ and $\lvert \lambda \rvert \geq \lvert \mu \rvert + 2$. Take the first row $i$ with $\mu_i < \lambda_i$. Then $\mu_{i-1} = \lambda_{i-1} \geq \lambda_i > \mu_i$ if $i > 1$, so the cell $(i, \mu_i + 1)$ can be added to $\mu$. The result lies strictly between $\mu$ and $\lambda$.

A ballot sequence of shape $\lambda$ is a word in the letters $1, 2, \dots$ with $\lambda_i$ letters $i$ for each $i$. It must satisfy one condition: for each $i \geq 1$, each beginning of the word has at least as many letters $i$ as letters $i + 1$. The order A, B, A, C, A, B is the ballot sequence $1\,2\,1\,3\,1\,2$ of shape $(3, 2, 1)$.

::: proposition prop:ptab-chains (Chains, tableaux and ballots) {lean="none: a statement about chains of diagrams; Mathlib has SemistandardYoungTableau but no standard tableaux and no ballot sequences"}

1. $\mathbb{Y}$ is a lattice. The join of $\lambda$ and $\mu$ is the union $\lambda \cup \mu$ of the diagrams, and the meet is the intersection $\lambda \cap \mu$. Their rows are $\max(\lambda_i, \mu_i)$ and $\min(\lambda_i, \mu_i)$.
2. If $\mu \subseteq \lambda$, there is a saturated chain from $\mu$ to $\lambda$, and each one has the length $\lvert \lambda \rvert - \lvert \mu \rvert$.
3. The saturated chains from $\emptyset$ to $\lambda$, the standard tableaux of shape $\lambda$ and the ballot sequences of shape $\lambda$ are in bijection. Step $k$ of the chain adds the cell of $\lambda$ with the entry $k$, and the letter number $k$ is the row of this cell.
:::

::: proof
For part 1, the sequence of the numbers $\max(\lambda_i, \mu_i)$ decreases weakly, and so does the sequence of the numbers $\min(\lambda_i, \mu_i)$. So both are partitions. Their diagrams are the union and the intersection. The union is the smallest set of cells that contains both diagrams, so it is the join. In the same way the intersection is the meet.

For part 2, each step of a saturated chain adds one cell, so the length is $\lvert \lambda \rvert - \lvert \mu \rvert$. If $\mu \neq \lambda$, we saw above that some cell of $\lambda$ can be added to $\mu$. We repeat this until we reach $\lambda$.

For part 3, let a chain from $\emptyset$ to $\lambda$ be given, and write $k$ in the cell that is added at step $k$. The cells with entries at most $k$ form the diagram $\lambda^{(k)}$. If a cell $c$ lies to the right of $c'$ in its row or below $c'$ in its column, each diagram that contains $c$ contains $c'$. So the entry of $c'$ is smaller, and the tableau is standard. Conversely, let $T$ be a standard tableau of shape $\lambda$. The cells with entries at most $k$ form a diagram, because the entries to the left of a cell and above it are smaller. These diagrams give a chain, and the two maps are inverse to each other.

Now read off the rows of the cells that are added at the steps $1, 2, \dots$ of a chain. The first $k$ letters contain the letter $i$ exactly $\lambda^{(k)}_i$ times. So the condition on ballot sequences says $\lambda^{(k)}_i \geq \lambda^{(k)}_{i+1}$ for all $i$ and $k$. That is the condition that each $\lambda^{(k)}$ is a partition.
:::

We write $f^\lambda$ for the number of standard tableaux of shape $\lambda$, with $f^\emptyset = 1$. By part 3 it is the number of saturated chains from $\emptyset$ to $\lambda$. The cell with the entry $n$ is a corner, so for $\lvert \lambda \rvert = n \geq 1$

$$
f^\lambda = \sum_{\mu} f^\mu , \qquad \text{the sum over all } \mu \text{ that } \lambda \text{ covers.}
$$ {#eq:ptab-recurrence}

@fig:ptab-lattice shows the smallest partitions with their covers.

::: figure fig:ptab-lattice {fig=d6-ptab-lattice width=0.95}
Young's lattice up to the size 5. Each line adds one cell. The interval from $(2)$ to $(3, 2)$ is drawn in color. It has six elements and three saturated chains, each of length 3.
:::

A chain need not start at $\emptyset$. The three chains from $(2)$ to $(3, 2)$ add three cells: one in the first row and two in the second. The order of the steps is free, up to one condition: the cell $(2, 1)$ comes before $(2, 2)$. The cells $(1, 1)$ and $(1, 2)$ play no part in this count. The next section takes them away.

::: check chk:ptab-lattice
1. Find the join and the meet of $(4, 1, 1)$ and $(3, 3)$, and their sizes.
2. Write the chain and the ballot sequence of the tableau $125|34$.
3. How many saturated chains from $(1)$ to $(3, 1)$ are there?
:::
