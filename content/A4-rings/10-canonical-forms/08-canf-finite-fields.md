---
title: Over finite fields
---

Over a finite field there are finitely many matrices of each size, so there are finitely many similarity classes, and we can count them. @thm:canf-similarity turns the count into a count of lists of invariant factors. Jordan found his form in 1870 for matrices over the fields $\mathbb{Z}/p$, in his study of the groups of invertible matrices over them.

Let $F$ be a finite field with $q$ elements. We count the monic polynomials of degree $2$ first. There are $q^2$ of them, $x^2 + bx + c$. The reducible ones are $(x - a)^2$, $q$ of them, and $(x - a)(x - b)$ with $a \neq b$, $q(q - 1)/2$ of them. So there are
$$ q^2 - q - \frac{q(q - 1)}{2} = \frac{q^2 - q}{2} $$
monic irreducible polynomials of degree $2$ over $F$.

::: proposition prop:canf-classes-gl2 (The classes of 2 by 2 matrices over a finite field)
Let $F$ be a finite field with $q$ elements.

1. There are $q^2 + q$ similarity classes of $2 \times 2$ matrices over $F$, of four types:

| Type | Invariant factors | Classes | Matrices in a class |
| --- | --- | --- | --- |
| scalar $aI$ | $x - a,\ x - a$ | $q$ | $1$ |
| one block $J_2(a)$ | $(x - a)^2$ | $q$ | $q^2 - 1$ |
| two eigenvalues $a \neq b$ | $(x - a)(x - b)$ | $q(q - 1)/2$ | $q(q + 1)$ |
| no eigenvalue | $f$ irreducible of degree $2$ | $(q^2 - q)/2$ | $q(q - 1)$ |

2. The group $\mathrm{GL}_2(F)$ has $q^2 - 1$ conjugacy classes. They are the classes of part 1 with no eigenvalue $0$: $q - 1$ scalar classes, $q - 1$ classes of the type $J_2(a)$, $(q - 1)(q - 2)/2$ with two eigenvalues, and $(q^2 - q)/2$ with no eigenvalue.
:::

::: proof
1. By @thm:canf-similarity, the classes correspond to the lists $d_1 \mid \dots \mid d_s$ of monic polynomials of degree at least $1$ with degrees adding up to $2$. Either $s = 2$, and then $d_1 = x - a$ divides $d_2$ of degree $1$, so $d_2 = d_1$. Or $s = 1$, and $d_1$ is any monic quadratic. Sorting the quadratics as above gives the four rows, and $q + q + q(q - 1)/2 + (q^2 - q)/2 = q^2 + q$.

For the sizes, $\mathrm{GL}_2(F)$ acts on the matrices by $S \cdot A = SAS^{-1}$, and the classes are the orbits. By the orbit-stabilizer theorem (@thm:act-orbit-stabilizer), a class has $\lvert \mathrm{GL}_2(F) \rvert / \lvert Z(A) \rvert$ elements, where $Z(A) = \{ S : SA = AS \}$ is the [[centralizer|centralizer]] of $A$ in $\mathrm{GL}_2(F)$, and $\lvert \mathrm{GL}_2(F) \rvert = (q^2 - 1)(q^2 - q)$. A scalar matrix commutes with every $S$, so its class has one element. Let $A$ be not scalar. Then some $v$ is not an eigenvector, and $v, Av$ is a basis. If $SA = AS$, write $Sv = sv + tAv$. Then $S$ and $sI + tA$ agree on $v$, and on $Av$ since $S(Av) = A(Sv)$. So $Z(A)$ is the set of invertible $sI + tA$.

- For $A = J_2(a)$, $sI + tA$ is triangular with the diagonal $s + ta$, so it is invertible for $q^2 - q$ pairs $(s, t)$. The class has $q^2 - 1$ elements.
- For $A = \operatorname{diag}(a, b)$ with $a \neq b$, $sI + tA = \operatorname{diag}(s + ta, s + tb)$. The map $(s, t) \mapsto (s + ta, s + tb)$ is a bijection of $F^2$, so $(q - 1)^2$ pairs give an invertible matrix. The class has $q(q + 1)$ elements.
- For $A$ with an irreducible $\chi_A = f$, $sI + tA$ is singular only if it has an eigenvalue $0$. Then $s + t\mu = 0$ for a root $\mu$ of $f$, which needs $s = t = 0$, since $\mu \notin F$. So $q^2 - 1$ pairs give an invertible matrix, and the class has $q(q - 1)$ elements.

2. Two invertible matrices are conjugate in $\mathrm{GL}_2(F)$ exactly when they are similar. A matrix is invertible exactly when $0$ is not a root of $\chi_A$. This removes $a = 0$ from the first two rows, and the pairs with $0 \in \{a, b\}$ from the third. No irreducible $f$ of degree $2$ has the root $0$. So the count is $2(q - 1) + (q - 1)(q - 2)/2 + (q^2 - q)/2 = q^2 - 1$.
:::

The sizes check the count. In $M_2(F)$ the classes have $q + q(q^2 - 1) + \frac{q(q-1)}{2} q(q + 1) + \frac{q^2 - q}{2} q(q - 1) = q^4$ elements together, the number of all $2 \times 2$ matrices.

::: example ex:canf-classes-f3 (The field with three elements)
For $q = 3$ there are $12$ similarity classes of $2 \times 2$ matrices. The $3$ scalar classes have $1$ element each. The $3$ classes $J_2(a)$ have $8$ each. The $3$ classes with two eigenvalues have $12$ each. The $3$ classes with no eigenvalue, for $x^2 + 1$, $x^2 + x + 2$ and $x^2 + 2x + 2$, have $6$ each. Together $3 + 24 + 36 + 18 = 81 = 3^4$. The group $\mathrm{GL}_2(\mathbb{Z}/3)$ has $48$ elements in $8$ classes, of the sizes $1, 1, 8, 8, 12, 6, 6, 6$. @fig:canf-gl2-classes draws the classes.
:::

::: figure fig:canf-gl2-classes {fig=a4-canf-gl2-classes width=0.95}
The $12$ similarity classes of $2 \times 2$ matrices over the field with $3$ elements, one row for each type. Each box is one class, with its invariant factors, and its width is the number of matrices in the class. The classes of the singular matrices, with the eigenvalue $0$, are shaded. The others are the $8$ conjugacy classes of $\mathrm{GL}_2$.
:::

The same method counts the classes of larger matrices. It also gives the conjugacy classes of $\mathrm{GL}_n(F)$, which are the starting point for the characters of these groups in A8.

::: check chk:canf-finite-fields
1. How many similarity classes of $2 \times 2$ matrices are there over the field with $5$ elements? How many conjugacy classes does $\mathrm{GL}_2$ have over it?
2. Which classes of $2 \times 2$ matrices over the field with $2$ elements contain a matrix $A$ with $A^2 = I$?
3. Check the sizes for $\mathrm{GL}_2$ over the field with $3$ elements: do they add up to $48$?
:::
