---
title: Fano and Vámos
---

Chapter 8 met three small matroids of rank 3 and 4: the Fano matroid $F_7$, the non-Fano matroid $F_7^-$ and the Vámos matroid $V_8$ (@def:mtd-fano, @def:mtd-vamos). This section finds the fields over which the first two are representable. Then it proves an inequality for ranks that each representable matroid obeys and that $V_8$ breaks.

## The Fano matroid and the field

Number the seven columns of the matrix of @def:mtd-fano from $1$ to $7$, so $1 = (1,0,0)$, $2 = (0,1,0)$, $3 = (0,0,1)$, $4 = (1,1,0)$, $5 = (1,0,1)$, $6 = (0,1,1)$ and $7 = (1,1,1)$. The seven lines of $F_7$ are
$$ 124, \quad 135, \quad 236, \quad 167, \quad 257, \quad 347, \quad 456 , $$
and $F_7^-$ has the first six of them. In both matroids each pair is independent, the three-element sets on the lines are the dependent triples, and the rank is $3$. @fig:mdm-fano shows the seven points and their lines.

::: proposition prop:mdm-fano (Fano and non-Fano) {lean="none: Mathlib has no representable matroids and no Fano matroid at commit fc4f59e577f; planned for Math3/D13/Ch10Duality.lean, which is not written yet"}
Let $\mathbb{K}$ be a field. The Fano matroid $F_7$ is representable over $\mathbb{K}$ exactly when $1 + 1 = 0$ in $\mathbb{K}$. The non-Fano matroid $F_7^-$ is representable over $\mathbb{K}$ exactly when $1 + 1 \neq 0$ in $\mathbb{K}$.
:::

::: proof
Let $M$ be $F_7$ or $F_7^-$, and suppose that $M = M[A]$ over $\mathbb{K}$. The set $B = \{1, 2, 3\}$ is a base of $M$. By @prop:mdm-standard-form we may take $A = (I_3 \mid D)$, and the column of $e \notin B$ has nonzero entries exactly in the rows of $C(e, B) \setminus \{e\}$. No triple $\{i, j, 7\}$ with $i, j \le 3$ is a line, so $C(7, B) = \{1, 2, 3, 7\}$, and column $7$ is $(p, q, s)$ with $p, q, s \neq 0$. Multiply $A$ on the left by the diagonal matrix with the entries $p^{-1}$, $q^{-1}$, $s^{-1}$, and scale the columns $1, 2, 3$ back to unit vectors. Then column $7$ is $(1, 1, 1)$. The lines $124$, $135$ and $236$ give the supports of the columns $4$, $5$, $6$. After scaling, these columns are $(1, x, 0)$, $(1, 0, y)$ and $(0, 1, z)$ with $x, y, z \neq 0$. The lines through $7$ give three determinants:
$$ \det(3, 4, 7) = 1 - x , \qquad \det(2, 5, 7) = y - 1 , \qquad \det(1, 6, 7) = 1 - z . $$ {#eq:mdm-fano-dets}
These triples are dependent, so $x = y = z = 1$. Now $A$ is the matrix of @def:mtd-fano, read over $\mathbb{K}$. The last three columns satisfy
$$ (1, 1, 0) + (1, 0, 1) - (0, 1, 1) = (2, 0, 0) , $$
and $\det(4, 5, 6) = -2$. The triple $456$ is dependent in $F_7$ and independent in $F_7^-$. So $F_7$ forces $1 + 1 = 0$, and $F_7^-$ forces $1 + 1 \neq 0$.

Conversely, read the matrix of @def:mtd-fano over $\mathbb{K}$. Two different columns are never parallel, since their supports differ. A triple of columns $u, v, w$ has an integer determinant $d = u \cdot (v \times w)$, where $v \times w$ is the cross product. The entries of $v \times w$ lie in $\{-1, 0, 1\}$, and they do not all have the same nonzero sign: three entries $1$ would need $v = w = (1, 1, 1)$, and then $v \times w = 0$. The same holds for three entries $-1$. Since $u$ has entries $0$ and $1$, we get $\lvert d \rvert \le 2$. For the six lines of $F_7^-$, one column is the sum of the other two over the integers, so $d = 0$. For $456$, $d = -2$. Each other triple is independent in $F_7$, that is, over $\mathbb{F}_2$, so $d$ is odd, and $d = \pm 1$. So over $\mathbb{K}$ the dependent triples are the six lines and, when $1 + 1 = 0$, also $456$. The rank is $3$, since $B$ is independent. This is $F_7$ when $1 + 1 = 0$ and $F_7^-$ otherwise.
:::

::: figure fig:mdm-fano {fig=d13-mdm-fano width=0.6}
The seven points with the coordinates that the proof of @prop:mdm-fano forces. The six straight lines are dependent triples over each field. The dashed circle through $4$, $5$ and $6$ is dependent exactly when $1 + 1 = 0$, since $(1, 1, 0) + (1, 0, 1) - (0, 1, 1) = (2, 0, 0)$.
:::

In particular $F_7$ is binary and not representable over $\mathbb{F}_3$, and $F_7^-$ is representable over $\mathbb{F}_3$ and not binary. By part 3 of @prop:mdm-representable-dual, a matroid with a minor isomorphic to $F_7$ and another minor isomorphic to $F_7^-$ is representable over no field.

## Ingleton's inequality

The rank function of each matroid obeys (R3) of @thm:mtd-rank. Ranks of vectors obey one more inequality, for four sets at a time.

::: lemma lem:mdm-ingleton (Ingleton's inequality) {lean="none: Mathlib has `Submodule.finrank_sup_add_finrank_inf_eq` but no representable matroids at commit fc4f59e577f; planned for Math3/D13/Ch10Duality.lean, which is not written yet"}
Let $M$ be a matroid that is representable over some field, with rank function $r$, and let $A, B, C, D$ be subsets of its ground set. Then
$$ \begin{aligned} & r(A) + r(B) + r(A \cup B \cup C) + r(A \cup B \cup D) + r(C \cup D) \\ & \quad \le r(A \cup B) + r(A \cup C) + r(A \cup D) + r(B \cup C) + r(B \cup D) . \end{aligned} $$ {#eq:mdm-ingleton}
This inequality is **Ingleton's inequality**.
:::

::: proof
Let $M = M[A_0]$ over $\mathbb{K}$, and for $X \subseteq E$ let $U_X$ be the span of the columns of $X$. Then $r(X) = \dim U_X$ and $U_{X \cup Y} = U_X + U_Y$. Put $Z = U_A \cap U_B$. We use @thm:dimension-of-sum in the form $\dim (P + Q) + \dim (P \cap Q) = \dim P + \dim Q$, three times.

First, $Z + U_C$ lies in $(U_A + U_C) \cap (U_B + U_C)$, and the sum of these two spaces is $U_A + U_B + U_C$. So
$$ \dim (U_A + U_C) + \dim (U_B + U_C) \ge \dim (U_A + U_B + U_C) + \dim (Z + U_C) . $$
In the same way, with $D$ in place of $C$,
$$ \dim (U_A + U_D) + \dim (U_B + U_D) \ge \dim (U_A + U_B + U_D) + \dim (Z + U_D) . $$
Next, $Z$ lies in $(Z + U_C) \cap (Z + U_D)$, and the sum of these two spaces contains $U_C + U_D$. So $\dim (Z + U_C) + \dim (Z + U_D) \ge \dim (U_C + U_D) + \dim Z$. Add the three inequalities, and add $\dim (U_A + U_B)$ to both sides. On the right we get $\dim Z + \dim (U_A + U_B) = \dim U_A + \dim U_B$. This is @eq:mdm-ingleton.
:::

Not every matroid obeys @eq:mdm-ingleton. Chapter 8 promised to come back to the Vámos matroid here.

::: theorem thm:mdm-vamos (The Vámos matroid breaks Ingleton's inequality) {lean="none: Mathlib has no Vámos matroid and no representable matroids at commit fc4f59e577f; planned for Math3/D13/Ch10Duality.lean, which is not written yet"}
In $V_8$, take $A = \{a, a'\}$, $B = \{b, b'\}$, $C = \{c, c'\}$ and $D = \{d, d'\}$. The left side of @eq:mdm-ingleton is $16$ and the right side is $15$. So $V_8$ is representable over no field.
:::

::: proof
By @prop:mtd-vamos, $V_8$ has rank $4$, each set with at most three elements is independent, and the dependent sets with four elements are the five sets of @eq:mtd-vamos-planes. So $r(A) = r(B) = 2$. The set $cc'dd'$ is a base, so $r(C \cup D) = 4$. The set $aa'bc$ is not in @eq:mtd-vamos-planes, so it is a base, and $r(A \cup B \cup C) = 4$. In the same way $aa'bd$ is a base, and $r(A \cup B \cup D) = 4$. The left side is $2 + 2 + 4 + 4 + 4 = 16$. The five unions $A \cup B$, $A \cup C$, $A \cup D$, $B \cup C$ and $B \cup D$ are the five sets of @eq:mtd-vamos-planes. Each is dependent and has three independent elements, so each has rank $3$. The right side is $5 \cdot 3 = 15$. By @lem:mdm-ingleton, $V_8$ is not representable.
:::

@prop:mtd-vamos gave a direct proof of the last statement. @eq:mdm-ingleton gives a test that needs only the rank function. For $V_8$ our program tried each choice of $A, B, C, D$ among the $16$ unions of the pairs $aa'$, $bb'$, $cc'$, $dd'$. The inequality fails for exactly four choices: $\{A, B\} = \{aa', bb'\}$ and $\{C, D\} = \{cc', dd'\}$, in each order.

::: check chk:mdm-fano-vamos

1. In the proof of @prop:mdm-fano, compute $\det(4, 5, 6)$ for the columns $(1, x, 0)$, $(1, 0, y)$, $(0, 1, z)$ before $x, y, z$ are known.
2. Is $F_7^-$ representable over $\mathbb{F}_5$? Over $\mathbb{Q}$?
3. In $V_8$, compute both sides of @eq:mdm-ingleton for $A = cc'$, $B = dd'$, $C = aa'$, $D = bb'$.
:::
