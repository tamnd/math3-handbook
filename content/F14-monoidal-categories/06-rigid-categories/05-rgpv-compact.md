---
title: Compact closed categories
---

For vector spaces the swap of two factors carries a left dual to a right dual. What does a braiding do in general?

## Duals and a braiding

::: proposition prop:rgpv-braided-duals (In a braided category one dual is enough)
Let $X$ have a left dual $X^*$ in a braided monoidal category. Then $X^*$ is also a right dual of $X$, with
$$ \operatorname{ev}'_X = \operatorname{ev}_X \circ \sigma_{X, X^*} \colon X \otimes X^* \to I , \qquad \operatorname{coev}'_X = \sigma_{X^*, X}^{-1} \circ \operatorname{coev}_X \colon I \to X^* \otimes X . $$ {#eq:rgpv-braided-duals}
:::

::: proof
Write $c = \operatorname{coev}'_X$. We must show $(\operatorname{ev}'_X \otimes 1_X) \circ (1_X \otimes c) = 1_X$. A strand can move past the turn $c$ and past the turn $\operatorname{ev}_X$, by the naturality of $\sigma$ and @prop:brcr-unit. With the hexagons this says
$$ (1_{X^*} \otimes \sigma_{X, X}) \circ (\sigma_{X, X^*} \otimes 1_X) \circ (1_X \otimes c) = c \otimes 1_X , $$
$$ (1_X \otimes \operatorname{ev}_X) \circ (\sigma_{X^*, X} \otimes 1_X) \circ (1_{X^*} \otimes \sigma_{X, X}) = \operatorname{ev}_X \otimes 1_X . $$
We solve the first equation for $(\sigma_{X, X^*} \otimes 1_X)(1_X \otimes c)$ and then use the second one:
$$ (\operatorname{ev}'_X \otimes 1_X) (1_X \otimes c) = (\operatorname{ev}_X \otimes 1_X) (1_{X^*} \otimes \sigma_{X, X}^{-1}) (c \otimes 1_X) = (1_X \otimes \operatorname{ev}_X) (\sigma_{X^*, X} c \otimes 1_X) . $$
Since $\sigma_{X^*, X} \circ c = \operatorname{coev}_X$, this is $1_X$ by @eq:rgpv-zigzag. For the other equation we move a strand of $X^*$ past the two turns. In the same way
$$ (1_{X^*} \otimes \operatorname{ev}'_X) (c \otimes 1_{X^*}) = (1_{X^*} \otimes \operatorname{ev}_X) (\sigma_{X^*, X^*}^{-1} \otimes 1_X) (1_{X^*} \otimes c) = (\operatorname{ev}_X \otimes 1_{X^*}) (1_{X^*} \otimes \sigma_{X^*, X} c) = 1_{X^*} . $$
:::

So a braided category in which each object has a left dual is rigid. The morphisms $\operatorname{ev}'_X$ and $\operatorname{coev}'_X$ depend on the braiding. The braiding $\bar\sigma_{A, B} = \sigma_{B, A}^{-1}$ of @exr:brcr-inverse-braiding gives other ones in general. For a symmetry the two choices agree.

::: definition def:rgpv-compact (Compact closed category)
A **compact closed category** is a symmetric monoidal category in which each object has a left dual.
:::

By the proposition a compact closed category is rigid, and $\operatorname{ev}'_X = \operatorname{ev}_X \circ \sigma_{X, X^*}$ and $\operatorname{coev}'_X = \sigma_{X, X^*} \circ \operatorname{coev}_X$. Examples are the finite-dimensional objects of $\mathsf{Vect}_K$ and of $\mathsf{sVect}_K$, the finitely generated projective modules over a commutative ring, $\operatorname{Rep}_K(G)$ and $\mathsf{Rel}$.

## Teleportation

A quantum bit is a unit vector in $H = \mathbb{C}^2$. Alice has a quantum bit $v$ that she does not know. Can she give it to Bob if she can send him only two ordinary bits? She can if they share a pair of particles in the state $\frac{1}{\sqrt{2}} (e_1 \otimes e_1 + e_2 \otimes e_2)$. This vector is a coevaluation, up to a factor.

We need one rule of quantum mechanics. Let $b_1, \dots, b_m$ be an orthonormal basis of a space $E$, and let the unit vector $s = \sum_k b_k \otimes s_k \in E \otimes H$ be the state of two systems. A measurement of the first system in this basis gives the result $k$ with the probability $\lVert s_k \rVert^2$, and then the second system has the state $s_k / \lVert s_k \rVert$. Inner products are linear in the second variable, and $U^\dagger$ is the adjoint of $U$.

::: proposition prop:rgpv-teleportation (Teleportation)
Let $H$ be a complex space of dimension $d$ with an inner product and an orthonormal basis $e_1, \dots, e_d$, and let $\Omega = \sum_j e_j \otimes e_j \in H \otimes H$.

1. For a linear map $U \colon H \to H$ let $\varepsilon_U \colon H \otimes H \to \mathbb{C}$, $\varepsilon_U(x) = \langle (U \otimes 1) \Omega, x \rangle$. Then
$$ (\varepsilon_U \otimes 1_H)(v \otimes \Omega) = U^\dagger v \qquad (v \in H) . $$ {#eq:rgpv-teleportation}
2. Let $U_1, \dots, U_{d^2}$ be unitary maps with $\operatorname{Tr}(U_k^\dagger U_l) = 0$ for $k \neq l$. Then the vectors $b_k = \frac{1}{\sqrt{d}} (U_k \otimes 1) \Omega$ form an orthonormal basis of $H \otimes H$. Let $\lVert v \rVert = 1$, and measure the first two factors of the state $v \otimes \frac{1}{\sqrt{d}} \Omega$ in the basis $b_k$. Each result $k$ has the probability $\frac{1}{d^2}$. If the result is $k$ and we apply $U_k$ to the third factor, then its state is $v$.
:::

::: proof
*Part 1.* For each $j$ we have $\varepsilon_U(v \otimes e_j) = \sum_i \langle U e_i, v \rangle \langle e_i, e_j \rangle = \langle U e_j, v \rangle = \langle e_j, U^\dagger v \rangle$. So the left side is $\sum_j \langle e_j, U^\dagger v \rangle \, e_j = U^\dagger v$.

*Part 2.* We have $\langle b_k, b_l \rangle = \frac{1}{d} \sum_i \langle U_k e_i, U_l e_i \rangle = \frac{1}{d} \operatorname{Tr}(U_k^\dagger U_l)$. This is $0$ for $k \neq l$ and $1$ for $k = l$. So the $d^2$ vectors $b_k$ form an orthonormal basis. By part 1
$$ v \otimes \tfrac{1}{\sqrt{d}} \Omega = \sum_k b_k \otimes s_k , \qquad s_k = \tfrac{1}{\sqrt{d}} \cdot \tfrac{1}{\sqrt{d}} \, (\varepsilon_{U_k} \otimes 1)(v \otimes \Omega) = \tfrac{1}{d} \, U_k^\dagger v . $$
Since $U_k^\dagger$ is unitary, $\lVert s_k \rVert^2 = \frac{1}{d^2}$. The state after the result $k$ is $U_k^\dagger v$, and $U_k U_k^\dagger v = v$.
:::

For $U = 1$ equation @eq:rgpv-teleportation is a zigzag equation: $H$ is its own right dual, with $\varepsilon_1$ and $1 \mapsto \Omega$. The box $U$ on the bent strand becomes $U^\dagger$ when we pull the strand straight, and Bob's box $U$ cancels it (@fig:rgpv-teleportation).

::: figure fig:rgpv-teleportation {fig=f14-rgpv-teleportation width=0.95}
Teleportation as one strand. Alice's state $v$ comes from above on the left. The turn at the top is the shared pair, and the turn at the bottom is Alice's measurement with the result $k$. It contributes the box $U_k^\dagger$. Bob applies the box $U_k$ on the right. The strand is pulled straight, and the two boxes cancel.
:::

::: example ex:rgpv-qubit (One quantum bit)
For $d = 2$ take the four matrices of Pauli,
$$ U_1 = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix} , \quad U_2 = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} , \quad U_3 = \begin{pmatrix} 0 & -i \\ i & 0 \end{pmatrix} , \quad U_4 = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix} . $$
They are unitary, and $\operatorname{Tr}(U_k^\dagger U_l) = 0$ for $k \neq l$. Let $v = \frac{3}{5} e_1 + \frac{4}{5} e_2$. The four vectors $s_k$ are
$$ \tfrac{1}{2} (\tfrac{3}{5} e_1 + \tfrac{4}{5} e_2) , \quad \tfrac{1}{2} (\tfrac{4}{5} e_1 + \tfrac{3}{5} e_2) , \quad \tfrac{i}{2} (- \tfrac{4}{5} e_1 + \tfrac{3}{5} e_2) , \quad \tfrac{1}{2} (\tfrac{3}{5} e_1 - \tfrac{4}{5} e_2) . $$
Each has the square length $\frac{1}{4}$. So the result $k$ says nothing about $v$, and Bob needs the two bits of $k$ to choose his box.
:::

## The free compact closed category

Strands that bend and cross give morphisms of each compact closed category. Which pictures are equal? Kelly and Laplaza described the compact closed category that is freely generated by a category $\mathcal{A}$ [@kellylaplaza1980]. Up to equivalence its objects are words in the objects of $\mathcal{A}$ and their formal duals. A morphism is given by two things: a way to join the ends of the two words in pairs, with a morphism of $\mathcal{A}$ on each strand, and a finite family of closed loops. A loop carries an endomorphism of $\mathcal{A}$, and $g f$ and $f g$ give the same loop. So two pictures have equal values in all compact closed categories exactly if they join the same ends with the same labels and have the same loops. The proof is in the paper.

::: check chk:rgpv-compact
1. Which step of the proof of @prop:rgpv-teleportation fails for a space $H$ of infinite dimension?
2. Let $K$ be a field. Is each object of $\mathsf{sVect}_K$ dualizable? Which object is the dual of an odd line?
3. In the free compact closed category on one object with only its identity, what are the morphisms $I \to I$?
:::
