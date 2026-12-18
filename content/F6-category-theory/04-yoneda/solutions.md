---
title: Solutions
---

## Check yourself

::: answer chk:yon-cayley
1. $\lambda_1$ sends $h$ to $1 + h$, so it is the cycle $(0\,1\,2\,3)$.
2. The right multiplication $\rho_s \colon h \mapsto h s$. It commutes with each $\lambda_g$, since $g (h s) = (g h) s$. If $\rho_s = \lambda_g$, then $g = \lambda_g(1) = \rho_s(1) = s$, but $\rho_s(t) = t s$ and $\lambda_s(t) = s t$ differ, since $s$ and $t$ do not commute.
3. $\mathord{\downarrow} 6 = \{1, 2, 3, 6\}$. The down-set $\{1, 2, 3\}$ has no greatest element, so it is not $\mathord{\downarrow} x$ for any $x$.
:::

::: answer chk:yon-representable
1. Let $A = \{0, 1\} \times \{0, 1\}$. Send $\chi \colon X \to A$ to the pair $(\chi^{-1}(\{1\} \times \{0, 1\}), \chi^{-1}(\{0, 1\} \times \{1\}))$. This is a bijection, since a map to $A$ is a pair of maps to $\{0, 1\}$, and each of these is a subset by @prop:yon-power-set. It is natural for the same reason as in that proof: $(\chi \circ f)^{-1}(B) = f^{-1}(\chi^{-1}(B))$.
2. $\operatorname{Hom}(-, 0)$ has the one vertex $1_0$ and no edges, since $\operatorname{Hom}(1, 0)$ is empty. $\operatorname{Hom}(-, 1)$ has the two vertices $u$ and $v$ and the one edge $1_1$, from $1_1 \circ u = u$ to $1_1 \circ v = v$.
3. The subset $1_{\{0, 1\}}^{-1}(1) = \{1\}$ of $\{0, 1\}$, and the open set $\{1\}$ of $S$.
:::

::: answer chk:yon-lemma
1. $\alpha^S_{\{a, b\}}(f) = \mathcal{P}(f)(S) = f^{-1}(\{1, 2\}) = \{a\}$.
2. Two, one for each edge of $F$, as $|F(1)| = 2$. The edge of $\operatorname{Hom}(-, 1)$ goes to one of the loops, and both vertices go to the one vertex.
3. The forgetful functor $U$ is represented by $\mathbb{Z}[x]$, by A4, @prop:pring-universal. So the transformations $U \Rightarrow U$ match the elements of $U(\mathbb{Z}[x]) = \mathbb{Z}[x]$. The polynomial $p$ gives the transformation $r \mapsto p(r)$ at each ring. There are countably many.
:::

::: answer chk:yon-embedding
1. $\mathsf{y}(1)(0) = \{0 \to 1\}$, $\mathsf{y}(1)(1) = \{1_1\}$ and $\mathsf{y}(1)(2) = \varnothing$. The map for $0 \le 1$ sends $1_1$ to $0 \to 1$, and the maps for $1 \le 2$ and $0 \le 2$ are the empty maps.
2. $\mathsf{y}(1) = \lambda_1$ sends $h$ to $1 + h$, so $0 \mapsto 1 \mapsto 2 \mapsto 0$. It commutes with each right multiplication, since $1 + (h + g) = (1 + h) + g$.
3. The map $m \mapsto \lambda_m$, with $\lambda_m(h) = m h$, is a homomorphism of monoids, and it is injective since $\lambda_m(1) = m$. Its image is a monoid of maps $M \to M$. These maps need not be bijections: in the monoid $(\mathbb{Z}, \cdot)$, the map $\lambda_0$ sends every element to $0$.
:::

::: answer chk:yon-universal
1. The functor $S \mapsto \operatorname{Hom}(R, S) \times S \times S$, with the universal element $(R[x, y], (\iota, x, y))$.
2. Yes: each subset $T \subseteq Y$ is $f^{-1}(\{0\})$ for exactly one map $f \colon Y \to \{0, 1\}$, the map with $f = 0$ on $T$ and $f = 1$ off $T$. The isomorphism $h$ has $h^{-1}(\{1\}) = \{0\}$, so $h$ is the map that swaps $0$ and $1$.
3. The universal element $(X \times Y, (p_1, p_2))$ of the presheaf $Z \mapsto \operatorname{Hom}(Z, X) \times \operatorname{Hom}(Z, Y)$ on $\mathsf{Set}$. A map $Z \to X \times Y$ is determined by its two coordinates.
:::

::: answer chk:yon-elements
1. The edge $(1, 1_1)$. From the vertex $(0, u)$ there is exactly one morphism to it, $u$, and from $(0, v)$ exactly one, $v$. From itself there is only the identity.
2. For each object $(G, g)$ there is exactly one homomorphism $f \colon \mathbb{Z} \to G$ with $f(1) = g$, namely $f(n) = g^n$.
3. For $\mathbb{Z}/4$ acting on itself, all four objects are terminal. For the action on $\{0, 1\}$, none: the stabilizer of each point is $\{0, 2\}$, so each $y$ is $x \cdot g$ for two elements $g$.
:::

::: answer chk:yon-compute
1. Five: the three identities of $(0, u)$, $(0, v)$ and $(1, 1_1)$, and the morphisms $u$ and $v$ to $(1, 1_1)$.
2. It tries every map $F(0) \to F(0)$ and every map $F(1) \to F(1)$, so $m^m \cdot n^n$ families.
:::

## Exercises

::: solution exr:yon-abelian
A homomorphism $f \colon \mathbb{Z} \to A$ is determined by $f(1)$, since $f(n) = n f(1)$, and each $a \in A$ gives the homomorphism $n \mapsto n a$. So $f \mapsto f(1)$ is a bijection $\operatorname{Hom}(\mathbb{Z}, A) \to A$. It is natural: for $\varphi \colon A \to B$, the map $\varphi \circ f$ goes to $\varphi(f(1))$. So $(\mathbb{Z}, 1)$ is a universal element. So is $(\mathbb{Z}, -1)$: each $a$ is $f(-1)$ for exactly one $f$, namely $f(n) = -n a$.
:::

::: solution exr:yon-products-of-sets
Let $1 = \{\ast\}$. A map $f \colon 1 \to X$ is determined by $f(\ast)$, and $g \circ f$ goes to $g(f(\ast))$, so $(1, \ast)$ is a universal element of the identity functor. Let $2 = \{0, 1\}$. A map $f \colon 2 \to X$ is determined by the pair $(f(0), f(1))$, and $g \circ f$ goes to $(g(f(0)), g(f(1))) = (g \times g)(f(0), f(1))$. So $(2, (0, 1))$ is a universal element of $X \mapsto X \times X$.
:::

::: solution exr:yon-empty-presheaf
$E$ is not representable. For each set $A$, the hom-set $\operatorname{Hom}(\varnothing, A)$ has one element, the empty map, but $E(\varnothing)$ is empty. The presheaf $F$ is represented by a set $1$ with one element: $\operatorname{Hom}(X, 1)$ has exactly one element for each $X$, and every map $\{0\} \to \{0\}$ is the identity, so the bijections are natural. The universal element is $(1, 0)$.
:::

::: solution exr:yon-down-set-representable
By @def:yon-universal-element, $(x, \ast)$ is a universal element of $D$ when, for each $y$ with $D(y) \ne \varnothing$, there is exactly one morphism $y \to x$, and there is none when $D(y) = \varnothing$. In a poset there is at most one morphism $y \to x$, so the condition says: $y \in D$ exactly when $y \le x$. That is, $x \in D$, $D = \mathord{\downarrow} x$, and $x$ is the greatest element of $D$. Conversely, if $x$ is the greatest element of the down-set $D$, then $D = \mathord{\downarrow} x$ and $(x, \ast)$ is universal. By @prop:yon-universal, $D$ is representable exactly in this case.
:::

::: solution exr:yon-power-units
By @prop:yon-ring-units, $U$ is represented by $A = \mathbb{Z}[x, x^{-1}]$, with the universal element $x$. By @cor:yon-covariant, the transformations $U \Rightarrow U$ match the units of $A$, and the unit $w$ gives the transformation that sends $u$ to $\varphi_u(w)$, where $\varphi_u \colon A \to R$ is the homomorphism with $\varphi_u(x) = u$.

The units of $A$ are $\pm x^n$ with $n \in \mathbb{Z}$. Write a unit as $f = x^a g$ with $g \in \mathbb{Z}[x]$ and $g(0) \ne 0$, and its inverse as $x^b k$ in the same way. Then $g k = x^{-a-b}$ in $\mathbb{Z}[x]$, and $g(0) k(0) \ne 0$, so $a + b = 0$ and $g k = 1$. The units of $\mathbb{Z}[x]$ are $\pm 1$, so $f = \pm x^a$.

So the transformations are $u \mapsto u^n$ and $u \mapsto -u^n$ for $n \in \mathbb{Z}$. The first ones are homomorphisms of groups at each ring, since the rings are commutative. The second ones are not: at $\mathbb{Q}$ they send $1$ to $-1$.
:::

::: solution exr:yon-idempotents
Let $A = \mathbb{Z}[x]/(x^2 - x)$. By A4, @prop:pring-universal, a homomorphism $\mathbb{Z}[x] \to R$ is determined by the image $e$ of $x$, and every $e$ occurs. By A4, @prop:rquo-universal, it factors through $A$ exactly when it sends $x^2 - x$ to $0$, that is, when $e^2 = e$. So $\varphi \mapsto \varphi(x)$ is a bijection from $\operatorname{Hom}(A, R)$ to the idempotents of $R$. It is natural, since $\psi \circ \varphi$ goes to $\psi(\varphi(x))$, as in the proof of @prop:yon-ring-units.

The homomorphism $\mathbb{Z}[x] \to \mathbb{Z} \times \mathbb{Z}$, $p \mapsto (p(0), p(1))$, is onto, since $a + (b - a) x$ goes to $(a, b)$. Its kernel is the ideal $(x^2 - x)$: divide $p$ by the monic polynomial $x^2 - x$ to get $p = (x^2 - x) q + c + d x$. Then $p(0) = c$ and $p(1) = c + d$, so both vanish exactly when $c = d = 0$. The first isomorphism theorem gives $A \cong \mathbb{Z} \times \mathbb{Z}$.
:::

::: solution exr:yon-equivalence-relations
1. If $\sim$ is an equivalence relation on $X$, then $f(y) \sim f(y')$ is reflexive, symmetric and transitive in $y$ and $y'$, so $Q(f)(\sim)$ is one on $Y$. For the identity map, $Q(1_X)(\sim) = {\sim}$. For $g \colon Z \to Y$, both $Q(f \circ g)(\sim)$ and $Q(g)(Q(f)(\sim))$ relate $z$ and $z'$ exactly when $f(g(z)) \sim f(g(z'))$.
2. Suppose $Q \cong \operatorname{Hom}(-, A)$. A set with one element has one equivalence relation, and $\operatorname{Hom}(\{0\}, A)$ has $|A|$ elements, so $|A| = 1$. Then $\operatorname{Hom}(\{0, 1\}, A)$ has one element, but $\{0, 1\}$ has two equivalence relations. This is a contradiction.
:::

::: solution exr:yon-down-set-meets
1. For each $z$, the statement $z \le x \wedge y$ is the same as $z \le x$ and $z \le y$, by the definition of a greatest lower bound. So $z \in \mathord{\downarrow} (x \wedge y)$ exactly when $z \in \mathord{\downarrow} x \cap \mathord{\downarrow} y$.
2. $\mathord{\downarrow} 4 \cup \mathord{\downarrow} 6 = \{1, 2, 4\} \cup \{1, 2, 3, 6\} = \{1, 2, 3, 4, 6\}$, and $\mathord{\downarrow} 12$ is all six divisors. The least upper bound of $4$ and $6$ is $12$, and the union misses $12$.
:::

::: solution exr:yon-closed-sets
Send a continuous map $\chi \colon X \to S$ to $\chi^{-1}(0)$. This is the complement of $\chi^{-1}(1)$, which is open, so it is closed. A closed set $Z$ is $\chi^{-1}(0)$ for exactly one continuous $\chi$, the map $\chi_U$ of @prop:yon-sierpinski with $U = X \setminus Z$. The bijections are natural, since $(\chi \circ f)^{-1}(0) = f^{-1}(\chi^{-1}(0))$. The universal element is $(S, \{0\})$, the closed point.

The maps $U \mapsto X \setminus U$ are bijections from the open sets to the closed sets, and they form a natural isomorphism, since $f^{-1}(X \setminus U) = Y \setminus f^{-1}(U)$ for $f \colon Y \to X$.
:::

::: solution exr:yon-covariant-power-set
The image of the image is the image under the composite, $g(f(S)) = (g \circ f)(S)$, and $1_X(S) = S$, so $\mathcal{P}_\ast$ is a functor. Suppose $\mathcal{P}_\ast \cong \operatorname{Hom}(A, -)$. The set $\mathcal{P}_\ast(\varnothing) = \{\varnothing\}$ has one element, so $\operatorname{Hom}(A, \varnothing)$ has one element, and then $A = \varnothing$. But $\operatorname{Hom}(\varnothing, \{0\})$ has one element, and $\mathcal{P}_\ast(\{0\})$ has two. This is a contradiction.
:::

::: solution exr:yon-covariant-direct
Let $\theta(\alpha) = \alpha_X(1_X)$. For $x \in G(X)$, let $\alpha^x_Y(f) = G(f)(x)$ for $f \colon X \to Y$. This is natural: for $g \colon Y \to Z$, $\alpha^x_Z(g \circ f) = G(g \circ f)(x) = G(g)(G(f)(x)) = G(g)(\alpha^x_Y(f))$. Then $\theta(\alpha^x) = G(1_X)(x) = x$. Conversely, let $\alpha$ be natural, and $f \colon X \to Y$. The naturality square of $f$, applied to $1_X$, gives $\alpha_Y(f \circ 1_X) = G(f)(\alpha_X(1_X))$, so $\alpha = \alpha^{\theta(\alpha)}$. So $\theta$ and $x \mapsto \alpha^x$ are inverse bijections.
:::

::: solution exr:yon-truth-values
1. Let $D$ be the set of the $x$ with $F(x) \ne \varnothing$. If $y \le x$ and $F(x) \ne \varnothing$, then $F$ gives a map $F(x) \to F(y)$, so $F(y) \ne \varnothing$. So $D$ is a down-set. The presheaf of $D$, with $\{\ast\}$ on $D$, is isomorphic to $F$, since the maps between sets with one element are bijections and every square of them commutes.
2. A transformation needs a map $F(x) \to G(x)$ at each $x$. Such a map exists exactly when $F(x) = \varnothing$ or $G(x) \ne \varnothing$, and it is unique, since $G(x)$ has at most one element. For the same reason every square commutes. So there is one transformation when $D_F \subseteq D_G$, and none otherwise.
3. Each $\mathsf{y}(x)$ has at most one element in each set, and its down-set is $\mathord{\downarrow} x$. By @thm:yon-embedding, $\operatorname{Hom}(x, x')$ is in bijection with the transformations $\mathsf{y}(x) \Rightarrow \mathsf{y}(x')$. By part 2, one side is not empty exactly when $x \le x'$, and the other exactly when $\mathord{\downarrow} x \subseteq \mathord{\downarrow} x'$.
:::

::: solution exr:yon-frac-direct
Let $j \colon R \to \operatorname{Frac} R$ be $a \mapsto a/1$. The property of $K$, applied to $j$, gives $\Phi \colon K \to \operatorname{Frac} R$ with $\Phi \circ \iota = j$. A4, @thm:idom-universal, applied to $\iota$, gives $\Psi \colon \operatorname{Frac} R \to K$ with $\Psi \circ j = \iota$. Then $\Phi \circ \Psi \circ j = j$. The identity of $\operatorname{Frac} R$ also satisfies this, so the uniqueness in A4, @thm:idom-universal, gives $\Phi \circ \Psi = 1$. In the same way $\Psi \circ \Phi \circ \iota = \iota$, and the uniqueness in the property of $K$ gives $\Psi \circ \Phi = 1$. So $\Phi$ is an isomorphism that sends $\iota(a)$ to $a/1$. Any such isomorphism satisfies $\Phi \circ \iota = j$, so it is unique.

In the proof of @thm:yon-unique, the composites $\Phi \circ \Psi$ and $\Psi \circ \Phi$ are hidden in $\gamma = (\alpha^b)^{-1} \circ \alpha^a$ and its inverse, and the uniqueness steps are the injectivity of $\alpha^b_A$ and @cor:yon-iso.
:::

::: solution exr:yon-abelian-elements
1. The objects are the pairs $(A, a)$ of an abelian group and an element. A morphism $(A, a) \to (B, b)$ is a homomorphism $f$ with $f(a) = b$, and composition is the composition of homomorphisms.
2. By @thm:yon-elements, the initial objects are the universal elements. $(A, a)$ is one exactly when each $(B, b)$ has exactly one $f$ with $f(a) = b$. Applied to $(\mathbb{Z}, 1)$, this gives an isomorphism $A \to \mathbb{Z}$ that sends $a$ to $1$, by @thm:yon-unique and @exr:yon-abelian. So the initial objects are the pairs of an infinite cyclic group and a generator, among them $(\mathbb{Z}, 1)$ and $(\mathbb{Z}, -1)$. Between two of them there is exactly one isomorphism, the homomorphism that sends one generator to the other.
3. Let $(T, t)$ be terminal. There is exactly one morphism from $(0, 0)$, so $t = 0$. The morphisms $(\mathbb{Z}, 0) \to (T, 0)$ are all homomorphisms $\mathbb{Z} \to T$, which are $|T|$ in number, so $|T| = 1$. Conversely, a group with one element $t$ has exactly one morphism from each object. So the terminal objects are the trivial groups with their one element.
:::

::: solution exr:yon-ext
1. The map $q$ is onto and its kernel is $i(\mathbb{Z}/p)$, which has $p$ elements, so $|E| = p \cdot p$. By A3, @thm:fab-structure, $E$ is $\mathbb{Z}/p^2$ or $\mathbb{Z}/p \times \mathbb{Z}/p$.
2. Let $E = \mathbb{Z}/p \times \mathbb{Z}/p$. Put $e_1 = i(1)$, and pick $e_2$ with $q(e_2) = 1$. Then $e_1$ and $e_2$ are a basis of $E$ over $\mathbb{F}_p$, and the linear map that sends them to $(1, 0)$ and $(0, 1)$ is an equivalence to the extension with $i(x) = (x, 0)$ and $q(x, y) = y$. So these extensions form one class.

Let $E = \mathbb{Z}/p^2$. The elements of order $p$ are the multiples $c p$ with $c \not\equiv 0$, so $i(1) = a p$ with $a \in (\mathbb{Z}/p)^{\times}$. The map $q$ is $q(1) = b$ with $b \ne 0$ in $\mathbb{Z}/p$, and its kernel is $p \mathbb{Z}/p^2$, as needed. An isomorphism $E \to E$ is $x \mapsto u x$ for a unit $u$ of $\mathbb{Z}/p^2$. It is an equivalence from $(a, b)$ to $(a', b')$ exactly when $a' = u a$ and $b = u b'$ modulo $p$. So the product $a b$ in $(\mathbb{Z}/p)^{\times}$ does not change, and two pairs with the same product are equivalent, with $u \equiv a'/a$. This gives $p - 1$ classes. Extensions with different groups $E$ are not equivalent. So there are $1 + (p - 1) = p$ classes.
:::

::: solution exr:yon-enriched
1. Let $M = F(\ast)$ and $m \cdot a = F(a)(m)$. A presheaf reverses composites, so $(m \cdot a) \cdot b = F(b)(F(a)(m)) = F(a b)(m) = m \cdot (a b)$, and $m \cdot 1 = m$. Each $F(a)$ is linear, and $F$ is linear in $a$, so the action is bilinear. This is a right $A$-module. In $\operatorname{Hom}(-, \ast)$, the map of $a$ sends $h$ to $h \circ a = h a$, which is right multiplication.
2. A sum and a scalar multiple of module homomorphisms are module homomorphisms, so they form a vector space, and $\varphi \mapsto \varphi(1)$ is linear. A module homomorphism has $\varphi(a) = \varphi(1 \cdot a) = \varphi(1) \cdot a$, so it is determined by $\varphi(1)$. Each $m$ gives the homomorphism $a \mapsto m \cdot a$, which respects the action since $m \cdot (a b) = (m \cdot a) \cdot b$. So the map is a linear bijection.
3. For $M = A$, the homomorphism of $a$ is $\lambda_a \colon h \mapsto a h$. Then $\lambda_a \circ \lambda_b = \lambda_{a b}$ and $\lambda_1 = 1$, so $a \mapsto \lambda_a$ is an isomorphism of algebras onto the homomorphisms $A \to A$ of right $A$-modules.
:::

::: solution exr:yon-graph-compute
1. By @thm:yon-lemma, there are $|F(0)| = 2$ and $|F(1)| = 3$, and `Nats` finds $2$ and $3$.
2. Call the edges $e_0 \colon 0 \to 1$, $e_1 \colon 1 \to 0$ and $e_2 \colon 1 \to 1$. A map of graphs sends each edge to an edge between the images of its ends. If it fixes both vertices, it sends each edge to the only edge with the same ends, so it is the identity. If it sends both vertices to $1$, it sends each edge to the loop $e_2$, and this is a map. If it sends both vertices to $0$, the loop $e_2$ has no image, since there is no loop at $0$. If it swaps the vertices, $e_2$ again has no image. So there are $2$ maps.
3. The objects are the $2$ vertices and the $3$ edges. The morphisms are the $5$ identities and, for each edge, the morphism $u$ from its source and $v$ from its target, so $5 + 6 = 11$. No object is terminal, as in @ex:yon-elements. Remove the edges $e_1$ and $e_2$: the graph becomes $\operatorname{Hom}(-, 1)$, and the edge $e_0$ is terminal.
:::

::: solution exr:yon-lean-iso
The Yoneda embedding is fully faithful, so `preimageIso` of `Yoneda.fullyFaithful` gives the isomorphism:

```lean
import Mathlib.CategoryTheory.Yoneda
open CategoryTheory

example {C : Type*} [Category C] (X Y : C) (e : yoneda.obj X ≅ yoneda.obj Y) : X ≅ Y :=
  Yoneda.fullyFaithful.preimageIso e
```

Its morphism $X \to Y$ is `e.hom.app (op X) (𝟙 X)`. This is the morphism $h$ of the proof of @cor:yon-iso, the value at $1_X$ of the transformation `e.hom`, by @cor:yon-hom.
:::
