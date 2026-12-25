---
title: Coherence for functors
---

Let $F$ be a monoidal functor and $X$, $Y$, $Z$ three objects. How many maps from $F(X) \otimes F(Y) \otimes F(Z)$ to $F(X \otimes Y \otimes Z)$ can we build? We can join $X$ and $Y$ first or $Y$ and $Z$ first. We can also insert units by $\varphi_0$, move brackets inside or outside of $F$, and remove the units again. Do all these ways agree?

## The iterated structure map

We work with a lax monoidal functor $(F, \varphi, \varphi_0) \colon \mathcal{C} \to \mathcal{D}$. In the proof of @thm:mlch-coherence we built a map $\varphi_v$ for the functor $\Lambda$ by recursion on the word $v$. Now we do this for $F$.

Let $X_s$ be objects of $\mathcal{C}$ for $s \in S$, and let $F X$ be the family of the objects $F(X_s)$ of $\mathcal{D}$. For a word $v$ we have the object $v(X)$ of $\mathcal{C}$ and the object $v(F X)$ of $\mathcal{D}$. For $v = (a \otimes b) \otimes I$ these are $(X_a \otimes X_b) \otimes I$ and $(F(X_a) \otimes F(X_b)) \otimes I$. The *standard map* $\varphi_v \colon v(FX) \to F(v(X))$ is
$$ \varphi_s = 1 , \qquad \varphi_I = \varphi_0 , \qquad \varphi_{v \otimes w} = \varphi_{v(X), w(X)} \circ (\varphi_v \otimes \varphi_w) . $$ {#eq:mlch-standard-map}

Which other maps can one build? Consider objects of $\mathcal{D}$ such as $F(X \otimes Y) \otimes (F(Z) \otimes I)$. Such an object is given by a word $u$ and one word $w_t$ for each letter $t$ of $u$: we put $F(w_t(X))$ in the place of $t$. We call this a *mixed word* $P$. If we take $w_t(FX)$ in the place of $F(w_t(X))$, we get a word in the letters $S$ without $F$, the *expansion* $P^\circ$ of $P$. In the example $P = F(X \otimes Y) \otimes (F(Z) \otimes I)$ it is $(x \otimes y) \otimes (z \otimes I)$. A *step* $P \to Q$ is one of the following maps, tensored with identities:

- a map $\alpha$, $\lambda$ or $\rho$ of $\mathcal{D}$, or an inverse;
- a map $F(g(X))$ inside one factor, where $g$ is a formal morphism;
- a map $\varphi \colon F(v(X)) \otimes F(w(X)) \to F((v \otimes w)(X))$, or the map $\varphi_0 \colon I \to F(I)$.

::: theorem thm:mlch-iterated (Coherence for a monoidal functor)
Let $(F, \varphi, \varphi_0) \colon \mathcal{C} \to \mathcal{D}$ be a lax monoidal functor, and let $X_s$ be objects of $\mathcal{C}$ for $s \in S$.

1. For each formal morphism $f \colon v \to w$ over $S$,
$$ F(f(X)) \circ \varphi_v = \varphi_w \circ f(FX) . $$ {#eq:mlch-iterated}
2. Let $v$ and $w$ be words with the same plain word, and $c \colon v \to w$ the formal morphism. Then each composite of steps from $v(FX)$ to $F(w(X))$ is equal to $\varphi_w \circ c(FX)$. In particular any two such composites are equal.

If $F$ is strong, then part 2 holds also if we allow the inverses of $\varphi$ and $\varphi_0$ as steps.
:::

::: proof
*Part 1.* The proof is the one of the claim @eq:mlch-claim, with $f(FX)$ in the place of the identity. For $f = \alpha_{u, v, w}$ the equation is the first equation of @def:mcc-monoidal-functor for the objects $u(X)$, $v(X)$ and $w(X)$, composed with $(\varphi_u \otimes \varphi_v) \otimes \varphi_w$. Here the naturality of $\alpha$ in $\mathcal{D}$ moves the three maps $\varphi_u$, $\varphi_v$, $\varphi_w$ past $\alpha$. For $f = \lambda_v$ we have
$$ F(\lambda) \circ \varphi_{I \otimes v} = F(\lambda) \circ \varphi_{I, v(X)} \circ (\varphi_0 \otimes 1) \circ (1_I \otimes \varphi_v) = \lambda \circ (1_I \otimes \varphi_v) = \varphi_v \circ \lambda , $$
by the second equation of @def:mcc-monoidal-functor and the naturality of $\lambda$. The map $\rho_v$ is similar. If @eq:mlch-iterated holds for $f$, compose it with $F(f(X))^{-1}$ on the left and $f(FX)^{-1}$ on the right to get it for $f^{-1}$. No inverse of $\varphi$ occurs here. For a composite, use the equation for each of the two parts. For $f \otimes f'$ use the naturality of $\varphi$ and the interchange law.

*Part 2.* For a mixed word $P$ given by $u$ and the words $w_t$, let $\varphi_P \colon P^\circ(FX) \to P$ be the tensor product of the maps $\varphi_{w_t}$, with the brackets of $u$. We claim that for each step $h \colon P \to Q$ there is a formal morphism $h^\circ \colon P^\circ \to Q^\circ$ with
$$ h \circ \varphi_P = \varphi_Q \circ h^\circ(FX) . $$ {#eq:mlch-step}
For a map $\alpha$, $\lambda$, $\rho$ of $\mathcal{D}$ or an inverse this is naturality, with the same map on the expansions as $h^\circ$. For $F(g(X))$ it is part 1 with $h^\circ = g$. For $\varphi$ and $\varphi_0$ it is the definition @eq:mlch-standard-map, and $h^\circ$ is an identity. If $h$ is tensored with identities, so is $h^\circ$.

The property @eq:mlch-step passes to composites. So let $h$ be a composite of steps from $P = v(FX)$ to $Q = F(w(X))$. Here $\varphi_P = 1$ and $\varphi_Q = \varphi_w$, so $h = \varphi_w \circ h^\circ(FX)$ with a formal morphism $h^\circ \colon v \to w$. By @thm:mlch-coherence there is only one, $h^\circ = c$. If $F$ is strong, all $\varphi_P$ are isomorphisms, and a step $h$ with @eq:mlch-step has an inverse with the same property.
:::

The first equation of @def:mcc-monoidal-functor is the case of three factors without units. For a word $v$ with all brackets on the right and no units, we get one standard map
$$ F(X_1) \otimes F(X_2) \otimes \dots \otimes F(X_n) \to F(X_1 \otimes X_2 \otimes \dots \otimes X_n) , $$
and for $n = 0$ it is $\varphi_0$. For the free vector space functor it sends $e_{x_1} \otimes \dots \otimes e_{x_n}$ to $e_{(x_1, \dots, x_n)}$. For the lax functor from spaces to sets that forgets the linear structure, it sends a list of vectors to their tensor product.

A lax functor needs care in one point: the theorem compares maps in the direction from many factors $F(X_i)$ to one $F$. In the other direction a lax functor gives no maps. Epstein proved a coherence theorem of this kind for categories with a symmetry [@epstein1966b].

## A strict functor

By @thm:mlch-strictification we can replace a monoidal category by a strict one. Can we also replace a strong monoidal functor by a strict one? The construction $\mathcal{E}(\mathcal{C})$ does not help: a functor $F \colon \mathcal{C} \to \mathcal{D}$ does not send an endofunctor of $\mathcal{C}$ to an endofunctor of $\mathcal{D}$. We use another strictification, whose objects are finite sequences.

::: proposition prop:mlch-strict-functor (Strictification of a functor)
Let $(F, \varphi, \varphi_0) \colon \mathcal{C} \to \mathcal{D}$ be a strong monoidal functor. There are strict monoidal categories $\mathcal{C}'$ and $\mathcal{D}'$, monoidal equivalences $E \colon \mathcal{C} \to \mathcal{C}'$ and $E' \colon \mathcal{D} \to \mathcal{D}'$, and a strict monoidal functor $G \colon \mathcal{C}' \to \mathcal{D}'$ such that $G \circ E = E' \circ F$ as monoidal functors.
:::

::: proof
*The category $\mathcal{C}'$.* An object is a finite sequence $\mathbf{X} = (X_1, \dots, X_n)$ of objects of $\mathcal{C}$, with $n \ge 0$. Let $[\mathbf{X}] = X_1 \otimes (X_2 \otimes (\cdots \otimes X_n))$ be the product with all brackets on the right, and $[()] = I$. A morphism $\mathbf{X} \to \mathbf{Y}$ is a morphism $[\mathbf{X}] \to [\mathbf{Y}]$ of $\mathcal{C}$. The product $\mathbf{X} \otimes \mathbf{Y}$ is the joined sequence $(X_1, \dots, X_n, Y_1, \dots, Y_m)$. By @thm:mlch-coherence there is exactly one formal isomorphism
$$ c_{\mathbf{X}, \mathbf{Y}} \colon [\mathbf{X}] \otimes [\mathbf{Y}] \to [\mathbf{X} \otimes \mathbf{Y}] , $$
where we use one letter for each place of the two sequences, even if some objects are equal. For morphisms $f \colon \mathbf{X} \to \mathbf{X}'$ and $g \colon \mathbf{Y} \to \mathbf{Y}'$ let
$$ f \otimes' g = c_{\mathbf{X}', \mathbf{Y}'} \circ (f \otimes g) \circ c_{\mathbf{X}, \mathbf{Y}}^{-1} . $$ {#eq:mlch-word-product}
This is a functor, because $\otimes$ is one. The product of the objects is strictly associative, and $()$ is a strict unit.

For morphisms $f$, $g$ and $h$ we compare $(f \otimes' g) \otimes' h$ and $f \otimes' (g \otimes' h)$. By @eq:mlch-word-product the first is $d' \circ ((f \otimes g) \otimes h) \circ d^{-1}$, where $d \colon ([\mathbf{X}] \otimes [\mathbf{Y}]) \otimes [\mathbf{Z}] \to [\mathbf{X} \otimes \mathbf{Y} \otimes \mathbf{Z}]$ is formal and $d'$ is the same map for the targets. The second is $e' \circ (f \otimes (g \otimes h)) \circ e^{-1}$ with formal maps $e$ and $e'$ from the other bracketing. Coherence says $d = e \circ \alpha$ and $d' = e' \circ \alpha$. So the two are equal by the naturality of $\alpha$. With $c_{(), \mathbf{X}} = \lambda$ and $c_{\mathbf{X}, ()} = \rho$, the naturality of $\lambda$ and $\rho$ gives $1_{()} \otimes' f = f = f \otimes' 1_{()}$. So $\mathcal{C}'$ is a strict monoidal category.

*The functor $E$.* Let $E(X) = (X)$, the sequence with one entry, and $E(f) = f$. Let $(X, Y) \to (X \otimes Y)$ and $() \to (I)$ be the morphisms of $\mathcal{C}'$ that are given by the identities of $X \otimes Y$ and of $I$. They are natural isomorphisms. In the equations of @def:mcc-monoidal-functor for $E$ all maps are formal morphisms of $\mathcal{C}$ between words with one letter for each factor. So these equations hold by @cor:mlch-diagrams. The functor $E$ is full and faithful by the definition of the morphisms. Each $\mathbf{X}$ is isomorphic to $E([\mathbf{X}])$ by the identity of $[\mathbf{X}]$. So $E$ is a monoidal equivalence. The category $\mathcal{D}'$ and the functor $E'$ are built from $\mathcal{D}$ in the same way.

*The functor $G$.* Let $G(X_1, \dots, X_n) = (F(X_1), \dots, F(X_n))$. Let $\varphi_{\mathbf{X}} \colon [F\mathbf{X}] \to F([\mathbf{X}])$ be the standard map @eq:mlch-standard-map for the word with all brackets on the right. It is an isomorphism, since $F$ is strong. For $f \colon \mathbf{X} \to \mathbf{Y}$ let
$$ G(f) = \varphi_{\mathbf{Y}}^{-1} \circ F(f) \circ \varphi_{\mathbf{X}} \colon [F\mathbf{X}] \to [F\mathbf{Y}] . $$
This is a functor, and on objects it keeps $()$ and the product. For the product of morphisms we need part 1 of @thm:mlch-iterated for the formal morphism $c_{\mathbf{X}, \mathbf{Y}}$:
$$ F(c_{\mathbf{X}, \mathbf{Y}}) \circ \varphi_{[\mathbf{X}], [\mathbf{Y}]} \circ (\varphi_{\mathbf{X}} \otimes \varphi_{\mathbf{Y}}) = \varphi_{\mathbf{X} \otimes \mathbf{Y}} \circ c_{F\mathbf{X}, F\mathbf{Y}} . $$
We use it for the sources and for the targets of $f$ and $g$, and the naturality of $\varphi$ between them:
$$ \begin{aligned} \varphi_{\mathbf{X}' \otimes \mathbf{Y}'} \circ (G(f) \otimes' G(g)) &= \varphi_{\mathbf{X}' \otimes \mathbf{Y}'} \circ c_{F\mathbf{X}', F\mathbf{Y}'} \circ (G(f) \otimes G(g)) \circ c_{F\mathbf{X}, F\mathbf{Y}}^{-1} \\ &= F(c_{\mathbf{X}', \mathbf{Y}'}) \circ \varphi_{[\mathbf{X}'], [\mathbf{Y}']} \circ (F(f) \otimes F(g)) \circ (\varphi_{\mathbf{X}} \otimes \varphi_{\mathbf{Y}}) \circ c_{F\mathbf{X}, F\mathbf{Y}}^{-1} \\ &= F(c_{\mathbf{X}', \mathbf{Y}'}) \circ F(f \otimes g) \circ F(c_{\mathbf{X}, \mathbf{Y}})^{-1} \circ \varphi_{\mathbf{X} \otimes \mathbf{Y}} = F(f \otimes' g) \circ \varphi_{\mathbf{X} \otimes \mathbf{Y}} . \end{aligned} $$
So $G(f) \otimes' G(g) = G(f \otimes' g)$, and $G$ is a strict monoidal functor.

*The square.* On objects $G(E(X)) = (F(X)) = E'(F(X))$. For a sequence with one entry the standard map is the identity, so $G(E(f)) = F(f) = E'(F(f))$. By @prop:mnct-compose the structure of $G \circ E$ is $G$ applied to the identity of $X \otimes Y$, as a morphism $(X, Y) \to (X \otimes Y)$. This is $1^{-1} \circ F(1) \circ \varphi_{X, Y} = \varphi_{X, Y}$. The structure of $E' \circ F$ is $\varphi_{X, Y}$ too. For the unit both are $\varphi_0$.
:::

The proof gives more than an isomorphism: the square commutes on the nose. The price is a large category. Its objects are lists, and the list $(X, Y)$ is isomorphic to the list $(X \otimes Y)$ but not equal to it. This is another strictification of $\mathcal{C}$, and its objects are easier to describe than module endofunctors.

::: example ex:mlch-lists (The standard map for a scalar)
Let $F$ be the identity functor of $\mathsf{Vect}_K$ with $\varphi = c$ and $\varphi_0 = c^{-1}$ for a number $c \neq 0$ of $K$. This is a strong monoidal functor: in the first equation of @def:mcc-monoidal-functor both sides have the factor $c^2$, and in the other two the factors cancel. For a word with $n$ letters and $k$ units, there are $n + k - 1$ products. So the standard map is $c^{n + k - 1} \cdot c^{-k} = c^{n - 1}$. As @thm:mlch-iterated says, it depends on the plain word only. The strict functor $G$ is the identity on lists and it multiplies a morphism from a list of length $n$ to a list of length $m$ by $c^{n - m}$.
:::

::: check chk:mlch-functors
1. Let $F$ be lax. Write the two composites of steps from $F(X) \otimes F(Y)$ to $F(X \otimes Y)$, one with $\varphi$ only and one that inserts a unit between the factors.
2. Let $F$ be a homomorphism of monoids, seen as a monoidal functor. What is $\mathcal{C}'$ for a monoid $M$, and what is $G$?
3. In @ex:mlch-lists let $f$ go from a list of length $2$ to a list of length $1$, and $g$ from there to a list of length $3$. Check $G(g \circ f) = G(g) \circ G(f)$.
:::
