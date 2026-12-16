---
title: Abelian groups again
---

Take $R = \mathbb{Z}$. A module over $\mathbb{Z}$ is an abelian group (@prop:modh-abelian-z), so the results of this chapter specialise to the results of A3.

::: corollary cor:snf-abelian-groups (Finitely generated abelian groups)
1. A subgroup of $\mathbb{Z}^n$ is free of rank at most $n$ (@thm:fab-subgroup-free).
2. A finitely generated abelian group is isomorphic to $\mathbb{Z}^s \oplus \mathbb{Z}/d_1 \oplus \dots \oplus \mathbb{Z}/d_t$ with integers $1 < d_1 \mid d_2 \mid \dots \mid d_t$, and $s$ and the $d_i$ are determined by the group (@thm:fab-structure and @thm:fab-uniqueness).
3. It is also isomorphic to $\mathbb{Z}^s$ plus a direct sum of cyclic groups of prime power order, and these orders are determined by the group, with their repetitions.
:::

::: proof
These are @thm:snf-submodule-free, @thm:snf-structure, @thm:snf-uniqueness and @thm:snf-elementary for $R = \mathbb{Z}$. The units of $\mathbb{Z}$ are $\pm 1$, so we can take each $d_i$ positive, and then it is unique.
:::

The proofs in A3 and here run the same algorithm. A3 reduced a matrix over $\mathbb{Z}$ with division with remainder, and the size $|a|$ of an entry went down at each step. Here a Bézout step replaces the division, and the length $\ell(a)$ goes down. So the proofs of this chapter work for every principal ideal domain, also for rings such as $\mathbb{Z}[(1 + \sqrt{-19})/2]$ that have no division with remainder. For $R = F[x]$ the chapter gives the canonical forms of A2, which is the subject of Chapter 10.

The structure theorem also counts things. A subgroup $N$ of index $n$ in $\mathbb{Z}^2$ is a lattice, and the quotient $\mathbb{Z}^2 / N$ is a group of order $n$. By @cor:snf-cyclic-test the quotient is cyclic exactly when $d_1 = 1$, that is, when the entries of a matrix of a basis of $N$ have the gcd $1$.

::: proposition prop:snf-sublattice-count (Subgroups of finite index in the plane)
For each $n \geq 1$, the subgroups of index $n$ in $\mathbb{Z}^2$ are the subgroups spanned by $(a, b)$ and $(0, d)$ with $ad = n$ and $0 \leq b < d$, each once. So there are $\sigma(n) = \sum_{d \mid n} d$ of them. The quotient by such a subgroup is cyclic exactly when $\gcd(a, b, d) = 1$.
:::

::: proof
Let $N$ have index $n$. Then $n \mathbb{Z}^2 \subseteq N$, since $n$ kills the quotient. The vectors of $N$ of the form $(0, y)$ form a subgroup $0 \oplus d\mathbb{Z}$ with $d \geq 1$, since it holds $(0, n)$. The first coordinates of the vectors of $N$ form a subgroup $a\mathbb{Z}$ with $a \geq 1$. Pick $(a, b) \in N$. We can add multiples of $(0, d)$, so there is exactly one such vector with $0 \leq b < d$.

Let $(x, y) \in N$. Then $x = ka$ for some integer $k$, and $(x, y) - k(a, b) = (0, y - kb)$ lies in $N$, so it is a multiple of $(0, d)$. So $(a, b)$ and $(0, d)$ span $N$. The matrix $\begin{pmatrix} a & b \\ 0 & d \end{pmatrix}$ has the determinant $ad$, so the index is $ad$ by @prop:fab-index-det, and $ad = n$. The numbers $a$, $d$ and $b$ are determined by $N$, so different triples give different subgroups. For each divisor $d$ of $n$ there are $d$ choices of $b$, which gives $\sigma(n)$ subgroups.

The quotient is cyclic exactly when $d_1 = 1$. By @prop:snf-minors, $d_1$ is the gcd of the entries $a$, $b$, $0$ and $d$.
:::

@fig:snf-sublattice-count shows the count for $n \leq 40$. For $n$ without a square factor every quotient is cyclic, as @cor:snf-cyclic-test predicts: a group of order $n$ with $\mathbb{Z}/d_1 \oplus \mathbb{Z}/d_2$ and $d_1 \mid d_2$ has $d_1^2 \mid n$. @exr:snf-sublattice-count shows that the number with a cyclic quotient is $n \prod_{p \mid n} (1 + 1/p)$.

::: figure fig:snf-sublattice-count {fig=a4-snf-sublattice-count width=0.95}
The number $\sigma(n)$ of subgroups of index $n$ in $\mathbb{Z}^2$ for $n = 1, \dots, 40$. The lower part of each bar counts the subgroups with a cyclic quotient. The upper part, which is there only when $n$ has a square factor, counts the subgroups with the quotient $\mathbb{Z}/d_1 \oplus \mathbb{Z}/d_2$ and $d_1 > 1$. For $n = 36$ the parts are $72$ and $19$.
:::

::: example ex:snf-index-four (The subgroups of index 4)
The divisors of $4$ give $1 + 2 + 4 = 7$ subgroups. With $a = 4$, $d = 1$: the subgroup spanned by $(4, 0), (0, 1)$. With $a = 2$, $d = 2$: $(2, 0), (0, 2)$ and $(2, 1), (0, 2)$. With $a = 1$, $d = 4$: $(1, b), (0, 4)$ for $b = 0, 1, 2, 3$. Only $2\mathbb{Z}^2$, spanned by $(2, 0)$ and $(0, 2)$, has $\gcd(a, b, d) = 2$. Its quotient is $\mathbb{Z}/2 \oplus \mathbb{Z}/2$. The other six quotients are $\mathbb{Z}/4$.
:::

::: check chk:snf-abelian
1. How many abelian groups of order $72$ are there, up to isomorphism?
2. How many subgroups of index $6$ does $\mathbb{Z}^2$ have, and are all the quotients cyclic?
3. Is the subgroup spanned by $(2, 2)$ and $(0, 4)$ one of the subgroups of @prop:snf-sublattice-count? What is its quotient?
:::
