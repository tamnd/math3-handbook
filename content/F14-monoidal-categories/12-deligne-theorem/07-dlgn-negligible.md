---
title: Negligible morphisms
---

Let $t = 1$, and let $e \colon X \to X$ be the diagram with two blocks of @ex:dlgn-standard. Then $e - 1 \neq 0$. Can a trace see this morphism? We have $e^2 = e$ and $\operatorname{tr}(e) = \operatorname{tr}(1) = 1$, so $\operatorname{tr}(g(e - 1)) = 0$ for $g = 1$ and for $g = e$, and these two are a basis of $\operatorname{End}(X)$. No trace sees it. The functor to the representations of $S_1$ sends it to $0$. What do we get if we send all such morphisms to $0$?

::: definition def:dlgn-tensor-ideal (Tensor ideal)
Let $\mathcal{C}$ be a linear monoidal category over a field $K$. A **tensor ideal** $\mathcal{J}$ of $\mathcal{C}$ consists of a subspace $\mathcal{J}(X, Y) \subseteq \operatorname{Hom}(X, Y)$ for all objects $X, Y$ such that for each $f \in \mathcal{J}(X, Y)$

- $g f h$ is in $\mathcal{J}$ for all morphisms $h$ to $X$ and $g$ from $Y$;
- $f \otimes 1_Z$ and $1_Z \otimes f$ are in $\mathcal{J}$ for each object $Z$.

The *quotient* $\mathcal{C} / \mathcal{J}$ has the objects of $\mathcal{C}$ and the morphisms $\operatorname{Hom}(X, Y) / \mathcal{J}(X, Y)$.
:::

Composition and $\otimes$ are well defined on classes, since $f \otimes g = (f \otimes 1)(1 \otimes g)$. The associator, the duals, a pivotal structure and a symmetry of $\mathcal{C}$ give those of the quotient, and their equations stay true. The kernel of a $K$-linear strong monoidal functor is a tensor ideal. If $1_I \in \mathcal{J}$, then all $1_X = 1_I \otimes 1_X$ are in $\mathcal{J}$, and $\mathcal{J}$ contains every morphism. If $1_I \notin \mathcal{J}$, then $\mathcal{J}$ is *proper*.

::: definition def:dlgn-negligible (Negligible morphism)
A morphism $f \colon X \to Y$ of a spherical category is **negligible** if $\operatorname{tr}(g f) = 0$ for all $g \colon Y \to X$.
:::

::: theorem thm:dlgn-negligible (The largest proper tensor ideal)
Let $\mathcal{C}$ be a spherical category that is a linear monoidal category over $K$ with $\operatorname{End}(I) = K$. The negligible morphisms form a proper tensor ideal $\mathcal{N}$, and $\mathcal{N}$ contains each proper tensor ideal of $\mathcal{C}$. In $\mathcal{C} / \mathcal{N}$ only $0$ is negligible.
:::

::: proof
*$\mathcal{N}$ is a tensor ideal.* The trace is linear, so $\mathcal{N}(X, Y)$ is a subspace. Let $f \colon X \to Y$ be negligible. For $h \colon X' \to X$, $k \colon Y \to Y'$ and $g \colon Y' \to X'$ part 1 of @prop:rgpv-trace-rules gives $\operatorname{tr}(g k f h) = \operatorname{tr}((h g k) f) = 0$. For $g \colon Y \otimes Z \to X \otimes Z$ we close the strand $Z$. By parts 2 and 1 of @lem:dlgn-partial-trace
$$ \operatorname{tr}(g \circ (f \otimes 1_Z)) = \operatorname{tr}(\operatorname{ptr}_Z(g \circ (f \otimes 1_Z))) = \operatorname{tr}(\operatorname{ptr}_Z(g) \circ f) = 0 . $$
For $1_Z \otimes f$ we close $Z$ on the left. The mirror image of the lemma holds for the left trace, and the category is spherical, so the left trace is $\operatorname{tr}$. Finally $\operatorname{tr}(1_I) = 1$, so $\mathcal{N}$ is proper.

*It is the largest one.* Let $\mathcal{J}$ be a proper tensor ideal, $f \in \mathcal{J}(X, Y)$ and $g \colon Y \to X$. The trace of $g f$ is a composite with $g f \otimes 1_{X^*}$, so it is in $\mathcal{J}(I, I)$. This is a subspace of $\operatorname{End}(I) = K$ without $1_I$, so it is $0$. Hence $f$ is negligible.

*The quotient.* The functor to $\mathcal{C} / \mathcal{N}$ keeps traces. If the class of $f$ is negligible there, then $\operatorname{tr}(g f) = 0$ for all $g$, and $f \in \mathcal{N}$.
:::

::: example ex:dlgn-natural-quotient (The Deligne category at a natural number)
Let $K$ have characteristic 0 and $t = n$. The functor $F \colon \operatorname{Rep}(S_t) \to \operatorname{Rep}_K(S_n)$ of @cor:dlgn-interpolation is full and keeps traces. So $f$ is negligible exactly if $F(f)$ is negligible. In $\operatorname{Rep}_K(S_n)$ this holds only for $0$: if $a \colon V \to W$ is not $0$, then by @thm:rphf-maschke there is $b \colon W \to V$ such that $b a$ is a projection onto a complement of $\ker a$. Its trace is the rank of $a$, and this is not $0$ in $K$. So the kernel of $F$ is $\mathcal{N}$, and $F$ gives an equivalence $\operatorname{Rep}(S_t) / \mathcal{N} \simeq \operatorname{Rep}_K(S_n)$. So the diagrams and their traces know the representations of $S_n$.
:::

## The quotient is semisimple

An object is *indecomposable* if it is not $0$ and not a direct sum of two nonzero objects.

::: theorem thm:dlgn-semisimplification (Semisimplification)
Let $\mathcal{C}$ be as in @thm:dlgn-negligible. Assume also that $\mathcal{C}$ has finite direct sums and split idempotents, that all spaces $\operatorname{Hom}(X, Y)$ have finite dimension, and that each nilpotent endomorphism has the trace $0$. Then:

1. the category $\mathcal{C} / \mathcal{N}$ is abelian, and each object is a finite direct sum of simple objects;
2. an indecomposable object $X$ of $\mathcal{C}$ becomes $0$ in $\mathcal{C} / \mathcal{N}$ if $1_X$ is negligible, and simple otherwise. This gives a bijection between the isomorphism classes of the indecomposable objects of $\mathcal{C}$ with $1_X \notin \mathcal{N}$ and those of the simple objects of $\mathcal{C} / \mathcal{N}$;
3. if $\operatorname{End}(X)$ is $K$ plus a nilpotent ideal, then $1_X$ is negligible exactly if $\dim X = 0$.
:::

The category $\mathcal{C} / \mathcal{N}$ is the **semisimplification** of $\mathcal{C}$.

::: proof
Let $A = \operatorname{End}_{\mathcal{C}}(X)$ with the radical $R$, the largest nilpotent ideal of $A$. For $r \in R$ and $g \in A$ the element $g r$ is nilpotent, so $\operatorname{tr}(g r) = 0$. Hence $R \subseteq \mathcal{N}(X, X)$, and the algebra $\overline{A} = A / \mathcal{N}(X, X)$ is a quotient of the semisimple algebra $A / R$.

*Step 1: indecomposable objects.* Since $\operatorname{End}(X)$ has finite dimension, each object of $\mathcal{C}$ is a finite direct sum of indecomposable ones. Let $X$ be indecomposable. Idempotents split in $\mathcal{C}$, so $A$ has only the idempotents $0$ and $1$. Idempotents of $A / R$ lift to $A$, since $R$ is nilpotent. So the semisimple algebra $A / R$ has only the idempotents $0$ and $1$ too, and it is a division algebra. Its quotient $\overline{A}$ is $0$ or $A / R$. It is $0$ exactly if $1_X \in \mathcal{N}$.

*Step 2: morphisms between them.* Let $X$ and $Y$ be indecomposable in $\mathcal{C}$, with $1_X, 1_Y \notin \mathcal{N}$, and let $f \colon X \to Y$ be not negligible. There is $g$ with $\operatorname{tr}(g f) = \operatorname{tr}(f g) \neq 0$. So $g f \notin R$. An element of $A$ that is not in $R$ is invertible modulo $R$, and then it is invertible. The same holds for $f g$ in $\operatorname{End}(Y)$. So $f$ is an isomorphism, already in $\mathcal{C}$.

*Step 3: the quotient.* By steps 1 and 2 each object of $\mathcal{C} / \mathcal{N}$ is a sum of objects $S_i^{m_i}$, where $D_i = \operatorname{End}(S_i)$ is a division algebra and there is no nonzero morphism between $S_i$ and $S_j$ for $i \neq j$. So a morphism is a finite family of matrices over the $D_i$. Row reduction gives a kernel and a cokernel, and each injective matrix is a kernel and each surjective one a cokernel. The $S_i$ are simple. This is part 1, and part 2 is contained in steps 1 and 2.

*Part 3.* Write $g \in \operatorname{End}(X)$ as $c + r$ with $c \in K$ and $r$ nilpotent. Then $\operatorname{tr}(g) = c \dim X$.
:::

If $\mathcal{C}$ is compact closed, then the quotient is too. The condition on nilpotent endomorphisms holds if there is a symmetric strong monoidal $K$-linear functor to $\mathsf{Vect}_K$, since such a functor keeps traces.

## The Verlinde category

Let $K$ be a field of characteristic $p > 0$ and $\mathbb{Z}/p = \langle g \rangle$. By @prop:modr-cyclic-p the indecomposable representations of $\mathbb{Z}/p$ are $J_1, \dots, J_p$, where $g$ acts on $J_j = K[x] / ((x - 1)^j)$ as the multiplication by $x$. This is one Jordan block of size $j$ with the eigenvalue 1. Its endomorphisms are the multiplications by elements of $J_j$, that is, $K$ plus a nilpotent ideal. Its dimension in $K$ is $j$. This is $0$ only for $j = p$.

::: definition def:dlgn-verlinde (Verlinde category)
Let $K$ be a field of characteristic $p > 0$. The **Verlinde category** $\mathsf{Ver}_p$ is the semisimplification of $\operatorname{Rep}_K(\mathbb{Z}/p)$. We write $L_j$ for the image of $J_j$.
:::

So $\mathsf{Ver}_p$ is a symmetric fusion category with the simple objects $I = L_1, \dots, L_{p - 1}$, and $L_p = 0$. We need the products of Jordan blocks.

::: lemma lem:dlgn-jordan-two (Products with the block of size 2)
For $1 \leq k < p$ we have $J_2 \otimes J_k \cong J_{k - 1} \oplus J_{k + 1}$, where $J_0 = 0$.
:::

::: proof
Let $g$ act on $K[x, y]$ by the substitution $x \mapsto x$, $y \mapsto y + x$, and let $V_k$ be the space of the homogeneous polynomials of degree $k - 1$. For $k \leq p$ it is a copy of $J_k$: its dimension is $k$, and $(g - 1)^{k - 1}$ sends $y^{k - 1}$ to $(k - 1)! \, x^{k - 1} \neq 0$. Consider
$$ 0 \to V_{k - 1} \xrightarrow{ i } V_2 \otimes V_k \xrightarrow{ m } V_{k + 1} \to 0 , \qquad i(f) = x \otimes y f - y \otimes x f , \qquad m(a \otimes b) = a b . $$
Both maps commute with $g$. For $i$ we use that $x \otimes (y + x) - (y + x) \otimes x = x \otimes y - y \otimes x$. The map $i$ is injective, $m$ is surjective, $m i = 0$, and $(k - 1) + (k + 1) = 2k$. So the sequence is exact. Now let $s(h) = x \otimes \partial_x h + y \otimes \partial_y h$ for $h \in V_{k + 1}$. By the chain rule $\partial_x (g h) = g(\partial_x h) + g(\partial_y h)$ and $\partial_y (g h) = g(\partial_y h)$, so $s$ commutes with $g$. Euler's formula says $m(s(h)) = k h$, since $h$ has the degree $k$. As $k \neq 0$ in $K$, the sequence splits.
:::

::: figure fig:dlgn-jordan {fig=f14-dlgn-jordan width=0.95}
The products $J_r \otimes J_s$ for $p = 5$. Each row of boxes is a Jordan block. The crossed rows have length 5. Their dimension is $0$ in $K$, and they vanish in $\mathsf{Ver}_5$.
:::

::: proposition prop:dlgn-verlinde-small (The first three Verlinde categories)
Let $K$ be a field of characteristic $p$.

1. For $p = 2$ the category $\mathsf{Ver}_2$ is equivalent to $\mathsf{Vect}_K$, restricted to finite dimension.
2. For $p = 3$ it is equivalent to $\mathsf{sVect}_K$, the super spaces of finite dimension.
3. For $p = 5$ the object $X = L_3$ satisfies $X \otimes X \cong I \oplus X$. There is no $K$-linear strong monoidal functor from $\mathsf{Ver}_5$ to spaces or super spaces of finite dimension.

The equivalences are $K$-linear, symmetric and strong monoidal.
:::

::: proof
*Part 1.* The only simple object is $I$, with $\operatorname{End}(I) = K$. So $K^n \mapsto I^n$ is an equivalence.

*Part 2.* The simple objects are $I$ and $L = L_2$. By @lem:dlgn-jordan-two $J_2 \otimes J_2 \cong J_1 \oplus J_3$, so there is an isomorphism $u \colon L \otimes L \to I$. The symmetry $\sigma_{L, L}$ is a scalar $s$, since $\operatorname{End}(L \otimes L) \cong K$. By @prop:dlgn-cycles $\dim L = \operatorname{tr}(\sigma_{L, L}) = s (\dim L)^2$. In $K$ we have $\dim L = 2 = -1$, so $s = -1$. We send $V_0 \oplus V_1$ to $V_0 \otimes I \oplus V_1 \otimes L$ and use $u$ for the product of two odd parts. For three odd parts we need $u \otimes 1_L = 1_L \otimes u$ up to the associator. By the hexagon $\sigma_{L, L \otimes L} = s^2 = 1$, and the naturality of $\sigma$ for $u$ gives this equation. The functor is symmetric since $u \circ \sigma_{L, L} = -u$. It is an equivalence, because $I$ and $L$ are the simple objects and have the endomorphisms $K$.

*Part 3.* By the lemma $J_2 \otimes J_2 \cong J_1 \oplus J_3$, $J_2 \otimes J_3 \cong J_2 \oplus J_4$ and $J_2 \otimes J_4 \cong J_3 \oplus J_5$. We compute $J_2 \otimes J_2 \otimes J_3$ in two ways:
$$ J_3 \oplus (J_3 \otimes J_3) \cong J_2 \otimes (J_2 \oplus J_4) \cong J_1 \oplus J_3 \oplus J_3 \oplus J_5 . $$
The numbers of the blocks are unique, so $J_3 \otimes J_3 \cong J_1 \oplus J_3 \oplus J_5$. In $\mathsf{Ver}_5$ the last block is $0$. A functor as in the claim would send $X$ to a space with $N$ basis vectors and $N^2 = 1 + N$. No natural number has this property.
:::

The dimension of $X$ is $3$, and $3^2 = 9 = 1 + 3$ in characteristic 5. The object $X^{\otimes n}$ is the image of $J_3^{\otimes n}$, so its length is at most $3^n$. So $\mathsf{Ver}_5$ is a symmetric fusion category, its objects have moderate growth, and it is not the category of the representations of a super group. The words "characteristic 0" in @thm:dlgn-deligne and @cor:dlgn-fusion are needed.

::: check chk:dlgn-negligible
1. Where does the proof of @thm:dlgn-semisimplification use that nilpotent endomorphisms have the trace $0$?
2. In $\operatorname{Rep}_K(\mathbb{Z}/p)$ find a negligible morphism $J_1 \to J_2$ that is not $0$. Is the functor to $\mathsf{Ver}_p$ exact?
3. Read $J_4 \otimes J_4$ for $p = 5$ in @fig:dlgn-jordan. Which object of $\mathsf{Ver}_5$ behaves like the odd line?
:::
