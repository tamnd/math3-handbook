---
title: Exercises
---

::: exercise exr:snf-two-by-two {level=1}
Find the Smith normal form over $\mathbb{Z}$ of each matrix, and the group $\mathbb{Z}^2 / N$, where $N$ is spanned by the columns.

1. $\begin{pmatrix} 3 & 6 \\ 9 & 12 \end{pmatrix}$.
2. $\begin{pmatrix} 4 & 10 \\ 6 & 14 \end{pmatrix}$.
3. $\begin{pmatrix} 5 & 0 \\ 0 & 7 \end{pmatrix}$.
:::

::: exercise exr:snf-z4-z6-z9 {level=1}
Let $G = \mathbb{Z}/4 \oplus \mathbb{Z}/6 \oplus \mathbb{Z}/9$.

1. Find the elementary divisors and the invariant factors of $G$.
2. Is $G$ isomorphic to $\mathbb{Z}/12 \oplus \mathbb{Z}/18$?
:::

::: exercise exr:snf-order-60 {level=1}
List the abelian groups of order $60$ up to isomorphism. Give each one by its invariant factors and by its elementary divisors.
:::

::: exercise exr:snf-cyclic-sums {level=1}
Which of these modules are cyclic?

1. $\mathbb{Z}/6 \oplus \mathbb{Z}/35$ and $\mathbb{Z}/6 \oplus \mathbb{Z}/9$, over $\mathbb{Z}$.
2. $\mathbb{Q}[x]/(x^2 + 1) \oplus \mathbb{Q}[x]/(x - 1)$, over $\mathbb{Q}[x]$.
3. $\mathbb{Q}[x]/(x - 1) \oplus \mathbb{Q}[x]/(x - 1)$, over $\mathbb{Q}[x]$.
:::

::: exercise exr:snf-order-360 {level=2}
List the abelian groups of order $360$ up to isomorphism, by their invariant factors. How many of them are cyclic?
:::

::: exercise exr:snf-qx-two {level=2}
Over $\mathbb{Q}[x]$, find the Smith normal form of $xI - A$ for each matrix $A$, and describe the module $V_A$ as a direct sum of cyclic modules.

1. $A = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$.
2. $A = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$.
3. $A = \begin{pmatrix} 2 & 0 \\ 0 & 3 \end{pmatrix}$.
:::

::: exercise exr:snf-stacked-basis {level=2}
Let $N \subseteq \mathbb{Z}^2$ be spanned by $(3, 1)$ and $(1, 3)$. Find stacked bases for $N \subseteq \mathbb{Z}^2$, check that they work, and find $\mathbb{Z}^2 / N$.
:::

::: exercise exr:snf-z3-quotient {level=2}
Let $N \subseteq \mathbb{Z}^3$ be spanned by the columns of
$$ A = \begin{pmatrix} 2 & 4 & 4 \\ -6 & 6 & 12 \\ 10 & -4 & -16 \end{pmatrix} . $$
Find the invariant factors and the elementary divisors of $\mathbb{Z}^3 / N$, and check that its order is $|\det A|$.
:::

::: exercise exr:snf-index-p {level=2}
Let $p$ be a prime.

1. Show that a subgroup $N$ of index $p$ in $\mathbb{Z}^n$ contains $p\mathbb{Z}^n$, and that $\mathbb{Z}^n / N \cong \mathbb{Z}/p$.
2. Show that the subgroups of index $p$ correspond to the subspaces of dimension $n - 1$ of $\mathbb{F}_p^n$, and that there are $(p^n - 1)/(p - 1)$ of them.
3. Check the count against @prop:snf-sublattice-count for $n = 2$.
:::

::: exercise exr:snf-not-pid {level=2}
Over $R = \mathbb{Z}[x]$, show that the $1 \times 2$ matrix $\begin{pmatrix} 2 & x \end{pmatrix}$ is not equivalent to a matrix $\begin{pmatrix} d & 0 \end{pmatrix}$. So @thm:snf-smith fails over $\mathbb{Z}[x]$.
:::

::: exercise exr:snf-subgroups-q {level=3}
1. Show that every finitely generated subgroup of $\mathbb{Q}$ is cyclic.
2. Deduce that $\mathbb{Q}$ is not finitely generated as a $\mathbb{Z}$-module.
3. Show that $\mathbb{Q}$ has no torsion elements except $0$. Which hypothesis of @cor:snf-torsion-free fails?
:::

::: exercise exr:snf-unimodular-row {level=3}
Let $R$ be a principal ideal domain, and let $a_1, \dots, a_n \in R$ have the gcd $1$. Show that there is an invertible $n \times n$ matrix over $R$ whose first row is $(a_1, \dots, a_n)$. Find one for $(6, 10, 15)$ over $\mathbb{Z}$.
:::

::: exercise exr:snf-hom-count {level=3}
Let $G = \mathbb{Z}/m_1 \oplus \dots \oplus \mathbb{Z}/m_k$ and $H = \mathbb{Z}/n_1 \oplus \dots \oplus \mathbb{Z}/n_l$.

1. Show that the number of homomorphisms $G \to H$ is $\prod_{i, j} \gcd(m_i, n_j)$. Use @prop:modh-hom-cyclic.
2. Count the homomorphisms $\mathbb{Z}/4 \oplus \mathbb{Z}/6 \to \mathbb{Z}/6 \oplus \mathbb{Z}/8$.
3. Show that two finite abelian groups $G$ and $G'$ with $|\operatorname{Hom}(\mathbb{Z}/q, G)| = |\operatorname{Hom}(\mathbb{Z}/q, G')|$ for every prime power $q$ are isomorphic.
:::

::: exercise exr:snf-sublattice-count {level=3}
Let $n \geq 1$.

1. Show that the subgroups $N$ of $\mathbb{Z}^2$ with $\mathbb{Z}^2 / N \cong \mathbb{Z}/n$ are the kernels of the onto homomorphisms $\mathbb{Z}^2 \to \mathbb{Z}/n$, and that two such maps have the same kernel exactly when they differ by an automorphism of $\mathbb{Z}/n$.
2. Show that there are $n^2 \prod_{p \mid n} (1 - 1/p^2)$ onto homomorphisms $\mathbb{Z}^2 \to \mathbb{Z}/n$.
3. Deduce that the number of these subgroups is $n \prod_{p \mid n} (1 + 1/p)$, and check it for $n = 4$ against @ex:snf-index-four.
:::

::: exercise exr:snf-smith1861 {level=4 source=smith1861}
Smith's paper [@smith1861] works with a rectangular matrix of integers. Find where it defines the invariants of the matrix by the gcds of its minors, and where it proves that a matrix can be brought to a diagonal form. Compare the statements with @thm:snf-smith and @prop:snf-minors. Which steps of the proof of @thm:snf-smith does Smith's proof use?
:::

::: exercise exr:snf-frobenius1879 {level=4 source=frobenius1879}
Frobenius [@frobenius1879] treats matrices of integers and matrices of polynomials together. Find his name for the invariant factors, and his proof that two matrices of the same size are equivalent exactly when they have the same invariant factors. Compare it with the proof of @thm:snf-uniqueness, which uses modules in place of matrices.
:::

::: exercise exr:snf-kaplansky1949 {level=4 source=kaplansky1949}
Kaplansky [@kaplansky1949] calls a commutative ring $R$ an *elementary divisor ring* when every matrix over $R$ is equivalent to a diagonal matrix whose diagonal entries divide one another in turn.

1. Read the definition in the paper, and check that a principal ideal domain is an elementary divisor ring.
2. A domain is a *Bézout domain* when each ideal with two generators is principal. Show that an elementary divisor domain is a Bézout domain. Use the matrix $\begin{pmatrix} a & b \end{pmatrix}$.
:::

::: exercise exr:snf-compute {level=2 compute=true}
Use the package `examples/A4/smith`.

1. Find the Smith normal form of the $6 \times 6$ matrix $G$ with the entries $\gcd(i, j)$. Check that the product of the invariant factors is $\det G = \varphi(1)\varphi(2)\cdots\varphi(6) = 32$, where $\varphi$ is Euler's function.
2. Do the same for the $8 \times 8$ matrix, and compare.
3. Pick $2 \times 2$ matrices with entries from $-10$ to $10$ at random, and keep those with $\det A \neq 0$. Estimate the part of them for which $\mathbb{Z}^2 / A\mathbb{Z}^2$ is cyclic. Compare it with $1/\zeta(4) = 90/\pi^4 \approx 0.924$, the density of the integer quadruples with the gcd $1$.
:::

## Talk about it

- The structure theorem has two forms, by invariant factors and by elementary divisors. Discuss with a friend which form makes it easier to count the groups of a given order, and which form makes it easier to read off the least number of generators.
- The proof of @thm:snf-smith needs only that each pair of elements has a gcd that is a combination of them. Talk about where the proof would break over $\mathbb{Z}[x]$, and why the length $\ell(a)$ is needed.
- Over a field every module is free, and the structure theorem says only that a vector space has a dimension. Explain what new information the theorem gives over $\mathbb{Z}$, and what it gives over $F[x]$.
- A small project: for each $n$ up to $200$, count the abelian groups of order $n$, and find the $n$ with the most groups.
