---
title: The transfer matrix method
---

Many counting problems become counts of walks once you choose the right graph. The objects are built one step at a time, and a small amount of memory, the state, decides which steps may come next. This section sets up the graph, proves the counting theorem for it, and works three examples.

## Weighted graphs and their matrices

We allow the edges to have a direction and a weight. A weighted directed graph has a finite set of vertices $1, \dots, m$, which we call states, and a finite set of edges. Each edge goes from a state $i$ to a state $j$, where $j = i$ is allowed, and two edges may join the same states. Each edge $e$ has a weight $w(e)$, a number or a polynomial. A walk of length $n$ is a list of $n$ edges in which each edge starts where the one before it ends. Its weight is the product of the weights of its edges, and a walk of length 0 at one state has the weight 1.

::: definition def:tfm-transfer-matrix (Transfer matrix)
The **transfer matrix** of a weighted directed graph with the states $1, \dots, m$ is the $m \times m$ matrix $A$ whose entry $a_{ij}$ is the sum of the weights of the edges from $i$ to $j$.
:::

::: lean def:tfm-transfer-matrix
:::

When each weight is 1, $a_{ij}$ is the number of edges from $i$ to $j$. For a graph of A1 each edge is two directed edges, one each way, and the transfer matrix is the adjacency matrix.

::: theorem thm:tfm-transfer (The transfer matrix theorem)
Let $A$ be the transfer matrix of a weighted directed graph, let $W_{ij}(n)$ be the sum of the weights of the walks of length $n$ from $i$ to $j$, and let $Q(x) = \det(I - xA)$. Then $W_{ij}(n) = (A^n)_{ij}$, so
$$ \sum_{n \ge 0} W_{ij}(n) x^n = \frac{(-1)^{i+j} \det (I - xA)_{(j,i)}}{Q(x)} , $$
and the sum of the weights of the closed walks of length $n \ge 1$ with a marked start has the generating function $-x Q'(x)/Q(x)$.
:::

::: proof
The first claim is proved as @thm:walks, by induction on $n$. A walk of length $n + 1$ from $i$ to $j$ is a walk of length $n$ from $i$ to some $l$ and an edge from $l$ to $j$. Its weight is the product of their weights. For a fixed $l$ the sum of these weights is $W_{il}(n) \, a_{lj}$, by the distributive law, so $W_{ij}(n + 1) = \sum_l W_{il}(n) a_{lj}$, the entry $(i, j)$ of $A^n A$. The rest is @prop:tfm-cramer-entries and @thm:tfm-cycle-trace.
:::

::: lean thm:tfm-transfer
:::

The **transfer matrix method** counts a set of objects in three steps. First choose the states, so that each object of size $n$ is a walk of length $n$ in a graph of states, and each walk is one object. Then write the transfer matrix, with a weight that records any other parameter. Last, read the generating function from @thm:tfm-transfer. Often the objects are the walks that start in a set $S$ of states and end in a set $T$. Then the generating function is the sum of the entries $(i, j)$ of $(I - xA)^{-1}$ with $i \in S$ and $j \in T$. This is $\mathbf{u}^{\mathsf T} (I - xA)^{-1} \mathbf{v}$, where the vectors $\mathbf{u}$ and $\mathbf{v}$ of zeros and ones mark $S$ and $T$.

## Words with no two adjacent ones

Let $a_n$ be the number of words of length $n$ in the letters 0 and 1 in which no two ones are adjacent. D1 found $a_n = F_{n+2}$ by a recurrence (@exr:rec-no-adjacent-ones). Here is the same count by a transfer matrix. The state of a word is its last letter. After a 0 you may write either letter, and after a 1 only a 0. @fig:tfm-state-graph draws the graph and its matrix.

::: figure fig:tfm-state-graph {fig=d2-tfm-state-graph width=0.8}
The states of the words with no two adjacent ones are the last letters 0 and 1. The coloured edges are the steps that write a 1. The transfer matrix has the rows $(1, 1)$ and $(1, 0)$, and the word 01001 is the walk $0, 1, 0, 0, 1$ through the states.
:::

A word of length $n \ge 1$ is its first letter followed by a walk of length $n - 1$ that starts in that state, so with $\mathbf{u} = (1, 1)$,
$$ \sum_{n \ge 1} a_n x^n = x \, \mathbf{u}^{\mathsf T} (I - xA)^{-1} \mathbf{u} = \frac{x \bigl(1 + x + x + (1 - x)\bigr)}{1 - x - x^2} = \frac{2x + x^2}{1 - x - x^2} . $$
The coefficients are $2, 3, 5, 8, \dots$, and the inverse of the matrix is the one we found in @sec:tfm-walks.

## Colourings of a path and a cycle

A proper colouring of a graph with $q$ colours gives each vertex a colour so that the two ends of each edge have different colours. For a path $v_1, \dots, v_n$, the colours $c_1, c_2, \dots, c_n$ form a walk of length $n - 1$ in the graph $K_q$ of the colours, in which two colours are joined when they differ. So the transfer matrix is $A = J - I$, where $J$ is the $q \times q$ matrix of ones. The number of colourings of the path is the sum of the entries of $A^{n-1}$, which is $q (q - 1)^{n-1}$, since each row of $A$ has the sum $q - 1$.

A cycle $C_n$ with $n \ge 3$ adds the edge $v_n v_1$. Now the colours form a closed walk of length $n$ with a marked start, the colour of $v_1$. @fig:tfm-cycle-colourings draws one such colouring and its walk.

::: figure fig:tfm-cycle-colourings {fig=d2-tfm-cycle-colourings width=0.9}
Left: a proper colouring of the cycle $C_5$ with three colours, starting at the marked vertex $v_1$. Right: the same colouring as a closed walk of length 5 in the triangle of the three colours. Each of the 30 colourings is one such walk.
:::

By @thm:tfm-transfer the number of colourings is $\operatorname{tr}(A^n)$, and we find it from $Q(x) = \det(I - x(J - I))$. The matrix $J$ has the eigenvalue $q$ once, on the vector of ones, and 0 on the vectors whose entries add up to 0, a space of dimension $q - 1$. So $A = J - I$ has the eigenvalues $q - 1$ once and $-1$ with multiplicity $q - 1$, and
$$ Q(x) = \bigl(1 - (q - 1)x\bigr)(1 + x)^{q-1} , \qquad \frac{-x Q'(x)}{Q(x)} = \frac{(q - 1)x}{1 - (q - 1)x} - \frac{(q - 1)x}{1 + x} . $$
The coefficient of $x^n$ gives the number of proper colourings of $C_n$:
$$ \operatorname{tr}(A^n) = (q - 1)^n + (-1)^n (q - 1) . $$ {#eq:tfm-cycle-colourings}
For $q = 3$ and $n = 5$ this is $32 - 2 = 30$. A path and a cycle differ by one edge, and the term $(-1)^n (q - 1)$ is the correction for the closing edge.

## Words with runs of odd length

A run of a word is a maximal block of equal letters, so 0001101 has the runs 000, 11, 0 and 1. How many words of length $n$ in 0 and 1 have only runs of odd length? Here the last letter is not enough memory: after 00 you must write another 0. So the state is the last letter together with the parity of the length of the last run. This gives four states, $(0, \text{odd})$, $(0, \text{even})$, $(1, \text{odd})$ and $(1, \text{even})$. From $(0, \text{odd})$ you may go to $(0, \text{even})$ by a 0 or to $(1, \text{odd})$ by a 1, and from $(0, \text{even})$ only to $(0, \text{odd})$ by a 0. The states with 1 behave in the same way.

A word starts in a state with an odd run of length 1 and must end in such a state. With the order of the states above, the vectors that mark the start and the end are both $\mathbf{u} = (1, 0, 1, 0)$, and @alg:tfm-faddeev gives $\det(I - xA) = 1 - 3x^2 + x^4$. The generating function is
$$ x \, \mathbf{u}^{\mathsf T} (I - xA)^{-1} \mathbf{u} = \frac{2x (1 + x - x^2)}{(1 - x - x^2)(1 + x - x^2)} = \frac{2x}{1 - x - x^2} , $$
so the number is $2 F_n$. The determinant has a factor that cancels. This is common, and a smaller graph of states would give the reduced form directly. Here the reason is a bijection. A word with odd runs is given by its first letter and the list of the lengths of its runs, a list of odd numbers with the sum $n$. Let $b_n$ be the number of such lists. Those with the last entry 1 are $b_{n-1}$, and those with a last entry of at least 3 become the lists for $n - 2$ when you subtract 2 from it. So $b_n = b_{n-1} + b_{n-2}$ with $b_1 = b_2 = 1$, and $b_n = F_n$.

::: check chk:tfm-method
1. Write the transfer matrix of the words in 0, 1 and 2 in which no two adjacent letters are equal, and count those of length 4.
2. How many proper colourings with 4 colours does the cycle $C_6$ have?
3. List the 6 words of length 4 with only runs of odd length.
:::
