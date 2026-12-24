---
title: The decomposition matrix
---

From now on $k \supseteq F$ is algebraically closed, and $S_1, \dots, S_l$ are the simple $k[G]$-modules, with the Brauer characters $\varphi_1, \dots, \varphi_l$. By @thm:modr-number-simples, $l$ is the number of $p$-regular classes.

::: theorem thm:modr-brauer-basis (Brauer characters are a basis) {lean="none: Mathlib has no theory of Brauer characters and modular representations of finite groups, and the proof is left to a later pass"}
The functions $\varphi_1, \dots, \varphi_l$ are a basis of the space of complex class functions on the $p$-regular elements of $G$.
:::

::: proof
They are linearly independent by @thm:modr-brauer-nesbitt, and that space has dimension $l$.
:::

The proof rests on @thm:modr-brauer-nesbitt, which we did not prove.

## The matrix D

::: definition def:modr-decomposition (Decomposition matrix) {lean="none: the definition counts the composition factors of a reduction modulo p, and Mathlib has no such counts for representations, so it is left to a later pass"}
For $\chi \in \operatorname{Irr}(G)$, let $d_{\chi j}$ be the number of times $S_j$ is a composition factor of a reduction of $\chi$ modulo $p$. The **decomposition matrix** of $G$ at $p$ is $D = (d_{\chi j})$, with a row for each $\chi$ and a column for each $S_j$.
:::

By @thm:modr-brauer-nesbitt, $d_{\chi j}$ does not depend on the reduction. By @prop:modr-reduction-character, it is given by the equation
$$ \chi(g) = \sum_{j=1}^l d_{\chi j}\varphi_j(g) \qquad (g \text{ is } p\text{-regular}) . $$
So a row of $D$ is the restriction of $\chi$ to the $p$-regular classes, written in the basis of @thm:modr-brauer-basis.

::: algorithm alg:modr-brauer (Decomposition matrices)
Input: integer matrices for the generators of $G$ in some representations, and a prime $p$. Output: the Brauer characters of the composition factors modulo $p$, the matrix $D$, and the matrix $C$ of @sec:modr-cartan.

1. Reduce the matrices modulo $p$ and find the composition factors by @alg:modr-spin. This step works over $\mathbb{F}_p$, so it needs every simple module to be defined over $\mathbb{F}_p$. This holds for the symmetric groups.
2. For each factor and each $p$-regular class, of order $e$, compute the Brauer value. If $\Phi_d$ is irreducible modulo $p$ for every $d \mid e$, its roots in $F$ are the eigenvalues of order $d$. They lift to all the primitive $d$th roots of unity, whose sum is $r_d(1)$ of @prop:bpq-primitive-sums.
3. Match the factors with equal Brauer characters, which are equal modules by @thm:modr-brauer-nesbitt, and count them.
:::

In step 2, let $n_d$ be the dimension of the kernel of $\Phi_d(A)$, where $A$ is the matrix of the element. Each root of $\Phi_d$ is then an eigenvalue $n_d/\phi(d)$ times, and the Brauer value is the sum of the $r_d(1)n_d/\phi(d)$.

```go file=examples/A8/modular/modular.go region=brauer
for d := 1; d <= m; d++ {
    if m%d != 0 {
        continue
    }
    if orderMod(p, d) != totient(d) {
        return 0, false
    }
    f := cyclotomic(d)
    fa := make(fingroup.Mat, n) // Phi_d(a), by Horner's rule
    for i := range fa {
        fa[i] = make([]int, n)
    }
    for k := len(f) - 1; k >= 0; k-- {
        fa = fingroup.MulMod(fa, a, p)
        for i := range fa {
            fa[i][i] = mod(fa[i][i]+f[k], p)
        }
    }
    nd := n - rank(fa, p)
    val += mobius(d) * nd / totient(d)
}
```

The program refuses a class when some $\Phi_d$ is reducible modulo $p$, as $\Phi_7$ is modulo $2$. For the groups below this does not occur.

::: proposition prop:modr-small (Small decomposition matrices) {lean="none: the statement is a computation with a concrete character table, which is left to a later pass"}
With the characters ordered as $1, \operatorname{sgn}, \chi_2$ for $S_3$ and $1, \operatorname{sgn}, \chi_2, \chi_3, \chi_3'$ for $S_4$, as in Chapter 4, the matrices are
$$ D_{S_3, 2} = \begin{pmatrix} 1 & 0 \\ 1 & 0 \\ 0 & 1 \end{pmatrix}, \quad D_{S_3, 3} = \begin{pmatrix} 1 & 0 \\ 0 & 1 \\ 1 & 1 \end{pmatrix}, \quad D_{S_4, 2} = \begin{pmatrix} 1 & 0 \\ 1 & 0 \\ 0 & 1 \\ 1 & 1 \\ 1 & 1 \end{pmatrix}, $$
and $D_{S_4, 3}$ has the rows $(1, 0, 0, 0)$, $(0, 1, 0, 0)$, $(1, 1, 0, 0)$, $(0, 0, 1, 0)$ and $(0, 0, 0, 1)$.
:::

::: proof
The simple modules are those of @sec:modr-count. For $S_3$ at $p = 2$ and $S_4$ at $p = 2$, take the classes of $1$ and $(1\,2\,3)$. The module $V_0$ is the reduction of the lattice of sum $0$ in $\mathbb{Z}^3$, so $\varphi_{V_0}$ is $\chi_2$ of $S_3$ on these classes, $(2, -1)$, and $\varphi_1 = (1, 1)$. For $S_4$, $\chi_2 = (2, -1)$ and $\chi_3 = \chi_3' = (3, 0) = \varphi_1 + \varphi_{V_0}$ there. For $S_3$ at $p = 3$, take $1$ and $(1\,2)$: $\chi_2 = (2, 0) = \varphi_1 + \varphi_{\operatorname{sgn}}$. For $S_4$ at $p = 3$, $W$ is the reduction of the lattice of sum $0$ in $\mathbb{Z}^4$, so $\varphi_W = \chi_3$, and $\varphi_{W \otimes \operatorname{sgn}} = \chi_3'$, on the $p$-regular classes. On the classes of $1$, $(1\,2)$, $(1\,2)(3\,4)$ and $(1\,2\,3\,4)$, $\chi_2 = (2, 0, 2, 0) = \varphi_1 + \varphi_{\operatorname{sgn}}$.
:::

The tests of the package find these matrices, and those of $S_5$ in @exr:modr-specht. @fig:modr-decomposition draws the two matrices of $S_4$.

::: figure fig:modr-decomposition {fig=a8-modr-decomposition width=0.9}
The decomposition matrices of $S_4$ at $p = 2$ and $p = 3$ as grids. A row is a character, a column is a simple module, and a filled cell is an entry $1$.
:::

::: corollary cor:modr-coprime (The coprime case) {lean="none: Mathlib has no theory of Brauer characters and modular representations of finite groups, and the proof is left to a later pass"}
If $p \nmid |G|$, the reduction of each $\chi \in \operatorname{Irr}(G)$ is simple, and $\chi \mapsto \bar\chi$ is a bijection onto the simple modules. So $D$ is the identity, for a suitable order of the columns.
:::

::: proof
Here $k[G]$ is semisimple by @thm:msk-maschke, so $k[G] \cong \bigoplus_j S_j^{n_j}$ with $n_j = \dim S_j$ and $\sum_j n_j^2 = |G|$ (@cor:artw-closed). Also $k[G]$ is the reduction of the lattice $R[G]$ of the regular representation, whose character is $\sum_\chi \chi(1)\chi$. Comparing Brauer characters, $n_j = \sum_\chi d_{\chi j}\chi(1)$. Each row of $D$ has a nonzero entry. So
$$ |G| = \sum_j n_j^2 \ge \sum_j\sum_\chi d_{\chi j}^2\chi(1)^2 \ge \sum_\chi \chi(1)^2 = |G| . $$
Equality forces each row to have exactly one nonzero entry, equal to $1$, and each column to have at most one nonzero entry. Since every class is $p$-regular, $D$ is square, so it is a permutation matrix.
:::

::: check chk:modr-decomposition
1. Read the dimensions of the simple modules of $S_4$ at $p = 2$ from the first column of characters and $D_{S_4, 2}$.
2. Why is the sum of each row of $D$, weighted by $\dim S_j$, equal to $\chi(1)$?
3. What is $D$ for $C_3$ at $p = 3$?
:::
