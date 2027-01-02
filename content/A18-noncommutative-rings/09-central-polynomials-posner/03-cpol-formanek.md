---
title: The Formanek polynomial
---

We build one polynomial $G_n$ with integer coefficients that is a central polynomial of $M_n(C)$ for every nonzero commutative $k$-algebra $C$. It vanishes on all smaller matrix rings.

## Polynomials from commutative polynomials

Let $n \geq 1$, and let $x, y_1, \dots, y_n$ be variables that do not commute. Let $\varphi \in \mathbb{Z}[t_1, \dots, t_{n+1}]$ be a polynomial in $n + 1$ commuting variables, written as $\varphi = \sum_e c_e \, t_1^{e_1} \cdots t_{n+1}^{e_{n+1}}$. Put
$$ g_\varphi(x; y_1, \dots, y_n) = \sum_e c_e \, x^{e_1} y_1 x^{e_2} y_2 \cdots x^{e_n} y_n x^{e_{n+1}} . $$ {#eq:cpol-g-phi}
The exponent $e_i$ tells how many factors $x$ stand in the gap before $y_i$, and $e_{n+1}$ counts those after $y_n$. Each word of $g_\varphi$ has degree $1$ in each $y_j$. So $g_\varphi$ is linear in each $y_j$: if $C$ is a commutative ring, $x \in M_n(C)$ is fixed and $\beta \in C$, then
$$ g_\varphi(x; \dots, y_j + \beta y_j', \dots) = g_\varphi(x; \dots, y_j, \dots) + \beta \, g_\varphi(x; \dots, y_j', \dots) . $$
On diagonal matrices and matrix units the value of $g_\varphi$ is a value of $\varphi$.

::: lemma lem:cpol-diagonal-value (Values at a diagonal matrix) {lean="none: Mathlib has Matrix.diagonal and Matrix.single but not this computation"}
Let $C$ be a commutative ring, $\lambda_1, \dots, \lambda_n \in C$ and $x = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$. Let $y_j = E_{a_j b_j}$ with $a_j, b_j \in \{ 1, \dots, n \}$. Then $g_\varphi(x; y_1, \dots, y_n) = 0$ unless $b_j = a_{j+1}$ for $j = 1, \dots, n - 1$. If these equalities hold, then
$$ g_\varphi(x; y_1, \dots, y_n) = \varphi(\lambda_{a_1}, \lambda_{a_2}, \dots, \lambda_{a_n}, \lambda_{b_n}) \, E_{a_1 b_n} . $$
:::

::: proof
We have $x^e E_{ab} = \lambda_a^e E_{ab}$ and $E_{ab} x^e = \lambda_b^e E_{ab}$. Also $E_{ab} E_{cd} = E_{ad}$ if $b = c$, and $E_{ab} E_{cd} = 0$ if $b \neq c$. So the word $x^{e_1} y_1 x^{e_2} \cdots y_n x^{e_{n+1}}$ is $0$ unless $b_j = a_{j+1}$ for all $j < n$. If these equalities hold, then the factor $x^{e_j}$ stands directly before $E_{a_j a_{j+1}}$ and gives $\lambda_{a_j}^{e_j}$, and the last factor $x^{e_{n+1}}$ gives $\lambda_{b_n}^{e_{n+1}}$. So the word is $\lambda_{a_1}^{e_1} \cdots \lambda_{a_n}^{e_n} \lambda_{b_n}^{e_{n+1}} E_{a_1 b_n}$. Multiply by $c_e$ and add over $e$.
:::

## The choice of the commutative polynomial

We want a $\varphi$ that kills all tuples of matrix units except those that run once around all the indices. Put
$$ p = \prod_{i=2}^{n} (t_1 - t_i)(t_{n+1} - t_i) \prod_{2 \leq i < j \leq n} (t_i - t_j)^2 . $$ {#eq:cpol-p}
For $n = 1$ both products are empty and $p = 1$. The first product has $2(n - 1)$ factors and the second has $(n - 1)(n - 2)$ factors. So $p$ is homogeneous of degree $n(n - 1)$.

Let $a = (a_1, \dots, a_n)$ list the numbers $1, \dots, n$ in some order, so that $a$ is a permutation. We call
$$ (E_{a_1 a_2}, E_{a_2 a_3}, \dots, E_{a_{n-1} a_n}, E_{a_n a_1}) $$
the *cycle tuple* of $a$. For $n = 1$ it is $(E_{11})$. @fig:cpol-cycle draws a cycle tuple for $n = 3$.

::: figure fig:cpol-cycle {fig=a18-cpol-cycle width=0.8}
A cycle tuple for $n = 3$ and $a = (2, 3, 1)$. The three arrows are the matrix units $E_{23}$, $E_{31}$, $E_{12}$, in this order. The path starts at $2$, visits $3$ and $1$, and comes back to $2$. The product $E_{23} E_{31} E_{12}$ is $E_{22}$.
:::

For a tuple that is not a cycle tuple, some factor of $p$ becomes $0$. The next lemma makes this exact, and it needs no condition on $C$.

::: lemma lem:cpol-cycle-value (Values of $g_p$) {lean="none: Mathlib has Matrix.diagonal and Matrix.single but not this computation"}
Let $C$ be a commutative ring, $x = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$ with $\lambda_i \in C$, and let $y_1, \dots, y_n$ be matrix units in $M_n(C)$. Put $\Delta = \prod_{1 \leq i < j \leq n} (\lambda_i - \lambda_j)^2$.

1. If $(y_1, \dots, y_n)$ is the cycle tuple of a permutation $a$, then $g_p(x; y_1, \dots, y_n) = \Delta \, E_{a_1 a_1}$.
2. Otherwise $g_p(x; y_1, \dots, y_n) = 0$.
:::

::: proof
Write $y_j = E_{a_j b_j}$. By @lem:cpol-diagonal-value the value is $0$ unless $b_j = a_{j+1}$ for all $j < n$. Let these equalities hold. Then the value is $p(\lambda_{a_1}, \dots, \lambda_{a_n}, \lambda_{b_n}) E_{a_1 b_n}$, and we look at the factors of $p$ at this point.

If $a_i = a_j$ for some $2 \leq i < j \leq n$, then the factor $(t_i - t_j)^2$ becomes $(\lambda_{a_i} - \lambda_{a_i})^2 = 0$. If $a_1 = a_i$ for some $i \geq 2$, then the factor $t_1 - t_i$ becomes $0$. If $b_n = a_i$ for some $i \geq 2$, then the factor $t_{n+1} - t_i$ becomes $0$. In all other cases $a_1, \dots, a_n$ are distinct, so $a$ is a permutation of $\{ 1, \dots, n \}$. Then $b_n \notin \{ a_2, \dots, a_n \}$ gives $b_n = a_1$, and the tuple is the cycle tuple of $a$. This proves part 2.

For part 1, put $t_i = \lambda_{a_i}$ for $i \leq n$ and $t_{n+1} = \lambda_{a_1}$. The factors $(t_1 - t_i)(t_{n+1} - t_i)$ become $(\lambda_{a_1} - \lambda_{a_i})^2$. So
$$ p(\lambda_{a_1}, \dots, \lambda_{a_n}, \lambda_{a_1}) = \prod_{1 \leq i < j \leq n} (\lambda_{a_i} - \lambda_{a_j})^2 . $$
The right side is $\Delta$, since $a$ is a permutation and each factor is a square.
:::

A single $g_p$ gives $\Delta E_{a_1 a_1}$, which is not a scalar matrix for $n \geq 2$. The cycle tuple of $a$ starts at $a_1$. If we rotate the tuple, it starts at another index. The sum over all rotations fills the whole diagonal (@fig:cpol-shifts).

::: definition def:cpol-formanek-polynomial (Formanek polynomial) {lean="none: Mathlib has FreeAlgebra but no central polynomials"}
Let $n \geq 1$ and let $p$ be as in @eq:cpol-p. The **Formanek polynomial** is
$$ G_n(x; y_1, \dots, y_n) = \sum_{j=0}^{n-1} g_p(x; y_{j+1}, \dots, y_n, y_1, \dots, y_j) . $$
It is an element of $\mathbb{Z}\langle x, y_1, \dots, y_n \rangle$.
:::

The term for $j = 0$ is $g_p(x; y_1, \dots, y_n)$. We call $G_n$ the Formanek polynomial because Formanek answered Kaplansky's question with a central polynomial of degree $n^2$ [@drenskykostadinov2026, Section 1]. We could not open Formanek's paper, so we do not claim that $G_n$ agrees with his polynomial in every detail.

::: example ex:cpol-formanek-small (The cases $n = 1$ and $n = 2$)
For $n = 1$ we have $p = 1$, so $g_p = y_1$ and $G_1 = y_1$. For $n = 2$,
$$ p = (t_1 - t_2)(t_3 - t_2) = t_1 t_3 - t_1 t_2 - t_2 t_3 + t_2^2 . $$
So $g_p = x y_1 y_2 x - x y_1 x y_2 - y_1 x y_2 x + y_1 x^2 y_2$. Expand $[x, y_1][x, y_2] = (x y_1 - y_1 x)(x y_2 - y_2 x)$. This gives $g_p = -[x, y_1][x, y_2]$, and
$$ G_2 = -\bigl( [x, y_1][x, y_2] + [x, y_2][x, y_1] \bigr) . $$
This is the polynomial of @eq:cpol-linearized-square with the sign changed.
:::

::: figure fig:cpol-shifts {fig=a18-cpol-shifts width=0.9}
The rotations for $n = 3$ and the cycle tuple $(E_{23}, E_{31}, E_{12})$ of @fig:cpol-cycle. The rotation by $j$ starts the path at $a_{j+1}$, where $a = (2, 3, 1)$. The term $j$ of $G_3$ has the value $\Delta E_{22}$, $\Delta E_{33}$ or $\Delta E_{11}$ at a diagonal $x$. The three terms add up to $\Delta I$.
:::

## The theorem

::: theorem thm:cpol-formanek (The Formanek polynomial is central) {lean="none: Mathlib has Matrix.charpoly but no central polynomials"}
Let $n \geq 1$. The Formanek polynomial $G_n \in \mathbb{Z}\langle x, y_1, \dots, y_n \rangle$ is homogeneous of degree $n^2$, and it is linear in each $y_j$.

1. For every commutative ring $C$ and all $x, y_1, \dots, y_n \in M_n(C)$, the value $G_n(x; y_1, \dots, y_n)$ is a scalar matrix.
2. Let $1 \leq m < n$. For every commutative ring $C$, all values of $G_n$ on $M_m(C)$ are $0$.
3. For every field $k$ there are $x \in M_n(k)$ and matrix units $y_1, \dots, y_n$ with $G_n(x; y_1, \dots, y_n) \neq 0$.

So for every field $k$ and every commutative $k$-algebra $C \neq 0$ with $1$, the polynomial $G_n$ is a central polynomial of the $k$-algebra $M_n(C)$.
:::

::: proof
Each word of $g_p$ has degree $n(n - 1)$ in $x$ and degree $1$ in each $y_j$, so it has degree $n^2$. A rotation of the $y_j$ does not change this.

*The diagonal case.* Let $x = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$ and let $y_1, \dots, y_n$ be matrix units. If $(y_1, \dots, y_n)$ is the cycle tuple of $a$, then the rotation $(y_{j+1}, \dots, y_n, y_1, \dots, y_j)$ is the cycle tuple of the permutation $(a_{j+1}, \dots, a_n, a_1, \dots, a_j)$. By part 1 of @lem:cpol-cycle-value its term is $\Delta E_{a_{j+1} a_{j+1}}$. The sum over $j$ is $\Delta (E_{11} + \dots + E_{nn}) = \Delta I$. If $(y_1, \dots, y_n)$ is not a cycle tuple, then no rotation of it is a cycle tuple. Indeed, this tuple is a rotation of each of its rotations, and a rotation of a cycle tuple is again a cycle tuple. By part 2 of the lemma, $G_n(x; y_1, \dots, y_n) = 0$. Now let $y_1, \dots, y_n \in M_n(C)$ be any matrices. Write each $y_j$ as a combination of matrix units with coefficients in $C$, and expand by the linearity of $G_n$ in each $y_j$. Every term is a scalar matrix, so $G_n(x; y_1, \dots, y_n)$ is a scalar matrix.

*Part 1.* Let $X, Y_1, \dots, Y_n$ be generic matrices over $\mathbb{Z}$, as in @sec:cpol-central with $m = n + 1$ and $X = X_1$. By part 2 of @prop:cpol-generic with $\Lambda = \mathbb{Z}$, it is enough to show that $G_n(X; Y_1, \dots, Y_n)$ is a scalar matrix. Let $L$ be the field of fractions of $\mathbb{Q}[\xi]$, so that $\mathbb{Z}[\xi] \subseteq L$. By part 4 of @prop:cpol-generic with $k = \mathbb{Q}$, there are a field $K \supseteq L$ and an invertible $P \in M_n(K)$ such that $D = P^{-1} X P$ is diagonal. Conjugation by $P$ keeps sums and products. So
$$ P^{-1} G_n(X; Y_1, \dots, Y_n) P = G_n(D; P^{-1} Y_1 P, \dots, P^{-1} Y_n P) . $$
By the diagonal case over $K$, the right side is $zI$ for some $z \in K$. Then $G_n(X; Y_1, \dots, Y_n) = P (zI) P^{-1} = zI$. Its entries lie in $\mathbb{Z}[\xi]$, so $z \in \mathbb{Z}[\xi]$.

*Part 2.* For $b \in M_m(C)$ let $\iota(b) \in M_n(C)$ be the matrix with $b$ in the upper left corner and $0$ elsewhere. The map $\iota$ keeps sums and products, though $\iota(I) \neq I$. Every word of $G_n$ contains at least one letter, so $\iota(G_n(b_0; b_1, \dots, b_n)) = G_n(\iota(b_0); \iota(b_1), \dots, \iota(b_n))$. By part 1 the right side is $\mu I$ for some $\mu \in C$. The entry $(n, n)$ of the left side is $0$, since $m < n$. So $\mu = 0$, and $G_n(b_0; b_1, \dots, b_n) = 0$ because $\iota$ is one to one.

*Part 3.* Let $c \in M_n(k)$ be the companion matrix of part 3 of @prop:cpol-generic. It belongs to $h = t^n - 1$ or to $h = t^n - t$. By that part and @lem:cpol-diagonalize, there are a field $K \supseteq k$, distinct $\lambda_1, \dots, \lambda_n \in K$ and an invertible $P$ with $P^{-1} c P = D = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$. Then $\Delta \neq 0$. By the diagonal case, $G_n(D; E_{12}, E_{23}, \dots, E_{n1}) = \Delta I \neq 0$. Conjugate back:
$$ G_n(c; P E_{12} P^{-1}, \dots, P E_{n1} P^{-1}) = \Delta I \neq 0 . $$
Each $P E_{ab} P^{-1}$ is a combination $\sum_{u, v} \beta_{uv} E_{uv}$ with $\beta_{uv} \in K$. Expand by the linearity in each $y_j$, with coefficients in $K$. If $G_n(c; E_{u_1 v_1}, \dots, E_{u_n v_n}) = 0$ for all choices of matrix units, the sum would be $0$. So some choice of matrix units gives a nonzero value, and $c$ and these matrix units lie in $M_n(k)$.

*The last claim.* Let $C \neq 0$ be a commutative $k$-algebra. Then $k \to C$ is one to one, since $k$ is a field, and $M_n(k) \subseteq M_n(C)$. The constant term of $G_n$ is $0$. Its values on $M_n(C)$ are scalar matrices, which lie in the center. By part 3 one value on $M_n(k)$ is not $0$.
:::

The proof of the diagonal case gives a formula. For $x = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$ and any $y_1, \dots, y_n$,
$$ G_n(x; y_1, \dots, y_n) = \Delta \sum_{a} (y_1)_{a_1 a_2} (y_2)_{a_2 a_3} \cdots (y_n)_{a_n a_1} \cdot I , $$ {#eq:cpol-diagonal-formula}
where the sum is over the $n!$ permutations $a$. The program of @exr:cpol-compute checks @eq:cpol-diagonal-formula on small cases.

Part 3 needs care in small fields. Let $k = \mathbb{F}_2$ and $n = 3$. A diagonal $x \in M_3(\mathbb{F}_2)$ has two equal entries, so $\Delta = 0$, and $G_3$ vanishes at every diagonal $x$ by @eq:cpol-diagonal-formula. The proof uses the companion matrix of $t^3 - 1$ instead. Its eigenvalues are the three distinct roots of $t^3 - 1$ in the field $\mathbb{F}_4$ with four elements.

## Simple algebras

We now pass from matrix rings to simple algebras of finite dimension over their centers. The next lemma finds points where given polynomials are not $0$. Recall that $X_1, \dots, X_m$ are the generic matrices over a field.

::: lemma lem:cpol-transfer (From generic matrices to simple algebras) {lean="none: Mathlib has Algebra.TensorProduct and MvPolynomial.eval but not this lemma"}
Let $F$ be an infinite field, and $A$ a central simple algebra over $F$ with $\dim_F A = n^2$. Let $f_1, \dots, f_s \in F\langle x_1, \dots, x_m \rangle$ with $f_i(X_1, \dots, X_m) \neq 0$ in $M_n(F[\xi])$ for each $i$. Then there are $a_1, \dots, a_m \in A$ with $f_i(a_1, \dots, a_m) \neq 0$ for $i = 1, \dots, s$.
:::

::: proof
Let $e_1, \dots, e_N$ be a basis of $A$ over $F$, with $N = n^2$, and write $e_u e_v = \sum_w \gamma_{uvw} e_w$ with $\gamma_{uvw} \in F$. Let $z_{lu}$ be commuting variables, for $1 \leq l \leq m$ and $1 \leq u \leq N$. For a field $K \supseteq F$, the algebra $A \otimes_F K$ has the basis $e_u \otimes 1$ over $K$ (A6, @thm:tnsm-free), with the same $\gamma_{uvw}$. Expand $f_i$ at the elements $\sum_u z_{lu} e_u$ with the rule for $e_u e_v$. We get polynomials $P_{iw} \in F[z]$ with this property: for every field $K \supseteq F$ and every point $c$ with coordinates $c_{lu} \in K$,
$$ f_i \Bigl( \sum_u c_{1u} (e_u \otimes 1), \dots, \sum_u c_{mu} (e_u \otimes 1) \Bigr) = \sum_w P_{iw}(c) \, (e_w \otimes 1) . $$

Fix $i$. Some entry of $f_i(X_1, \dots, X_m)$ is a nonzero polynomial in $F[\xi]$. By @lem:cpol-nonzero-value it is not $0$ at some point with coordinates in $F$. So $f_i$ has a nonzero value on $M_n(F)$, and then also on $M_n(\bar F)$ for an algebraic closure $\bar F$ of $F$. By A6, @prop:csa-dimension-square, there is an isomorphism of $\bar F$-algebras $A \otimes_F \bar F \cong M_n(\bar F)$. So $f_i$ has a nonzero value on $A \otimes_F \bar F$. By the formula above, $P_{iw} \neq 0$ for some $w = w_i$.

By @lem:cpol-nonzero-value there is a point $c$ with coordinates in $F$ such that $P_{i w_i}(c) \neq 0$ for all $i$. Put $a_l = \sum_u c_{lu} e_u$. Take $K = F$ in the formula. Then the coordinate of $f_i(a_1, \dots, a_m)$ at $e_{w_i}$ is $P_{i w_i}(c) \neq 0$.
:::

::: proposition prop:cpol-formanek-simple (The Formanek polynomial on simple algebras) {lean="none: Mathlib has no central polynomials"}
Let $k$ be a field and $A$ a $k$-algebra with $1$ that is a simple ring. Let $F$ be the center of $A$, and suppose that $F$ is a field with $\dim_F A = n^2$.

1. $G_n$ is a central polynomial of $A$.
2. Let $m > n$. Then $G_m(a_0; a_1, \dots, a_m) = 0$ for all $a_0, \dots, a_m \in A$.
:::

::: proof
The algebra $A$ is central simple over $F$. Let $\bar F$ be an algebraic closure of $F$, and $\psi : A \otimes_F \bar F \to M_n(\bar F)$ an isomorphism (A6, @prop:csa-dimension-square). The map $\iota : A \to A \otimes_F \bar F$ with $\iota(a) = a \otimes 1$ keeps sums and products. It is one to one, since a basis of $A$ goes to a basis (A6, @thm:tnsm-free). The polynomials $G_n$ and $G_m$ have integer coefficients, so their values commute with the ring homomorphism $\psi \circ \iota$.

1. The constant term of $G_n$ is $0$. Let $v = G_n(a_0; a_1, \dots, a_n)$ with $a_l \in A$. By part 1 of @thm:cpol-formanek, $\psi(\iota(v))$ is a scalar matrix, so $\iota(v)$ commutes with $\iota(b)$ for each $b \in A$. Then $\iota(vb - bv) = 0$, so $vb = bv$, and $v \in F$.

We find a nonzero value. Let $F$ be infinite. By part 3 of @thm:cpol-formanek with $k = F$, the polynomial $G_n$ has a nonzero value on $M_n(F)$. Part 1 of @prop:cpol-generic, with $\Lambda = F$, gives $G_n(X; Y_1, \dots, Y_n) \neq 0$ for the generic matrices over $F$. Now @lem:cpol-transfer with $s = 1$ gives a nonzero value on $A$.

Let $F$ be finite. Then $A$ is finite, so it is left Artinian, and $A \cong M_r(D)$ for a division ring $D$ (A6, @thm:artw-wedderburn). The ring $D$ is finite, so it is a field (A6, @thm:csa-little-wedderburn). A matrix in $M_r(D)$ that commutes with every $E_{ij}$ is a scalar matrix. So the center of $M_r(D)$ is $D I$, and $D \cong F$. Comparing dimensions over $D \cong F$ gives $r^2 = n^2$. So $A \cong M_n(F)$ as rings. By part 3 of @thm:cpol-formanek with $k = F$, the polynomial $G_n$ has a nonzero value on $M_n(F)$. A ring isomorphism carries it to a nonzero value on $A$.

2. Part 2 of @thm:cpol-formanek, for the polynomial $G_m$ and the smaller size $n < m$, says that all values of $G_m$ on $M_n(\bar F)$ are $0$. So $\psi(\iota(G_m(a_0; \dots, a_m))) = 0$, and $G_m(a_0; \dots, a_m) = 0$.
:::

So the polynomials $G_m$ tell the simple algebras of dimension $n^2$ over their centers apart by $n$. On such an algebra $G_m$ is central and not an identity when $m = n$, and it vanishes when $m > n$. When $m < n$ its values need not be central: $G_1 = y_1$ takes every value in $M_2(k)$.

::: check chk:cpol-formanek

1. Write the polynomial $p$ of @eq:cpol-p for $n = 3$, and check that its degree is $6$.
2. Let $n = 2$, $x = \operatorname{diag}(\lambda_1, \lambda_2)$, $y_1 = E_{12}$ and $y_2 = E_{21}$. Compute $G_2(x; y_1, y_2)$ with @ex:cpol-formanek-small.
3. Is $(E_{12}, E_{21}, E_{11})$ a cycle tuple for $n = 3$? Find the value of $g_p$ at a diagonal $x$ and this tuple.
:::
