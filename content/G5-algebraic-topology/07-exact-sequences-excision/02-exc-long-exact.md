---
title: The long exact sequence
---

A short exact sequence of chain complexes ties the homology of the three complexes into one long exact sequence. Applied to a space and a subspace, it gives the homology of the pair. This section builds the sequence and proves the five lemma, which compares two such sequences.

## The connecting homomorphism

Let $A_\bullet$, $B_\bullet$ and $C_\bullet$ be chain complexes of abelian groups (@def:shom-chain-complex), and let $i \colon A_\bullet \to B_\bullet$ and $j \colon B_\bullet \to C_\bullet$ be chain maps (@def:shom-chain-map). The sequence $0 \to A_\bullet \xrightarrow{i} B_\bullet \xrightarrow{j} C_\bullet \to 0$ is *short exact* if $0 \to A_n \to B_n \to C_n \to 0$ is exact for each $n$. For a subspace $A$ of a space $X$, the singular chains of $A$ form a subcomplex of those of $X$, and the inclusion and the quotient map give such a sequence.

Let $c \in C_n$ be a cycle. We build a cycle of $A_{n-1}$ from it by a chase in the diagram (@fig:exc-zigzag). Since $j$ is onto, $c = j(b)$ for some $b \in B_n$. Then $j(\partial b) = \partial j(b) = \partial c = 0$, so $\partial b = i(a)$ for one $a \in A_{n-1}$. Now $i(\partial a) = \partial i(a) = \partial \partial b = 0$, and $i$ is injective, so $\partial a = 0$. Define
$$ \partial [c] = [a] \in H_{n-1}(A_\bullet) , \quad \text{where } j(b) = c \text{ and } i(a) = \partial b . $$ {#eq:exc-connecting}

::: figure fig:exc-zigzag {fig=g5-exc-zigzag width=0.75}
The connecting homomorphism. Three columns hold the complexes $A_\bullet$, $B_\bullet$ and $C_\bullet$, with the boundary maps going down. The path starts at the cycle $c$ in $C_n$, goes back along $j$ to $b$, down along $\partial$ to $\partial b$ in $B_{n-1}$, and back along $i$ to $a$ in $A_{n-1}$.
:::

The class $[a]$ does not depend on the choices. A second preimage $b'$ of $c$ has $j(b' - b) = 0$, so $b' = b + i(a')$ for some $a' \in A_n$. Then $\partial b' = i(a + \partial a')$, which changes $a$ by a boundary. If $c$ is replaced by $c + \partial c''$, write $c'' = j(b'')$. Then $b + \partial b''$ is a preimage of $c + \partial c''$ with the same boundary $\partial b$. So @eq:exc-connecting defines a map $\partial \colon H_n(C_\bullet) \to H_{n-1}(A_\bullet)$. It is a homomorphism, since the sum of two sets of choices is a set of choices for the sum. It is the *connecting homomorphism* of the sequence.

::: theorem thm:exc-long-exact (Long exact sequence in homology)
Let $0 \to A_\bullet \xrightarrow{i} B_\bullet \xrightarrow{j} C_\bullet \to 0$ be a short exact sequence of chain complexes.

1. The sequence
$$ \cdots \to H_n(A_\bullet) \xrightarrow{i_*} H_n(B_\bullet) \xrightarrow{j_*} H_n(C_\bullet) \xrightarrow{\partial} H_{n-1}(A_\bullet) \xrightarrow{i_*} H_{n-1}(B_\bullet) \to \cdots $$
is exact.
2. The sequence is natural. Let $0 \to A'_\bullet \to B'_\bullet \to C'_\bullet \to 0$ be a second short exact sequence, and let $\alpha$, $\beta$ and $\gamma$ be chain maps from the first to the second sequence with $\beta i = i' \alpha$ and $\gamma j = j' \beta$. Then $\beta_* i_* = i'_* \alpha_*$, $\gamma_* j_* = j'_* \beta_*$ and $\alpha_* \partial = \partial' \gamma_*$.
:::

::: proof
We prove part 1. Part 2 is @exr:exc-natural. At each of the three places we show that the image lies in the kernel, and then the converse.

At $H_n(B_\bullet)$: $j_* i_* = (j i)_* = 0$. Let $b$ be a cycle with $j_* [b] = 0$, so $j(b) = \partial c'$ for some $c' \in C_{n+1}$. Write $c' = j(b')$. Then $j(b - \partial b') = 0$, so $b - \partial b' = i(a)$ for some $a$. Also $i(\partial a) = \partial b = 0$, so $a$ is a cycle, and $i_* [a] = [b]$.

At $H_n(C_\bullet)$: if $c = j(b)$ with $b$ a cycle, then $\partial b = 0 = i(0)$, so $\partial [c] = 0$. Conversely, let $\partial [c] = 0$, with $b$ and $a$ as in @eq:exc-connecting and $a = \partial a'$. Then $b - i(a')$ is a cycle, since $\partial (b - i(a')) = i(a) - i(\partial a') = 0$. It maps to $c$, so $[c] = j_* [b - i(a')]$.

At $H_{n-1}(A_\bullet)$: $i_* \partial [c] = [i(a)] = [\partial b] = 0$. Conversely, let $a$ be a cycle with $i(a) = \partial b$. Then $c = j(b)$ is a cycle, since $\partial c = j(i(a)) = 0$, and $\partial [c] = [a]$ by @eq:exc-connecting.
:::

::: lean thm:exc-long-exact
:::

The sequence of part 1 is the **long exact sequence in homology** of the short exact sequence. Part 2 says that a map of short exact sequences gives a map of long exact sequences in which each square commutes.

## The five lemma

Two long exact sequences joined by maps are compared by the five lemma. Let
$$ A_1 \xrightarrow{\alpha_1} A_2 \xrightarrow{\alpha_2} A_3 \xrightarrow{\alpha_3} A_4 \xrightarrow{\alpha_4} A_5 , \qquad B_1 \xrightarrow{\beta_1} B_2 \xrightarrow{\beta_2} B_3 \xrightarrow{\beta_3} B_4 \xrightarrow{\beta_4} B_5 $$ {#eq:exc-five-rows}
be exact sequences of abelian groups, and let $f_k \colon A_k \to B_k$ be homomorphisms with $f_{k+1} \alpha_k = \beta_k f_k$ for $k = 1, \dots, 4$.

::: proposition prop:exc-five-lemma (The five lemma)
In this situation, if $f_1$ is onto, $f_2$ and $f_4$ are isomorphisms and $f_5$ is injective, then $f_3$ is an isomorphism.
:::

::: proof
Injective: let $x \in A_3$ with $f_3(x) = 0$. Then $f_4(\alpha_3 x) = \beta_3 f_3(x) = 0$, so $\alpha_3 x = 0$, and $x = \alpha_2 y$ for some $y \in A_2$. Now $\beta_2 f_2(y) = f_3(x) = 0$, so $f_2(y) = \beta_1 z$ with $z \in B_1$, and $z = f_1(w)$ since $f_1$ is onto. Then $f_2(\alpha_1 w) = \beta_1 f_1(w) = f_2(y)$, so $y = \alpha_1 w$, since $f_2$ is injective. So $x = \alpha_2 \alpha_1 w = 0$.

Onto: let $z \in B_3$. Since $f_4$ is onto, $\beta_3 z = f_4(y)$ for some $y \in A_4$. Then $f_5(\alpha_4 y) = \beta_4 \beta_3 z = 0$, so $\alpha_4 y = 0$, and $y = \alpha_3 x$ for some $x \in A_3$. Now $\beta_3 (z - f_3(x)) = f_4(y) - f_4(\alpha_3 x) = 0$. So $z - f_3(x) = \beta_2 u$ with $u \in B_2$, and $u = f_2(v)$ since $f_2$ is onto. Then $f_3(x + \alpha_2 v) = f_3(x) + \beta_2 f_2(v) = z$.
:::

::: lean prop:exc-five-lemma
:::

The first half of the proof uses only that $f_1$ is onto and that $f_2$ and $f_4$ are injective. The second half uses only that $f_2$ and $f_4$ are onto and that $f_5$ is injective. In most uses, all four outer maps are isomorphisms.

## Relative homology

Let $A$ be a subspace of $X$. The boundary of a singular chain of $A$ is a chain of $A$, so $C_\bullet(A)$ is a subcomplex of $C_\bullet(X)$ (@def:shom-singular).

::: definition def:exc-relative (Relative homology) {lean="none: Mathlib has singular homology, but not relative homology"}
For a subspace $A \subseteq X$, the quotient groups $C_n(X, A) = C_n(X) / C_n(A)$, with the boundary maps induced by $\partial$, form a chain complex. Its homology groups $H_n(X, A)$ are the **relative homology groups** of the pair $(X, A)$.
:::

The group $C_n(X, A)$ is free abelian on the singular simplices whose image is not inside $A$. A class of $H_n(X, A)$ is given by a chain $z$ of $X$ with $\partial z$ in $A$, a *relative cycle*. Its class is $0$ when $z = \partial w + a$ with $a$ a chain of $A$. A *map of pairs* $f \colon (X, A) \to (Y, B)$ is a map $f \colon X \to Y$ with $f(A) \subseteq B$. Its chain map $f_\#$ sends $C_\bullet(A)$ into $C_\bullet(B)$, so it induces $f_* \colon H_n(X, A) \to H_n(Y, B)$. If $F \colon X \times I \to Y$ is a homotopy with $F(A \times I) \subseteq B$, then the prism operator of @prop:shom-prism sends the chains of $A$ to chains of $B$. So $F_0$ and $F_1$ induce chain homotopic maps of the quotient complexes, and the same map on $H_n(X, A)$ by @prop:shom-chain-homotopy.

::: proposition prop:exc-pair-sequence (The sequences of a pair and of a triple) {lean="none: the statement uses relative homology, which Mathlib does not have"}
Let $A \subseteq X$, with inclusion $i \colon A \to X$ and quotient chain map $j$.

1. The sequence $\cdots \to H_n(A) \xrightarrow{i_*} H_n(X) \xrightarrow{j_*} H_n(X, A) \xrightarrow{\partial} H_{n-1}(A) \to \cdots \to H_0(X, A) \to 0$ is exact, and $\partial [z] = [\partial z]$ for a relative cycle $z$.
2. If $A$ is not empty, the same holds with $\tilde{H}_n(A)$ and $\tilde{H}_n(X)$ in place of $H_n(A)$ and $H_n(X)$.
3. For subspaces $B \subseteq A \subseteq X$ the sequence $\cdots \to H_n(A, B) \to H_n(X, B) \to H_n(X, A) \to H_{n-1}(A, B) \to \cdots$ of the triple, with maps induced by inclusions, is exact.
4. Maps of pairs and of triples give maps of these sequences in which each square commutes.
:::

::: proof
1. Apply @thm:exc-long-exact to $0 \to C_\bullet(A) \to C_\bullet(X) \to C_\bullet(X, A) \to 0$. A relative cycle $z$ is a preimage of its own class, and $\partial z$ lies in $C_{n-1}(A)$, so @eq:exc-connecting gives $\partial [z] = [\partial z]$. The sequence ends with $H_0(X, A) \to 0$, since $C_{-1}(A) = 0$.
2. Use the augmented complexes of @def:shom-reduced, with $\mathbb{Z}$ in degree $-1$ for both $A$ and $X$. The augmentation of $X$ restricts to that of $A$, so the quotient complex is again $C_\bullet(X, A)$, with $0$ in degree $-1$.
3. The sequences $0 \to C_n(A) / C_n(B) \to C_n(X) / C_n(B) \to C_n(X) / C_n(A) \to 0$ are exact, by the third isomorphism theorem.
4. This is part 2 of @thm:exc-long-exact.
:::

The connecting map of part 1 takes a relative cycle to its boundary, a cycle of $A$. The sequences of part 1 and part 2 are the *long exact sequences of the pair*. Three cases show how they work.

1. For a point $x_0 \in X$, part 2 and $\tilde{H}_n(x_0) = 0$ (@thm:shom-point) give $H_n(X, x_0) \cong \tilde{H}_n(X)$ for all $n$.
2. If the inclusion $A \to X$ is a homotopy equivalence, each $i_*$ is an isomorphism, by @thm:shom-homotopy-invariance. Since $i_*$ is onto, $j_* = 0$, so $\partial$ is injective. Since $i_*$ is injective, $\partial = 0$. So $H_n(X, A) = 0$ for all $n$.
3. Let $I = [0, 1]$ and $\partial I = \{ 0, 1 \}$. Part 2 gives the exact sequence $0 = \tilde{H}_1(I) \to H_1(I, \partial I) \to \tilde{H}_0(\partial I) \to \tilde{H}_0(I) = 0$. The group $\tilde{H}_0(\partial I) \cong \mathbb{Z}$ is generated by $[1] - [0]$. The identity of $I = \Delta^1$ is a relative cycle with this boundary, so its class generates $H_1(I, \partial I) \cong \mathbb{Z}$. The other groups $H_n(I, \partial I)$ are $0$.

The sequence also tells a band from a Möbius band. Let $M$ be the Möbius band and $\partial M$ its boundary circle. In the square of @ex:htpy-mobius, $\partial M$ is the image of the edges $y = \pm 1$. The retraction onto the core maps these edges onto the core circle, and it covers the core twice. So $i_* \colon H_1(\partial M) \to H_1(M)$ is the multiplication by $2$ on $\mathbb{Z}$ (@ex:htpy-mobius, @thm:shom-hurewicz). Both spaces are path-connected, so the reduced sequence reads
$$ 0 \to H_2(M, \partial M) \to \mathbb{Z} \xrightarrow{2} \mathbb{Z} \to H_1(M, \partial M) \to 0 , $$
and $H_2(M, \partial M) = 0$, $H_1(M, \partial M) \cong \mathbb{Z}/2$. For the annulus $N = S^1 \times I$ with its two boundary circles, each circle maps onto the generator of $H_1(N)$. Here $H_1(\partial N) \cong \mathbb{Z}^2$ maps onto $\mathbb{Z}$ by $(s, t) \mapsto s + t$, and the same sequence gives $H_2(N, \partial N) \cong \mathbb{Z}$, generated by a class whose boundary is the difference of the two circles. Chapter 11 reads this difference as orientability.

::: check chk:exc-long-exact
1. Let $0 \to A_\bullet \to B_\bullet \to C_\bullet \to 0$ be short exact, with $H_n(A_\bullet) = 0$ for all $n$. Show that $j_* \colon H_n(B_\bullet) \to H_n(C_\bullet)$ is an isomorphism for all $n$.
2. Compute $H_n(X, \varnothing)$.
3. Let $X$ be path-connected and $A \subseteq X$ not empty. Show that $H_0(X, A) = 0$.
:::
