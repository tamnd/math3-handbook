---
title: Vectors for sets
---

## Oddtown

For a set $S \subseteq [n]$ and a field $F$, the *incidence vector* $v_S \in F^n$ has the entry 1 at the places $i \in S$ and the entry 0 at the other places. Write $x \cdot y = x_1 y_1 + \dots + x_n y_n$ for the scalar product on $F^n$. Then

$$ v_S \cdot v_T = \lvert S \cap T \rvert \quad \text{and} \quad v_S \cdot v_S = \lvert S \rvert, $$ {#eq:ldim-product}

where the integers on the right are read in $F$. For $F = \mathbb{F}_2$ they are read modulo 2.

A town in which each club has an odd number of members and each two different clubs have an even number of common members is called an **Oddtown**.

::: theorem thm:ldim-oddtown (Oddtown)
Let $S_1, \dots, S_m$ be subsets of $[n]$. Suppose that each $\lvert S_i \rvert$ is odd and that $\lvert S_i \cap S_j \rvert$ is even for all $i \ne j$. Then $m \le n$.
:::

::: proof
Let $v_i \in \mathbb{F}_2^n$ be the incidence vector of $S_i$. By @eq:ldim-product we have $v_i \cdot v_i = 1$, and $v_i \cdot v_j = 0$ for $i \ne j$. Suppose that $c_1 v_1 + \dots + c_m v_m = 0$ with $c_i \in \mathbb{F}_2$. Take the scalar product of both sides with $v_j$. All terms but one vanish, and we get $c_j = 0$. This holds for each $j$, so $v_1, \dots, v_m$ are linearly independent. By @thm:exchange a space of dimension $n$ has at most $n$ independent vectors, so $m \le n$.
:::

The sets need not be called different in the theorem: if $S_i = S_j$ for $i \ne j$, then $\lvert S_i \cap S_j \rvert = \lvert S_i \rvert$ is odd. The bound is attained for each $n$ by the sets $\{1\}, \dots, \{n\}$. For even $n$ it is also attained by the $n$ sets with $n - 1$ elements, as in @fig:ldim-opening. In A1 it is an exercise (@exr:oddtown), taken from the notes of Babai and Frankl [@babai1992]. Here it is the model for the whole chapter: the rule makes the matrix of all products a diagonal matrix without zeros on the diagonal.

## Eventown

If all sizes are even too, the vectors can be dependent, and the bound $n$ fails. The scalar product still helps, in another way.

::: theorem thm:ldim-eventown (Eventown)
Let $\mathcal{F}$ be a family of different subsets of $[n]$ such that $\lvert S \rvert$ is even for each $S \in \mathcal{F}$, and $\lvert S \cap T \rvert$ is even for all $S, T \in \mathcal{F}$. Then $\lvert \mathcal{F} \rvert \le 2^{\lfloor n/2 \rfloor}$, and this bound is attained for each $n \ge 1$.
:::

::: proof
Let $U$ be the subspace of $\mathbb{F}_2^n$ that the vectors $v_S$ with $S \in \mathcal{F}$ span, and let $d$ be its dimension. The product of every two of these vectors is 0. The product is linear in each factor, so $x \cdot y = 0$ for all $x, y \in U$.

Let $U^{\perp}$ be the set of all $y \in \mathbb{F}_2^n$ with $x \cdot y = 0$ for all $x \in U$. It is the set of solutions of the $d$ equations $b_i \cdot y = 0$ for a basis $b_1, \dots, b_d$ of $U$. The matrix with the rows $b_i$ has rank $d$, so by @thm:rank-nullity-maps the space $U^{\perp}$ has dimension $n - d$. Now $U \subseteq U^{\perp}$, so $d \le n - d$ and $d \le \lfloor n/2 \rfloor$. The space $U$ has $2^d$ elements, and different sets have different vectors. So $\lvert \mathcal{F} \rvert \le 2^{\lfloor n/2 \rfloor}$.

For the last claim take the couples $\{1, 2\}, \{3, 4\}, \dots$, which are $\lfloor n/2 \rfloor$ disjoint pairs in $[n]$. The unions of couples, with the empty union, are $2^{\lfloor n/2 \rfloor}$ sets with even sizes and even intersections.
:::

Over $\mathbb{R}$ a subspace and its orthogonal complement have only the zero vector in common. Over $\mathbb{F}_2$ a subspace can lie inside $U^{\perp}$, as in this proof. Such subspaces are the self-orthogonal codes of coding theory.

::: pitfall pit:ldim-empty (The empty club)
The empty set has even size, so it counts in @thm:ldim-eventown. If a club must have a member, then the bound is $2^{\lfloor n/2 \rfloor} - 1$. For $n = 1$ the family contains only the empty set, and the theorem gives the right value $2^0 = 1$. In @thm:ldim-oddtown the empty set never occurs, since 0 is not odd.
:::

## The same number of common members

The next rule fixes the number of common members of two clubs, and it says nothing about the sizes. Parity is now no help. We work over $\mathbb{R}$ and use that a sum of squares is never negative.

::: theorem thm:ldim-fisher (Nonuniform Fisher inequality)
Let $n \ge 1$ and $\lambda \ge 1$, and let $S_1, \dots, S_m$ be different subsets of $[n]$ with $\lvert S_i \cap S_j \rvert = \lambda$ for all $i \ne j$. Then $m \le n$.
:::

This is the **nonuniform Fisher inequality**. Fisher proved it for block designs, where all sets have the same size [@fisher1940]. Majumdar proved it for sets of any sizes [@majumdar1953].

::: proof
For $m = 1$ there is nothing to prove, so let $m \ge 2$. Each $S_i$ contains the intersection with another set, so $\lvert S_i \rvert \ge \lambda$.

Suppose first that one set has exactly $\lambda$ elements, say $\lvert S_1 \rvert = \lambda$. Then $S_1 \subseteq S_i$ for each $i$. For $i \ge 2$ let $R_i = S_i \setminus S_1$. This set is not empty, since $S_i \ne S_1$. For $2 \le i < j$ the sets $S_i$ and $S_j$ have only the $\lambda$ elements of $S_1$ in common, so $R_i$ and $R_j$ are disjoint. So the $m - 1$ sets $R_i$ need $m - 1$ different elements outside $S_1$, and $m - 1 \le n - \lambda \le n - 1$.

Now suppose that $\lvert S_i \rvert > \lambda$ for all $i$. Let $v_i \in \mathbb{R}^n$ be the incidence vector of $S_i$, and let $d_i = \lvert S_i \rvert - \lambda > 0$. Suppose that $c_1 v_1 + \dots + c_m v_m = 0$ for real numbers $c_i$. By @eq:ldim-product,

$$ 0 = \Bigl( \sum_i c_i v_i \Bigr) \cdot \Bigl( \sum_i c_i v_i \Bigr) = \lambda \sum_{i \ne j} c_i c_j + \sum_i \lvert S_i \rvert c_i^2 = \lambda \Bigl( \sum_i c_i \Bigr)^2 + \sum_i d_i c_i^2 . $$ {#eq:ldim-fisher}

Both terms on the right are at least 0. So both are 0, and since all $d_i$ are positive, all $c_i$ are 0. The vectors are independent, and $m \le n$.
:::

The proof shows that the matrix $\lambda J + D$ is positive definite. Here $J$ is the matrix with all entries 1, and $D$ is the diagonal matrix of the numbers $d_i$. @fig:ldim-fisher shows a family with $m = n = 5$ and $\lambda = 1$.

::: figure fig:ldim-fisher {fig=d7-ldim-fisher width=1}
Left: five sets in $[5]$, one large set $\{1, 2, 3, 4\}$ and four pairs $\{i, 5\}$. Every two of them have exactly one common element. Middle: the table $A$ with a row for each set. Right: the product $A A^{\mathsf T}$. The sizes $4, 2, 2, 2, 2$ are on the diagonal, and all other entries are 1. So $A A^{\mathsf T} = J + D$ with $D = \operatorname{diag}(3, 1, 1, 1, 1)$, and its determinant is 16.
:::

::: example ex:ldim-near-pencil (Why $\lambda = 0$ is different)
The family of @fig:ldim-fisher exists for each $n \ge 3$: take $[n - 1]$ and the pairs $\{i, n\}$ for $i < n$. These are $n$ sets with $\lambda = 1$, so the bound is attained. For $\lambda = 0$ the sets are disjoint. Then the empty set can be added to $\{1\}, \dots, \{n\}$, and we have $n + 1$ sets. The proof fails at the first case: a set with $\lambda = 0$ elements is the empty set, and the disjoint sets $R_i$ can fill all $n$ elements.
:::

The determinant in the figure comes from @eq:ldim-fisher in another form. For positive $d_i$ we have $\det(\lambda J + D) = d_1 \cdots d_m \bigl( 1 + \lambda \sum_i 1/d_i \bigr)$. For the figure this is $3 \cdot \bigl( 1 + \frac13 + 4 \bigr) = 16$.

The theorem has a geometric form, which you will prove in @exr:ldim-lines. Take $n$ points of the plane, not all on one line, and all lines through at least two of them. Then there are at least $n$ lines. The proof turns the roles around: the sets are the points, and the elements are the lines.

::: check chk:ldim-oddtown
1. Where does the proof of @thm:ldim-oddtown use that the sizes are odd?
2. How many different clubs with even sizes and even intersections can 9 people have?
3. Seven sets in $[7]$ have the sizes $4, 4, 4, 4, 4, 4, 4$, and every two have 2 common elements. What is the determinant of $A A^{\mathsf T}$?
:::
