---
title: Matrix rings over division rings
---

## The left ideals of a matrix ring

The ring $M_2(\mathbb{F}_2)$ has $16$ elements, and a search through its subsets finds exactly five left ideals. They are $0$, the whole ring, and three left ideals of $4$ elements each. Each of the three is the set of matrices whose rows lie in one line $W$ of the row space $\mathbb{F}_2^2$ (@fig:artw-left-ideals). For example, the matrices with both rows in $W = \langle (1, 0) \rangle$ are the matrices with second column $0$.

::: figure fig:artw-left-ideals {fig=a6-artw-left-ideals width=0.95}
The three lines through $0$ in $\mathbb{F}_2^2$, and the three left ideals of $M_2(\mathbb{F}_2)$ with $4$ elements. A matrix lies in the left ideal of the same colour when both of its rows lie in the line $W$. Here $a, b \in \mathbb{F}_2$.
:::

The reason is that left multiplication acts on rows. Row $i$ of $BA$ is $\sum_k b_{ik} \cdot (\text{row } k \text{ of } A)$, a combination of the rows of $A$ with coefficients on the left. The same holds over each division ring $D$. Write $D^{1 \times n}$ for the row space, a left vector space over $D$, and let $E_{ij}$ be the matrix units.

::: proposition prop:artw-left-ideals (Left ideals and subspaces) {lean="none: the bijection with subspaces needs a row by row argument with matrix units, a long argument that is not in Lean yet"}
Let $D$ be a division ring and $n \geq 1$. For a left subspace $W$ of $D^{1 \times n}$, let $L_W$ be the set of matrices in $M_n(D)$ whose rows all lie in $W$. Then $W \mapsto L_W$ is a bijection from the left subspaces of $D^{1 \times n}$ to the left ideals of $M_n(D)$, and it keeps inclusions.
:::

::: proof
The rows of $BA$ are combinations of the rows of $A$, so $L_W$ is a left ideal. Let $L$ be a left ideal, and let $W$ be the set of all rows of all elements of $L$. If $r$ is row $i$ of $A \in L$, then $E_{1i} A \in L$ has first row $r$ and other rows $0$. So $E_{1i}A + E_{1j}A'$ has first row $r + r'$, and $(d E_{11})E_{1i}A$ has first row $dr$. Thus $W$ is a left subspace, and $L \subseteq L_W$ by the choice of $W$. Conversely, let $A \in L_W$ with rows $a_1, \dots, a_n$. Each $a_i$ is row $j_i$ of some $A_i \in L$, so $E_{i j_i} A_i \in L$ has row $i$ equal to $a_i$ and the other rows $0$. Their sum is $A$, so $A \in L$. Hence $L = L_W$. The subspace $W$ is the set of rows of $L_W$, so $W \mapsto L_W$ is injective.
:::

So the left ideals of $M_n(D)$ form the same lattice as the left subspaces of $D^{1 \times n}$, the row vectors. For $D = \mathbb{F}_2$ and $n = 2$ there are five subspaces, which gives the five left ideals above.

::: definition def:artw-minimal-left-ideal (Minimal left ideal)
A **minimal left ideal** of a ring $R$ is a left ideal $L \neq 0$ that contains no left ideal except $0$ and $L$.
:::

::: lean def:artw-minimal-left-ideal
:::

A minimal left ideal is the same thing as a simple submodule of ${}_R R$. In $M_n(D)$ the minimal left ideals are the $L_W$ with $\dim W = 1$. For $W = D e_1$ this is the set $C_1$ of matrices that are $0$ outside the first column, as in @prop:ssm-matrix-simple. The ring $\mathbb{Z}$ has no minimal ideal, since $n\mathbb{Z} \supsetneq 2n\mathbb{Z} \neq 0$ for every $n \geq 1$.

## Simple rings

The two-sided ideals of $M_n(D)$ are much fewer than the left ideals. A4 proved that $M_n(F)$ has no two-sided ideals other than $0$ and itself for a field $F$ (@prop:rng-matrix-ideals). The same proof works over a division ring.

::: definition def:artw-simple-ring (Simple ring)
A ring $R$ is a **simple ring** when $R \neq 0$ and its only two-sided ideals are $0$ and $R$.
:::

::: lean def:artw-simple-ring
:::

A division ring is simple, since each nonzero element is a unit. A commutative ring is simple exactly when it is a field (@thm:rng-field-ideals). A simple ring need not be a simple module over itself: $M_2(\mathbb{F}_2)$ is a simple ring with three left ideals other than $0$ and $M_2(\mathbb{F}_2)$.

::: theorem thm:artw-matrix-simple (Matrix rings over a division ring)
Let $D$ be a division ring and $n \geq 1$. Then $M_n(D)$ is a simple ring, it is left and right Artinian, and it is semisimple. Its only simple left module, up to isomorphism, is the column module $D^n$, and $\operatorname{End}_{M_n(D)}(D^n) \cong D^{\mathrm{op}}$.
:::

::: proof
Let $J \neq 0$ be a two-sided ideal, and let $A \in J$ with $a_{kl} \neq 0$. For all $i, j$,
$$ (a_{kl}^{-1} I) \, E_{ik} \, A \, E_{lj} = a_{kl}^{-1} a_{kl} E_{ij} = E_{ij} , $$
and this lies in $J$. So $I = E_{11} + \dots + E_{nn} \in J$ and $J = M_n(D)$.

Each left ideal is a left subspace of $M_n(D) \cong D^{n^2}$ for the scalar matrices $dI$, so a strictly descending chain of left ideals has length at most $n^2$. The same holds for right ideals. So $M_n(D)$ is left and right Artinian (see also @def:flen-left-artinian). The last statements are @prop:ssm-matrix-ring, @prop:ssm-matrix-simple and @ex:ssm-end-column.
:::

::: lean thm:artw-matrix-simple
:::

The rest of this chapter proves the converse. A simple ring that is left Artinian is some $M_n(D)$ (@thm:artw-wedderburn), and a semisimple ring is a product of such rings (@thm:artw-artin-wedderburn).

::: pitfall pit:artw-end-op
The ring $\operatorname{End}_{M_n(D)}(D^n)$ is $D^{\mathrm{op}}$, not $D$. The map $\rho_d(v) = vd$ is linear, and $\rho_d \rho_{d'}(v) = v d' d$, so $\rho_d \rho_{d'} = \rho_{d'd}$. For a field, or for the quaternions $\mathbb{H}$, which are isomorphic to their opposite by $q \mapsto \bar q$, the difference does not show. In general it does, so keep track of the side.
:::

::: check chk:artw-matrix-rings
1. How many left ideals does $M_2(\mathbb{F}_3)$ have?
2. Which left ideal of $M_3(\mathbb{Q})$ corresponds to the plane $x_3 = 0$ of row vectors?
3. Is $\mathbb{Z}/6$ a simple ring? Is $\mathbb{Z}/7$?
:::
