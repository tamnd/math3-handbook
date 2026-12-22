---
title: Solutions
---

## Check yourself

::: answer chk:pidm-by-hand
1. $\operatorname{diag}(2, 12)$, with $P = \begin{pmatrix} 1 & 1 \\ 3 & 2 \end{pmatrix}$ and $Q = \begin{pmatrix} -1 & 3 \\ 1 & -2 \end{pmatrix}$. Both have determinant $-1$, and $P \operatorname{diag}(4, 6) Q = \operatorname{diag}(2, 12)$.
2. The entries have gcd $\Delta_1 = 2$. The $2 \times 2$ minors are $4$, $8$ and $8$, so $\Delta_2 = 4$ and $d_2 = 4/2 = 2$. The form is $\begin{pmatrix} 2 & 0 & 0 \\ 0 & 2 & 0 \end{pmatrix}$.
3. Yes. The diagonal entries are monic and $x - 1$ divides $(x - 1)^2$.
:::

::: answer chk:pidm-abelian
1. Use $e_3 = -e_1 - e_2$. Then $6e_3 = 0$ gives $6e_1 + 6e_2 = 0$, that is, $2e_2 = 0$, since $6e_1 = 0$ and $4e_2 = 0$. So the group is $\langle e_1, e_2 \mid 2e_1, 2e_2 \rangle = \mathbb{Z}/2 \oplus \mathbb{Z}/2$, and the Smith normal form of the $3 \times 4$ relations matrix is $\operatorname{diag}(1, 2, 2)$ followed by a column of zeros.
2. $(16)$, $(2, 8)$, $(4, 4)$, $(2, 2, 4)$ and $(2, 2, 2, 2)$, one for each partition of $4$.
3. The elements of order dividing $2$ form $(\mathbb{Z}/2)^3$, so $7$ have order $2$. Only $\mathbb{Z}/30$ has elements of order $5$, and it has $4$ of them.
:::

::: answer chk:pidm-hermite
1. The row $(6, 4) - (4, 6) = (2, -2)$ and $(4, 6) - 2(2, -2) = (0, 10)$ span the same subgroup. Reduce $-2$ modulo $10$: $\begin{pmatrix} 2 & 8 \\ 0 & 10 \end{pmatrix}$.
2. Yes. $(3, 4) - 3(1, 2) = (0, -2)$, and $(1, 2) + (0, -2) = (1, 0)$, so both pairs have the Hermite form $\begin{pmatrix} 1 & 0 \\ 0 & 2 \end{pmatrix}$.
3. Divide by $2$: $2x + 3y = 5$, with the solution $(1, 1)$ and the kernel spanned by $(3, -2)$. So $x = 1 + 3t$, $y = 1 - 2t$, $t \in \mathbb{Z}$.
:::

::: answer chk:pidm-critical
1. With the vertices $1, 2, 3$ in a row and $q = 3$, $L_q = \begin{pmatrix} 1 & -1 \\ -1 & 2 \end{pmatrix}$ has determinant $1$, so $K = 0$.
2. $L_q = \begin{pmatrix} 2 & -1 \\ -1 & 2 \end{pmatrix}$, with determinant $3$. Both vertices have degree $2$, so the stable configurations are $(0, 0)$, $(1, 0)$, $(0, 1)$ and $(1, 1)$. The test adds $(1, 1)$. From $(1, 1)$ we get $(2, 2)$, then $(0, 3)$, then $(1, 1)$, and each vertex fires once. From $(0, 1)$ we get $(1, 2)$, $(2, 0)$, $(0, 1)$. The case $(1, 0)$ is the same, and $(0, 0)$ gives $(1, 1)$, which is stable. So $3$ are recurrent, as $|K(K_3)| = 3$.
3. Firing $v$ changes $c$ by $-Le_v$, so firing all vertices changes it by $-L\mathbf{1} = 0$, since each row of $L$ adds up to $0$.
:::

::: answer chk:pidm-canonical
1. $xI - J_2(5) = \begin{pmatrix} x - 5 & -1 \\ 0 & x - 5 \end{pmatrix}$ has $\Delta_1 = 1$ and $\Delta_2 = (x - 5)^2$, so its form is $\operatorname{diag}(1, (x - 5)^2)$. The matrix $xI - 5I = \operatorname{diag}(x - 5, x - 5)$ is in Smith form. The forms differ, so the matrices are not similar.
2. The rational form is $C(x) \oplus C(x^2) = (0) \oplus \begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix}$, and the Jordan form is $J_1(0) \oplus J_2(0)$.
3. No. Invariant factors divide each other in order, and $x - 1$ does not divide $(x - 2)^2$.
:::

::: answer chk:pidm-recurrences
1. $x^2 - 6x + 9 = (x - 3)^2$, so $a_n = (c_0 + c_1n)3^n$. Then $c_0 = 1$ and $3(1 + c_1) = 6$, so $a_n = (1 + n)3^n$.
2. The equation is $(D - 1)^3g = 0$, with the basis $e^t$, $te^t$, $t^2e^t$.
3. The combinations of $e^t$ and $te^t$.
:::

::: answer chk:pidm-beyond
1. $r = xy + y^2$ and $s = -x^2$.
2. No, and yes. A generator of $(2, x)$ would divide $2$ and $x$, so it would be $\pm 1$, but every element of $(2, x)$ has an even constant term. So the ideal is not principal, and the proof of @prop:pidm-xy-not-free works in the domain $\mathbb{Z}[x]$.
3. For nonzero $a = p/2^m$ and $b = r/2^n$, $2^mr \cdot a = pr = 2^np \cdot b \neq 0$. So two nonzero subgroups meet, and $\mathbb{Z}[\tfrac12]$ is indecomposable. It is not cyclic, since $\mathbb{Z}c$ does not contain $c/2$.
:::

## Exercises

::: solution exr:pidm-smith-three
Subtract twice column $1$ from columns $2$ and $3$, then add $3$ times row $1$ to row $2$ and subtract $5$ times row $1$ from row $3$. This gives $(2) \oplus \begin{pmatrix} 18 & 24 \\ -24 & -36 \end{pmatrix}$. In the block, subtract column $1$ from column $2$ and swap the columns: $\begin{pmatrix} 6 & 18 \\ -12 & -24 \end{pmatrix}$. Subtract $3$ times column $1$ from column $2$ and add twice row $1$ to row $2$: $\operatorname{diag}(6, 12)$. So the form is $\operatorname{diag}(2, 6, 12)$. Minors: all entries are even and $2$ occurs, so $\Delta_1 = 2$; the gcd of the $2 \times 2$ minors is $\Delta_2 = 12 = 2 \cdot 6$; and $|\det| = 144 = 2 \cdot 6 \cdot 12$. The group is $\mathbb{Z}/2 \oplus \mathbb{Z}/6 \oplus \mathbb{Z}/12$, of order $144$.
:::

::: solution exr:pidm-order-72
1. $72 = 2^3 \cdot 3^2$. The partitions $3$, $2 + 1$, $1 + 1 + 1$ of the exponent of $2$ and $2$, $1 + 1$ of the exponent of $3$ give $(72)$, $(2, 36)$, $(2, 2, 18)$, $(3, 24)$, $(6, 12)$, $(2, 6, 6)$.
2. $\mathbb{Z}/4 \oplus \mathbb{Z}/18 \cong \mathbb{Z}/4 \oplus \mathbb{Z}/2 \oplus \mathbb{Z}/9$, which is $(2, 36)$. The group $\mathbb{Z}/6 \oplus \mathbb{Z}/12$ is $(6, 12)$.
3. A group with $s$ even invariant factors has $2^s - 1$ elements of order $2$, and one with $t$ factors divisible by $3$ has $3^t - 1$ of order $3$. In the order of part 1 the counts of order $2$ are $1, 3, 7, 1, 3, 7$, and of order $3$ they are $2, 2, 2, 8, 8, 8$.
:::

::: solution exr:pidm-relations-two
The relations matrix $\begin{pmatrix} 2 & 6 \\ 4 & 2 \end{pmatrix}$, with one column for each relation, has $\Delta_1 = 2$ and $|\det| = 20$, so its form is $\operatorname{diag}(2, 10)$ and the group is $\mathbb{Z}/2 \oplus \mathbb{Z}/10$.
:::

::: solution exr:pidm-hermite-two
Row $2$ minus row $1$ is $(1, -1, -3)$, and row $1$ minus $3$ times this is $(0, 9, 18)$. Add $(0, 9, 18)$ to $(1, -1, -3)$ to make the entry above the pivot $9$ lie in $[0, 9)$: $H = \begin{pmatrix} 1 & 8 & 15 \\ 0 & 9 & 18 \end{pmatrix}$. If $(1, 2, 3) = a(1, 8, 15) + b(0, 9, 18)$, then $a = 1$ and $9b = -6$, which has no integer solution. So $(1, 2, 3)$ is not in the subgroup.
:::

::: solution exr:pidm-cycle-four
1. The vertices $1, 2, 3$ have degree $2$, so the stable configurations are the eight vectors in $\{0, 1\}^3$.
2. The test adds $\beta = (1, 0, 1)$. From $(0, 1, 1)$: $(1, 1, 2)$; vertex $3$ fires, $(1, 2, 0)$; vertex $2$ fires, $(2, 0, 1)$; vertex $1$ fires, $(0, 1, 1)$. Each fired once, so $(0, 1, 1)$ is recurrent. From $(1, 0, 0)$: $(2, 0, 1)$, then $(0, 1, 1)$, and the vertices $2, 3$ never fire. From $(0, 1, 0)$: $(1, 1, 1)$, which is stable. Neither is recurrent.
3. In the same way $(1, 1, 1)$, $(0, 1, 1)$, $(1, 0, 1)$, $(1, 1, 0)$ are recurrent, and the configurations with two or three empty vertices are not.
:::

::: solution exr:pidm-integer-solutions
$6 + 10 - 15 = 1$, so $(7, 7, -7)$ is a solution. If $6a + 10b + 15c = 0$, then $5 \mid 6a$, so $a = 5s$. Then $6s + 2b + 3c = 0$, so $c$ is even, $c = -2t$, and $b = 3t - 3s$. So $(a, b, c) = s(5, -3, 0) + t(0, 3, -2)$, with unique $s, t$, and these two vectors are a basis. The solutions are $(7, 7, -7) + s(5, -3, 0) + t(0, 3, -2)$ with $s, t \in \mathbb{Z}$.
:::

::: solution exr:pidm-square-diagonal
1. The degrees are $3, 2, 3, 2$, and $L_4 = \begin{pmatrix} 3 & -1 & -1 \\ -1 & 2 & -1 \\ -1 & -1 & 3 \end{pmatrix}$.
2. Swap rows $1$ and $2$, add $3$ times the new row $1$ to row $2$ and subtract it from row $3$, then clear row $1$ with columns. This gives $(-1) \oplus \begin{pmatrix} 5 & -4 \\ -3 & 4 \end{pmatrix}$. Add row $2$ to row $1$ of the block: $\begin{pmatrix} 2 & 0 \\ -3 & 4 \end{pmatrix}$, then add row $1$ to row $2$: $\begin{pmatrix} 2 & 0 \\ -1 & 4 \end{pmatrix}$. Swap the rows, add twice row $1$ to row $2$ and $4$ times column $1$ to column $2$: $\operatorname{diag}(-1, 8)$. With signs fixed the form is $\operatorname{diag}(1, 1, 8)$, so $K(G) \cong \mathbb{Z}/8$.
3. There are $3 \cdot 2 \cdot 3 = 18$ stable configurations. The test adds $\beta = (1, 0, 1)$, and the recurrent ones are $(0, 1, 2)$, $(1, 0, 2)$, $(1, 1, 2)$, $(2, 0, 1)$, $(2, 0, 2)$, $(2, 1, 0)$, $(2, 1, 1)$, $(2, 1, 2)$. The tests of `examples/A6/pidwork` count them.
:::

::: solution exr:pidm-jordan-four
1. The characteristic polynomial is the product $(x - 2)^2(x - 3)^2$, and the minimal polynomial is the last factor $(x - 2)(x - 3)^2$.
2. The rational form is $C(x - 2) \oplus C(x^3 - 8x^2 + 21x - 18)$. The elementary divisors are $x - 2$, $x - 2$, $(x - 3)^2$, so the Jordan form is $J_1(2) \oplus J_1(2) \oplus J_2(3)$.
3. $A - 2I$ is $0$ on the two blocks $J_1(2)$ and invertible on $J_2(3)$, so its rank is $2$. $A - 3I$ is invertible on the blocks for $2$ and has rank $1$ on $J_2(3)$, so its rank is $3$.
:::

::: solution exr:pidm-repeated-root
$f = x^3 + x^2 - x - 1 = (x - 1)(x + 1)^2$. By @thm:pidm-recurrence, $a_n = c_0 + (c_1 + c_2n)(-1)^n$. The start gives $c_0 + c_1 = 1$, $c_0 - c_1 - c_2 = 0$, $c_0 + c_1 + 2c_2 = 3$, so $c_2 = 1$, $c_0 = 1$, $c_1 = 0$, and $a_n = 1 + n(-1)^n$: $1, 0, 3, -2, 5, \dots$ The rule gives $a_3 = -3 + 0 + 1 = -2$.
:::

::: solution exr:pidm-system-ode
1. $\chi_A = x^2 - 4x + 4 = (x - 2)^2$ and $A - 2I = \begin{pmatrix} -1 & 1 \\ -1 & 1 \end{pmatrix} \neq 0$, so the Jordan form is $J_2(2)$.
2. $m_A = (x - 2)^2$, so the coordinates are combinations of $e^{2t}$ and $te^{2t}$.
3. $e^{tA} = e^{2t}(I + t(A - 2I))$, since $(A - 2I)^2 = 0$. So $x(t) = e^{2t}(1 - t, -t)$. Check: $x' = e^{2t}(1 - 2t, -1 - 2t)$ and $Ax = e^{2t}\bigl((1 - t) - t, -(1 - t) - 3t\bigr)$, which is the same.
:::

::: solution exr:pidm-compute
The program gives, for $n = 3, \dots, 12$, the invariant factors $(4, 4)$, $(3, 15)$, $(11, 11)$, $(8, 40)$, $(29, 29)$, $(21, 105)$, $(76, 76)$, $(55, 275)$, $(199, 199)$, $(144, 720)$. For odd $n$ these are $L_n, L_n$, and for even $n$ they are $F_n, 5F_n$. So $K(W_n) \cong (\mathbb{Z}/L_n)^2$ for odd $n$ and $\mathbb{Z}/F_n \oplus \mathbb{Z}/5F_n$ for even $n$, and in both cases the order is $L_{2n} - 2$. Biggs proved this for all $n$ [@biggs1999].
:::

::: solution exr:pidm-lean
Apply `ZMod.chineseRemainder` with $m = 2$ and $n = 3$. Lean reduces `2 * 3` to `6`, and `decide` proves that $2$ and $3$ are coprime.

```lean
example : ZMod 6 ≃+* ZMod 2 × ZMod 3 :=
  ZMod.chineseRemainder (m := 2) (n := 3) (by decide)
```
:::

::: solution exr:pidm-hermite-count
1. A subgroup $\Lambda$ of index $N$ is free of rank $3$ (@thm:snf-submodule-free), and the matrix of a basis has $|\det| = N$ (@prop:fab-index-det). By @thm:pidm-hermite all such matrices of $\Lambda$ have one Hermite form $H$, and $\Lambda$ is spanned by its rows. Here $H$ is upper triangular with positive diagonal $d_1, d_2, d_3$, so $\det H = d_1d_2d_3 = N$.
2. Above the pivot $d_j$ there are $j - 1$ entries, each in $[0, d_j)$. For $N = p$ the diagonals $(p, 1, 1)$, $(1, p, 1)$, $(1, 1, p)$ give $1$, $p$ and $p^2$ matrices.
3. They are $\{x : x_1 \text{ even}\}$ and the six subgroups $\{x : x_3 \equiv ax_1 + bx_2 \pmod 2\}$ and $\{x : x_2 \equiv ax_1 \pmod 2\}$, one for each $(a, b)$ and each $a$. Together, they are the kernels of the seven nonzero maps $\mathbb{Z}^3 \to \mathbb{Z}/2$.
:::

::: solution exr:pidm-local-global
An integer solution is a solution modulo every $N$. Conversely, let $D = PAQ$ be the Smith form and $c = Pb$. Since $P$ and $Q$ are invertible modulo $N$, $Ax \equiv b$ has a solution modulo $N$ exactly when $Dy \equiv c$ does. If $Ax = b$ has no integer solution, @thm:pidm-integer-systems gives an $i \leq r$ with $d_i \nmid c_i$, or an $i > r$ with $c_i \neq 0$. In the first case row $i$ modulo $N = d_i$ reads $0 \equiv c_i$, which fails. In the second case take $N = |c_i| + 1$, and row $i$ reads $0 \equiv c_i$, which fails too. The equation $2x = 1$ has the rational solution $\tfrac12$, no integer solution, and no solution modulo $2$.
:::

::: solution exr:pidm-critical-tree
1. Row $u$ of $L_q$ has $1$ in place $u$ and, if $w \neq q$, $-1$ in place $w$. If $w = q$, row and column $u$ are already $(1)$ and zeros. If $w \neq q$, add column $u$ to column $w$, and then row $u$ to row $w$. Row and column $u$ become $(1)$ and zeros, and the entry $(w, w)$ becomes $\deg w - 1$, the degree of $w$ in $T - u$. The rest is $L_q(T - u)$.
2. By induction on the number of vertices, $L_q(T)$ has Smith form $I$: for the tree with one edge, $L_q = (1)$. So $K(T) = 0$ and, by @thm:pidm-recurrent-group, $T$ has one recurrent configuration. The configuration $m$ with $m_v = \deg v - 1$ is recurrent. After adding $\beta$, the vertices fire in order of their distance to $q$, starting with the neighbours of $q$. Indeed each vertex receives one chip from its neighbour nearer to $q$ and then has $\deg v$ chips. Each vertex fires once.
:::

::: solution exr:pidm-recurrence-module
1. $(x^j \cdot u)_i = u_{i+j}$. For $i, j < d$ this is $0$ when $i + j < d - 1$ and $1$ when $i + j = d - 1$. So the $d \times d$ matrix of the first $d$ terms of $u, x \cdot u, \dots, x^{d-1} \cdot u$ has $1$ on the antidiagonal and $0$ above it, so its determinant is $\pm 1$ and it is invertible. A sequence in $S_f$ is fixed by its first $d$ terms, so these $d$ vectors are a basis.
2. The map $g \mapsto g \cdot u$ is $k[x]$-linear and onto $S_f$ by part 1. It kills $f$, since $u \in S_f$, so it factors through $k[x]/(f)$. Both spaces have dimension $d$, so the map $k[x]/(f) \to S_f$ is an isomorphism.
3. The annihilator of $k[x]/(f)$ is $(f)$.
:::

::: solution exr:pidm-hermite1851
1. As in @exr:pidm-hermite-count, the subgroups of index $N$ match the $n \times n$ Hermite forms with diagonal $d_1, \dots, d_n$ and $d_1 \cdots d_n = N$. Column $j$ has $j - 1$ free entries above the pivot, each with $d_j$ values. So the diagonal $(d_1, \dots, d_n)$ gives $d_2 d_3^2 \cdots d_n^{n-1}$ forms.
2. For $n = 2$ the sum is $\sum_{d_1d_2 = N} d_2 = \sigma(N)$.
3. The diagonals with product $p^2$ are $(p^2, 1, 1)$, $(1, p^2, 1)$, $(1, 1, p^2)$, $(p, p, 1)$, $(p, 1, p)$, $(1, p, p)$, with the counts $1$, $p^2$, $p^4$, $p$, $p^2$, $p \cdot p^2$. The sum is $1 + p + 2p^2 + p^3 + p^4$, and $1 + 2 + 8 + 8 + 16 = 35$.
:::

::: solution exr:pidm-sandpile
1. Vertex $v$ loses $\deg v$ chips and gains one from each neighbour other than $q$, that is $\deg v - \beta_v$ chips. So $c$ becomes $c - \beta$. If $c$ is recurrent, the stabilization of $c + \beta$ fires each vertex once and ends at $c + \beta - \beta = c$.
2. Firing $v \neq q$ subtracts column $v$ of $L_q$ from $c$; the chip sent to $q$ is not in $c$.
3. The configuration $(1, 0, 1)$ has one empty vertex, so it is recurrent by @exr:pidm-cycle-four, and $(1, 0, 1) = L_q(1, 1, 1)$. The map $\varphi(c) = c_1 + 2c_2 + 3c_3$ kills the columns $(2, -1, 0)$, $(-1, 2, -1)$, $(0, -1, 2)$ modulo $4$, and it takes the values $0, 1, 2, 3$ on $(1, 0, 1)$, $(0, 1, 1)$, $(1, 1, 1)$, $(1, 1, 0)$.
4. On $K_3$, $c \mapsto c_1 + 2c_2 \bmod 3$ kills the columns of $L_q$, and it takes the values $0, 2, 1$ on the recurrent configurations $(1, 1)$, $(0, 1)$, $(1, 0)$ of @chk:pidm-critical, one in each coset.
:::
