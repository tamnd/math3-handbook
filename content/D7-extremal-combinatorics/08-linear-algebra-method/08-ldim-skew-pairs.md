---
title: Skew pairs of sets
---

## A weaker condition

Let $A_1, \dots, A_m$ be sets of size $a$ and $B_1, \dots, B_m$ sets of size $b$. D4 proves with a random order (@thm:fmm-set-pairs) that $m \le \binom{a+b}{a}$ if $A_i \cap B_j = \emptyset$ holds exactly for $i = j$. That proof needs $A_i \cap B_j \ne \emptyset$ for all $i \ne j$. In many uses the pairs come in an order, and we know this only for $i < j$. Does the bound survive?

The random order does not help here, but linear algebra does. The next theorem is the **skew set-pairs theorem**. It follows from work of Lovász [@lovasz1977], and Frankl proved it in this form [@frankl1982].

::: theorem thm:ldim-skew-bollobas (Skew pairs of sets)
Let $a, b \ge 0$, and let $A_1, \dots, A_m$ and $B_1, \dots, B_m$ be finite sets with $\lvert A_i \rvert = a$ and $\lvert B_i \rvert = b$ for all $i$. Suppose that $A_i \cap B_i = \emptyset$ for all $i$, and that $A_i \cap B_j \ne \emptyset$ for all $i < j$. Then $m \le \binom{a+b}{a}$.
:::

Nothing is assumed about $A_i \cap B_j$ for $i > j$. The bound is attained: take all $a$-subsets $A_i$ of $[a + b]$ and their complements $B_i$.

The proof gives a vector $w_x \in \mathbb{R}^{a+b}$ to each element $x$, and it puts the vectors of $A_i$ and $B_j$ together into a square matrix. If $A_i$ and $B_j$ have a common element, then two rows are equal and the determinant is 0. If they are disjoint, we want a nonzero determinant. So we need vectors such that every $a + b$ of them are independent.

::: lemma lem:ldim-general-position (Vectors in general position)
Let $r \ge 1$, and let $t_1, \dots, t_N$ be different real numbers. The vectors $w_i = (1, t_i, t_i^2, \dots, t_i^{r-1}) \in \mathbb{R}^r$ have the property that every $r$ of them with different indices are linearly independent.
:::

::: proof
Write $r$ of the vectors as the rows of a square matrix. If its columns are dependent, there are numbers $c_0, \dots, c_{r-1}$, not all 0, with $c_0 + c_1 t + \dots + c_{r-1} t^{r-1} = 0$ for $r$ different values of $t$. But a nonzero polynomial of degree at most $r - 1$ has at most $r - 1$ roots. So the columns are independent, the matrix has rank $r$, and by @thm:row-rank-column-rank the rows are independent too.
:::

::: proof {of=thm:ldim-skew-bollobas}
If $a = 0$, then all $A_i$ are empty, and $A_i \cap B_j \ne \emptyset$ never holds. So $m \le 1 = \binom{b}{0}$. The case $b = 0$ is the same. Let $a, b \ge 1$ and $r = a + b$.

*The matrices.* Give the elements of the union of all the sets different real numbers. By @lem:ldim-general-position this gives a vector $w_x \in \mathbb{R}^r$ for each element $x$, such that every $r$ vectors of different elements are independent. Fix an order of the elements. Let $P_i$ be the $a \times r$ matrix with the rows $w_x$ for $x \in A_i$, and $Q_j$ the $b \times r$ matrix with the rows $w_x$ for $x \in B_j$. Let $D_{ij}$ be the determinant of the $r \times r$ matrix with $P_i$ on top of $Q_j$.

If $A_i \cap B_j \ne \emptyset$, two rows are equal and $D_{ij} = 0$. If $A_i \cap B_j = \emptyset$, the rows belong to $r$ different elements, so they are independent and $D_{ij} \ne 0$. So $D_{ii} \ne 0$ for all $i$, and $D_{ij} = 0$ for $i < j$. The $m \times m$ matrix $D = (D_{ij})$ is triangular without zeros on the diagonal. By @prop:triangular-det its determinant is not 0, and its rank is $m$.

*The rank is small.* By @thm:det-formula, $D_{ij}$ is a sum over all permutations $\sigma$ of $[r]$. Group the terms by the set $I = \{ \sigma(1), \dots, \sigma(a) \}$ of the columns that the first $a$ rows use. For a fixed $I$, a permutation $\sigma$ consists of a bijection from the first $a$ rows to $I$ and a bijection from the last $b$ rows to $[r] \setminus I$. Its sign is a sign $\varepsilon_I$ that depends only on $I$, times the signs of the two bijections, where the columns are taken in increasing order. So the terms with the set $I$ add up to $\varepsilon_I$ times the product of two smaller determinants:

$$ D_{ij} = \sum_{I} \varepsilon_I \, \det P_i[I] \, \det Q_j\bigl[ [r] \setminus I \bigr] . $$ {#eq:ldim-laplace}

Here $I$ runs over the $a$-subsets of $[r]$, and $P_i[I]$ is the square matrix of the columns of $P_i$ with index in $I$. Now define two vectors with a coordinate for each $a$-subset $I$ of $[r]$: $u_i$ has the entries $\varepsilon_I \det P_i[I]$, and $z_j$ has the entries $\det Q_j[[r] \setminus I]$. Then $D_{ij} = u_i \cdot z_j$. So $D$ is the product of an $m \times \binom{r}{a}$ matrix and a $\binom{r}{a} \times m$ matrix, and its rank is at most $\binom{r}{a}$. We get $m \le \binom{a+b}{a}$.
:::

The formula @eq:ldim-laplace is the Laplace expansion of a determinant along its first $a$ rows. For $a = 1$ it is the usual expansion along the first row. Its sign is $\varepsilon_I = (-1)^{\sum_{i \in I} i - a(a+1)/2}$, but the proof does not need this.

::: example ex:ldim-skew-small (The case $a = b = 1$)
Let $A_i = \{x_i\}$ and $B_i = \{y_i\}$. The rule says $x_i \ne y_i$, and $x_i = y_j$ for $i < j$. The bound is 2, and $A_1 = \{1\}, B_1 = \{2\}, A_2 = \{2\}, B_2 = \{1\}$ attains it. For three pairs we would need $x_1 = y_2 = y_3$ and $x_2 = y_3$, so $x_2 = y_2$, a contradiction. In the proof, $w_x = (1, t_x)$ and $D_{ij} = t_{y_j} - t_{x_i}$. This is a product of the vectors $u_i = (1, -t_{x_i})$ and $z_j = (t_{y_j}, 1)$ in the plane.
:::

::: pitfall pit:ldim-skew-sizes (Constant sizes)
The theorem in D4 has a stronger form with a sum of $1 / \binom{\lvert A_i \rvert + \lvert B_i \rvert}{\lvert A_i \rvert}$, for sets of any sizes (@eq:fmm-lym). For skew pairs this sum can be larger than 1. Take $A_1 = \{1\}$, $B_1 = \emptyset$, $A_2 = \emptyset$, $B_2 = \{1\}$. The two disjoint pairs are fine, and $A_1 \cap B_2 \ne \emptyset$, but the sum is $1 + 1 = 2$. So the sizes must be constant here.
:::

## Weakly saturated graphs

Let $r \ge 3$, and start with a graph $G$ on $n$ vertices. An allowed step adds a missing edge if this edge completes a copy of $K_r$, so that the new graph has a $K_r$ with this edge that was not there before. If some order of allowed steps leads to $K_n$, then $G$ is called *weakly $K_r$-saturated*. A graph with this property is a **weakly saturated graph**. How few edges can it have? The name and the question are from Bollobás [@bollobas1968].

For $r = 3$ a step joins two vertices with a common neighbor. Then $G$ must be connected, and each connected graph works (@exr:ldim-weak-triangles). So the least number of edges is $n - 1$, attained by the trees.

::: corollary cor:ldim-weak-saturation (Weak saturation)
Let $n \ge r \ge 3$. The least number of edges of a weakly $K_r$-saturated graph with $n$ vertices is $\binom{n}{2} - \binom{n-r+2}{2}$.
:::

::: proof
*Lower bound.* Let $G$ be weakly $K_r$-saturated with the vertex set $V$. Let $e_1, \dots, e_m$ be the missing edges in the order in which they are added. When $e_i$ is added, it completes a copy of $K_r$. Let $K^i \subseteq V$ be the vertex set of this copy, so $\lvert K^i \rvert = r$ and $e_i \subseteq K^i$. Put

$$ A_i = e_i, \qquad B_i = V \setminus K^i . $$

Then $\lvert A_i \rvert = 2$, $\lvert B_i \rvert = n - r$ and $A_i \cap B_i = \emptyset$. For $j > i$ the edge $e_j$ is not yet there when $e_i$ is added. So $e_j$ is not an edge of the copy on $K^i$, and $e_j \not\subseteq K^i$. So $A_j \cap B_i \ne \emptyset$ for all $j > i$.

This is the condition of @thm:ldim-skew-bollobas for the pairs in the reversed order $m, m - 1, \dots, 1$. So $m \le \binom{2 + n - r}{2}$, and $G$ has at least $\binom n2 - \binom{n-r+2}{2}$ edges.

*A graph with this number.* Choose a set $C$ of $r - 2$ vertices, and let $G$ have all edges with at least one end in $C$. The missing edges are the pairs in $V \setminus C$, and there are $\binom{n-r+2}{2}$ of them. Each missing edge $xy$ completes a $K_r$ on $C \cup \{x, y\}$ at once. So $G$ is weakly $K_r$-saturated.
:::

The graph of this proof is not the only one with the least number of edges. @fig:ldim-weak-saturation shows another one for $r = 4$ and $n = 6$.

::: figure fig:ldim-weak-saturation {fig=d7-ldim-weak-saturation width=1}
A smallest weakly $K_4$-saturated graph on 6 vertices, different from the one in the proof. Left: two vertices $i$ and $j$ are joined if $\lvert i - j \rvert \le 2$. There are 9 edges and 6 missing pairs. Right: the missing edges in an order of allowed steps, with a number for each step. For example, step 1 adds $14$ and completes the copy of $K_4$ on $1, 2, 3, 4$.
:::

::: example ex:ldim-weak-k4 (Copies of $K_4$)
For $r = 4$ the least number of edges is $\binom n2 - \binom{n-2}{2} = 2n - 3$. For $n = 4, 5, 6, 7$ this is $5, 7, 9, 11$. For $n = 4$ it is $K_4$ without one edge. In @fig:ldim-weak-saturation the order is $14, 25, 36$, then $15, 26$, and then $16$. The step $15$ uses the copy on $1, 3, 4, 5$, which has the new edge $14$. The number $2n - 3$ is also the number of bars that make a frame with $n$ joints in the plane rigid. This is not an accident: Kalai proved the corollary with rigid frames [@kalai1984].
:::

How would you prove the lower bound without the theorem? For $r = 3$ an invariant works: the number of components does not change in a step. For larger $r$ no equally short invariant is known to us. The determinants keep track of all steps at once.

::: check chk:ldim-skew-pairs
1. Which values of $a$ and $b$ and which bound do we get for $r = 5$ and $n = 8$ in @cor:ldim-weak-saturation?
2. In the proof of @thm:ldim-skew-bollobas, where do we use $A_i \cap B_i = \emptyset$?
3. Is the cycle with 5 vertices weakly $K_3$-saturated? Is it smallest?
:::
