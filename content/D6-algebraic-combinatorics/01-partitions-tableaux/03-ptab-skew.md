---
title: Skew tableaux
---

The chains from $\mu$ to $\lambda$ see only the cells of $\lambda$ that are not in $\mu$. We give such sets of cells a name and fill them with numbers that may repeat. Then we prove a symmetry of the number of fillings that one does not see at first.

## Skew diagrams

::: definition def:ptab-skew-diagram (Skew diagram, horizontal and vertical strip) {lean="none: Mathlib has YoungDiagram but no skew diagrams"}
Let $\mu \subseteq \lambda$. The **skew diagram** $\lambda/\mu$ is the set of the cells of $\lambda$ that are not in $\mu$, and $\lvert \lambda/\mu \rvert = \lvert \lambda \rvert - \lvert \mu \rvert$ is its size. A skew diagram is a **horizontal strip** if no two of its cells lie in one column. It is a **vertical strip** if no two of its cells lie in one row.
:::

A skew diagram is a set of cells and not a pair of partitions. Different pairs can give the same set: both $(2, 1)/(2)$ and $(1, 1)/(1)$ consist of the cell $(2, 1)$. The diagram of $\lambda$ is the skew diagram $\lambda/\emptyset$; we call it a straight shape. Row $i$ of $\lambda/\mu$ consists of the cells $(i, j)$ with $\mu_i < j \leq \lambda_i$, so it has no gaps. The columns have no gaps either, by reflection.

The strips have a description by inequalities. The skew diagram $\lambda/\mu$ is a horizontal strip if and only if

$$
\lambda_1 \geq \mu_1 \geq \lambda_2 \geq \mu_2 \geq \lambda_3 \geq \cdots .
$$ {#eq:ptab-interlace}

Indeed, columns have no gaps, so two cells in one column give two cells $(i, j)$ and $(i + 1, j)$ of $\lambda/\mu$, and then $\mu_i < j \leq \lambda_{i+1}$. Conversely, if $\mu_i < \lambda_{i+1}$ for some $i$, both cells $(i, \lambda_{i+1})$ and $(i + 1, \lambda_{i+1})$ lie in $\lambda/\mu$. For example, $(4, 2, 1)/(2, 1)$ is a horizontal strip with the cells $(1, 3), (1, 4), (2, 2), (3, 1)$.

## Skew tableaux

::: definition def:ptab-skew-tableau (Skew tableau, weight) {lean="none: Mathlib has SemistandardYoungTableau for straight shapes only"}
Let $\lambda/\mu$ be a skew diagram. A **skew tableau** of shape $\lambda/\mu$ is a filling $T$ of its cells with positive integers that increase weakly along each row and strictly down each column. It is also called a semistandard tableau of this shape. Its weight is the sequence $\alpha = (\alpha_1, \alpha_2, \dots)$ in which $\alpha_i$ is the number of entries equal to $i$. Let $K_{\lambda/\mu, \alpha}$ be the number of skew tableaux of shape $\lambda/\mu$ and weight $\alpha$. A skew tableau is standard if its entries are $1, 2, \dots, \lvert \lambda/\mu \rvert$, each once. The number of standard ones is $f^{\lambda/\mu}$.
:::

A weight is any sequence of integers $\geq 0$ with only finitely many nonzero terms. Zeros may stand between the other terms: a tableau with the entries $1, 1, 3$ has the weight $(2, 0, 1)$, and we leave out the zeros at the end. If the sum of $\alpha$ is not $\lvert \lambda/\mu \rvert$, then $K_{\lambda/\mu, \alpha} = 0$. For $\mu = \emptyset$ these are the [[semistandard-tableau|semistandard tableaux]] of D2 (@def:lgv-semistandard-tableau). If also $\alpha$ is a partition, $K_{\lambda/\emptyset, \alpha}$ is the [[kostka-number|Kostka number]] $K_{\lambda\alpha}$ of A8 (@def:ytab-kostka).

In the text we write a skew tableau by its rows and put a dot for each cell of $\mu$. The skew tableau $\cdot\, 1\, 2 \,|\, 1\, 3$ has the shape $(3, 2)/(1)$ and the weight $(2, 1, 1)$. Its entries at most $1$, at most $2$ and at most $3$ fill up larger and larger diagrams together with $\mu$:

$$ (1) \subseteq (2, 1) \subseteq (3, 1) \subseteq (3, 2) . $$

::: lemma lem:ptab-strips (A tableau as a chain of strips) {lean="none: Mathlib has no skew tableaux"}
Let $\mu \subseteq \lambda$ and $m \geq 0$. The skew tableaux of shape $\lambda/\mu$ with entries at most $m$ are in bijection with the sequences $\mu = \lambda^{(0)} \subseteq \lambda^{(1)} \subseteq \cdots \subseteq \lambda^{(m)} = \lambda$ of partitions in which each $\lambda^{(i)}/\lambda^{(i-1)}$ is a horizontal strip. The cells of this strip are the cells with the entry $i$. So the weight is $\alpha_i = \lvert \lambda^{(i)} \rvert - \lvert \lambda^{(i-1)} \rvert$.
:::

::: proof
Let $T$ be a skew tableau, and let $\lambda^{(i)}$ be $\mu$ together with the cells of entries at most $i$. The entries increase weakly to the right and downward, so $\lambda^{(i)}$ is a diagram. The cells with the entry $i$ lie in different columns, because the columns increase strictly. So they form a horizontal strip. Conversely, let a sequence of strips be given, and write $i$ in the cells of $\lambda^{(i)}/\lambda^{(i-1)}$. A cell to the left of another cell in its row, or above it in its column, enters the sequence at the same step or before. So rows and columns increase weakly. No two equal entries lie in one column, so the columns increase strictly.
:::

For the weight $(1, 1, \dots, 1)$ the strips are single cells, and the lemma says that $f^{\lambda/\mu}$ is the number of saturated chains from $\mu$ to $\lambda$. For $\mu = \emptyset$ this is part 3 of @prop:ptab-chains.

## The order of the weight does not matter

Let us count the skew tableaux of shape $(3, 2)/(1)$ for three weights that differ only in their order.

| Weight | Skew tableaux |
| --- | --- |
| $(2, 1, 1)$ | rows $1\,1$, $2\,3$; rows $1\,2$, $1\,3$; rows $1\,3$, $1\,2$ |
| $(1, 2, 1)$ | rows $1\,2$, $2\,3$; rows $1\,3$, $2\,2$; rows $2\,2$, $1\,3$ |
| $(1, 1, 2)$ | rows $1\,2$, $3\,3$; rows $1\,3$, $2\,3$; rows $2\,3$, $1\,3$ |

The number is 3 each time, although no rule for the tableaux treats the numbers 1, 2 and 3 alike. This is a general fact. It is the reason why the sums over tableaux in Chapter 4 are symmetric in their variables.

::: theorem thm:ptab-bender-knuth (The weight in any order) {lean="none: Mathlib has no skew tableaux and no Bender-Knuth involution"}
Let $\lambda/\mu$ be a skew diagram, and let the weight $\beta$ arise from the weight $\alpha$ by a permutation of its terms, zeros included. Then

$$ K_{\lambda/\mu, \alpha} = K_{\lambda/\mu, \beta} . $$
:::

It is enough to exchange two neighbors $\alpha_i$ and $\alpha_{i+1}$. We look for a map of tableaux that exchanges the number of entries $i$ and the number of entries $i + 1$. To turn each $i$ into $i + 1$ and back would break the columns that hold both. The plan of the proof has four steps:

1. Do not touch the columns that hold both $i$ and $i + 1$, and call the other entries $i$ and $i + 1$ free.
2. Show that the free entries of a row stand side by side.
3. In each row with $a$ free $i$ and $b$ free $i + 1$, write $b$ entries $i$ and then $a$ entries $i + 1$.
4. Check that the result is a skew tableau with the same free cells, so that the map undoes itself.

@fig:ptab-bender-knuth shows one case.

::: figure fig:ptab-bender-knuth {fig=d6-ptab-bender-knuth width=1.0}
The involution for $i = 2$ on a skew tableau of shape $(7, 4, 2)/(2)$. A gray line joins the 2 and the 3 of a column that holds both. The colored cells are free. In row 1 two free 2 and one free 3 become one 2 and two 3. In row 3 one free 2 becomes a 3. The weight $(1, 6, 4)$ becomes $(1, 4, 6)$.
:::

::: proof
Let $T$ be a skew tableau of shape $\lambda/\mu$, and fix $i \geq 1$. Each column holds at most one $i$ and at most one $i + 1$. If it holds both, then $i + 1$ stands directly below $i$, because the column has no gaps and no integer lies between them. In this case we call the two entries tied. An entry $i$ or $i + 1$ that is not tied is free.

*Free entries stand side by side.* The entries $i$ and $i + 1$ of row $r$ form one block. We claim that this block reads from left to right: tied $i$, free $i$, free $i + 1$, tied $i + 1$. Let the $i$ in the cell $(r, j)$ be tied, and let $(r, j')$ with $j' < j$ also hold $i$. Then $(r + 1, j)$ holds $i + 1$. The cell $(r + 1, j')$ lies in $\lambda/\mu$, because $\mu_{r+1} \leq \mu_r < j' < j \leq \lambda_{r+1}$. Its entry is larger than $i$ and at most $i + 1$, so it is $i + 1$, and the $i$ in $(r, j')$ is tied. Now let the $i + 1$ in $(r, j)$ be tied, and let $(r, j')$ with $j' > j$ also hold $i + 1$. Then $(r - 1, j)$ holds $i$. The cell $(r - 1, j')$ lies in $\lambda/\mu$, because $\mu_{r-1} < j < j' \leq \lambda_r \leq \lambda_{r-1}$. Its entry is smaller than $i + 1$ and at least $i$, so it is $i$, and the $i + 1$ in $(r, j')$ is tied. This proves the claim.

*The map.* In each row, let $a$ be the number of free $i$ and $b$ the number of free $i + 1$. In the $a + b$ free cells of the row write $b$ entries $i$ and to the right of them $a$ entries $i + 1$. All other entries stay. Call the result $T^*$.

*$T^*$ is a skew tableau.* By the claim, the rows of $T^*$ increase weakly. A column of $T$ with a free entry has exactly one entry from $\{i, i + 1\}$. All entries above it are smaller than $i$, and all entries below it are larger than $i + 1$. So the column stays strict when this entry changes between $i$ and $i + 1$. The columns without free entries do not change.

*The map undoes itself.* A column of $T^*$ holds both $i$ and $i + 1$ exactly when the same column of $T$ does. So $T^*$ has the same free cells as $T$. In each row of $T^*$ there are $b$ free $i$ and $a$ free $i + 1$. The map writes $a$ entries $i$ and $b$ entries $i + 1$ again, so $(T^*)^* = T$.

*The weight.* Let $p$ be the number of columns that hold both $i$ and $i + 1$. Let $A$ be the number of all free $i$ in $T$, and $B$ the number of all free $i + 1$. Then $\alpha_i = p + A$ and $\alpha_{i+1} = p + B$. The weight of $T^*$ has $p + B$ at place $i$ and $p + A$ at place $i + 1$, and nothing else changes. So $T \mapsto T^*$ is a bijection between the skew tableaux of weight $\alpha$ and those of the weight with $\alpha_i$ and $\alpha_{i+1}$ exchanged.

*Any permutation.* Choose $N$ such that $\alpha_i = \beta_i = 0$ for all $i > N$. The first $N$ terms of $\alpha$ and of $\beta$ are the same numbers in another order, since the nonzero terms agree with their multiplicities. A finite list can be brought into any order by exchanges of neighbors. Each exchange keeps the number of skew tableaux.
:::

The map $T \mapsto T^*$ is the **Bender-Knuth involution** for $i$. It is an [[involution]] on all skew tableaux of a shape, not a [[sign-reversing-involution|sign-reversing]] one as in D2. Its fixed points are the tableaux with $a = b$ in every row.

::: example ex:ptab-bk-two-rows (Two rows with free entries) {lean="none: a worked example"}
Take the tableau of @fig:ptab-bender-knuth, with $i = 2$ and the rows

$$ \cdot\, \cdot\, 2\, 2\, 2\, 2\, 3 , \qquad 1\, 2\, 3\, 3 , \qquad 2\, 3 . $$

The columns 2, 3 and 4 hold both a 2 and a 3. In row 1 the first two entries 2 are tied, so two free 2 and one free 3 remain, in the columns 5, 6 and 7. Row 2 has no free entries: its 2 is tied to the 3 below it, and its entries 3 are tied to the 2 above them. Row 3 has one free 2 in column 1. The involution gives the rows

$$ \cdot\, \cdot\, 2\, 2\, 2\, 3\, 3 , \qquad 1\, 2\, 3\, 3 , \qquad 3\, 3 . $$

Column 1 now holds 1 and 3. A second step brings the first tableau back.
:::

For straight shapes and partitions $\alpha$ the theorem also follows from A8: by [[young-rule|Young's rule]] the numbers $K_{\lambda\alpha}$ are multiplicities in a permutation module, and the module does not depend on the order of the parts. The proof above needs no module and holds for skew shapes.

The involutions for $i$ and for $j$ commute if $\lvert i - j \rvert \geq 2$. For $i$ and $i + 1$ they do not satisfy the relation $(1\ 2)(2\ 3)(1\ 2) = (2\ 3)(1\ 2)(2\ 3)$ of the transpositions in $S_3$: the tableau with the rows $1\,2$ and $3$ shows this for $i = 1$. So they do not give an action of a symmetric group on tableaux. The theorem needs only the numbers, so this does no harm.

::: check chk:ptab-skew
1. Which of the skew diagrams $(4, 2)/(2)$, $(3, 3)/(2)$ and $(3, 2, 1)/(2, 1)$ are horizontal strips? Which are vertical strips?
2. Apply the Bender-Knuth involution for $i = 1$ to the tableau with the rows $1\,1\,1\,2$ and $2\,3$.
3. Why is $K_{\lambda/\mu, (0, 2, 1)} = K_{\lambda/\mu, (2, 1)}$ for each skew diagram $\lambda/\mu$?
:::
