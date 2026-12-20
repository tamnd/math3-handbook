---
title: Solutions
---

## Check yourself

::: answer chk:mnd-examples
1. $\mu_X([[b], [\,], [a, b], [a]]) = [b, a, b, a]$, and $\eta_X^\ast([b, a]) = [[b], [a]]$.
2. The sets $\{\{a\}\}$ and $\{\varnothing, \{a\}\}$.
3. $\mu_X(2, (2, x)) = (4, x) = (1, x)$, since $4 = 1$ in $\mathbb{Z}/3$. And $\eta_{T(X)}(1, x) = (0, (1, x))$, which $\mu_X$ sends back to $(1, x)$.
:::

::: answer chk:mnd-definition
1. $G F(X) = (X \times Y)^Y$, and $\eta_X(x)$ is the function $y \mapsto (x, y)$. This is the state monad of @sec:mnd-programs with $S = Y$.
2. The first map is monotone, $x \le c(x)$ for each $x$, and $c(c(x)) = c(x)$, so it is a monad. The second is not monotone, since $0 \le 1$ but $c(0) = 2 > 1 = c(1)$. So it is not a functor.
3. An element of $T(T(S))$ is a word in the elements of the free group $F(S)$ and their inverses. The map $\mu_S$ multiplies it out in $F(S)$. It writes the reduced words one after the other and then reduces. A word with the exponent $-1$ is written with its letters in reverse order and inverted.
:::

::: answer chk:mnd-algebras
1. The product $x y = \max(x, y)$ with the unit $0$.
2. No. An infinite set $A \subseteq \mathbb{N}$ has no largest element and no least upper bound in $\mathbb{N}$. By @prop:mnd-power-set-algebras, $a(A)$ would be its least upper bound.
3. Let the $x_i$ be closed, and let $m$ be their greatest lower bound. Then $m \le x_i$ gives $c(m) \le c(x_i) = x_i$ for each $i$, so $c(m) \le m$. With $m \le c(m)$ this gives $c(m) = m$.
:::

::: answer chk:mnd-kleisli
1. The identity is $\eta_X(x) = \{x\}$, which is the diagonal relation $\{(x, x) : x \in X\}$.
2. $(g \circ_T f)(0) = g(0) \, g(0) = [0, 1, 0, 1]$, and $(f \circ_T g)(0) = f(0) \, f(1) = [0, 0, 1, 1]$.
3. $K(G)$ is the set of $G$ with the map that multiplies out a word in the elements of $G$ and their inverses, computed in $G$.
:::

::: answer chk:mnd-beck
1. $T(a) = a + 1$. It sends the inner new point, which lies in $T(X)$, to $a(\ast) = x_0$, and it sends the outer new point to the new point of $T(X)$.
2. A split coequalizer is given by four equations between composites, which every functor keeps, and these equations make it a coequalizer with no other condition. A coequalizer in general is given by a universal property, which refers to all the morphisms of the category. For instance, in $\mathsf{Grp}$ the coequalizer of $0$ and $n \mapsto 2n$ on $\mathbb{Z}$ is $\mathbb{Z} \to \mathbb{Z}/2$, but in $\mathsf{Set}$ the coequalizer of the same maps has infinitely many elements.
3. No. The discrete space functor is left adjoint to $U \colon \mathsf{Haus} \to \mathsf{Set}$, and as for $\mathsf{Top}$ the monad is the identity and $K = U$. This $K$ is not full: the identity map from $\mathbb{R}$ with its usual topology to the discrete $\mathbb{R}$ is not continuous.
:::

::: answer chk:mnd-ultrafilter
1. $\widehat{A}$ has one element, the principal ultrafilter of $a$.
2. The image of $\eta_{\mathbb{N}}$ is the principal ultrafilters. The principal ultrafilter of $n$ contains $\{n\}$, while an ultrafilter that contains $\mathbb{N} \setminus \{n\}$ does not contain $\{n\}$.
3. The sets $(0, 1/n]$ form a filter base, so by the ultrafilter lemma they lie in an ultrafilter $\mathcal{U}$. If $\mathcal{U}$ converged to $x \in (0, 1]$, then $(x/2, 1]$ and $(0, x/2]$ would both lie in $\mathcal{U}$, but they are disjoint.
:::

::: answer chk:mnd-programs
1. $T(f)(m) = m \gg\!= (\eta \circ f)$. For $f(x) = x + 1$ it sends $[1, 2]$ to $[2] \, [3] = [2, 3]$.
2. The first tick returns $3$ and sets the state to $4$. The second returns $4$ and sets the state to $5$.
3. `safeDiv 7 2` is `some 3`, and `safeDiv 3 0` is `none`, so `twoSteps 7 2 0 = none`.
:::

## Exercises

::: solution exr:mnd-maybe-laws
Write $T(X) = \{a, \ast\}$, $T(T(X)) = \{a, \ast, \ast'\}$ and $T(T(T(X))) = \{a, \ast, \ast', \ast''\}$, where each new point is added on the outside. Then $\eta_X(a) = a$, $\mu_X$ keeps $a$ and $\ast$ and sends $\ast'$ to $\ast$, the map $\eta_{T(X)}$ is the inclusion, and $T(\eta_X)$ sends $a \mapsto a$ and $\ast \mapsto \ast'$. So $\mu_X \circ \eta_{T(X)}$ and $\mu_X \circ T(\eta_X)$ are the identity of $\{a, \ast\}$.

The map $\mu_{T(X)}$ keeps $a$ and $\ast$ and sends $\ast'$ and $\ast''$ to $\ast'$. The map $T(\mu_X)$ keeps $a$, sends $\ast$ and $\ast'$ to $\ast$, and sends $\ast''$ to $\ast'$. Both composites with $\mu_X$ send $a$ to $a$ and the three new points to $\ast$.

For $f \colon \{a, b\} \to \{a\}$, both $T(f) \circ \mu_{\{a, b\}}$ and $\mu_{\{a\}} \circ T(T(f))$ send $a$ and $b$ to $a$ and the two new points to $\ast$.
:::

::: solution exr:mnd-maybe-algebras
The unit law $a \circ \eta_X = 1$ says that $a(x) = x$ for $x \in X$. So $a$ is given by $x_0 = a(\ast)$, and $X$ is not empty. Conversely, let $a$ be the identity on $X$ with $a(\ast) = x_0$. The associative law holds on $X$. At the inner new point, $\mu_X$ gives $\ast$ and then $x_0$, while $T(a)$ gives $a(\ast) = x_0$ and then $x_0$. At the outer new point, both paths give $\ast$ and then $x_0$. A map $f$ is a morphism $(X, a) \to (Y, b)$ when $f \circ a = b \circ T(f)$. On $X$ this always holds, and at $\ast$ it says $f(x_0) = y_0$.
:::

::: solution exr:mnd-ab-monad
The monad sends $S$ to the set $\mathbb{Z}^{(S)}$ of the finite formal sums $\sum n_s e_s$, and a map $f$ to $\sum n_s e_s \mapsto \sum n_s e_{f(s)}$. The unit is $\eta_S(s) = e_s$. The counit $\varepsilon_A$ sends $\sum n_a e_a$ to $\sum n_a a$, computed in $A$, so $\mu_S$ sends a formal sum $\sum n_v e_v$ of elements $v$ of $\mathbb{Z}^{(S)}$ to the sum $\sum n_v v$ in $\mathbb{Z}^{(S)}$. Here $\mu_S(2 e_u + 3 e_v) = 2(e_x - e_y) + 3 e_y = 2 e_x + e_y$.
:::

::: solution exr:mnd-two-point
By @prop:mnd-closure-operator, a monad is a monotone $c$ with $x \le c(x)$ and $c(c(x)) = c(x)$. Then $c(1) = 1$, and $c(0)$ is $0$ or $1$. Both choices are monotone and idempotent. The first is the identity. The second has $c(0) = c(1) = 1$, and its only algebra is $1$, since $c(0) \not\le 0$.
:::

::: solution exr:mnd-kleisli-partial
For a partial function $f \colon X \to Y$, the map $L(f) = \varepsilon_{F(Y)} \circ F(f)$ is the map $X + 1 \to Y + 1$ that agrees with $f$ where $f$ is defined and sends the other points and $\ast$ to $\ast$. The partial function $f$ is the restriction of $L(f)$ to $X$, so $L$ is faithful. A map of pointed sets $g \colon X + 1 \to Y + 1$ sends $\ast$ to $\ast$, so it is $L$ of the partial function defined at the $x$ with $g(x) \ne \ast$. So $L$ is full. A pointed set $(Y, y_0)$ is isomorphic to $L(Y \setminus \{y_0\})$, by the map that is the identity on $Y \setminus \{y_0\}$ and sends $y_0$ to $\ast$. So $L$ is [[essentially-surjective-functor|essentially surjective]], and an equivalence by @thm:eqv-criterion. Fix the new point $\ast$ of each $X + 1$ once and for all, with $\ast \ne 0$. Then $L$ is not an isomorphism: the base point of $L(X)$ is always $\ast$, so the pointed set $(\mathbb{N}, 0)$ is not of the form $L(X)$.
:::

::: solution exr:mnd-power-set-algebras
The unit law holds, since $\sup \{x\} = x$. For the associative law, let $\mathcal{A}$ be a set of subsets. An element $u$ is an upper bound of $\bigcup \mathcal{A}$ exactly when it is an upper bound of each $A \in \mathcal{A}$, that is, when $u \ge \sup A$ for each $A \in \mathcal{A}$. So $\sup \bigcup \mathcal{A} = \sup \{\sup A : A \in \mathcal{A}\}$. The two constructions are inverse, since in a complete lattice $\sup \{x, y\} = y$ exactly when $x \le y$.

A map $f$ between two such algebras is a morphism when $f(\sup A) = \sup f(A)$ for each $A$, which says that $f$ preserves all least upper bounds. Such a map is monotone: from $x \le y$ we get $f(y) = f(\sup \{x, y\}) = \sup \{f(x), f(y)\} \ge f(x)$.
:::

::: solution exr:mnd-action-algebras
The unit law says $a(e, x) = x$. The associative law at $(g, (h, x))$ says $a(g h, x) = a(g, a(h, x))$, since $\mu$ gives $(g h, x)$ and $T(a)$ gives $(g, a(h, x))$. These are the axioms of an action. A morphism satisfies $f(a(g, x)) = b(g, f(x))$, which is $f(g x) = g f(x)$.

Let $F(X) = G \times X$ with the action $g (h, x) = (g h, x)$. A map of $G$-sets $\varphi \colon G \times X \to Y$ satisfies $\varphi(g, x) = g \varphi(e, x)$, so it is determined by the map $x \mapsto \varphi(e, x)$, and each map $X \to Y$ arises. So $F$ is left adjoint to the forgetful functor, with unit $\eta_X(x) = (e, x)$. The counit is the action map $G \times Y \to Y$, so $\mu_X(g, (h, x)) = (g h, x)$.

An action of $\mathbb{Z}/2$ on $\{0, 1, 2\}$ is given by the image of $1$, a permutation $p$ with $p^2 = 1$. There are $4$ of them: the identity and the three transpositions.
:::

::: solution exr:mnd-ab-monadic
The free abelian group $\mathbb{Z}^{(S)}$ is left adjoint to $U$ (@ex:adj-free-three). Let $f, g \colon A \to B$ be homomorphisms of abelian groups, and let $e \colon B \to C$, $s$ and $t$ be a split coequalizer of $U(f)$ and $U(g)$. As in the proof of @prop:mnd-grp-monadic, $c + c' = e(s(c) + s(c'))$ satisfies $e(b) + e(b') = e(b + b')$, and it makes $C$ a group and $e$ a homomorphism. The group is abelian, since $e(b) + e(b') = e(b + b') = e(b' + b) = e(b') + e(b)$ and $e$ is surjective. The factorization of a homomorphism $h$ with $h \circ f = h \circ g$ is $h \circ s$, a homomorphism by the same computation. If $U(q)$ is a coequalizer for a homomorphism $q$, then the bijection $\varphi$ with $\varphi \circ q = e$ is a homomorphism. So $U$ creates the coequalizers of $U$-split pairs, and $U$ is monadic by @thm:mnd-beck.
:::

::: solution exr:mnd-comonad-product
For the counit laws, $\varepsilon_{T(X)}(\delta_X(x, a)) = \varepsilon_{T(X)}((x, a), a) = (x, a)$, and $T(\varepsilon_X)((x, a), a) = (\varepsilon_X(x, a), a) = (x, a)$. For the coassociative law, both $T(\delta_X) \circ \delta_X$ and $\delta_{T(X)} \circ \delta_X$ send $(x, a)$ to $(((x, a), a), a)$.

Write $c(x) = (c_1(x), \varphi(x))$. The counit law says $c_1(x) = x$, so $c(x) = (x, \varphi(x))$ for a map $\varphi \colon X \to A$. The coassociative law then holds for each $\varphi$, since both sides send $x$ to $((x, \varphi(x)), \varphi(x))$.

Let $\Sigma \colon \mathsf{Set}/A \to \mathsf{Set}$ send a map $p \colon Y \to A$ to $Y$, and let $R(X)$ be the projection $X \times A \to A$. A map over $A$ from $p$ to $R(X)$ is a pair $(u, p)$ with $u \colon Y \to X$, so $\mathsf{Set}(\Sigma(p), X) \cong (\mathsf{Set}/A)(p, R(X))$ and $\Sigma \dashv R$. The comonad $\Sigma R$ sends $X$ to $X \times A$, with the projection as counit.
:::

::: solution exr:mnd-from-adjunction
Let $\delta_Y = F(\eta_{G(Y)})$. Naturality of $\eta$ at $G(h)$ gives $\eta_{G(Y')} \circ G(h) = G F G(h) \circ \eta_{G(Y)}$, and applying $F$ shows that $\delta$ is natural. The first counit law $\varepsilon_{F G(Y)} \circ F(\eta_{G(Y)}) = 1$ is the first triangle identity at $X = G(Y)$. The second is $F G(\varepsilon_Y) \circ F(\eta_{G(Y)}) = F(G(\varepsilon_Y) \circ \eta_{G(Y)}) = 1$, by the second triangle identity. For the coassociative law, naturality of $\eta$ at the morphism $\eta_{G(Y)}$ gives $G F(\eta_{G(Y)}) \circ \eta_{G(Y)} = \eta_{G F G(Y)} \circ \eta_{G(Y)}$. Applying $F$ gives $F G(\delta_Y) \circ \delta_Y = \delta_{F G(Y)} \circ \delta_Y$.

For the free monoid adjunction, $F G(M) = U(M)^\ast$ is the free monoid on the elements of $M$. The counit $\varepsilon_M$ multiplies out a word, and $\delta_M = F(\eta_{U(M)})$ replaces each letter $(m)$ by the one-letter word $((m))$. So $\delta_M((m_1)(m_2)) = ((m_1))((m_2))$, a word of length $2$ whose letters are words of length $1$.
:::

::: solution exr:mnd-list-monoids
The unit law holds, since the product of one element is that element. Let $L = [w_1, \dots, w_k]$ be a list of lists. Then $a(\mu_M(L))$ is the product of the concatenation of the $w_i$. By the general associative law, which follows from the associative law by induction, this equals the product of the products $a(w_i)$, where an empty list contributes the unit. That is $a(T(a)(L))$. So $(M, a)$ is an algebra.

Starting from a monoid, the algebra gives back $a([\,]) = e$ and $a([x, y]) = x y$, the same monoid. Starting from an algebra, the monoid gives the map that takes products, which is $a$ by the proof of @thm:mnd-list-monoids. With the matching of morphisms in that proof, the functor $\mathsf{Mon} \to \mathsf{Set}^T$ that sends $M$ to $(M, a)$ and $h$ to $h$ is an isomorphism of categories. It is the comparison functor, since $K(M) = (U(M), U(\varepsilon_M))$ and $U(\varepsilon_M)$ multiplies out a list.
:::

::: solution exr:mnd-initial-terminal
Let $\varphi(h) = G(h) \circ \eta_X$ be the bijection $\mathcal{D}(F(X), Y) \to \mathcal{C}(X, G(Y))$ of the adjunction, with inverse $f \mapsto \varepsilon_Y \circ F(f)$. So $L$ is $\varphi^{-1}$ on each hom-set. It sends identities to identities, since $L(\eta_X) = \varepsilon_{F(X)} \circ F(\eta_X) = 1$. For $f \colon X \to T(Y)$ and $g \colon Y \to T(Z)$, naturality of $\varepsilon$ at $\varepsilon_{F(Z)}$ and at $F(g)$ gives
$$ L(g \circ_T f) = \varepsilon_{F(Z)} \circ F G(\varepsilon_{F(Z)}) \circ F G F(g) \circ F(f) = \varepsilon_{F(Z)} \circ F(g) \circ \varepsilon_{F(Y)} \circ F(f) = L(g) \circ L(f) . $$
Next, $G(L(f)) = G(\varepsilon_{F(Y)}) \circ G F(f) = \mu_Y \circ T(f) = G_T(f)$, and $L(F_T(f)) = \varepsilon_{F(Y)} \circ F(\eta_Y) \circ F(f) = F(f)$ by a triangle identity.

Let $L'$ be another such functor. Then $L'(X) = L'(F_T(X)) = F(X)$. For $f \colon X \to T(Y)$, the morphism $L'(f) \colon F(X) \to F(Y)$ has $\varphi(L'(f)) = G_T(f) \circ \eta_X = \mu_Y \circ \eta_{T(Y)} \circ f = f$, by naturality of $\eta$. Since $\varphi$ is a bijection, $L'(f) = \varphi^{-1}(f) = L(f)$.

Since $L$ is $\varphi^{-1}$ on hom-sets, it is fully faithful. Its image lies in the full subcategory of $\mathcal{D}$ on the objects $F(X)$, and it reaches each of them. So $L$ is an equivalence onto this subcategory, by @thm:eqv-criterion.
:::

::: solution exr:mnd-beck
Let $G = U^T$, with $f, g \colon (A, \alpha) \to (B, b)$ and the split coequalizer $e$, $s$, $t$ in $\mathcal{C}$. Put $c = e \circ b \circ T(s)$. Using $s \circ e = g \circ t$, the equation $b \circ T(g) = g \circ \alpha$, then $e \circ g = e \circ f$, the equation $f \circ \alpha = b \circ T(f)$ and $f \circ t = 1$:
$$ c \circ T(e) = e \circ b \circ T(g) \circ T(t) = e \circ g \circ \alpha \circ T(t) = e \circ f \circ \alpha \circ T(t) = e \circ b \circ T(f \circ t) = e \circ b . $$
The unit law is $c \circ \eta_C = e \circ b \circ \eta_B \circ s = e \circ s = 1$. For the associative law, $T(T(e))$ is a split epimorphism, and both $c \circ \mu_C$ and $c \circ T(c)$ give $e \circ b \circ T(b)$ after it, by the equation $c \circ T(e) = e \circ b$ and the laws of $(B, b)$. So $(C, c)$ is an algebra and $e$ is a morphism of algebras. Since $T(e)$ is an epimorphism, $c$ is the only such structure.

Let $h \colon (B, b) \to (Z, z)$ be a morphism of algebras with $h \circ f = h \circ g$. In $\mathcal{C}$, $h = k \circ e$ with $k = h \circ s$. Then $k \circ c \circ T(e) = h \circ b = z \circ T(h) = z \circ T(k) \circ T(e)$, and cancelling $T(e)$ shows that $k$ is a morphism of algebras. So $e$ is a coequalizer in $\mathcal{C}^T$. If a morphism of algebras $q \colon (B, b) \to (Y, y)$ has $U^T(q)$ a coequalizer, let $\varphi \colon Y \to C$ be the isomorphism with $\varphi \circ q = e$. Then $q$ is a split epimorphism, and the same cancellation shows that $\varphi$ is a morphism of algebras. So $q$ is a coequalizer in $\mathcal{C}^T$. Hence $U^T$ creates the coequalizers of $U^T$-split pairs.

For a monadic $G = U^T \circ K$, a $G$-split pair $f, g$ in $\mathcal{D}$ gives the $U^T$-split pair $K(f), K(g)$. Its created coequalizer $q \colon K(B) \to (C, c)$ is isomorphic to $K(q')$ for a morphism $q' \colon B \to Y$, since $K$ is full and [[essentially-surjective-functor|essentially surjective]]. Then $q'$ is a coequalizer, since an equivalence reflects coequalizers, and $G(q')$ is isomorphic to $e$. In the same way $G$ reflects these coequalizers, since $U^T$ and $K$ do.
:::

::: solution exr:mnd-chaus
The sets $\widehat{A}$ cover $\beta X$ and $\widehat{A} \cap \widehat{B} = \widehat{A \cap B}$, so they form a basis. For $\mathcal{U} \ne \mathcal{V}$ there is $A \in \mathcal{U}$ with $X \setminus A \in \mathcal{V}$, and $\widehat{A}$ and $\widehat{X \setminus A}$ are disjoint neighbourhoods. So $\beta X$ is Hausdorff. Suppose that the basic sets $\widehat{A_i}$ cover $\beta X$ with no finite subcover. Then each finite intersection of the sets $X \setminus A_i$ is not empty, so these sets form a filter base, which lies in an ultrafilter $\mathcal{U}$ by @thm:club-ultrafilter-exists. This $\mathcal{U}$ lies in no $\widehat{A_i}$, a contradiction. So $\beta X$ is compact.

Let $f \colon X \to K$ with $K$ compact Hausdorff, and put $\bar f(\mathcal{U}) = \lim f(\mathcal{U})$. Then $\bar f(\eta_X(x)) = f(x)$. For continuity, let $V$ be open with $\bar f(\mathcal{U}) \in V$. Since $K$ is regular, there is an open $W$ with $\bar f(\mathcal{U}) \in W$ and $\overline{W} \subseteq V$. Then $A = f^{-1}(W) \in \mathcal{U}$. For each $\mathcal{U}' \in \widehat{A}$, the closed set $\overline{W}$ lies in $f(\mathcal{U}')$, so $\lim f(\mathcal{U}') \in \overline{W} \subseteq V$. So $\widehat{A} \subseteq \bar f^{-1}(V)$. Each nonempty basic set $\widehat{A}$ contains a principal ultrafilter, so $\eta_X(X)$ is dense, and two continuous maps into a Hausdorff space that agree on it are equal. So $\eta_X$ is a universal arrow, and $X \mapsto \beta X$ is left adjoint to the forgetful functor (@thm:adj-universal-arrows).

The monad sends $X$ to the set $\beta X$, with the unit $\eta_X$. The counit at $K$ extends the identity, so it is $\mathcal{U} \mapsto \lim \mathcal{U}$, and $\mu_X(\mathfrak{U})$ is the limit of $\mathfrak{U}$ in $\beta X$. Let $\mathcal{V} = \{A : \widehat{A} \in \mathfrak{U}\}$. The basic neighbourhoods of $\mathcal{V}$ are the $\widehat{A}$ with $A \in \mathcal{V}$, and they lie in $\mathfrak{U}$. So $\mathfrak{U}$ converges to $\mathcal{V}$, and $\mu_X$ is the multiplication of the ultrafilter monad. On a finite set $X$, the space $\beta X$ is $X$ with the discrete topology, so the monad is the identity monad, up to the bijection $\eta_X$.
:::

::: solution exr:mnd-manes
The sets $\varnothing$ and $X$ are closed, and any intersection of closed sets is closed. If $A \cup B \in \mathcal{U}$, then $A \in \mathcal{U}$ or $B \in \mathcal{U}$, so $a(\mathcal{U}) \in A \cup B$ when $A$ and $B$ are closed. So the closed sets form a topology.

Let $c(A) = \{a(\mathcal{U}) : A \in \mathcal{U}\}$. It contains $A$, by the principal ultrafilters, and each closed set that contains $A$ contains $c(A)$. We show that $c(A)$ is closed. Let $c(A) \in \mathcal{U}$. For $B \in \mathcal{U}$, the set $B \cap c(A)$ is not empty, so the set $S_B = \widehat{A} \cap a^{-1}(B)$ of $\beta X$ is not empty. The sets $S_B$ are closed under finite intersections, so they lie in an ultrafilter $\mathfrak{U}$ on $\beta X$. Then $\beta a(\mathfrak{U}) \supseteq \mathcal{U}$, so $\beta a(\mathfrak{U}) = \mathcal{U}$, and $A \in \mu_X(\mathfrak{U})$ since $\widehat{A} \in \mathfrak{U}$. By the associative law, $a(\mathcal{U}) = a(\mu_X(\mathfrak{U})) \in c(A)$. So $c(A)$ is the closure of $A$.

If $a(\mathcal{U}) = x$ and $O$ is an open set that contains $x$, then $X \setminus O$ is closed and does not contain $a(\mathcal{U})$, so $X \setminus O \notin \mathcal{U}$ and $O \in \mathcal{U}$. So $\mathcal{U}$ converges to $a(\mathcal{U})$. Conversely, let $\mathcal{U}$ converge to $x$. Then $x \in c(B)$ for each $B \in \mathcal{U}$, so the sets $\widehat{B} \cap a^{-1}(\{x\})$ for $B \in \mathcal{U}$ are not empty, and they lie in an ultrafilter $\mathfrak{U}$. Then $\beta a(\mathfrak{U}) = \eta_X(x)$ and $\mu_X(\mathfrak{U}) = \mathcal{U}$, so $a(\mathcal{U}) = a(\eta_X(x)) = x$ by the associative law. So each ultrafilter converges, to exactly the point $a(\mathcal{U})$. The space is compact by @thm:fil-compact-ultrafilters. A filter with two limits lies in an ultrafilter with two limits, so the space is Hausdorff by @thm:fil-closure-filters.

In a compact Hausdorff space, $x \in \overline{A}$ exactly when some ultrafilter that contains $A$ converges to $x$, by @thm:fil-closure-filters and @lem:fil-ultra-cluster. So the closed sets are determined by $\lim$, and the topology is unique. Last, let $f \colon (X, a) \to (Y, b)$ be a morphism of algebras and $B \subseteq Y$ closed. If $f^{-1}(B) \in \mathcal{U}$, then $B \in \beta f(\mathcal{U})$, so $f(a(\mathcal{U})) = b(\beta f(\mathcal{U})) \in B$. So $f^{-1}(B)$ is closed, and $f$ is continuous.
:::

::: solution exr:mnd-moggi
Write $i_x(y) = (x, y)$, so $t(x, w) = T(i_x)(w)$. For $g \colon Y \to Y'$, $(1 \times g) \circ i_x = i_x \circ g$, so $T(1 \times g)(t(x, w)) = t(x, T(g)(w))$. For $h \colon X \to X'$, $(h \times 1) \circ i_x = i_{h(x)}$, so $T(h \times 1)(t(x, w)) = t(h(x), w)$. By naturality of $\eta$, $t(x, \eta_Y(y)) = \eta(i_x(y)) = \eta(x, y)$. By naturality of $\mu$, $t(x, \mu_Y(W)) = \mu(T(T(i_x))(W))$. The other side of the axiom, $\mu \circ T(t) \circ t_{X, T(Y)}$ at $(x, W)$, is $\mu(T(t(x, -))(W)) = \mu(T(T(i_x))(W))$.

Let $t'$ be natural in $X$, with $t'_{1, Y}(\ast, w) = T(i_\ast)(w)$. For $x \in X$, let $p_x \colon \{\ast\} \to X$ pick $x$. Naturality at $p_x$ gives $t'(x, w) = T(p_x \times 1)(T(i_\ast)(w)) = T(i_x)(w)$.

For $m \colon X \to T(Y)$ and $f \colon X \times Y \to T(Z)$, the program `do let y ← m x; f x y` means the map
$$ x \mapsto \mu_Z\bigl(T(f)(t(x, m(x)))\bigr) . $$
The strength carries the context $x$ into the computation $m(x)$, so that $f$ can use both $x$ and $y$. For the list monad it is the concatenation of the lists $f(x, y)$ for the entries $y$ of $m(x)$.
:::

::: solution exr:mnd-compute
`Algebras(Power{}, 3)` returns $6$ maps. By @prop:mnd-power-set-algebras, an algebra on $\{0, 1, 2\}$ is a complete lattice with $a = \sup$. A lattice on $3$ elements has a least element $\sup \varnothing$ and a greatest element $\sup X$, and the third element lies between them, so it is a chain. The chains on $3$ named elements are the $3! = 6$ orders. The maybe monad has $3$ algebras, one for each choice of the base point. The monad $\mathbb{Z}/3 \times -$ has $3$ algebras, one for each homomorphism $\mathbb{Z}/3 \to S_3$: the trivial one and the two that send $1$ to a $3$-cycle.
:::

::: solution exr:mnd-lean
Mathlib builds `adj.toMonad` with the functor `F ⋙ G`, the unit `adj.unit` and the multiplication `G` applied to the counit at `F.obj X`. So both statements hold by definition:

```lean
import Mathlib.CategoryTheory.Monad.Adjunction
open CategoryTheory

example {C D : Type*} [Category C] [Category D] {F : C ⥤ D} {G : D ⥤ C}
    (adj : F ⊣ G) (X : C) : adj.toMonad.obj X = G.obj (F.obj X) :=
  rfl

example {C D : Type*} [Category C] [Category D] {F : C ⥤ D} {G : D ⥤ C}
    (adj : F ⊣ G) (X : C) :
    adj.toMonad.μ.app X = G.map (adj.counit.app (F.obj X)) :=
  rfl
```
:::
