---
title: The structure theorem, invariant factor form
---

We now put the pieces together. A finitely generated module is a quotient of $R^n$, and stacked bases make the quotient a direct sum of cyclic modules.

::: theorem thm:snf-structure (Finitely generated modules over a principal ideal domain)
Let $R$ be a principal ideal domain and $M$ a finitely generated $R$-module. Then
$$ M \cong R^s \oplus R/(d_1) \oplus R/(d_2) \oplus \dots \oplus R/(d_t) $$
for an integer $s \geq 0$ and nonzero elements $d_1, \dots, d_t$ of $R$ that are not units, with $d_1 \mid d_2 \mid \dots \mid d_t$.
:::

::: proof
Let $M$ be spanned by $n$ elements, and let $\pi: R^n \to M$ send the standard basis to them. It is onto, so $M \cong R^n / K$ with $K = \ker \pi$, by the first isomorphism theorem. By @prop:snf-stacked there are stacked bases $e_1, \dots, e_n$ and $d_1, \dots, d_r$ for $K \subseteq R^n$. By @cor:snf-quotient-of-stacked,
$$ M \cong R/(d_1) \oplus \dots \oplus R/(d_r) \oplus R^{n - r} . $$
If $d_i$ is a unit, then $(d_i) = R$ and $R/(d_i) = 0$, so we leave these summands out. Since $d_1 \mid d_2 \mid \dots$, the units come first: if $d_i$ is a unit and $j < i$, then $d_j$ divides a unit, and is one. The elements that remain are nonzero, are not units, and still divide one another in turn. Put $s = n - r$, and number them $d_1, \dots, d_t$ again.
:::

@thm:snf-structure is the **structure theorem for finitely generated modules** over a principal ideal domain. The proof is constructive when we can compute in $R$: choose generators, find a presentation matrix, and reduce it to Smith normal form. @sec:snf-uniqueness proves that $s$ and the $d_i$, up to units, depend only on $M$.

::: definition def:snf-invariant-factors (Invariant factors of a module)
In @thm:snf-structure the elements $d_1, \dots, d_t$, each up to a unit, are the **invariant factors of a module** $M$, and the integer $s$ is the *rank* of $M$.
:::

::: lean def:snf-invariant-factors
:::

Over $\mathbb{Z}$ we take the $d_i$ positive, and these are the invariant factors of an abelian group in A3 (@def:fab-invariant-factors). Over $F[x]$ we take them monic. For the module $V_A$ of a matrix they are the invariant factors of A2 (@def:rcf-invariant-factors) that are not $1$, as Chapter 10 shows. If $M$ is free, the rank of $M$ agrees with the rank of a free module (@def:modh-rank), since then $t = 0$ by @thm:snf-uniqueness.

::: example ex:snf-structure (Modules in invariant factor form)
1. $\mathbb{Z}/4 \oplus \mathbb{Z}/6$ is presented by $\operatorname{diag}(4, 6)$. Its minors give $\Delta_1 = 2$ and $\Delta_2 = 24$, so the Smith normal form is $\operatorname{diag}(2, 12)$, and $\mathbb{Z}/4 \oplus \mathbb{Z}/6 \cong \mathbb{Z}/2 \oplus \mathbb{Z}/12$. The invariant factors are $2, 12$, and the rank is $0$.
2. The matrix $\begin{pmatrix} 1 & 2 & 3 \\ 4 & 5 & 6 \\ 7 & 8 & 9 \end{pmatrix}$ has $\Delta_1 = 1$, $\Delta_2 = 3$ and determinant $0$. So its Smith normal form is $\operatorname{diag}(1, 3, 0)$, and the group that it presents is $\mathbb{Z} \oplus \mathbb{Z}/3$, of rank $1$ with the single invariant factor $3$.
3. For $A = \begin{pmatrix} 2 & 1 \\ 0 & 2 \end{pmatrix}$, the module $V_A$ over $\mathbb{Q}[x]$ is $\mathbb{Q}[x]/((x - 2)^2)$, by @ex:snf-two-reductions. It has rank $0$ and the single invariant factor $(x - 2)^2$.
4. $R^n$ has rank $n$ and no invariant factors. The zero module has rank $0$ and no invariant factors.
:::

The next example draws the isomorphism.

::: example ex:snf-lattice-quotient (A quotient of the plane lattice)
Let $N \subseteq \mathbb{Z}^2$ be spanned by $(2, 4)$ and $(6, 2)$, the columns of $A = \begin{pmatrix} 2 & 6 \\ 4 & 2 \end{pmatrix}$. @alg:snf-smith gives $\operatorname{diag}(2, 10)$, with
$$ P = \begin{pmatrix} 1 & 0 \\ 2 & -1 \end{pmatrix}, \qquad Q = \begin{pmatrix} 1 & -3 \\ 0 & 1 \end{pmatrix}, \qquad PAQ = \begin{pmatrix} 2 & 0 \\ 0 & 10 \end{pmatrix} . $$
The map $v \mapsto Pv$ sends $N$ onto $2\mathbb{Z} \oplus 10\mathbb{Z}$. So
$$ (a, b) \mapsto (a \bmod 2, \ (2a - b) \bmod 10) $$
is an isomorphism $\mathbb{Z}^2 / N \to \mathbb{Z}/2 \oplus \mathbb{Z}/10$. The group has $20 = |\det A|$ elements. The class of $(1, 2)$ has order $2$, and the class of $(0, 1)$ has order $10$. @fig:snf-lattice-quotient labels each point of a parallelogram of $N$ with its image.
:::

::: figure fig:snf-lattice-quotient {fig=a4-snf-lattice-quotient width=0.85}
The quotient $\mathbb{Z}^2 / N$ for $N$ spanned by $(2, 4)$ and $(6, 2)$. The circled points are the points of $N$. The twenty points of $\mathbb{Z}^2$ in the shaded parallelogram, with two of its sides included, lie in twenty different classes. Each carries the pair $(a \bmod 2, (2a - b) \bmod 10)$ of its class in $\mathbb{Z}/2 \oplus \mathbb{Z}/10$.
:::

For a module of rank $0$ the last invariant factor has a meaning of its own.

::: proposition prop:snf-annihilator (The last invariant factor)
Let $M$ be a finitely generated $R$-module of rank $0$, with the invariant factors $d_1 \mid \dots \mid d_t$. Then $\operatorname{Ann}(M) = (d_t)$, and some element of $M$ has the annihilator $(d_t)$.
:::

::: proof
Write $M = R/(d_1) \oplus \dots \oplus R/(d_t)$. Since $d_i \mid d_t$, $d_t$ kills each summand, so $(d_t) \subseteq \operatorname{Ann}(M)$. The element $m = (0, \dots, 0, 1)$ has $\operatorname{Ann}(m) = (d_t)$, so $\operatorname{Ann}(M) \subseteq \operatorname{Ann}(m) = (d_t)$.
:::

For $R = \mathbb{Z}$ this says that a finite abelian group has an element whose order is the exponent of the group, as in @prop:fab-exponent-element of A3. For $V_A$ it says that the last invariant factor is the minimal polynomial of $A$.

::: check chk:snf-invariant
1. Find the invariant factors of $\mathbb{Z}/6 \oplus \mathbb{Z}/10 \oplus \mathbb{Z}/15$.
2. The $\mathbb{Q}[x]$-module $M$ is presented by $\operatorname{diag}(x, x(x - 1))$. Find its invariant factors and $\operatorname{Ann}(M)$.
3. Find the annihilator of $\mathbb{Z}/4 \oplus \mathbb{Z}/6$, and an element of it whose annihilator is the same ideal.
:::
