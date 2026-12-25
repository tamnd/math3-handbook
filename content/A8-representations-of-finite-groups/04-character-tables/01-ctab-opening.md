---
title: The table of S4
---

## The table of a group

Let $G$ be a finite group with the conjugacy classes $C_1, \dots, C_r$, and choose $g_i \in C_i$. By @thm:chor-basis, $G$ has exactly $r$ irreducible characters $\chi_1, \dots, \chi_r$. A character is constant on each class, so its values at $g_1, \dots, g_r$ hold all of it.

::: definition def:ctab-table (Character table)
The **character table** of $G$ is the $r \times r$ matrix $X$ with the entries $X_{ij} = \chi_i(g_j)$. Its rows are the irreducible characters and its columns are the classes. We take $\chi_1 = 1$ and $C_1 = \{1\}$, so the first row is all $1$ and the first column holds the degrees. The class sizes are written above or under the columns.
:::

::: lean def:ctab-table
:::

The table depends on the order of the rows and of the columns, and on nothing else. Each row is a function on the classes, and the choice of $g_i$ in $C_i$ does not change it. Two tables are the same when a permutation of the rows and a permutation of the columns turn one into the other, and the column permutation keeps the class sizes.

## The classes of S4

Two permutations are conjugate in $S_n$ exactly when they have the same cycle type (@thm:alt-conjugacy). So $S_4$ has five classes, one for each partition of $4$. @prop:alt-class-size gives their sizes.

| cycle type | $1^4$ | $2\,1^2$ | $2^2$ | $3\,1$ | $4$ |
|---|---|---|---|---|---|
| element | $1$ | $(1\ 2)$ | $(1\ 2)(3\ 4)$ | $(1\ 2\ 3)$ | $(1\ 2\ 3\ 4)$ |
| class size | $1$ | $6$ | $3$ | $8$ | $6$ |

The sizes add up to $24$. So $S_4$ has five irreducible characters, and by @cor:chor-sum-squares the squares of their degrees add up to $24$.

## The table row by row

We find the rows without a list of representations, from three sources: characters we can write down, the test $\langle \chi, \chi \rangle = 1$ of @thm:chor-irreducibility, and the regular character.

The first two rows are the linear characters $1$ and $\operatorname{sgn}$. For the third, let $\pi$ count the fixed points of a permutation on $\{1, 2, 3, 4\}$. On the five classes, $\pi$ takes the values $4, 2, 0, 1, 0$. Then $\chi_3 = \pi - 1$ takes the values $3, 1, -1, 0, -1$, and
$$ \langle \chi_3, \chi_3 \rangle = \frac{1}{24}\left(9 + 6 \cdot 1 + 3 \cdot 1 + 8 \cdot 0 + 6 \cdot 1\right) = 1 . $$
So $\chi_3$ is irreducible. The product $\chi_3' = \operatorname{sgn} \cdot \chi_3$ is the character of the tensor product with the sign, by @prop:chor-constructions. It takes the values $3, -1, -1, 0, 1$. Its norm is $1$ by the same sum, and it differs from $\chi_3$, so it is a fourth irreducible character.

The degrees so far are $1, 1, 3, 3$, and $1 + 1 + 9 + 9 = 20$. The fifth character $\chi_2$ has the degree $d$ with $d^2 = 24 - 20 = 4$, so $d = 2$. For its values we use the regular character. By @cor:chor-regular, $\sum_\chi \chi(1)\chi(g) = 0$ for every $g \ne 1$. Solved for the missing term, this reads
$$ \chi_2(g) = -\tfrac{1}{2}\left(1 + \operatorname{sgn}(g) + 3\chi_3(g) + 3\chi_3'(g)\right) \qquad (g \ne 1) . $$
At $(1\ 2)$ this gives $-\frac{1}{2}(1 - 1 + 3 - 3) = 0$. At $(1\ 2)(3\ 4)$ it gives $-\frac{1}{2}(1 + 1 - 3 - 3) = 2$. At $(1\ 2\ 3)$ it gives $-\frac{1}{2}(1 + 1) = -1$, and at $(1\ 2\ 3\ 4)$ it gives $-\frac{1}{2}(1 - 1 - 3 + 3) = 0$. So $\chi_2$ takes the values $2, 0, 2, -1, 0$.

| | $1$ | $(1\ 2)$ | $(1\ 2)(3\ 4)$ | $(1\ 2\ 3)$ | $(1\ 2\ 3\ 4)$ |
|---|---|---|---|---|---|
| size | $1$ | $6$ | $3$ | $8$ | $6$ |
| $1$ | $1$ | $1$ | $1$ | $1$ | $1$ |
| $\operatorname{sgn}$ | $1$ | $-1$ | $1$ | $1$ | $-1$ |
| $\chi_2$ | $2$ | $0$ | $2$ | $-1$ | $0$ |
| $\chi_3$ | $3$ | $1$ | $-1$ | $0$ | $-1$ |
| $\chi_3'$ | $3$ | $-1$ | $-1$ | $0$ | $1$ |

This is the table of Chapter 3, Section 4. There $\chi_2$ came from the plane of the triangle and the map $S_4 \to S_3$, and here it came from the other rows. The cube of @fig:ctab-opening gives the row $\chi_3'$. A half turn about a face axis has the trace $-1$, a quarter turn has the trace $1$, and a third of a turn about a diagonal has the trace $0$.

## What we want to read

Every entry is real. Each permutation is conjugate to its inverse, since both have the same cycle type, so $\chi(g) = \chi(g^{-1}) = \overline{\chi(g)}$ by @prop:chor-basic. Real entries need not be integers. Each element of $A_5$ is also conjugate to its inverse, and the table of $A_5$ in Section 4.5 has the entry $(1 + \sqrt{5})/2$. The table of $A_4$ in Section 4.4 has entries that are not real.

The rest of this chapter asks what else the table tells. The rows already tell the degrees, and so the order $24 = \sum \chi(1)^2$. Section 4.2 reads the class sizes from the columns. Section 4.3 reads the normal subgroups $1 \subset V_4 \subset A_4 \subset S_4$ from the rows.

::: check chk:ctab-opening
1. Compute $\langle \chi_2, \chi_3 \rangle$ from the table.
2. Show that $\operatorname{sgn} \cdot \chi_2 = \chi_2$.
3. Which rows take the value $\chi(1)$ at $(1\ 2)(3\ 4)$?
:::
