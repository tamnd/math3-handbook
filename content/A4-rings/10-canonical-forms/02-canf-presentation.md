---
title: The presentation by xI - A
---

Chapter 8 stated that $xI - A$ is a presentation matrix of $V_A$, with a proof borrowed from A2 (@prop:modh-operator-presentation). This section proves it again in the language of exact sequences, for every field $F$, and adds that the first map is injective.

Write $F[x]^n$ for the free $F[x]$-module of the columns of $n$ polynomials, with the standard basis $e_1, \dots, e_n$. It contains $F^n$, the constant columns. A matrix $M$ over $F[x]$ of size $n \times n$ acts on it by $g \mapsto Mg$.

::: theorem thm:canf-presentation (The presentation of an operator)
Let $A$ be an $n \times n$ matrix over a field $F$, and let $\varepsilon: F[x]^n \to V_A$ be the homomorphism with $\varepsilon(e_i) = e_i$, that is
$$ \varepsilon(f_1, \dots, f_n) = f_1(A) e_1 + \dots + f_n(A) e_n . $$
Then the sequence of $F[x]$-modules
$$ 0 \longrightarrow F[x]^n \xrightarrow{\ xI - A\ } F[x]^n \xrightarrow{\ \varepsilon\ } V_A \longrightarrow 0 $$
is exact. So $V_A \cong F[x]^n / (xI - A) F[x]^n$.
:::

::: proof
The map $\varepsilon$ exists and is a homomorphism by @thm:modh-free-universal, since $F[x]^n$ is free with the basis $e_1, \dots, e_n$. It is the identity on the constant columns, so it is onto. Write $K = (xI - A) F[x]^n$, the image of the first map.

$K \subseteq \ker \varepsilon$. Column $j$ of $xI - A$ is $x e_j - \sum_i a_{ij} e_i$. Its image is $A e_j - \sum_i a_{ij} e_i = 0$, since $\sum_i a_{ij} e_i$ is column $j$ of $A$. So $\varepsilon$ kills the columns of $xI - A$, and so the submodule $K$ that they span.

$\ker \varepsilon \subseteq K$. We show first that each $f \in F[x]^n$ is congruent modulo $K$ to a constant column. For a constant column $c$, the column $(xI - A)c = xc - Ac$ lies in $K$, so $xc \equiv Ac$, again a constant column. By induction on $k$, $x^k c$ is congruent to the constant column $A^k c$. Each $f$ is a sum of terms $x^k c$, so $f \equiv c'$ for a constant column $c'$. Now let $\varepsilon(f) = 0$. Since $K \subseteq \ker \varepsilon$, $\varepsilon(c') = \varepsilon(f) = 0$. But $\varepsilon(c') = c'$, so $c' = 0$ and $f \in K$.

The first map is injective. Let $M = xI - A$ and $\chi_A = \det M$, a monic polynomial of degree $n$, so $\chi_A \neq 0$. The adjugate matrix satisfies $\operatorname{adj}(M)\, M = \chi_A I$ over every commutative ring, since it is a polynomial identity in the entries (@prop:adjugate). If $Mg = 0$, then $\chi_A g = 0$, so each entry of $g$ is $0$, since $F[x]$ is a domain.

The first isomorphism theorem for modules (@thm:modh-isomorphism-theorems) gives $V_A \cong F[x]^n / K$.
:::

The theorem says that the vectors $e_1, \dots, e_n$ generate $V_A$, and that the relations among them are the columns $x e_j = A e_j$ and their consequences. We give the sequence a name, since the rest of the chapter rests on it.

::: definition def:canf-operator-presentation (Presentation of an operator)
For an $n \times n$ matrix $A$ over $F$, the exact sequence of @thm:canf-presentation is the **presentation of an operator** $A$, or of the operator $T(v) = Av$. For an operator $T$ on a space $V$ with a basis, it is the presentation of the matrix of $T$ in that basis.
:::

A change of basis $B = S^{-1} A S$ changes the presentation matrix to $xI - B = S^{-1}(xI - A)S$, an equivalent matrix over $F[x]$. So the module, and everything we read from it, does not depend on the basis. By @prop:modh-change-presentation, any matrix equivalent to $xI - A$ presents $V_A$ too. That includes its Smith normal form.

::: example ex:canf-presentation (The presentation of the opening matrix)
For the matrix $A$ of @ex:canf-module,
$$ xI - A = \begin{pmatrix} x & 0 & -1 \\ 2 & x - 3 & 0 \\ 2 & -2 & x - 1 \end{pmatrix} . $$
We reduce it over $\mathbb{Q}[x]$. Swap the first and the last column, to put the unit $-1$ at the corner. Add $x - 1$ times the first row to the last row, and then $x$ times the first column to the last column. This clears the first row and column:
$$ \begin{pmatrix} -1 & 0 & x \\ 0 & x - 3 & 2 \\ x - 1 & -2 & 2 \end{pmatrix} \approx \begin{pmatrix} -1 & 0 & 0 \\ 0 & x - 3 & 2 \\ 0 & -2 & x^2 - x + 2 \end{pmatrix} . $$
The $2 \times 2$ block that remains has the unit entry $-2$, so the gcd of its entries is $1$. Its determinant is $(x - 3)(x^2 - x + 2) + 4 = x^3 - 4x^2 + 5x - 2$. By @prop:snf-minors the Smith normal form is
$$ \operatorname{diag}\big(1,\ 1,\ (x - 1)^2 (x - 2)\big) . $$
So $V_A \cong \mathbb{Q}[x]/(1) \oplus \mathbb{Q}[x]/(1) \oplus \mathbb{Q}[x]/((x - 1)^2(x - 2)) \cong \mathbb{Q}[x]/((x - 1)^2(x - 2))$. This agrees with @ex:canf-module, where $e_3$ generated $V_A$. @fig:canf-presentation draws the steps.
:::

::: figure fig:canf-presentation {fig=a4-canf-presentation width=0.95}
From the matrix $xI - A$ of @ex:canf-presentation to its Smith normal form and to the module it presents. Left: $xI - A$, with the unit entry $-1$ shaded. Middle: the Smith normal form, with the two units and the invariant factor $(x - 1)^2(x - 2)$. Right: the module $V_A$, a cyclic module over $\mathbb{Q}[x]$ with the basis $v, Av, A^2 v$ over $\mathbb{Q}$.
:::

The determinant of $xI - A$ is $\chi_A$, and the product of the diagonal entries of the Smith normal form is the same up to a unit. So no diagonal entry is $0$, and the Smith normal form is $\operatorname{diag}(1, \dots, 1, d_1, \dots, d_s)$ with monic $d_i$ of degree at least $1$. These $d_i$ are the invariant factors of A2 (@def:rcf-invariant-factors).

::: check chk:canf-presentation
1. Write down the presentation matrix of $V_A$ for $A = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$, and find its Smith normal form.
2. For $A = \begin{pmatrix} 2 & 0 \\ 0 & 3 \end{pmatrix}$, which constant column is congruent to $x^2 e_1 + x e_2$ modulo $(xI - A) F[x]^2$?
3. Why can a presentation matrix $xI - A$ never have a zero on the diagonal of its Smith normal form?
:::
