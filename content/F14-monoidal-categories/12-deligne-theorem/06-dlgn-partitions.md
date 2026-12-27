---
title: Representations of a symmetric group with t points
---

Let $S_n$ act on $V = K^n$ by permuting the basis $v_1, \dots, v_n$. Which linear maps $V \otimes V \to V$ commute with the action? The entries $a_{ij, k}$ of such a map are constant on the orbits of $S_n$ on the triples $(i, j, k)$. An orbit is determined by the places where the triple has equal numbers. For three places there are 5 cases: all equal, two equal in 3 ways, no two equal. The last case needs $n \geq 3$.

So the maps between tensor powers of $V$ are described by partitions of finite sets, and $n$ enters in two ways only. It counts colors, and it bounds the number of blocks. We keep the partitions and replace $n$ by a scalar.

## Partition diagrams

A *partition diagram* $\pi$ from $k$ to $l$ is a partition of a set with $k$ upper and $l$ lower points into blocks. A picture joins points of one block by strands, and it does not matter which points of a block we join. Let $\sigma$ be a diagram from $l$ to $m$. We put $\sigma$ below $\pi$ and join them at the $l$ middle points. The components that have an outer point give a diagram $\sigma \cdot \pi$ from $k$ to $m$. The other components have only middle points. They are *lost*, and $\operatorname{lost}(\sigma, \pi)$ is their number (@fig:dlgn-partitions).

::: figure fig:dlgn-partitions {fig=f14-dlgn-partitions width=0.95}
The composite of $\pi$ from 3 to 4 and $\sigma$ from 4 to 2. The dashed component has no outer point. It is lost and gives the factor $t$.
:::

::: definition def:dlgn-partition-category (Partition category)
Let $K$ be a field and $t \in K$. In the *partition category* $\mathsf{Par}(t)$ the objects are the numbers $0, 1, 2, \dots$, and $\operatorname{Hom}(k, l)$ is the vector space with the partition diagrams from $k$ to $l$ as a basis. The composition is bilinear with
$$ \sigma \circ \pi = t^{\operatorname{lost}(\sigma, \pi)} \; \sigma \cdot \pi . $$ {#eq:dlgn-partition-composite}
The tensor product is $k \otimes l = k + l$, with diagrams side by side.
:::

In a stack of three diagrams both ways to compose give the same outer diagram, and both count each component without an outer point once. So the composition is associative. A permutation of $n$ points is a diagram with $n$ blocks, and these diagrams give a symmetry. The two diagrams with one block on two points, both above or both below, satisfy the zigzag identities, so each object is its own dual. The closed diagram of the object $1$ is one lost component, and so $\dim 1 = t$. The program finds the components: for each middle point $m$ it joins a block of `b` to one of `a`.

```go file=examples/F14/partitions/partitions.go region=mul
low := b.Blocks()
for m := range b.Down {
    parent[find(b.Block[b.Up+m])] = find(low + a.Block[m])
}
```

::: definition def:dlgn-deligne-category (Deligne category)
Let $K$ have characteristic 0 and let $t \in K$. The **Deligne category** $\operatorname{Rep}(S_t)$ is the envelope $\operatorname{Kar}(\mathsf{Par}(t)^{\oplus})$ of @prop:cody-linear. We write $X$ for the object $1$.
:::

The tensor product, the symmetry and the duals extend to sums and to images of idempotents. So $\operatorname{Rep}(S_t)$ is a compact closed linear monoidal category over $K$. It has $\operatorname{End}(I) = K$, since there is one partition of no points, and $\dim X = t$. Each object is a direct summand of a finite sum of powers $X^{\otimes k}$. There is no group $S_t$, only the category.

::: example ex:dlgn-standard (The first summands)
The algebra $\operatorname{End}(X)$ has the basis $1, e$, where $e$ has two blocks, one point each. In $e \circ e$ one component is lost, so $e^2 = t e$. Let $t \neq 0$. Then $\frac{1}{t} e$ is an idempotent that factors through $I$, and $X \cong I \oplus X'$ with $\dim X' = t - 1$. For $t = n$ this is the splitting of $K^n$ into the constant vectors and the vectors with the sum of coordinates $0$. For $t = 0$ we have $e^2 = 0$, and $X$ does not split.
:::

## At a natural number

Let $V = K^n$. A *coloring* of the points of a diagram gives each point one of the numbers $1, \dots, n$. The matrix $F(\pi)$ of a linear map $V^{\otimes k} \to V^{\otimes l}$ has rows and columns numbered by the colorings of the lower and of the upper points. The entry is $1$ if the coloring of all $k + l$ points is constant on each block of $\pi$, and $0$ otherwise.

::: theorem thm:dlgn-partition-functor (Partition diagrams and the symmetric group)
Let $K$ be a field, let $n \geq 0$, and let $t$ be the image of $n$ in $K$.

1. Then $k \mapsto V^{\otimes k}$, $\pi \mapsto F(\pi)$ is a $K$-linear symmetric strong monoidal functor from $\mathsf{Par}(t)$ to $\operatorname{Rep}_K(S_n)$.
2. It is full: each map $V^{\otimes k} \to V^{\otimes l}$ of representations of $S_n$ is a linear combination of matrices $F(\pi)$.
3. The space $\operatorname{Hom}(k, l)$ has a basis $(x_\pi)$, numbered by the partition diagrams, such that the $x_\pi$ with more than $n$ blocks are a basis of the kernel of $F$. So $F$ is injective on $\operatorname{Hom}(k, l)$ exactly if $k + l \leq n$.
:::

::: proof
*Part 1.* The entry of $F(\sigma) F(\pi)$ at an outer coloring is the number of ways to color the middle points such that each component of the stack has one color. If the outer coloring is not constant on a block of $\sigma \cdot \pi$, there is no way. Otherwise the outer points fix the colors of their components, and each lost component has $n$ free choices. So $F(\sigma) F(\pi) = n^{\operatorname{lost}(\sigma, \pi)} F(\sigma \cdot \pi)$. A coloring of two diagrams side by side is constant on the blocks exactly if both parts are, so $F(\pi \otimes \rho) = F(\pi) \otimes F(\rho)$. The diagram of a permutation gives the matrix that permutes the tensor factors. A permutation of the colors does not change the condition on a coloring, so $F(\pi)$ commutes with $S_n$.

*Part 2.* The *pattern* of a coloring of $k + l$ points is the partition in which two points are together if they have the same color. It has at most $n$ blocks, and each partition with at most $n$ blocks is a pattern. Two colorings are in one orbit of $S_n$ exactly if they have the same pattern. For a partition $\mu$ let $M_\mu$ be the matrix with the entry $1$ at the colorings of pattern $\mu$ and $0$ elsewhere. It is $0$ if $\mu$ has more than $n$ blocks. The other $M_\mu$ are a basis of the maps that commute with $S_n$, since the entries of such a map are constant on orbits.

We write $\mu \geq \pi$ if each block of $\pi$ is contained in a block of $\mu$. A coloring is constant on the blocks of $\pi$ exactly if its pattern $\mu$ satisfies $\mu \geq \pi$. So
$$ F(\pi) = \sum_{\mu \geq \pi} M_\mu . $$ {#eq:dlgn-patterns}
In $\operatorname{Hom}(k, l)$ we define $x_\pi$ by $x_\pi = \pi - \sum_{\mu > \pi} x_\mu$, first for the partition with one block and then for finer ones. By induction $x_\pi$ is $\pi$ plus a combination of diagrams $\mu > \pi$, so the $x_\pi$ are a basis. By induction again, @eq:dlgn-patterns gives $F(x_\pi) = M_\pi$. So each $M_\pi$ is in the image of $F$, and this is part 2.

*Part 3.* The map $F$ sends the $x_\pi$ with at most $n$ blocks to a basis of its image, and the others to $0$. So the others are a basis of the kernel. There is a partition of $k + l$ points with more than $n$ blocks exactly if $k + l > n$.
:::

For $k = l = 2$ the diagrams with at most $n$ blocks are counted in @fig:dlgn-ranks.

::: figure fig:dlgn-ranks {fig=f14-dlgn-ranks width=0.95}
The 15 partition diagrams from 2 to 2, in groups with 1, 2, 3 and 4 blocks. The bracket for $n$ ends after the last diagram with at most $n$ blocks. Its number is the dimension of the space of endomorphisms of $V \otimes V$ that commute with $S_n$.
:::

For $n = 1$ and $k = l = 1$ the kernel has the basis $x_e = e - 1$: on a line the two diagrams of @ex:dlgn-standard have the same matrix $(1)$.

::: corollary cor:dlgn-interpolation (From the Deligne category to representations)
Let $K$ have characteristic 0. For $t = n$ the functor $F$ extends to a $K$-linear symmetric strong monoidal functor $\operatorname{Rep}(S_t) \to \operatorname{Rep}_K(S_n)$. It is full, and each representation of finite dimension is isomorphic to an image.
:::

::: proof
In $\operatorname{Rep}_K(S_n)$ there are direct sums and each idempotent splits, so $F$ extends by @prop:cody-linear. For idempotents $d$ on $Y$ and $d'$ on $Y'$ a map from the image of $F(d)$ to that of $F(d')$ is a map $F(d') \, h \, F(d)$. Here $h = F(h')$ for some $h'$, by part 2 of the theorem on each summand. So the extension is full.

The vectors $v_{w(1)} \otimes \dots \otimes v_{w(n)}$ with $w \in S_n$ are a part of the basis of $V^{\otimes n}$ that $S_n$ permutes, and they span a copy of $K[S_n]$. So $K[S_n]$ is a direct summand of $V^{\otimes n}$. Each representation $W$ is a quotient of some $K[S_n]^m$, and by @thm:rphf-maschke it is a direct summand. So $W$ is the image of an idempotent $F(a)$, with $a \in \operatorname{End}(Y)$ and $Y = (X^{\otimes n})^m$. We need an idempotent in place of $a$. The algebra $K[a]$ has finite dimension, so it is a finite product of local algebras $A_i$. The algebra $K[F(a)]$ is the product of quotients of the $A_i$, and each quotient is $0$ or local. The idempotents of a product of local algebras are the vectors with entries $0$ and $1$, so $F(a)$ is the image of such an idempotent of $K[a]$.
:::

## No functor to super spaces

For which $t$ can $\operatorname{Rep}(S_t)$ come from a group or a super group? At a natural number the category has a functor to spaces with a large kernel. Elsewhere we need one more fact.

::: theorem thm:dlgn-generic (Deligne)
Let $K$ be a field of characteristic 0, and let $t \in K$ be no natural number. Then $\operatorname{Rep}(S_t)$ is an abelian category and it is semisimple.
:::

This is stated here without proof [@deligne2007, Theorem 2.18], see also [@comesostrik2011].

::: proposition prop:dlgn-no-fibre (The Deligne category has no functor to super spaces)
By @thm:dlgn-generic, which we state without proof, the following holds. Let $K$ be a field of characteristic 0, and let $t \in K$ be no natural number.

1. There is no $K$-linear symmetric strong monoidal functor from $\operatorname{Rep}(S_t)$ to the category $\mathsf{sVect}_K$ of super spaces of finite dimension.
2. No Schur functor kills $X$, and $\operatorname{length}(X^{\otimes n}) \geq \sqrt{n!}$ for all $n$. So $X$ does not have moderate growth.
:::

::: proof
*Part 1, if $t$ is not an integer.* A strong monoidal functor $F$ keeps duals (@prop:rgpv-functor-dual). If it is symmetric, it keeps traces, since @eq:rgpv-symmetric-trace contains only the duals and the symmetry. So $\dim F(X) = t$. But the dimension of a super space is an integer $p - q$. This case does not use @thm:dlgn-generic.

*Part 1, if $t$ is a negative integer.* In a semisimple category each short exact sequence splits, so each additive functor is exact. Assume that $F$ exists. We forget the degrees and get an exact strong monoidal functor to $\mathsf{Vect}_K$, which is faithful by @cor:rgpv-faithful. Let $N$ be the number of basis vectors of $F(X)$, even and odd. Then
$$ \dim \operatorname{End}(X^{\otimes n}) \leq \dim \operatorname{End}_K(F(X)^{\otimes n}) = N^{2n} . $$
The left side is the number of partitions of $2n$ points. The diagrams of permutations are among them, so it is at least $n!$. But $n! \leq N^{2n}$ is false for large $n$, as we saw in the proof of @prop:dlgn-growth-schur.

*Part 2.* Different permutations of $n$ points are different partition diagrams, and the diagrams are a basis of $\operatorname{End}(X^{\otimes n})$. So the homomorphism $P \colon K[S_n] \to \operatorname{End}(X^{\otimes n})$ is injective. Hence $P(e_\lambda) \neq 0$ and $S_\lambda(X) \neq 0$ for each $\lambda$. By @thm:dlgn-generic the category is abelian, so part 1 of @prop:dlgn-growth-schur gives the bound, and part 2 gives the last claim.
:::

For $t = -1$ the object $X$ has the dimension of the odd line. But the symmetric square of the odd line is $0$, and no Schur functor kills $X$. So we cannot see from the dimension if a category comes from a super group.

::: check chk:dlgn-partitions
1. How many partition diagrams from 2 to 1 are there? Which $x_\pi$ among them does $F$ kill for $n = 2$?
2. Let $b$ be the diagram from 2 to 2 with the two upper points in one block and the two lower points in the other. Compute $b \circ b$. For which $t$ is some nonzero multiple of $b$ an idempotent?
3. At $t = 3$ the category $\operatorname{Rep}(S_t)$ has a functor to spaces. Which step of the proof of @prop:dlgn-no-fibre fails there?
:::
