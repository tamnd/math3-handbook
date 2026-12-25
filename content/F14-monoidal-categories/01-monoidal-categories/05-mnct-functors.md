---
title: Functors and transformations
---

The forgetful functor from representations to vector spaces keeps the tensor product. The forgetful functor from vector spaces to sets does not: a tensor is not a pair. But each pair $(v, w)$ gives a tensor $v \otimes w$. Such a map in one direction is often all that we have, and it is often enough.

## Lax, oplax and strong

We recall @def:mcc-monoidal-functor. A lax monoidal functor $(F, \varphi, \varphi_0) \colon \mathcal{C} \to \mathcal{D}$ has a natural transformation $\varphi_{A, B} \colon F(A) \otimes F(B) \to F(A \otimes B)$ and a morphism $\varphi_0 \colon I \to F(I)$ with
$$ F(\alpha_{A, B, C}) \circ \varphi_{A \otimes B, C} \circ (\varphi_{A, B} \otimes 1) = \varphi_{A, B \otimes C} \circ (1 \otimes \varphi_{B, C}) \circ \alpha_{F(A), F(B), F(C)} , $$ {#eq:mnct-lax-assoc}
$$ F(\lambda_A) \circ \varphi_{I, A} \circ (\varphi_0 \otimes 1) = \lambda_{F(A)} , \qquad F(\rho_A) \circ \varphi_{A, I} \circ (1 \otimes \varphi_0) = \rho_{F(A)} . $$ {#eq:mnct-lax-unit}
@fig:mnct-lax shows them. The functor is strong monoidal if $\varphi_0$ and all $\varphi_{A, B}$ are isomorphisms, and we call this a *monoidal functor*. Many texts use the words "monoidal functor" for the lax ones, so look at the definition when you open another book.

::: figure fig:mnct-lax {fig=f14-mnct-lax width=0.95}
The two kinds of equations of a lax monoidal functor $F$, written $FA$ for $F(A)$ and $AB$ for $A \otimes B$. Left: three factors. The two routes from $(FA \, FB) FC$ to $F(A(BC))$ agree. Right: the unit. The route through $F(IA)$ gives the unit map of $FA$. An oplax functor has the arrows $\varphi$ and $\varphi_0$ in the other direction.
:::

::: definition def:mnct-oplax (Oplax monoidal functor)
Let $\mathcal{C}$ and $\mathcal{D}$ be monoidal categories. An **oplax monoidal functor** $(F, \psi, \psi_0) \colon \mathcal{C} \to \mathcal{D}$ is a functor $F$ with a natural transformation $\psi_{A, B} \colon F(A \otimes B) \to F(A) \otimes F(B)$ and a morphism $\psi_0 \colon F(I) \to I$ such that
$$ \alpha_{F(A), F(B), F(C)} \circ (\psi_{A, B} \otimes 1) \circ \psi_{A \otimes B, C} = (1 \otimes \psi_{B, C}) \circ \psi_{A, B \otimes C} \circ F(\alpha_{A, B, C}) , $$ {#eq:mnct-oplax-assoc}
$$ \lambda_{F(A)} \circ (\psi_0 \otimes 1) \circ \psi_{I, A} = F(\lambda_A) , \qquad \rho_{F(A)} \circ (1 \otimes \psi_0) \circ \psi_{A, I} = F(\rho_A) . $$ {#eq:mnct-oplax-unit}
:::

The opposite category $\mathcal{C}^{\mathrm{op}}$ of a monoidal category is monoidal with the same product and with the inverse maps $\alpha^{-1}$, $\lambda^{-1}$ and $\rho^{-1}$. An oplax functor $\mathcal{C} \to \mathcal{D}$ is the same as a lax functor $\mathcal{C}^{\mathrm{op}} \to \mathcal{D}^{\mathrm{op}}$. So each statement on lax functors gives one on oplax functors. If $\varphi$ and $\varphi_0$ are isomorphisms, then $(F, \varphi, \varphi_0)$ is lax exactly if $(F, \varphi^{-1}, \varphi_0^{-1})$ is oplax.

::: example ex:mnct-functors (Five functors)
1. *Representations.* The forgetful functor $\operatorname{Rep}_K(G) \to \mathsf{Vect}_K$ is monoidal. The spaces $F(V) \otimes F(W)$ and $F(V \otimes W)$ are the same, and $\varphi$ and $\varphi_0$ are identities. The functor $\mathsf{Vect}_K(G) \to \mathsf{Vect}_K$ that forgets the degrees is monoidal in the same way.
2. *Power sets.* Let $P(X)$ be the set of the subsets of $X$, and for $f \colon X \to Y$ let $P(f)(S) = f(S)$. With $\varphi(S, T) = S \times T$ and $\varphi_0(\ast) = \{\ast\}$ this is a lax functor from $(\mathsf{Set}, \times, 1)$ to itself. It cannot be strong with any other maps, since $P(1)$ has two elements and $1$ has one (@exr:mnct-power-set).
3. *Free vector spaces.* The functor $X \mapsto K^{(X)}$ is monoidal from $(\mathsf{Set}, \times, 1)$ to $(\mathsf{Vect}_K, \otimes, K)$, by @prop:mcc-free-strong. It turns pairs into tensors: $e_x \otimes e_y \mapsto e_{(x, y)}$.
4. *Dual spaces.* The dual space reverses arrows, so it is a functor $V \mapsto V^*$ from $\mathsf{Vect}_K^{\mathrm{op}}$ to $\mathsf{Vect}_K$. It is lax with
$$ \varphi \colon V^* \otimes W^* \to (V \otimes W)^* , \qquad \varphi(f \otimes g)(v \otimes w) = f(v) g(w) , $$
and with the isomorphism $\varphi_0 \colon K \to K^*$ that sends $c$ to multiplication by $c$. On finite-dimensional spaces $\varphi$ is an isomorphism, since it sends a product of dual bases to the dual basis. For $V = W = K^{(\mathbb{N})}$ it is not surjective. The linear form $\beta$ with $\beta(e_i \otimes e_j) = 1$ for $i = j$ and $0$ otherwise is not a finite sum of forms $f \otimes g$, because its matrix does not have finite rank.
5. *Monoids.* For two monoids as monoidal categories with identity morphisms only, a lax functor is a map $F$ with $F(m) F(n) = F(mn)$ and $1 = F(1)$. This is a homomorphism.
:::

*A pitfall.* The words "$F$ is monoidal" suggest a property of $F$. But $\varphi$ and $\varphi_0$ are data, and one functor can have many. Take the identity functor of $\mathsf{Vect}_K$ and an element $c \neq 0$ of $K$. Then $\varphi_{V, W} = c$ and $\varphi_0 = c^{-1}$, both as multiplications, satisfy @eq:mnct-lax-assoc, where each side has the factor $c^2$, and @eq:mnct-lax-unit, where the factors cancel. So the identity functor has at least as many monoidal structures as $K$ has nonzero elements.

## Composites

::: proposition prop:mnct-compose (Composites of monoidal functors)
Let $(F, \varphi, \varphi_0) \colon \mathcal{C} \to \mathcal{D}$ and $(G, \gamma, \gamma_0) \colon \mathcal{D} \to \mathcal{E}$ be lax monoidal functors. Then $G \circ F$ is lax monoidal with
$$ \chi_{A, B} = G(\varphi_{A, B}) \circ \gamma_{F(A), F(B)} , \qquad \chi_0 = G(\varphi_0) \circ \gamma_0 . $$
If $F$ and $G$ are strong, then $G \circ F$ is strong. If $(F, \psi, \psi_0)$ and $(G, \psi', \psi'_0)$ are oplax, then $G \circ F$ is oplax with $\psi'_{F(A), F(B)} \circ G(\psi_{A, B})$ and $\psi'_0 \circ G(\psi_0)$.
:::

::: proof
The family $\chi$ is natural as a composite of natural transformations. For three factors we write $\alpha'$ for $\alpha_{F(A), F(B), F(C)}$ and $\alpha''$ for $\alpha_{GF(A), GF(B), GF(C)}$. The naturality of $\gamma$ for $\varphi_{A, B}$ and $1_{F(C)}$ lets us move $G(\varphi_{A, B}) \otimes 1$ to the left of $\gamma$:
$$ \begin{aligned} GF(\alpha) \circ \chi_{A \otimes B, C} \circ (\chi_{A, B} \otimes 1) &= G\bigl( F(\alpha) \circ \varphi_{A \otimes B, C} \circ (\varphi_{A, B} \otimes 1) \bigr) \circ \gamma_{F(A) \otimes F(B), F(C)} \circ (\gamma_{F(A), F(B)} \otimes 1) \\ &= G\bigl( \varphi_{A, B \otimes C} \circ (1 \otimes \varphi_{B, C}) \bigr) \circ G(\alpha') \circ \gamma_{F(A) \otimes F(B), F(C)} \circ (\gamma_{F(A), F(B)} \otimes 1) \\ &= G\bigl( \varphi_{A, B \otimes C} \circ (1 \otimes \varphi_{B, C}) \bigr) \circ \gamma_{F(A), F(B) \otimes F(C)} \circ (1 \otimes \gamma_{F(B), F(C)}) \circ \alpha'' \\ &= \chi_{A, B \otimes C} \circ (1 \otimes \chi_{B, C}) \circ \alpha'' . \end{aligned} $$
The second step is @eq:mnct-lax-assoc for $F$, the third is the same equation for $G$, and the last is the naturality of $\gamma$ for $1$ and $\varphi_{B, C}$. For the unit, the naturality of $\gamma$ for $\varphi_0$ and @eq:mnct-lax-unit for $F$ and for $G$ give
$$ GF(\lambda_A) \circ \chi_{I, A} \circ (\chi_0 \otimes 1) = G\bigl( F(\lambda_A) \circ \varphi_{I, A} \circ (\varphi_0 \otimes 1) \bigr) \circ \gamma_{I, F(A)} \circ (\gamma_0 \otimes 1) = G(\lambda_{F(A)}) \circ \gamma_{I, F(A)} \circ (\gamma_0 \otimes 1) = \lambda_{GF(A)} . $$
The equation for $\rho$ is the same with the factors exchanged. If all maps are isomorphisms, so are $\chi$ and $\chi_0$. The oplax case is the lax case for the opposite categories.
:::

## Points of an object

An element of a set $X$ is a map $1 \to X$, and a vector of $V$ is a linear map $K \to V$. In each monoidal category we can call a morphism $I \to A$ a point of $A$.

::: proposition prop:mnct-points (Points form a lax monoidal functor)
Let $\mathcal{C}$ be a locally small monoidal category. The functor $\operatorname{Hom}(I, -) \colon \mathcal{C} \to \mathsf{Set}$ is lax monoidal for the product of sets, with
$$ \varphi_{A, B}(x, y) = (x \otimes y) \circ \lambda_I^{-1} \colon I \to I \otimes I \to A \otimes B , \qquad \varphi_0(\ast) = 1_I . $$
:::

::: proof
Naturality is the interchange law: $(f \otimes g) \circ (x \otimes y) = (f \circ x) \otimes (g \circ y)$. Let $x \colon I \to A$, $y \colon I \to B$ and $z \colon I \to C$. One side of @eq:mnct-lax-assoc sends $((x, y), z)$ to
$$ \alpha_{A, B, C} \circ ((x \otimes y) \otimes z) \circ (\lambda_I^{-1} \otimes 1_I) \circ \lambda_I^{-1} = (x \otimes (y \otimes z)) \circ \alpha_{I, I, I} \circ (\lambda_I^{-1} \otimes 1_I) \circ \lambda_I^{-1} , $$
and the other side sends it to $(x \otimes (y \otimes z)) \circ (1_I \otimes \lambda_I^{-1}) \circ \lambda_I^{-1}$. By the triangle and $\rho_I = \lambda_I$ we have $(1_I \otimes \lambda_I) \circ \alpha_{I, I, I} = \lambda_I \otimes 1_I$. So $\alpha_{I, I, I} \circ (\lambda_I^{-1} \otimes 1_I) = 1_I \otimes \lambda_I^{-1}$, and the sides agree. For the unit, $\lambda_A \circ (1_I \otimes y) \circ \lambda_I^{-1} = y$ by the naturality of $\lambda$. In the same way $\rho_A \circ (x \otimes 1_I) \circ \rho_I^{-1} = x$, and $\rho_I = \lambda_I$ again.
:::

For $K$-spaces this is the forgetful functor to sets with $\varphi(v, w) = v \otimes w$. For representations a point of $V$ is a vector $v$ with $gv = v$ for all $g$, and $\operatorname{Hom}(I, V)$ is the set of the invariants $V^G$. The proposition says that $v \otimes w$ is invariant if $v$ and $w$ are. The converse is false. For the group $\{1, -1\}$ acting on $K$ by multiplication, with $1 \neq -1$ in $K$, the only invariant of $K$ is $0$, but $1 \otimes 1$ is invariant. So $\operatorname{Hom}(I, -)$ is not strong in general.

## Transformations

::: definition def:mnct-monoidal-transformation (Monoidal natural transformation)
Let $(F, \varphi, \varphi_0)$ and $(G, \gamma, \gamma_0)$ be lax monoidal functors from $\mathcal{C}$ to $\mathcal{D}$. A **monoidal natural transformation** $\theta \colon F \Rightarrow G$ is a natural transformation with
$$ \theta_{A \otimes B} \circ \varphi_{A, B} = \gamma_{A, B} \circ (\theta_A \otimes \theta_B) , \qquad \theta_I \circ \varphi_0 = \gamma_0 $$ {#eq:mnct-transformation}
for all objects $A$ and $B$.
:::

The composite of two monoidal natural transformations is monoidal, and if each $\theta_A$ is an isomorphism, then $\theta^{-1}$ is monoidal. To see the second statement, compose @eq:mnct-transformation with $\theta_{A \otimes B}^{-1}$ and with $\theta_A^{-1} \otimes \theta_B^{-1}$.

::: example ex:mnct-transformations (Two transformations)
1. The maps $\theta_X \colon X \to P(X)$, $x \mapsto \{x\}$, form a monoidal natural transformation from the identity functor to the power set functor, since $\{x\} \times \{y\} = \{(x, y)\}$.
2. Let $F$ be the identity functor of $\mathsf{Vect}_K$ with $\varphi = c$ and $\varphi_0 = c^{-1}$, as in the pitfall, and let $G$ be the identity functor with identity maps. Multiplication by $t \in K$ is a natural transformation $F \Rightarrow G$. The equations @eq:mnct-transformation say $tc = t^2$ and $t c^{-1} = 1$. So $t = c$ is the only solution. The many structures on the identity functor are different, but they are all isomorphic.
:::

::: check chk:mnct-functors
1. The functor $F(V) = V \oplus V$ on finite-dimensional $K$-spaces has $F(V) \otimes F(W)$ of dimension $4mn$ and $F(V \otimes W)$ of dimension $2mn$ for $\dim V = m$ and $\dim W = n$. Is $F$ strong monoidal for some $\varphi$? Is it lax for some $\varphi$?
2. What is a point of a $G$-graded space?
3. For the free vector space functor $F$ and the forgetful functor $U$, describe $\chi_{X, Y}$ for the composite $U \circ F$ on a pair of elements.
:::
