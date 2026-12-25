---
title: Free modules and invariant basis number
---

A4 defined free modules and proved that over a commutative ring all bases of a free module have the same number of elements (@thm:modh-rank). The definition of a basis works over any ring. The theorem does not: this section finds a ring $R$ with $R \cong R^2$.

## Bases and matrices

A basis of a left $R$-module $M$ is a family $(b_j)$ such that every $m \in M$ is $\sum r_jb_j$ for exactly one family $(r_j)$ of elements of $R$ with finitely many nonzero. A [[free-module|free module]] is a module with a basis, and $R^n$, with the standard basis $e_1, \dots, e_n$, is free. As in A4, a homomorphism out of a free module may send the basis anywhere (@thm:modh-free-universal); the proof did not use commutativity.

We write the elements of $R^n$ as rows and let a matrix act on the right, as in the proof of @thm:lmod-end-free. Then a homomorphism $R^m \to R^n$ is $u \mapsto uA$ for an $m \times n$ matrix $A$ over $R$, whose row $i$ is the image of $e_i$, and the composite of $u \mapsto uA$ and then $w \mapsto wB$ is $u \mapsto uAB$.

::: proposition prop:lmod-iso-matrices (Isomorphisms of free modules)
$R^m \cong R^n$ as left $R$-modules exactly when there are an $m \times n$ matrix $A$ and an $n \times m$ matrix $B$ over $R$ with $AB = I_m$ and $BA = I_n$.
:::

::: proof
An isomorphism $u \mapsto uA$ has an inverse homomorphism $w \mapsto wB$, and the two composites are the identities, so $AB = I_m$ and $BA = I_n$. Conversely such matrices give two homomorphisms that are inverse to each other.
:::

::: lean prop:lmod-iso-matrices
:::

::: definition def:lmod-ibn (Invariant basis number)
A ring $R$ has **invariant basis number** if $R^m \cong R^n$ as left $R$-modules only when $m = n$.
:::

::: lean def:lmod-ibn
:::

The proposition shows that this is a property of matrices over $R$. Taking transposes it also shows that the same condition for right modules is a condition on $R^{\mathrm{op}}$, and @exr:lmod-ibn-op asks you to check that the two conditions agree.

## Rings with invariant basis number

::: theorem thm:lmod-ibn-division (A map to a division ring gives invariant basis number)
Let $R$ be a ring and let $\varphi : R \to D$ be a ring homomorphism to a [[division-ring|division ring]] $D$. Then $R$ has invariant basis number.
:::

::: proof
Suppose $R^m \cong R^n$. By @prop:lmod-iso-matrices there are matrices with $AB = I_m$ and $BA = I_n$. Apply $\varphi$ to each entry. Since $\varphi$ keeps sums, products and $1$, the matrices $\varphi(A)$ and $\varphi(B)$ over $D$ satisfy the same equations, so $D^m \cong D^n$ as left $D$-modules. Now $D^m$ is a vector space over $D$ with a basis of $m$ elements. The exchange lemma of A1 uses only the sums and products of scalars and the inverses of nonzero scalars, in the order in which they are written. So it holds word for word over $D$, and all bases of a left vector space over $D$ have the same number of elements. Hence $m = n$.
:::

::: lean thm:lmod-ibn-division
:::

::: corollary cor:lmod-ibn-commutative (Commutative rings)
Every nonzero commutative ring has invariant basis number.
:::

::: proof
Let $\mathfrak{m}$ be a maximal ideal of $R$, which exists by @prop:rquo-maximal-exists. Then $R \to R/\mathfrak{m}$ is a homomorphism to a field. Apply @thm:lmod-ibn-division.
:::

::: lean cor:lmod-ibn-commutative
:::

This is the proof of @thm:modh-rank in A4, with the matrices of @prop:lmod-iso-matrices in place of the quotient $R^n/\mathfrak{m}R^n$, and in this form it no longer needs commutativity. The theorem also covers division rings and the group algebras $k[G]$ (map every $g$ to $1$ in $k$). It covers the triangular ring $T_2(k)$ (map a matrix to its entry $a_{11}$) and every path algebra (map every arrow to $0$, $e_1$ to $1$ and every other $e_i$ to $0$). Matrix rings $M_d(D)$ have no homomorphism to a division ring when $d \geq 2$, since they have zero divisors and no two-sided ideals other than $0$ and the whole ring. They still have invariant basis number, by the count of dimensions at the end of this section.

## A ring without invariant basis number

Let $V$ be a vector space over a field $k$ with a countable basis $v_0, v_1, v_2, \dots$, for example $V = k[x]$ with $v_i = x^i$. Let $R = \operatorname{End}_k(V)$, with the product given by composition. Define four elements of $R$ on the basis:
$$
\begin{aligned} &s_1(v_i) = v_{2i}, && t_1(v_{2i}) = v_i, && t_1(v_{2i+1}) = 0, \\ &s_2(v_i) = v_{2i+1}, && t_2(v_{2i}) = 0, && t_2(v_{2i+1}) = v_i. \end{aligned}
$$
The maps $s_1$ and $s_2$ copy $V$ onto the even and the odd basis vectors, and $t_1$ and $t_2$ read them back (@fig:lmod-no-ibn).

::: figure fig:lmod-no-ibn {fig=a6-lmod-no-ibn width=0.9}
The four shift maps on the basis $v_0, v_1, \dots, v_7$. Top: $s_1$ sends $v_i$ to $v_{2i}$ and $s_2$ sends $v_i$ to $v_{2i+1}$, so together they fit two copies of $V$ into one. Bottom: $t_1$ and $t_2$ undo them on the even and on the odd basis vectors.
:::

Check on the basis that
$$
t_1s_1 = 1, \quad t_2s_2 = 1, \quad t_1s_2 = 0, \quad t_2s_1 = 0, \quad s_1t_1 + s_2t_2 = 1.
$$ {#eq:lmod-cuntz}
For example $t_1s_2(v_i) = t_1(v_{2i+1}) = 0$, and $s_1t_1 + s_2t_2$ sends $v_{2i}$ to $s_1(v_i) = v_{2i}$ and $v_{2i+1}$ to $s_2(v_i) = v_{2i+1}$.

::: proposition prop:lmod-no-ibn (A ring without invariant basis number)
Let $R = \operatorname{End}_k(V)$ for a vector space $V$ of countable dimension. Then $R \cong R^2$ as left $R$-modules, and $R^m \cong R^n$ for all $m, n \geq 1$.
:::

::: proof
In the language of @prop:lmod-iso-matrices, take the $1 \times 2$ matrix $A = (s_1 \ \ s_2)$ and the $2 \times 1$ matrix $B$ with entries $t_1$ and $t_2$. Then $AB = s_1t_1 + s_2t_2 = 1$ and
$$
BA = \begin{pmatrix} t_1s_1 & t_1s_2 \\ t_2s_1 & t_2s_2 \end{pmatrix} = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}
$$
by @eq:lmod-cuntz. So $R \cong R^2$, by $r \mapsto (rs_1, rs_2)$ with inverse $(r_1, r_2) \mapsto r_1t_1 + r_2t_2$. Then $R^n = R^{n-1} \oplus R \cong R^{n-1} \oplus R^2 = R^{n+1}$ for every $n \geq 1$, and so $R^m \cong R^n$ for all $m, n \geq 1$.
:::

::: lean prop:lmod-no-ibn
:::

By @thm:lmod-ibn-division, this ring $R$ has no homomorphism to any division ring. The result says that a basis of $V$ can be split into two infinite halves, each in one to one correspondence with the whole; the ring sees this as $R \cong R^2$. For a vector space of finite dimension $d$, $\operatorname{End}_k(V) = M_d(k)$, and $M_d(k)^m \cong M_d(k)^n$ forces $m = n$ by counting dimensions over $k$: an isomorphism of $M_d(k)$-modules is $k$-linear, and the two sides have dimensions $d^2m$ and $d^2n$. The same count over $D$ works for $M_d(D)$.

::: pitfall pit:lmod-rank (Rank without invariant basis number)
Over a ring without invariant basis number, a free module has no well-defined rank, and a square matrix with a one-sided inverse need not be invertible: $t_1s_1 = 1$ while $s_1t_1 \neq 1$.
:::

::: check chk:lmod-free
1. Show that $\mathbb{Z}^2 \not\cong \mathbb{Z}^3$ by @cor:lmod-ibn-commutative with the map $\mathbb{Z} \to \mathbb{F}_2$.
2. In $R = \operatorname{End}_k(V)$, compute $s_1t_1(v_5)$ and $s_2t_2(v_5)$.
3. Write the isomorphism $R^2 \cong R^3$ of @prop:lmod-no-ibn as a pair of matrices.
:::
