---
title: The coalgebra of a fibre functor
---

An object is a space $V$ of finite dimension over a field $K$ with a linear map $N$ such that $N^2 = 0$. A morphism is a linear map that commutes with $N$. Let $\omega$ forget $N$. Can we find the algebra behind this category if we see only the category and $\omega$?

Look for the families of linear maps $\theta_V \colon V \to V$ that commute with all morphisms. The object $P = K^2$ with $N p = q$, $N q = 0$ has a special vector: for each $V$ and $v \in V$ there is exactly one morphism $P \to V$ with $p \mapsto v$. So $\theta$ is determined by $\theta_P(p) = \alpha p + \beta q$, and $\theta_V = \alpha + \beta N$. The families form the algebra $K[N]/(N^2)$. Its dual space is a coalgebra $B$ with the basis $1, x$ and
$$ \Delta(1) = 1 \otimes 1 , \qquad \Delta(x) = x \otimes 1 + 1 \otimes x , \qquad \rho(v) = v \otimes 1 + N v \otimes x . $$
A coaction of $B$ is a map $N$ with $N^2 = 0$. So the category is the category of comodules over a coalgebra of dimension 2.

This works for each category with a good functor to spaces. If the category is large, then no single object $P$ is enough, and we take a union of coalgebras.

::: theorem thm:tnag-coalgebra (The coalgebra of an exact faithful functor)
Let $K$ be any field. Let $\mathcal{C}$ be a $K$-linear abelian category whose isomorphism classes of objects form a set. Let $\omega \colon \mathcal{C} \to \mathsf{Vect}_K$ be an exact, faithful and $K$-linear functor whose values have finite dimension. Then there are a coalgebra $B$ over $K$ and natural coactions $\rho_X \colon \omega(X) \to \omega(X) \otimes B$ such that:

1. The functor $X \mapsto (\omega(X), \rho_X)$ is an equivalence from $\mathcal{C}$ to the category of right $B$-comodules of finite dimension.
2. For each vector space $V$ the map
$$ \operatorname{Hom}_K(B, V) \to \operatorname{Nat}(\omega, \omega \otimes V) , \qquad u \mapsto (1 \otimes u) \circ \rho , $$ {#eq:tnag-universal}
is bijective.
:::

Here $\omega \otimes V$ is the functor $X \mapsto \omega(X) \otimes V$. Part 2 says that $\rho$ is the universal natural transformation of this form. So the pair $(B, \rho)$ is unique up to a unique linear isomorphism, and this is an isomorphism of coalgebras, because $(\rho \otimes 1) \rho = (1 \otimes \Delta) \rho$ and $(1 \otimes \varepsilon) \rho = 1$ determine $\Delta$ and $\varepsilon$.

*Plan of the proof.* We cut $\mathcal{C}$ into pieces $\langle X \rangle$, one for each object $X$. In each piece we find one object $P_X$ with a special vector, as in the example. Then the piece is a category of modules over an algebra $A_X$ of finite dimension by @lem:rgpv-generator. The duals $A_X^*$ are coalgebras, and $B$ is their union.

## One object

For an object $X$ let $\langle X \rangle$ be the full subcategory of the objects that are isomorphic to subquotients of finite sums $X^m$. A *subquotient* is a quotient of a subobject. This subcategory is closed under subobjects, quotients and finite sums. So it is abelian, and its inclusion in $\mathcal{C}$ is exact.

We use some facts about $\omega$. All spaces $\operatorname{Hom}(X, Y)$ have finite dimension, since $\omega$ is faithful. If $\omega(Z) = 0$, then $1_Z = 0$ and $Z = 0$. Each object has finite length by @lem:rgpv-length. The functor $\omega$ is exact, so it keeps kernels, images, inverse images of subobjects and intersections of two subobjects. For $P \subseteq Z$ we regard $\omega(P)$ as a subspace of $\omega(Z)$. If $\omega(P) = \omega(Z)$, then $\omega(Z/P) = 0$ and $P = Z$.

::: lemma lem:tnag-generator (An object with a special vector)
Let $\mathcal{C}$ and $\omega$ be as in @thm:tnag-coalgebra. For each object $X$ there are an object $P_X$ of $\langle X \rangle$ and a vector $p_X \in \omega(P_X)$ such that for all $Y$ in $\langle X \rangle$ the map
$$ \operatorname{Hom}(P_X, Y) \to \omega(Y) , \qquad f \mapsto \omega(f)(p_X) , $$ {#eq:tnag-special-vector}
is bijective. The object $P_X$ is a projective generator of $\langle X \rangle$.
:::

::: proof
*The object.* Let $e_1, \dots, e_n$ be a basis of $\omega(X)$. Then $\omega(X^n) = \omega(X)^n$ is the space $\operatorname{End}_K(\omega(X))$, where $u$ corresponds to $(u(e_1), \dots, u(e_n))$. Each vector $v = \sum_i \lambda_i e_i$ gives the morphism $\operatorname{ev}_v = \sum_i \lambda_i \operatorname{pr}_i \colon X^n \to X$, and $\omega(\operatorname{ev}_v)(u) = u(v)$. Consider the subobjects $P$ of $X^n$ with $1 \in \omega(P)$. If $P$ and $P'$ are two of them, then so is $P \cap P'$. Since $X^n$ has finite length, there is a smallest one. We call it $P_X$, and $p_X = 1$.

*Injective.* Let $\omega(f)(p_X) = 0$. Then $p_X \in \omega(\ker f)$. So $\ker f$ is one of the subobjects above, and it is $P_X$ since $P_X$ is the smallest one. Hence $f = 0$.

*Surjective.* First let $Y = X^m$ and $w = (w_1, \dots, w_m) \in \omega(X)^m$. The morphism $(\operatorname{ev}_{w_1}, \dots, \operatorname{ev}_{w_m})$, restricted to $P_X$, sends $1$ to $w$. Next let $Y \subseteq X^m$ and $w \in \omega(Y)$. There is $f \colon P_X \to X^m$ with $\omega(f)(p_X) = w$. The subobject $f^{-1}(Y)$ of $P_X$ has $p_X \in \omega(f^{-1}(Y))$, so it is $P_X$. Hence $f$ goes to $Y$. Last let $Y$ be a quotient of $Y' \subseteq X^m$. A vector $w \in \omega(Y)$ has a preimage in $\omega(Y')$, and we compose the morphism $P_X \to Y'$ of this preimage with $Y' \to Y$.

So $\operatorname{Hom}(P_X, -) \cong \omega$ on $\langle X \rangle$. This functor is exact and faithful, which says that $P_X$ is projective and a generator.
:::

In the example take $X = (K^2, N)$ itself. Then $X^2 = \operatorname{End}(K^2)$ has dimension 4, and $P_X$ is the subspace spanned by the matrices $1$ and $N$.

::: lemma lem:tnag-pieces (The algebra of one piece)
Let $A_X = \operatorname{End}(\omega|_{\langle X \rangle})$ be the algebra of the natural endomorphisms of $\omega$ on $\langle X \rangle$.

1. The map $a \mapsto a_{P_X}(p_X)$ is an isomorphism of vector spaces $A_X \to \omega(P_X)$. In particular $A_X$ has finite dimension.
2. The functor $Y \mapsto \omega(Y)$ is an equivalence from $\langle X \rangle$ to the category of left $A_X$-modules of finite dimension.
3. For each vector space $V$ each natural transformation $\omega|_{\langle X \rangle} \to \omega|_{\langle X \rangle} \otimes V$ has the form $w \mapsto \sum_i a_i(w) \otimes v_i$ for exactly one element $\sum_i a_i \otimes v_i$ of $A_X \otimes V$.
4. If $\langle X \rangle \subseteq \langle X' \rangle$, then the restriction $A_{X'} \to A_X$ is surjective.
:::

::: proof
*Parts 1 and 3.* Write $P = P_X$ and $p = p_X$. By @eq:tnag-special-vector and the Yoneda lemma a natural transformation $\theta \colon \omega \to \omega \otimes V$ on $\langle X \rangle$ is given by the element $\theta_P(p)$ of $\omega(P) \otimes V$, and each element occurs. For $V = K$ this is part 1. The transformation in part 3 has the element $\sum_i a_i(p) \otimes v_i$. So part 3 follows from part 1.

*Part 2.* By @lem:rgpv-generator the functor $\operatorname{Hom}(P, -)$ is an equivalence from $\langle X \rangle$ to the left modules of finite dimension over $\operatorname{End}(P)^{\mathrm{op}}$. For $a \in A_X$ let $f_a \in \operatorname{End}(P)$ be the morphism with $\omega(f_a)(p) = a(p)$. Then
$$ (ab)(p) = a(\omega(f_b)(p)) = \omega(f_b)(a(p)) = \omega(f_b f_a)(p) . $$
So $f_{ab} = f_b f_a$, and $a \mapsto f_a$ is an isomorphism of algebras $A_X \to \operatorname{End}(P)^{\mathrm{op}}$. For $h \colon P \to Y$ we have $a(\omega(h)(p)) = \omega(h f_a)(p)$. So the isomorphism $\operatorname{Hom}(P, Y) \cong \omega(Y)$ respects the actions.

*Part 4.* The object $P$ lies in $\langle X' \rangle$. The subspace $A_{X'} p$ of $\omega(P)$ is a submodule over $A_{X'}$. By part 2 for $X'$ it is $\omega(Q)$ for a subobject $Q$ of $P$. It contains $p$, and $P$ is the smallest subobject with this property. So $A_{X'} p = \omega(P)$, and by part 1 each element of $A_X$ is a restriction.
:::

## The union

*Proof of @thm:tnag-coalgebra.* *Step 1: one piece.* Let $B_X = A_X^*$. This is a coalgebra of finite dimension with $B_X^* = A_X$: the coproduct is the dual of the product of $A_X$. By @prop:rphf-dual-modules the left $A_X$-modules of finite dimension are the right $B_X$-comodules, with $a(w) = \sum w_0 \, a(w_1)$. So part 2 of @lem:tnag-pieces gives natural coactions $\rho^X \colon \omega(Y) \to \omega(Y) \otimes B_X$ for $Y$ in $\langle X \rangle$, and $\langle X \rangle$ is equivalent to the category of $B_X$-comodules of finite dimension. Since $\operatorname{Hom}_K(B_X, V) = A_X \otimes V$, part 3 says that each natural transformation $\omega \to \omega \otimes V$ on $\langle X \rangle$ is $(1 \otimes u) \rho^X$ for exactly one linear map $u \colon B_X \to V$.

*Step 2: the union.* Write $X \leq X'$ if $\langle X \rangle \subseteq \langle X' \rangle$. Any two objects $X$, $X'$ satisfy $X, X' \leq X \oplus X'$. For $X \leq X'$ the dual of the surjective homomorphism $A_{X'} \to A_X$ is an injective map of coalgebras $B_X \to B_{X'}$. It sends $\rho^X$ to $\rho^{X'}$ on $\langle X \rangle$, since both give the same action of $A_{X'}$. We regard it as an inclusion. Take one object from each isomorphism class. The coalgebras $B_X$ for these objects form a directed system indexed by a set. Let $B$ be its union. It is a coalgebra, each $B_X$ is a subcoalgebra, and the coactions $\rho^X$ for all $X$ with $Y \in \langle X \rangle$ give one coaction $\rho_Y \colon \omega(Y) \to \omega(Y) \otimes B$.

*Step 3: part 2.* A natural transformation $\theta \colon \omega \to \omega \otimes V$ is the same as a natural transformation $\theta^X$ on each $\langle X \rangle$ such that $\theta^{X'}$ restricts to $\theta^X$ for $X \leq X'$. By step 1 these are linear maps $u_X \colon B_X \to V$ such that $u_{X'}$ restricts to $u_X$. They are the linear maps $u \colon B \to V$.

*Step 4: part 1.* The functor is faithful because $\omega$ is. Let $f \colon \omega(Y) \to \omega(Y')$ be a map of $B$-comodules, and put $X = Y \oplus Y'$. Both coactions have values in $\omega(-) \otimes B_X$, and $B_X \to B$ is injective. So $f$ is a map of $B_X$-comodules, and by step 1 it comes from a morphism $Y \to Y'$. The functor is full. Now let $W$ be a $B$-comodule of finite dimension. It has finitely many matrix coefficients, so all of them lie in one $B_X$. Then $W$ is a $B_X$-comodule, and by step 1 it is isomorphic to $\omega(Y)$ for some $Y$ in $\langle X \rangle$.

::: example ex:tnag-nilpotent (All nilpotent maps)
Let $\mathcal{C}$ be the category of the pairs $(V, N)$ with $V$ of finite dimension and $N$ nilpotent. Let $X_n$ be the space with the basis $p, Np, \dots, N^{n - 1} p$ and $N^n p = 0$. Then $\langle X_n \rangle$ consists of the pairs with $N^n = 0$, and $P_{X_n} = X_n$ with the vector $p$. So $A_{X_n} = K[N]/(N^n)$. Its dual $B_{X_n}$ has the basis $d_0, \dots, d_{n - 1}$ dual to $1, N, \dots, N^{n - 1}$, with $\Delta(d_k) = \sum_i d_i \otimes d_{k - i}$. The union $B$ is the coalgebra of divided powers of @ex:hpfm-coalgebras, and
$$ \rho(v) = \sum_i N^i v \otimes d_i . $$ {#eq:tnag-nilpotent-coaction}
The sum is finite since $N$ is nilpotent. @fig:tnag-coalgebra shows the first pieces.
:::

::: figure fig:tnag-coalgebra {fig=f14-tnag-coalgebra width=0.95}
The pieces of the category of nilpotent maps. Left: $\langle X_1 \rangle \subset \langle X_2 \rangle \subset \langle X_3 \rangle$, with $N$ drawn as arrows between basis vectors. Middle: the algebras get larger and the restrictions are surjective. Right: the dual coalgebras are contained in each other.
:::

::: remark rem:tnag-coend (The coalgebra as a coend)
A natural transformation $\omega \to \omega \otimes V$ is an element of the end of $\operatorname{Hom}_K(\omega(X), \omega(X) \otimes V) = \operatorname{Hom}_K(\omega(X)^* \otimes \omega(X), V)$. So @eq:tnag-universal and @prop:cody-hom say that $B$ is the coend $\int^X \omega(X)^* \otimes \omega(X)$. Its elements are matrix coefficients $\xi \otimes v$ of the objects, and two of them are equal if naturality forces it.
:::

::: check chk:tnag-coalgebra
1. Let $\mathcal{C}$ be the category of finite-dimensional spaces and $\omega(V) = V \otimes K^2$. Which coalgebra $B$ do you get? What is $P_X$ for $X = K$?
2. Where does the proof use that $\omega$ is faithful, and where that it is exact?
3. Which coalgebra belongs to the category of $\mathbb{Z}$-graded spaces of finite dimension?
:::
