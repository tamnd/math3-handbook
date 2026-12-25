---
title: Toral subalgebras
---

The diagonal matrices in $\mathfrak{sl}_3$ commute, and each of them acts on $\mathfrak{sl}_3$ by a diagonalizable operator. In a general $L$ there is no matrix to look at. We ask only for the second property, and the first one follows.

## Subalgebras of semisimple elements

::: definition def:rtsp-toral (Toral subalgebra)
Let $L$ be a semisimple Lie algebra over $\mathbb{C}$. A **toral subalgebra** of $L$ is a subalgebra $T$ such that every element of $T$ is a [[semisimple-element-lie|semisimple element]] of $L$. A maximal toral subalgebra is a toral subalgebra that lies in no larger toral subalgebra.
:::

::: lean def:rtsp-toral
:::

So $\operatorname{ad} x : L \to L$ is diagonalizable for every $x \in T$. The name comes from groups of matrices, where the invertible diagonal matrices are called a torus.

::: proposition prop:rtsp-toral-abelian (Toral subalgebras are abelian) {lean="none: Mathlib has no toral subalgebras; it works with Cartan subalgebras instead"}
Let $T$ be a toral subalgebra of a semisimple Lie algebra $L$ over $\mathbb{C}$. Then $[x, y] = 0$ for all $x, y \in T$.
:::

::: proof
Let $x \in T$. The operator $\operatorname{ad} x$ is diagonalizable on $L$ and maps $T$ into $T$. So its restriction to $T$ is diagonalizable (@lem:inv-restriction-diagonalizable). We show that every eigenvalue of this restriction is $0$. Then $\operatorname{ad} x$ is $0$ on $T$, and this is the claim.

Let $y \in T$ be nonzero with $[x, y] = ay$ for some $a \in \mathbb{C}$. Then $(\operatorname{ad} y)(x) = -ay$ and $(\operatorname{ad} y)^2(x) = [y, -ay] = 0$. The operator $\operatorname{ad} y$ is diagonalizable too, since $y \in T$. A diagonalizable operator $S$ has $\ker S^2 = \ker S$. So $(\operatorname{ad} y)(x) = 0$, that is, $ay = 0$. Since $y \neq 0$, $a = 0$.
:::

::: example ex:rtsp-toral-sl2 (Lines in $\mathfrak{sl}_2$)
By @ex:ssla-sl2-types, an element $x$ of $\mathfrak{sl}_2(\mathbb{C})$ is semisimple when $\det x \neq 0$, and also when $x = 0$. So the line $\mathbb{C}x$ is toral when $\det x \neq 0$. For example, $\mathbb{C}h$ and $\mathbb{C}(e + f)$ are toral. The line $\mathbb{C}e$ is not, since $\operatorname{ad} e$ is nilpotent and not $0$.

No toral subalgebra $T$ is larger. It would contain two independent elements $x$ and $y$, and they commute. But in $\mathfrak{sl}_2$ the elements that commute with $x \neq 0$ are the multiples of $x$. For $x = ae + bh + cf$ with $a \neq 0$ and $y = pe + qh + rf$, the equation $[x, y] = 0$ says $2(bp - aq) = 0$, $ar - cp = 0$ and $2(cq - br) = 0$. So $q = bp/a$ and $r = cp/a$, that is, $y = (p/a)x$. The cases $b \neq 0$ and $c \neq 0$ are similar.
:::

::: pitfall pit:rtsp-toral-span (Semisimple elements do not form a subspace)
The span of semisimple elements can contain elements that are not semisimple. In $\mathfrak{sl}_2$ the elements $h$ and $h + 2e$ have determinant $-1$, so both are semisimple. Their difference is $-2e$, which is ad-nilpotent. The condition of @def:rtsp-toral is on every element of $T$, and a test on a basis is not enough. It is enough when the elements of the basis commute (@prop:rtsp-commuting-toral).
:::

For the test on commuting elements we need the common eigenbasis for more than two operators. The case of two operators is @thm:inv-simultaneous-diagonal.

::: lemma lem:rtsp-common-basis (Many commuting operators) {lean="none: simultaneous diagonalization of a family of commuting operators in the book form; Mathlib states it differently"}
Let $S_1, \dots, S_r$ be diagonalizable operators on a finite-dimensional space $V$ over $\mathbb{C}$, with $S_iS_j = S_jS_i$ for all $i, j$. Then $V$ has a basis whose vectors are eigenvectors of every $S_i$.
:::

::: proof
We use induction on $r$. For $r = 1$ this is the definition of diagonalizable. For $r > 1$ let $V = E_1 \oplus \dots \oplus E_s$ be the splitting into the eigenspaces of $S_r$. Each $E_j$ is invariant under $S_1, \dots, S_{r-1}$ (@prop:inv-commuting-eigenspaces), and their restrictions to $E_j$ are diagonalizable (@lem:inv-restriction-diagonalizable). By induction each $E_j$ has a basis of common eigenvectors of $S_1, \dots, S_{r-1}$. They are also eigenvectors of $S_r$, since they lie in $E_j$. The bases of $E_1, \dots, E_s$ together form a basis of $V$.
:::

::: proposition prop:rtsp-commuting-toral (Commuting semisimple elements) {lean="none: needs toral subalgebras, which Mathlib does not have"}
Let $x_1, \dots, x_r$ be semisimple elements of $L$ that commute with each other. Then their span is a toral subalgebra. If $T$ is a toral subalgebra and $x \in L$ is semisimple with $[x, T] = 0$, then $T + \mathbb{C}x$ is a toral subalgebra.
:::

::: proof
The span is a subalgebra, since all brackets in it are $0$. The operators $\operatorname{ad} x_i$ are diagonalizable, and they commute because $[\operatorname{ad} x_i, \operatorname{ad} x_j] = \operatorname{ad}[x_i, x_j] = 0$. In a common basis of eigenvectors (@lem:rtsp-common-basis) every $\operatorname{ad}(c_1x_1 + \dots + c_rx_r)$ is diagonal. So every element of the span is semisimple. For the second claim, take a basis of $T$ together with $x$. These elements commute by @prop:rtsp-toral-abelian and the hypothesis.
:::

## A nonzero toral subalgebra exists

The subalgebra $0$ is toral, so toral subalgebras exist. We need more.

::: lemma lem:rtsp-toral-exists (Existence) {lean="none: needs toral subalgebras and the abstract Jordan decomposition; Mathlib has neither"}
Every semisimple Lie algebra $L$ over $\mathbb{C}$ has a nonzero toral subalgebra. So its maximal toral subalgebras are not $0$.
:::

::: proof
Suppose that some $x \in L$ has semisimple part $x_s \neq 0$. Then $\mathbb{C}x_s$ is a toral subalgebra, and it is not $0$.

Suppose now that $x_s = 0$ for every $x \in L$. Then $x = x_n$, so $\operatorname{ad} x$ is nilpotent for every $x$. By @thm:nsol-engel, $L$ is a nilpotent Lie algebra. So $L$ is solvable (@prop:nsol-nilpotent-solvable), and $\operatorname{Rad} L = L \neq 0$. This contradicts the semisimplicity of $L$.

For the last claim, let $T \neq 0$ be toral. Among the toral subalgebras that contain $T$, one of largest dimension is maximal, and it is not $0$. A maximal toral subalgebra equal to $0$ would lie in $T$ and would not be maximal.
:::

::: example ex:rtsp-toral-sl3 (Two toral subalgebras of $\mathfrak{sl}_3$)
The line of $z = \operatorname{diag}(1, 1, -2)$ is toral. It is not maximal, since it lies in the plane $H$ of all diagonal matrices of trace $0$. The elements of $\mathfrak{sl}_3$ that commute with $z$ are the matrices with a $2 \times 2$ block and a $1 \times 1$ block. They form a space of dimension $4$ that contains $E_{12}$. The elements that commute with all of $H$ are the diagonal ones, by @eq:rtsp-diagonal. So nothing outside $H$ commutes with $H$, and by @prop:rtsp-toral-abelian $H$ is a maximal toral subalgebra.
:::

In both examples the maximal toral subalgebra contains every element that commutes with it. Section 6.4 proves this for all $L$.

::: check chk:rtsp-toral
1. Is the line of $E_{12} + E_{21}$ in $\mathfrak{sl}_3(\mathbb{C})$ toral?
2. Is the line of $E_{12} + E_{33} - E_{11}$ in $\mathfrak{sl}_3(\mathbb{C})$ toral?
3. Let $L = L_1 \oplus L_2$ be a sum of two semisimple ideals, with toral subalgebras $T_1 \subseteq L_1$ and $T_2 \subseteq L_2$. Is $T_1 \oplus T_2$ toral?
:::
