---
title: The three rules
---

We now write the $n$ edges of a parallelepiped as the rows $\mathbf{r}_1, \dots, \mathbf{r}_n$ of an $n \times n$ matrix $A$, and we look for one number $D(A)$ with the properties of @sec:volume. The second property of that section, stretching, is one half of a stronger rule. Keep all rows but row $i$ fixed. Then $D$ is a linear function of row $i$: it respects sums and multiples of that row, as the product $A\mathbf{x}$ respects sums and multiples of $\mathbf{x}$ (@prop:mulvec-linear).

For a sum, take two parallelograms with a common edge $\mathbf{u}$ and second edges $\mathbf{v}$ and $\mathbf{w}$. The height of $\mathbf{v} + \mathbf{w}$ over the line of $\mathbf{u}$ is the sum of the heights of $\mathbf{v}$ and $\mathbf{w}$. So the area on $\mathbf{u}$, $\mathbf{v} + \mathbf{w}$ is the sum of the other two areas, as @fig:linearity-in-a-row shows. For signed areas this holds without a condition: $D(\mathbf{u}, \mathbf{v} + \mathbf{w}) = D(\mathbf{u}, \mathbf{v}) + D(\mathbf{u}, \mathbf{w})$. In coordinates it is the rule $a(d + d') - b(c + c') = (ad - bc) + (ad' - bc')$.

::: figure fig:linearity-in-a-row {fig=a1-linearity-in-a-row width=0.95}
The area is linear in one edge. (a) The parallelograms on $\mathbf{u} = (3, 0)$, $\mathbf{v} = (0.5, 1)$ and on $\mathbf{u}$, $\mathbf{w} = (1, 1.5)$ have the areas 3 and 4.5. (b) The parallelogram on $\mathbf{u}$ and $\mathbf{v} + \mathbf{w} = (1.5, 2.5)$ has height $1 + 1.5$ over the line of $\mathbf{u}$, and area $3 + 4.5 = 7.5$.
:::

::: definition def:determinant (Determinant)
A determinant function for $n \times n$ matrices is a rule $D$ that gives a number $D(A)$ for each $n \times n$ matrix $A$, with these three properties:

1. $D$ is linear in each row: if the other rows stay fixed, then $D(\dots, \mathbf{r} + \mathbf{s}, \dots) = D(\dots, \mathbf{r}, \dots) + D(\dots, \mathbf{s}, \dots)$ and $D(\dots, c\mathbf{r}, \dots) = c\, D(\dots, \mathbf{r}, \dots)$ in each place;
2. if two rows of $A$ are equal, then $D(A) = 0$;
3. $D(I) = 1$.

By @thm:det-unique there is exactly one determinant function for each $n$. Its value at $A$ is the **determinant** of $A$, written $\det A$ or $|A|$.
:::

::: lean def:determinant
:::

In the notation with bars, the rows stand between two vertical lines: $\begin{vmatrix} a & b \\ c & d \end{vmatrix} = \det \begin{bmatrix} a & b \\ c & d \end{bmatrix}$. For $n = 1$ the only determinant function is $D([a]) = a$, since $D([a]) = a\,D([1]) = a$ by rules 1 and 3.

The three rules are enough to compute. Here is the $2 \times 2$ case. Write the rows as $(a, b) = a\mathbf{e}_1 + b\mathbf{e}_2$ and $(c, d) = c\mathbf{e}_1 + d\mathbf{e}_2$, and use rule 1 in row 1 and then in row 2:
$$ D\!\begin{bmatrix} a & b \\ c & d \end{bmatrix} = ac\, D(\mathbf{e}_1, \mathbf{e}_1) + ad\, D(\mathbf{e}_1, \mathbf{e}_2) + bc\, D(\mathbf{e}_2, \mathbf{e}_1) + bd\, D(\mathbf{e}_2, \mathbf{e}_2) . $$
Rule 2 kills the first and the last term, and rule 3 gives $D(\mathbf{e}_1, \mathbf{e}_2) = 1$. The next proposition gives $D(\mathbf{e}_2, \mathbf{e}_1) = -1$. So
$$ \det \begin{bmatrix} a & b \\ c & d \end{bmatrix} = ad - bc , $$ {#eq:det-two}
the signed area of @sec:volume, and the number that decides in @eq:inverse-two whether the matrix has an inverse.

## Three consequences

The three rules give the effect of each row operation of Chapter 2.

::: proposition prop:axiom-consequences (Row operations and a determinant function)
Let $D$ be a determinant function, and let $A$ be an $n \times n$ matrix.

1. If $A$ has a zero row, then $D(A) = 0$.
2. If $B$ comes from $A$ by the exchange of two rows, then $D(B) = -D(A)$.
3. If $B$ comes from $A$ by adding $c$ times row $j$ to row $i$, with $i \neq j$, then $D(B) = D(A)$.
:::

::: proof
*Part 1.* A zero row is $0$ times itself, so by rule 1, $D(A) = 0 \cdot D(A) = 0$.

*Part 3.* By rule 1 in row $i$, $D(\dots, \mathbf{r}_i + c\mathbf{r}_j, \dots, \mathbf{r}_j, \dots) = D(\dots, \mathbf{r}_i, \dots, \mathbf{r}_j, \dots) + c\, D(\dots, \mathbf{r}_j, \dots, \mathbf{r}_j, \dots)$. The last matrix has row $j$ in two places, so by rule 2 its value is 0.

*Part 2.* We write only rows $i$ and $j$, since the other rows stay fixed. The matrix with $\mathbf{r}_i + \mathbf{r}_j$ in both places has two equal rows. By rule 2 and then by rule 1 in both places,
$$ 0 = D(\mathbf{r}_i + \mathbf{r}_j, \mathbf{r}_i + \mathbf{r}_j) = D(\mathbf{r}_i, \mathbf{r}_i) + D(\mathbf{r}_i, \mathbf{r}_j) + D(\mathbf{r}_j, \mathbf{r}_i) + D(\mathbf{r}_j, \mathbf{r}_j) . $$
The first and the last term are 0 by rule 2. So $D(\mathbf{r}_j, \mathbf{r}_i) = -D(\mathbf{r}_i, \mathbf{r}_j)$.
:::

::: lean prop:axiom-consequences
:::

The third row operation of Chapter 2, $R_i \to cR_i$ with $c \neq 0$, multiplies $D$ by $c$; this is rule 1. So each row operation multiplies the value of $D$ by a number that does not depend on $D$: by $-1$, by $c$, or by $1$. Part 3 is the shear of @fig:shear-preserves-area, now in each size.

## Exactly one determinant

::: theorem thm:det-unique (Exactly one determinant)
For each $n \ge 1$ there is exactly one determinant function for $n \times n$ matrices.
:::

::: proof
First, there is at most one. Let $D$ and $D'$ be two determinant functions, and let $A$ be an $n \times n$ matrix. Gauss-Jordan reduction (@alg:gauss-jordan) takes $A$ by row operations to its reduced echelon form $R$. By @prop:axiom-consequences and rule 1, each operation multiplies $D$ and $D'$ by the same nonzero number. So $D(R) = m\,D(A)$ and $D'(R) = m\,D'(A)$ with one number $m \neq 0$. If $R = I$, then $D(R) = D'(R) = 1$ by rule 3. If $R \neq I$, then $R$ has fewer than $n$ pivots, so its last row is zero, and $D(R) = D'(R) = 0$ by part 1 of @prop:axiom-consequences. In both cases $D(R) = D'(R)$, and so $D(A) = D'(A)$.

Second, there is one. @thm:det-formula in @sec:permutations writes down a function and checks the three rules for it.
:::

::: lean thm:det-unique
:::

The proof of uniqueness is also a method. It computes $\det A$ from the row operations that reduce $A$, and @sec:by-elimination makes it fast. The existence needs more work, because the method does not show that two different reductions of $A$ give the same number. A formula that does not depend on any choice settles this.

::: remark rem:exchange-rule (Another form of rule 2)
Many books take part 2 of @prop:axiom-consequences as a rule in place of rule 2: an exchange of two rows changes the sign. For real and complex numbers the two forms say the same. If two rows of $A$ are equal, their exchange leaves $A$ as it is and changes the sign of $D(A)$, so $D(A) = -D(A)$, and $D(A) = 0$. The last step divides by 2. In the field with the two elements 0 and 1 of @sec:general-solution, where $1 + 1 = 0$, the exchange form says nothing about equal rows, and rule 2 is the right one. @exr:lights-out computes in that field.
:::

::: pitfall pit:det-sum
The determinant is linear in each row, not in the whole matrix. In general $\det(A + B) \neq \det A + \det B$. For $A = B = I_2$ the left side is $\det(2I_2) = 4$ and the right side is 2.
:::

::: pitfall pit:det-scalar
Multiplying the whole matrix by $c$ multiplies each of its $n$ rows by $c$. So $\det(cA) = c^n \det A$, not $c \det A$. Doubling all edges of a cube in space multiplies its volume by $2^3 = 8$.
:::

::: check chk:three-rules
1. Use only the three rules to find $\det \begin{bmatrix} 0 & 3 \\ 2 & 0 \end{bmatrix}$.
2. A $3 \times 3$ matrix $A$ has $\det A = 5$. Find $\det(2A)$, $\det(-A)$, and the determinant of the matrix with rows 1 and 3 of $A$ exchanged.
3. Row 3 of $A$ is row 1 plus row 2. Show that $\det A = 0$.
:::
