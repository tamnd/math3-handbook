---
title: Exercises
---

::: exercise exr:pidm-smith-three {level=1}
Find the Smith normal form of $\begin{pmatrix} 2 & 4 & 4 \\ -6 & 6 & 12 \\ 10 & -4 & -16 \end{pmatrix}$ by moves, and check it with minors. Which abelian group has this matrix as its relations matrix?
:::

::: exercise exr:pidm-order-72 {level=1}
1. List the invariant factors of the six abelian groups of order $72$.
2. Which of them is $\mathbb{Z}/4 \oplus \mathbb{Z}/18$, and which is $\mathbb{Z}/6 \oplus \mathbb{Z}/12$?
3. Count the elements of order $2$ and of order $3$ in each group.
:::

::: exercise exr:pidm-relations-two {level=1}
Find the abelian group with the generators $e_1, e_2$ and the relations $2e_1 + 4e_2 = 0$ and $6e_1 + 2e_2 = 0$.
:::

::: exercise exr:pidm-hermite-two {level=1}
Find the Hermite normal form of $\begin{pmatrix} 3 & 6 & 9 \\ 4 & 5 & 6 \end{pmatrix}$. Is $(1, 2, 3)$ in the subgroup of $\mathbb{Z}^3$ spanned by the rows?
:::

::: exercise exr:pidm-cycle-four {level=1}
Take the cycle $C_4$ with the vertices $1, 2, 3, 4$ in order and the sink $4$.

1. List the eight stable configurations on the vertices $1, 2, 3$.
2. Run the test of @def:pidm-recurrent on $(0, 1, 1)$, on $(1, 0, 0)$ and on $(0, 1, 0)$.
3. Find the four recurrent configurations.
:::

::: exercise exr:pidm-integer-solutions {level=2}
Find all integer solutions of $6x + 10y + 15z = 7$. Give a basis of the solutions of $6x + 10y + 15z = 0$, and check that it is a basis.
:::

::: exercise exr:pidm-square-diagonal {level=2}
Let $G$ be the square $1, 2, 3, 4$ with the diagonal $13$.

1. Write the Laplacian $L$ and the reduced Laplacian $L_4$.
2. Find the Smith normal form of $L_4$ by moves, and conclude that $K(G) \cong \mathbb{Z}/8$.
3. Find the stable configurations, and check that $8$ of them are recurrent.
:::

::: exercise exr:pidm-jordan-four {level=2}
For a $4 \times 4$ complex matrix $A$, the Smith normal form of $xI - A$ is $\operatorname{diag}(1, 1, x - 2, (x - 2)(x - 3)^2)$.

1. Find the characteristic and the minimal polynomial of $A$.
2. Find the rational form and the Jordan form of $A$.
3. Find the ranks of $A - 2I$ and $A - 3I$.
:::

::: exercise exr:pidm-repeated-root {level=2}
Find the general solution of $a_{n+3} = -a_{n+2} + a_{n+1} + a_n$, and the solution with $a_0 = 1$, $a_1 = 0$, $a_2 = 3$.
:::

::: exercise exr:pidm-system-ode {level=2}
Let $A = \begin{pmatrix} 1 & 1 \\ -1 & 3 \end{pmatrix}$.

1. Find the Jordan form of $A$.
2. Use @prop:pidm-exp-jordan to say which functions appear in the solutions of $x' = Ax$.
3. Find the solution with $x(0) = (1, 0)$, and check it.
:::

::: exercise exr:pidm-compute {level=2 compute=true}
The wheel $W_n$ is the cycle $C_n$ with one more vertex joined to all $n$ vertices of the cycle.

1. With `examples/A6/pidwork`, or with a program of your own, compute the invariant factors of $K(W_n)$ for $n = 3, \dots, 12$.
2. Compare the numbers with the Fibonacci numbers $F_n$ and the Lucas numbers $L_n$ ($F_1 = F_2 = 1$, $L_1 = 1$, $L_2 = 3$), and guess $K(W_n)$ for odd and for even $n$.
:::

::: exercise exr:pidm-lean {level=2 lean=true}
In Mathlib, `ZMod.chineseRemainder` takes a proof that $m$ and $n$ are coprime and gives a ring isomorphism `ZMod (m * n) ≃+* ZMod m × ZMod n`. Prove that $\mathbb{Z}/6 \cong \mathbb{Z}/2 \times \mathbb{Z}/3$ as rings.

```lean
example : ZMod 6 ≃+* ZMod 2 × ZMod 3 :=
  sorry
```
:::

::: exercise exr:pidm-hermite-count {level=3}
1. Use @thm:pidm-hermite to show that the subgroups of index $N$ of $\mathbb{Z}^3$ match the $3 \times 3$ matrices in Hermite normal form with $\det = N$.
2. Show that $\mathbb{Z}^3$ has $p^2 + p + 1$ subgroups of index $p$, for a prime $p$.
3. List the seven subgroups of index $2$.
:::

::: exercise exr:pidm-local-global {level=3}
Let $A$ be an $m \times n$ integer matrix and $b \in \mathbb{Z}^m$. Show that $Ax = b$ has a solution in $\mathbb{Z}^n$ exactly when $Ax \equiv b \pmod N$ has a solution for every $N \geq 2$. Give an example where $Ax = b$ has a rational solution but no integer solution.
:::

::: exercise exr:pidm-critical-tree {level=3}
Let $T$ be a tree with at least two vertices, and $q$ a vertex. Let $u \neq q$ be a leaf, with the neighbour $w$.

1. Show that a column move and a row move turn $L_q(T)$ into $(1) \oplus L_q(T - u)$.
2. Deduce that $K(T) = 0$, so that $T$ has exactly one recurrent configuration. Show that it puts $\deg v - 1$ chips on each $v \neq q$.
:::

::: exercise exr:pidm-recurrence-module {level=3}
Let $f = x^d + c_{d-1}x^{d-1} + \dots + c_0$ over a field $k$.

1. Let $u \in S_f$ be the solution with $u_0 = \dots = u_{d-2} = 0$ and $u_{d-1} = 1$. Show that $u, x \cdot u, \dots, x^{d-1} \cdot u$ is a basis of $S_f$ over $k$.
2. Deduce that $g \mapsto g \cdot u$ gives an isomorphism $k[x]/(f) \cong S_f$ of $k[x]$-modules.
3. Deduce that the annihilator of $S_f$ is $(f)$.
:::

::: exercise exr:pidm-hermite1851 {level=4 source=hermite1851}
Hermite reduced a system of linear forms with integer coefficients to a triangular one, and the form of @def:pidm-hermite-form carries his name.

1. Show that the number of subgroups of index $N$ of $\mathbb{Z}^n$ is the sum of $d_2 d_3^2 \cdots d_n^{n-1}$ over the ordered factorizations $N = d_1 d_2 \cdots d_n$ with positive $d_i$.
2. Check that for $n = 2$ this is the sum of the divisors of $N$, as in @prop:snf-sublattice-count.
3. Show that $\mathbb{Z}^3$ has $1 + p + 2p^2 + p^3 + p^4$ subgroups of index $p^2$, which is $35$ for $p = 2$.
:::

::: exercise exr:pidm-sandpile {level=4 source=dhar1990}
Let $G$ be connected with the sink $q$, and let $\beta_v$ be the number of edges from $v$ to $q$.

1. Show that firing every vertex $v \neq q$ once changes $c$ to $c - \beta$. Deduce that a recurrent $c$ is the stabilization of $c + \beta$.
2. Show that firing a vertex does not change the coset of $c$ in $\mathbb{Z}^{n-1}/L_q\mathbb{Z}^{n-1}$.
3. On $C_4$ with the sink $4$, show that $(1, 0, 1)$ is the recurrent configuration in the coset of $0$, and that $c \mapsto c_1 + 2c_2 + 3c_3 \bmod 4$ maps the four recurrent configurations onto $\mathbb{Z}/4$.
4. Read the proof of @thm:pidm-recurrent-group in [@biggs1999], and check it on $K_3$ with the sink $3$.
:::
