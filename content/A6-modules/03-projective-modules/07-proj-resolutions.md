---
title: Resolutions
---

## Resolving a module

A presentation @eq:proj-presentation describes a module by generators and relations. The relations have relations of their own, and so on. Continuing gives a resolution.

::: definition def:proj-resolution (Projective resolution)
A **projective resolution** of a left $R$-module $M$ is an exact sequence
$$ \cdots \to P_2 \xrightarrow{d_2} P_1 \xrightarrow{d_1} P_0 \xrightarrow{\varepsilon} M \to 0 $$
in which every $P_i$ is projective. It is a free resolution when every $P_i$ is free. It has length $t$ when $P_t \neq 0$ and $P_i = 0$ for $i > t$.
:::

::: lean def:proj-resolution
:::

Leave out $M$. Then $P$ is a chain complex in the sense of @def:exsq-chain-complex, and exactness says $H_k(P) = 0$ for $k \geq 1$ and $H_0(P) = P_0 / \operatorname{im} d_1 \cong M$. So a resolution replaces $M$ by a complex of projective modules with the same homology. A10 computes with such complexes.

Every module has a free resolution. Choose an onto map $\varepsilon: F_0 \to M$ from a free module (@prop:modh-quotient-of-free). Choose an onto map from a free module $F_1$ to $\ker \varepsilon$, and let $d_1$ be its composite with the inclusion $\ker \varepsilon \to F_0$. Then $\operatorname{im} d_1 = \ker \varepsilon$. Go on with $\ker d_1$, and so on. If $R$ is commutative and Noetherian and $M$ is finitely generated, each kernel is finitely generated, so each $F_i$ can be $R^{n_i}$.

::: example ex:proj-resolution-zn (Over the integers)
For $n \geq 1$ the sequence $0 \to \mathbb{Z} \xrightarrow{\ n\ } \mathbb{Z} \to \mathbb{Z}/n \to 0$ is a free resolution of $\mathbb{Z}/n$ of length $1$. More generally, let $R$ be a principal ideal domain and $M = R^p / AR^q$. The image $AR^q$ is a submodule of $R^p$, so it is free (@thm:snf-submodule-free), say of rank $r$. A basis of it gives a one to one map $d_1: R^r \to R^p$ with image $AR^q$, and
$$ 0 \to R^r \xrightarrow{d_1} R^p \to M \to 0 $$
is a free resolution of length at most $1$. So over a principal ideal domain every finitely generated module has a free resolution of length at most $1$.
:::

The Smith normal form finds $d_1$. If $D = PAQ$ with $P$ and $Q$ invertible and $D$ diagonal of rank $r$, then $AQ = P^{-1}D$. Its columns after the first $r$ are $0$, and its first $r$ columns are $P^{-1}$ applied to $d_je_j$ with $d_j \neq 0$, so they are linearly independent. Since $Q$ is invertible, $AQ$ and $A$ have the same image.

::: algorithm alg:proj-resolution (A free resolution over a Euclidean domain) {lean="none: this library has not stated the steps of the algorithm yet"}
Input: an $n \times m$ matrix $A$ over $\mathbb{Z}$ or $\mathbb{Q}[x]$. Output: an $n \times r$ matrix $d_1$ with linearly independent columns and the same image as $A$, so that $0 \to R^r \xrightarrow{d_1} R^n \to R^n/AR^m \to 0$ is a free resolution.

1. Compute the Smith normal form $D = PAQ$ and its rank $r$.
2. Compute $AQ$, and check that its columns after the first $r$ are $0$.
3. Return the first $r$ columns of $AQ$.
:::

The steps in `examples/A6/projective`, with the Smith normal form of `examples/A4/smith`:

```go file=examples/A6/projective/projective.go region=resolution
s := smith.Smith(R, a)
aq := smith.MatMul(R, a, s.Q)
d1 := make([][]T, len(a))
for i := range a {
    for j := range aq[i] {
        if j >= s.Rank && !R.IsZero(aq[i][j]) {
            return nil, errors.New("projective: a Q has a nonzero column after the rank")
        }
    }
    d1[i] = aq[i][:s.Rank]
}
```

The tests resolve $\mathbb{Z}^2/A\mathbb{Z}^2 \cong \mathbb{Z}/2 \oplus \mathbb{Z}/4$ for the matrix $A$ of @ex:proj-presentations, where $d_1$ is square with $|\det d_1| = 8$, the order of the module. They also resolve $\mathbb{Z}/2$, presented by the row $(2\ 4)$, and the zero module, presented by $(2\ 3)$, where $d_1 = (\pm 1)$. Over $\mathbb{Q}[x]$, the row $(x^2\ x^3)$ presents $\mathbb{Q}[x]/(x^2)$, and the test finds $d_1 = (x^2)$ up to a unit.

## Two variables

Over $R = k[x, y]$ the module $k = R/(x, y)$, on which $x$ and $y$ act as $0$, needs a longer resolution.

::: theorem thm:proj-koszul (The Koszul resolution) {lean="none: exactness of the Koszul complex needs the complex and a long homotopy argument, which are not in Lean yet"}
Let $R = k[x, y]$ with $k$ a field, and let $\varepsilon: R \to k$ send a polynomial to its constant term. The sequence
$$ 0 \to R \xrightarrow{d_2} R^2 \xrightarrow{d_1} R \xrightarrow{\varepsilon} k \to 0, \qquad d_2(r) = \begin{pmatrix} -yr \\ xr \end{pmatrix}, \quad d_1\begin{pmatrix} a \\ b \end{pmatrix} = xa + yb , $$ {#eq:proj-koszul}
is exact. So it is a free resolution of $k$ of length $2$.
:::

::: proof
The map $\varepsilon$ is onto, and its kernel is the set of polynomials with constant term $0$, which is the ideal $(x, y) = \operatorname{im} d_1$. The map $d_2$ is one to one, since $xr = 0$ forces $r = 0$ in the domain $R$. Also $d_1d_2(r) = -xyr + yxr = 0$, so $\operatorname{im} d_2 \subseteq \ker d_1$. Conversely, let $xa + yb = 0$. The ring $R$ is a unique factorization domain (@thm:pring-ufd), and $y$ is a prime element that does not divide $x$. Since $y$ divides $xa = -yb$, it divides $a$: $a = yc$. Then $xyc = -yb$ gives $b = -xc$, and $(a, b) = (yc, -xc) = d_2(-c)$.
:::

@fig:proj-koszul shows the resolution on the monomials. The ideal $\ker \varepsilon = (x, y)$ is not principal, since a generator would divide both $x$ and $y$ and so be a nonzero constant. So $P_1$ needs rank $2$; the overlap of $xR$ and $yR$ is what $d_2$ records.

::: figure fig:proj-koszul {fig=a6-proj-koszul width=0.95}
The Koszul complex $0 \to R \to R^2 \to R \to k \to 0$ over $R = k[x, y]$, with the maps $(-y, x)^{\mathsf{T}}$ and $(x\ y)$. The images $xR$ and $yR$ cover every monomial except $1$, which gives the cokernel $k$. They overlap in $xyR$, which is isomorphic to $\ker (x\ y) = R(-y, x)$, and that is the image of the first map.
:::

The resolution @eq:proj-koszul is the case $n = 2$ of a general construction. For elements $x_1, \dots, x_n$ of a commutative ring $R$, the **Koszul complex** has the exterior power $\Lambda^p R^n$ in degree $p$, defined as in A2 for vector spaces. The proof of @thm:wedge-basis gives the basis $e_S$ of $\Lambda^p R^n$ word for word. The differential of the complex is
$$ d(e_{i_1} \wedge \cdots \wedge e_{i_p}) = \sum_{j = 1}^{p} (-1)^{j + 1} x_{i_j} \, e_{i_1} \wedge \cdots \wedge \widehat{e_{i_j}} \wedge \cdots \wedge e_{i_p} , $$
where the hat marks the factor that is left out. For $n = 2$ it sends $e_1 \wedge e_2$ to $x_1e_2 - x_2e_1$ and $e_i$ to $x_i$, which is @eq:proj-koszul. For $R = k[x_1, \dots, x_n]$ the Koszul complex of $x_1, \dots, x_n$ is a free resolution of $k$ of length $n$. Hilbert proved that no module needs more [@hilbert1890].

::: theorem thm:proj-syzygy (Hilbert's syzygy theorem) {lean="none: the Hilbert syzygy theorem is not in Mathlib"}
Let $k$ be a field. Every finitely generated module over $k[x_1, \dots, x_n]$ has a free resolution of length at most $n$ by finitely generated free modules.
:::

We state it without proof; A10 proves it.

## A resolution that never stops

::: proposition prop:proj-periodic (A periodic resolution) {lean="none: the periodic resolution needs an infinite complex and a proof that it is exact, which are not in Lean yet"}
Let $k$ be a field, $R = k[x]/(x^2)$, and $\varepsilon: R \to k$, $a + bx \mapsto a$.

1. The sequence $\cdots \xrightarrow{x} R \xrightarrow{x} R \xrightarrow{x} R \xrightarrow{\varepsilon} k \to 0$, with every map after $\varepsilon$ the multiplication by $x$, is a free resolution of $k$.
2. $k$ has no free resolution of finite length by finitely generated free $R$-modules.
:::

::: proof
1. Multiplication by $x$ sends $a + bx$ to $ax$. So its kernel and its image are both the line $kx$, and $kx$ is also the kernel of $\varepsilon$. So the sequence is exact at every place.

2. Suppose $0 \to R^{n_t} \to \cdots \to R^{n_0} \to k \to 0$ is exact. Each term is a vector space over $k$ of finite dimension, and $\dim_k R^{n_i} = 2n_i$. The alternating sum of the dimensions in an exact sequence is $0$ (@exr:exsq-alternating), so $1 = \dim_k k = 2n_0 - 2n_1 + 2n_2 - \cdots \pm 2n_t$. The right side is even, which is impossible.
:::

@fig:proj-periodic draws the resolution. The ring $k[x]/(x^2)$ is not a polynomial ring, and Hilbert's theorem fails for it. The ring $R$ is local (@exr:proj-kaplansky, part 4), so every finitely generated projective $R$-module is free by @exr:proj-kaplansky, so part 2 also rules out finite projective resolutions by finitely generated modules. A10 measures this with the projective dimension: $k$ has projective dimension $1$ over $k[x]$, $2$ over $k[x, y]$, and infinite projective dimension over $k[x]/(x^2)$.

::: figure fig:proj-periodic {fig=a6-proj-periodic width=0.95}
Over $R = k[x]/(x^2)$, multiplication by $x$ sends $1 \mapsto x$ and $x \mapsto 0$. Its kernel and its image are both the line $kx$, which is also the kernel of the augmentation $\varepsilon: R \to k$. So $\cdots \to R \xrightarrow{x} R \xrightarrow{x} R \xrightarrow{\varepsilon} k \to 0$ is a free resolution of $k$ that never stops.
:::

::: check chk:proj-resolutions
1. Write a free resolution of $\mathbb{Z}/4 \oplus \mathbb{Z}/6$ over $\mathbb{Z}$.
2. In @eq:proj-koszul, find $d_1$ of the element $(y, -x)$ and an element $r$ with $d_2(r) = (y, -x)$.
3. Over $R = k[x]/(x^2)$, is the sequence $0 \to kx \to R \to k \to 0$ a free resolution of $k$?
:::
