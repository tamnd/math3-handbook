---
title: Closed and rigid
---

The linear maps from $V$ to $W$ form a vector space, and for finite dimension this space is $W \otimes V^*$. With duals each internal hom is such a product.

## The internal hom

::: proposition prop:rgpv-rigid-closed (Rigid categories are closed)
Let $\mathcal{C}$ be a monoidal category in which each object has a left dual. Then $\mathcal{C}$ is a closed monoidal category with $[X, Z] = Z \otimes X^*$ and the evaluation $1_Z \otimes \operatorname{ev}_X \colon [X, Z] \otimes X \to Z$.
:::

::: proof
By @thm:rgpv-dual-adjunction $- \otimes X^*$ is right adjoint to $- \otimes X$ with the counit $1_Z \otimes \operatorname{ev}_X$. This is @def:mcc-closed.
:::

The converse fails. The category of sets is closed with $[X, Z] = \operatorname{Map}(X, Z)$, but only sets with one element have duals.

## Exactness

The tensor product of modules is right exact and in general not left exact. A dual on the correct side gives the missing half.

::: proposition prop:rgpv-exact (Duals make the tensor product exact)
Let $\mathcal{C}$ be an abelian category with a monoidal structure such that $\otimes$ is additive in each variable.

1. If $X$ has a left dual, then $- \otimes X$ is right exact and $X \otimes -$ is left exact.
2. If $X$ has a right dual, then $- \otimes X$ is left exact and $X \otimes -$ is right exact.
3. If $\mathcal{C}$ is rigid, then $\otimes$ is exact in each variable. Also $X \mapsto X^*$ is exact: a short exact sequence $0 \to A \to B \to C \to 0$ gives a short exact sequence $0 \to C^* \to B^* \to A^* \to 0$.
:::

::: proof
*Parts 1 and 2.* A left adjoint is right exact and a right adjoint is left exact (@prop:abc-adjoint-exact). If $X$ has a left dual, then $- \otimes X$ is a left adjoint and $X \otimes -$ is a right adjoint by @thm:rgpv-dual-adjunction. If $X$ has a right dual, then by the mirror image $X \otimes -$ is a left adjoint and $- \otimes X$ is a right adjoint.

*Part 3.* The first claim is parts 1 and 2 together. The functor $D \colon \mathcal{C}^{\mathrm{op}} \to \mathcal{C}$ with $D(X) = X^*$ and $D(f) = f^*$ is full and faithful by part 2 of @prop:rgpv-mates. Each object $Y$ is isomorphic to $({}^*Y)^*$. So $D$ is an equivalence (@thm:eqv-criterion). By @eq:rgpv-mate it is additive. An equivalence is a left and a right adjoint, so $D$ is exact. The sequence $0 \to C \to B \to A \to 0$ is a short exact sequence of $\mathcal{C}^{\mathrm{op}}$, and $D$ sends it to the claimed one.
:::

For $\mathsf{Mod}_R$ and a finitely generated projective module this is a part of @prop:injf-projective-flat: such a module is flat.

::: definition def:rgpv-tensor-category (Tensor category)
Let $K$ be a field. A **tensor category** over $K$ is an abelian category that is a rigid linear monoidal category over $K$ with $\operatorname{End}(I) = K$, in which each object has finite length and each space $\operatorname{Hom}(X, Y)$ has finite dimension.
:::

An object has finite length if there is a bound for the length $n$ of the chains $0 = X_0 \subsetneq X_1 \subsetneq \dots \subsetneq X_n = X$ of subobjects. An example is $\operatorname{Rep}_K(G)$, where $V^*$ is the dual representation (@exr:rgpv-representation). Another one is the category of the finite-dimensional objects of $\mathsf{Vect}_K(G, \omega)$. Each line in it is invertible, so it has duals (@exr:rgpv-invertible), and a finite direct sum of dualizable objects is dualizable.

## The unit is simple

In a tensor category $\operatorname{End}(I)$ is a field. This is a condition on one ring, but it says that $I$ has no subobjects except $0$ and $I$.

::: proposition prop:rgpv-unit-simple (The unit is simple)
Let $\mathcal{C}$ be a rigid monoidal category that is abelian, with $\otimes$ additive in each variable. If $\operatorname{End}(I)$ is a field, then $I$ is a simple object.
:::

::: proof
Since $1_I \neq 0$, we have $I \neq 0$. Let $i \colon U \to I$ be a monomorphism with the cokernel $q \colon I \to V$. The plan: we show that a subobject $U$ of $I$ with $U \otimes U = 0$ is $0$. Then we split $I$ into $U$ and a complement. The splitting is an idempotent of a field. We use that $\otimes$ is exact in each variable (@prop:rgpv-exact).

*Step 1: if $U \otimes U = 0$, then $U = 0$.* The morphism $q \otimes 1_U \colon U \to V \otimes U$ is an epimorphism, and $1_V \otimes i \colon V \otimes U \to V$ is a monomorphism. Their composite is $q \otimes i = q \circ i = 0$. So $V \otimes U = 0$. By the exact sequence $U \otimes U \to U \to V \otimes U \to 0$ the morphism $i \otimes 1_U \colon U \otimes U \to U$ is an epimorphism. If its source is $0$, then $U = 0$.

*Step 2: the complement.* The mate $i^* \colon I \to U^*$ is an epimorphism by part 3 of @prop:rgpv-exact. Let $n \colon N \to I$ be its kernel. We claim that $U \otimes N = 0$. First,
$$ (n \otimes 1_{U^*}) \circ (1_N \otimes i^*) = n \otimes i^* = i^* \circ n = 0 , $$
and $n \otimes 1_{U^*}$ is a monomorphism, so $1_N \otimes i^* = 0$. By @eq:rgpv-slide $i^* = (i \otimes 1_{U^*}) \circ \operatorname{coev}_U$. So $1_N \otimes i^*$ is the image of $1_N \otimes i \colon N \otimes U \to N$ under the bijection @eq:rgpv-bend-right. Thus $1_N \otimes i = 0$. This is a monomorphism, so $N \otimes U = 0$. Now $i \otimes n = i \circ (1_U \otimes n)$ is a monomorphism from $W = U \otimes N$ to $I$, and $W \otimes W = U \otimes (N \otimes U) \otimes N = 0$. By step 1 for $W$ we get $W = 0$.

*Step 3: the splitting.* By step 2 and the exact sequence $0 \to U \otimes N \to U \to U \otimes U^* \to 0$ the morphism $j = 1_U \otimes i^* \colon U \to U \otimes U^*$ is an isomorphism. We compare it with $\operatorname{coev}_U \circ i$:
$$ (i \otimes 1_{U^*}) \circ \operatorname{coev}_U \circ i = i^* \circ i = i \otimes i^* = (i \otimes 1_{U^*}) \circ j . $$
Since $i \otimes 1_{U^*}$ is a monomorphism, $\operatorname{coev}_U \circ i = j$. Let $p = j^{-1} \circ \operatorname{coev}_U \colon I \to U$. Then $p \circ i = 1_U$, so $i p$ is an idempotent of $\operatorname{End}(I)$. In a field it is $0$ or $1$. If $i p = 0$, then $i = i p i = 0$ and $U = 0$. If $i p = 1$, then $i$ is an epimorphism and $U = I$.
:::

The hypothesis on $\operatorname{End}(I)$ is needed. For a product of two fields $K \times K$ the finitely generated modules form a rigid abelian category, and the unit $K \times K$ is a sum of two simple modules.

::: corollary cor:rgpv-faithful (Exact functors to spaces are faithful)
Let $\mathcal{C}$ be as in @prop:rgpv-unit-simple, and let $F \colon \mathcal{C} \to \mathsf{Vect}_K$ be an exact strong monoidal functor for some field $K$. Then each $F(X)$ has finite dimension, $F(X) \neq 0$ for $X \neq 0$, and $F$ is faithful.
:::

::: proof
By @prop:rgpv-functor-dual $F(X)$ has a left dual, so by @thm:rgpv-dualizable-modules it has finite dimension. Let $X \neq 0$. If $\operatorname{ev}_X$ were $0$, then $1_X = 0$ by @eq:rgpv-zigzag. So $\operatorname{ev}_X \neq 0$, and it is an epimorphism, since $I$ is simple. The exact functor $F$ keeps epimorphisms, so $F(X^*) \otimes F(X) \to F(I) \cong K$ is onto and $F(X) \neq 0$. Now let $f \colon X \to Y$ be nonzero with the image $J \neq 0$. By exactness the image of $F(f)$ is isomorphic to $F(J) \neq 0$, so $F(f) \neq 0$. Since $F$ is additive, it is faithful.
:::

::: lemma lem:rgpv-length (A functor to spaces bounds the length)
Let $\mathcal{A}$ be an abelian category and $F \colon \mathcal{A} \to \mathsf{Vect}_K$ an exact faithful functor with values of finite dimension. Then each object $X$ has finite length, and the length is at most $\dim F(X)$.
:::

::: proof
Let $0 = X_0 \subsetneq X_1 \subsetneq \dots \subsetneq X_n = X$ be a chain of subobjects. The quotients $Q_k = X_k / X_{k-1}$ are not $0$, so $1_{Q_k} \neq 0$ and $1_{F(Q_k)} \neq 0$, since $F$ is faithful. By exactness $\dim F(X) = \sum_k \dim F(Q_k) \ge n$.
:::

## A projective generator

When is an abelian category a category of modules? An object $P$ of an abelian category is *projective* if $\operatorname{Hom}(P, -)$ is exact, and it is a *generator* if $\operatorname{Hom}(P, -)$ is faithful.

::: lemma lem:rgpv-generator (Projective generators)
Let $\mathcal{A}$ be a $K$-linear abelian category in which all spaces $\operatorname{Hom}(X, Y)$ have finite dimension. Let $P$ be a projective generator and $A = \operatorname{End}(P)^{\mathrm{op}}$. Then $H = \operatorname{Hom}(P, -)$ is an equivalence from $\mathcal{A}$ to the category of left $A$-modules of finite dimension.
:::

::: proof
The algebra $\operatorname{End}(P)$ acts on $H(Y)$ from the right by $h \cdot a = h \circ a$. So $H(Y)$ is a left $A$-module of finite dimension, and $H(P) = A$. The functor $H$ is $K$-linear and exact. The plan: we give each object a presentation by powers of $P$, and we carry claims from $P$ to all objects.

*Presentations.* Let $h_1, \dots, h_n$ be a basis of $H(Y)$, and let $h \colon P^n \to Y$ be the morphism with these components. Let $c \colon Y \to C$ be its cokernel. Each $h' \in H(Y)$ is a linear combination of the $h_i$, so $c \circ h' = 0$. Thus $H(c) = 0$ and $c = 0$, because $P$ is a generator. So $h$ is an epimorphism. We do the same for the kernel of $h$ and get an exact sequence $P^m \to P^n \to Y \to 0$.

*Full and faithful for powers of $P$.* A linear map $\varphi \colon A \to H(Y)$ of $A$-modules is determined by $g = \varphi(1_P)$, and $\varphi(a) = g \circ a = H(g)(a)$. So $H \colon \operatorname{Hom}(P, Y) \to \operatorname{Hom}_A(H(P), H(Y))$ is a bijection. Since $H$ keeps finite sums, the same holds for $P^n$ in place of $P$.

*Full and faithful.* Let $P^m \to P^n \to Y \to 0$ be exact and let $Z$ be an object. Since $\operatorname{Hom}(-, Z)$ and $\operatorname{Hom}_A(-, H(Z))$ are left exact (@thm:abc-hom-left-exact) and $H$ is exact, we have two exact rows
$$ \begin{array}{ccccccc} 0 & \to & \operatorname{Hom}(Y, Z) & \to & \operatorname{Hom}(P^n, Z) & \to & \operatorname{Hom}(P^m, Z) \\ & & \downarrow & & \downarrow & & \downarrow \\ 0 & \to & \operatorname{Hom}_A(H(Y), H(Z)) & \to & \operatorname{Hom}_A(H(P^n), H(Z)) & \to & \operatorname{Hom}_A(H(P^m), H(Z)) \end{array} $$
The vertical maps are given by $H$, and the squares commute. The second and the third vertical maps are bijections, so they identify the two kernels. The first one is a bijection too.

*Each module occurs.* Let $M$ be an $A$-module of finite dimension. A basis of $M$ gives a surjective map $A^n \to M$. Its kernel has finite dimension, so $M$ is the cokernel of a map $A^m \to A^n$. This map is $H(g)$ for some $g \colon P^m \to P^n$. Let $Y$ be the cokernel of $g$. Since $H$ is exact, $H(Y) \cong M$. Now @thm:eqv-criterion gives the claim.
:::

The ring $A$ is not unique. For finite-dimensional spaces $P = K$ gives $A = K$, and $P = K^2$ gives $A = M_2(K)^{\mathrm{op}}$ with $W \mapsto W^2$.

::: check chk:rgpv-closed
1. Which half of the exactness of $V \otimes -$ needs the right dual of $V$?
2. Let $\mathcal{C}$ be the category of finitely generated abelian groups. Why does @prop:rgpv-unit-simple not apply to it?
3. For which $n$ is $K^n$ a projective generator of the category of finite-dimensional spaces?
:::
