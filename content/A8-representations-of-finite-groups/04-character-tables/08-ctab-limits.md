---
title: What the table knows
---

## What the table gives

We can now list what the character table of $G$ tells, with the class sizes found from the columns.

- The order $|G| = \sum_\chi \chi(1)^2$, the number of classes, and the size of each class (@thm:ctab-column-orthogonality).
- Every normal subgroup, its order, and which normal subgroups contain which (@thm:ctab-normal-subgroups).
- The table of each quotient $G/N$ by a normal subgroup (@prop:ctab-lift).
- The center (@prop:ctab-centre) and the derived subgroup with its index (@prop:ctab-derived).
- The class constants, and the number of commuting pairs (@thm:ctab-class-constants, @prop:ctab-commuting-pairs).
- Whether $G$ is abelian, simple or solvable.

The abelianization $G/G'$ is determined up to isomorphism, and not only its order. The linear characters form a group under the product of functions, and the table shows which row is the product of two rows. This group is the group of the homomorphisms $G/G' \to \mathbb{C}^\times$. For a cyclic group $C_m$ this group of homomorphisms is again cyclic of order $m$, and a finite abelian group is a product of cyclic groups. So the group of linear characters is isomorphic to $G/G'$.

Solvability needs an argument. Call a chain $1 = N_0 \subset N_1 \subset \dots \subset N_m = G$ of normal subgroups of $G$ a prime power chain if each $|N_{t}/N_{t-1}|$ is a prime power. The table shows whether such a chain exists, since it gives all normal subgroups and their orders. We claim that $G$ is solvable exactly when such a chain exists. If it exists, each factor is a group of prime power order, and such a group is solvable. Extensions of solvable groups are solvable, so $G$ is solvable.

Conversely, let $G$ be solvable. Choose a chain of normal subgroups of $G$ that cannot be refined by another normal subgroup of $G$. Each factor $M = N_t/N_{t-1}$ is then a minimal normal subgroup of the solvable group $G/N_{t-1}$. Its derived subgroup $M'$ is normal in $G/N_{t-1}$ and smaller than $M$, so $M' = 1$ and $M$ is abelian. For a prime $q$ dividing $|M|$, the elements of $M$ with $x^q = 1$ form a normal subgroup other than $1$, by Cauchy's theorem. So it is all of $M$, and $|M|$ is a power of $q$.

For $S_4$ the chain $1 \subset V_4 \subset A_4 \subset S_4$ has the factors of orders $4$, $3$ and $2$. For $A_5$ there is no chain, since the only normal subgroups are $1$ and $A_5$.

## What the table does not give

The table does not determine the group. By @prop:ctab-d4-q8, $D_4$ and $Q_8$ have the same table. In the matching of the classes, the reflection $s$ of order $2$ stands under the same column as $j$ of order $4$. So the table does not give the orders of the elements. It does not give the number of elements of order $2$, and it does not give the subgroups that are not normal.

What is missing is the power map, the map that sends the class of $g$ to the class of $g^l$. In $D_4$ the square of each reflection is $1$, and in $Q_8$ the square of $j$ is $-1$. The two power maps differ, so the tables together with their power maps tell $D_4$ and $Q_8$ apart. Printed tables of large groups, such as the Atlas of finite groups, record the power maps with the table. The algorithm of Section 4.7 computes them in step 1.

## Two groups of matrices

The groups $\mathrm{SL}_2(\mathbb{F}_3)$ and $\mathrm{GL}_2(\mathbb{F}_3)$ show how far the table reaches. The group $\mathrm{GL}_2(\mathbb{F}_3)$ has order $48$ and $8$ classes. Its center is $\{\pm I\}$, and $\mathrm{GL}_2(\mathbb{F}_3)/\{\pm I\} \cong S_4$ through the action on the four lines of $\mathbb{F}_3^2$. The program of Section 4.7 gives the degrees $1, 1, 2, 2, 2, 3, 3, 4$. Five rows have $-I$ in their kernel, and they are the lifts of the five rows of $S_4$. The other three, of degrees $2$, $2$ and $4$, are faithful, and $4 + 4 + 16 = 48 - 24$. Two of the faithful rows take the values $\pm i\sqrt{2}$ at the elements of order $8$, so this table has entries that are not real.

The subgroup $\mathrm{SL}_2(\mathbb{F}_3)$ has order $24$ and $7$ classes, and its quotient by $\{\pm I\}$ is $A_4$. @exr:ctab-sl2f3 finds its degrees $1, 1, 1, 2, 2, 2, 3$ from these facts. It has the same order as $S_4$, and a different number of classes. So these two groups are told apart by the first column.

::: check chk:ctab-limits
1. How many linear characters does $\mathrm{GL}_2(\mathbb{F}_3)$ have, and what is the order of its derived subgroup?
2. Find a prime power chain for $A_4$.
3. Is the number of elements of order $4$ in a group of order $8$ read from the table?
:::
