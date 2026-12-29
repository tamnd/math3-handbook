---
title: Maps and the dictionary
---

Let $h \colon A \to B$ be a homomorphism of Boolean algebras. For an ultrafilter $V$ of $B$ put
$$ h^*(V) = h^{-1}(V) = \{ a \in A : h(a) \in V \} . $$ {#eq:stn-dual-map}
The map $h^*$ goes from $S(B)$ to $S(A)$, in the opposite direction to $h$, as @fig:stn-maps shows.

::: figure fig:stn-maps {fig=a14-stn-maps width=0.8}
A homomorphism $h \colon A \to B$ and its dual map $h^* \colon S(B) \to S(A)$. The inverse image of a basic set $\widehat{a}$ under $h^*$ is the basic set $\widehat{h(a)}$.
:::

::: theorem thm:stn-maps (Homomorphisms and continuous maps) {lean="none: Mathlib has BoolAlg and Profinite at commit fc4f59e577f and no form of this theorem; the tie waits for Math3/A14/Ch03Stone.lean"}
Let $A$, $B$ and $C$ be Boolean algebras.

1. For each homomorphism $h \colon A \to B$, the map $h^*$ of @eq:stn-dual-map is a continuous map of $S(B)$ to $S(A)$, and $(h^*)^{-1}(\widehat{a}) = \widehat{h(a)}$ for each $a \in A$.
2. Each continuous map $f \colon S(B) \to S(A)$ is $h^*$ for exactly one homomorphism $h \colon A \to B$.
3. For homomorphisms $h \colon A \to B$ and $g \colon B \to C$, $(g \circ h)^* = h^* \circ g^*$, and the identity of $A$ gives the identity of $S(A)$.
4. The image of $h^*$ is the closed set of the ultrafilters that contain the filter $h^{-1}(1)$. The map $h^*$ is onto exactly when $h$ is injective. It is injective exactly when $h$ is onto, and then it is a homeomorphism of $S(B)$ onto its image.
:::

::: proof
(1) Let $V \in S(B)$. Since $h$ keeps $1$, $\wedge$ and the order, $h^{-1}(V)$ is a filter. It is proper, since $h(0) = 0 \notin V$. For each $a$, the set $V$ contains $h(a)$ or $h(a)' = h(a')$, so $h^{-1}(V)$ contains $a$ or $a'$. By @prop:stn-prime-ultrafilter it is an ultrafilter. Next, $V \in (h^*)^{-1}(\widehat{a})$ exactly when $a \in h^{-1}(V)$, that is, when $h(a) \in V$. So the inverse image of each basic open set is open.

(2) Let $f$ be continuous. For $a \in A$ the set $f^{-1}(\widehat{a})$ is clopen. By @thm:stn-stone-space it is $\widehat{b}$ for exactly one $b \in B$; put $h(a) = b$. The maps $a \mapsto \widehat{a}$, $K \mapsto f^{-1}(K)$ and $\widehat{b} \mapsto b$ keep the operations, so $h$ is a homomorphism. For $V \in S(B)$ and $a \in A$,
$$ a \in h^*(V) \iff V \in \widehat{h(a)} = f^{-1}(\widehat{a}) \iff a \in f(V) . $$
So $h^* = f$. If also $k^* = f$, then by (1) $\widehat{k(a)} = f^{-1}(\widehat{a}) = \widehat{h(a)}$, so $k(a) = h(a)$ by @thm:stn-stone-space.

(3) This holds since $(g \circ h)^{-1}(W) = h^{-1}(g^{-1}(W))$.

(4) If $h(a) = 1$, then $a \in h^*(V)$ for each $V$. Conversely, let $U \in S(A)$ contain $h^{-1}(1)$. If $h(u) = 0$ with $u \in U$, then $h(u') = 1$, so $u' \in U$ and $0 = u \wedge u' \in U$, which is false. So the set of the $b \ge h(u)$, $u \in U$, is a proper filter of $B$. By @thm:bool-ultrafilter-lemma an ultrafilter $V$ contains it. Then $U \subseteq h^{-1}(V)$, and both are ultrafilters, so $h^*(V) = U$. The image is the intersection of the closed sets $\widehat{a}$ with $h(a) = 1$, so it is closed.

Let $h$ be injective. Then $h(a) = 1 = h(1)$ gives $a = 1$, so $h^{-1}(1) = \{1\}$, and $h^*$ is onto. Conversely, let $h^*$ be onto, and let $h(a) = h(b)$. Put $c = (a \wedge b') \vee (a' \wedge b)$, so that $h(c) = 0$. Suppose that $c \ne 0$. By @thm:bool-ultrafilter-lemma some ultrafilter $U$ contains $\mathord{\uparrow} c$. Then $U = h^*(V)$ for some $V$, and $h(c) = 0 \in V$, which is false. So $c = 0$. Then $a \wedge b' = 0$ and $a' \wedge b = 0$, so $a \le b$ and $b \le a$. Thus $h$ is injective.

Let $h$ be onto, and let $V \ne W$ in $S(B)$. Some $b$ lies in $V \setminus W$. If $b = h(a)$, then $a \in h^*(V) \setminus h^*(W)$. So $h^*$ is injective. Its image is compact (@thm:tcpt-image), so it is closed (@thm:tcpt-compact-closed). By @thm:tcpt-homeomorphism, $h^*$ is a homeomorphism onto its image.

Conversely, let $h^*$ be injective, and let $D = h(A)$, a subalgebra of $B$. Write $h = \iota \circ \pi$, with $\pi \colon A \to D$ onto and $\iota \colon D \to B$ the inclusion. By (3), $h^* = \pi^* \circ \iota^*$, so $\iota^*$ is injective. It is onto, since $\iota$ is injective. So $\iota^*$ is a continuous bijection of the compact space $S(B)$ onto the Hausdorff space $S(D)$. By @thm:tcpt-homeomorphism it is a homeomorphism. Let $b \in B$. The set $\iota^*(\widehat{b})$ is clopen, so it is the basic set of some $a \in D$ (@thm:stn-stone-space). By (1), $\widehat{b}$ is then the basic set of $\iota(a) = a$ in $S(B)$. So $b = a \in D$ by @thm:stn-stone-space, and $h$ is onto.
:::

Conversely, a continuous map $f \colon X \to Y$ of Boolean spaces gives the homomorphism $f^{-1} \colon \operatorname{Clop} Y \to \operatorname{Clop} X$. Write $\varepsilon_X$ and $\varepsilon_Y$ for the homeomorphisms of @thm:stn-recover. For $x \in X$,
$$ (f^{-1})^*(\varepsilon_X(x)) = \{ K \in \operatorname{Clop} Y : x \in f^{-1}(K) \} = \varepsilon_Y(f(x)) . $$ {#eq:stn-square}
So $\varepsilon_Y \circ f = (f^{-1})^* \circ \varepsilon_X$, as @fig:stn-square shows. Thus $f \mapsto f^{-1}$ is a bijection between the continuous maps $X \to Y$ and the homomorphisms $\operatorname{Clop} Y \to \operatorname{Clop} X$. Indeed, $f^{-1}$ determines $f$, since $\varepsilon_Y$ is injective. For a homomorphism $h$, the map $f = \varepsilon_Y^{-1} \circ h^* \circ \varepsilon_X$ is continuous. By the square, $(f^{-1})^* \circ \varepsilon_X = h^* \circ \varepsilon_X$, so $(f^{-1})^* = h^*$, and $f^{-1} = h$ by part (2). An isomorphism $h$ has the inverse $h^{-1}$, and by (3) the map $(h^{-1})^*$ is inverse to $h^*$. So isomorphic algebras have homeomorphic Stone spaces. The correspondence between Boolean algebras and Boolean spaces, and between homomorphisms and continuous maps in the opposite direction, is **Stone duality**.

::: figure fig:stn-square {fig=a14-stn-square width=0.55}
A continuous map $f \colon X \to Y$ of Boolean spaces and the dual map of $f^{-1}$. The two paths from $X$ to $S(\operatorname{Clop} Y)$ give the same map, so $\varepsilon_Y \circ f = (f^{-1})^* \circ \varepsilon_X$.
:::

::: example ex:stn-finite-maps (Maps of finite sets)
Let $X$ be a finite set. Each ultrafilter $U$ of $\mathcal{P}(X)$ contains $X$, the union of the sets $\{x\}$. Since $U$ is prime, it contains some $\{x\}$, and then $U = \mathord{\uparrow} \{x\}$. So $x \mapsto \mathord{\uparrow} \{x\}$ identifies $X$ with $S(\mathcal{P}(X))$, a discrete space.

Let $f \colon Y \to X$ be a map of finite sets, and let $h = f^{-1} \colon \mathcal{P}(X) \to \mathcal{P}(Y)$. For $y \in Y$,
$$ h^*(\mathord{\uparrow} \{y\}) = \{ a \subseteq X : y \in f^{-1}(a) \} = \mathord{\uparrow} \{f(y)\} . $$
So $h^*$ is $f$ itself. The map $h$ is injective exactly when $f$ is onto, and $h$ is onto exactly when $f$ is injective, as part (4) of @thm:stn-maps predicts. For example, let $X = \{1, 2\}$ and $Y = \{1, 2, 3\}$, and let $f$ send $1$ to $1$, and $2$ and $3$ to $2$. Then $h(\{2\}) = \{2, 3\}$, and $h$ is injective.
:::

The next result adds more entries to the dictionary.

::: proposition prop:stn-dictionary (Filters, ideals and products) {lean="none: Mathlib has Order.PFilter and TopologicalSpace.Clopens at commit fc4f59e577f and no form of this result; the tie waits for Math3/A14/Ch03Stone.lean"}
Let $A$ and $B$ be Boolean algebras, and let $S = S(A)$.

1. The map $F \mapsto \bigcap_{a \in F} \widehat{a}$ is a bijection of the set of the filters of $A$ onto the set of the closed subsets of $S$. It reverses inclusion. Its inverse sends $K$ to $\{a : K \subseteq \widehat{a}\}$.
2. The map $I \mapsto \bigcup_{a \in I} \widehat{a}$ is a bijection of the set of the ideals of $A$ onto the set of the open subsets of $S$. It keeps inclusion.
3. The space $S(A \times B)$ is the union of two disjoint clopen sets, homeomorphic to $S(A)$ and $S(B)$.
:::

::: proof
(1) Write $c(F) = \bigcap_{a \in F} \widehat{a}$, a closed set, and $\varphi(K) = \{a : K \subseteq \widehat{a}\}$, a filter by @eq:stn-hat-laws. By the definitions, $K \subseteq c(\varphi(K))$. Let $U \notin K$. Since $K$ is closed, some basic set $\widehat{a}$ contains $U$ and misses $K$. Then $a' \in \varphi(K)$ and $a' \notin U$, so $U \notin c(\varphi(K))$. Thus $c(\varphi(K)) = K$.

By the definitions, $F \subseteq \varphi(c(F))$. Let $a \notin F$. If $f \wedge a' = 0$ for some $f \in F$, then $f \le a$ and $a \in F$. So the set of the $x \ge f \wedge a'$, $f \in F$, is a proper filter. By @thm:bool-ultrafilter-lemma some ultrafilter $U$ contains it. Then $U \in c(F)$ and $U \notin \widehat{a}$, so $a \notin \varphi(c(F))$. Thus $\varphi(c(F)) = F$. Both maps reverse inclusion.

(2) For an ideal $I$, the set $J = \{a' : a \in I\}$ is a filter, and each filter is of this form. An ultrafilter $U$ misses $c(J)$ exactly when $a' \notin U$ for some $a \in I$, that is, when $a \in U$. So $\bigcup_{a \in I} \widehat{a}$ is the complement of $c(J)$, and (2) follows from (1).

(3) Let $p \colon A \times B \to A$ and $q \colon A \times B \to B$ be the projections, both onto. By @thm:stn-maps (4) the maps $p^*$ and $q^*$ are homeomorphisms onto closed subspaces. Put $e = (1, 0)$, so $e' = (0, 1)$. Each $p^*(U) = p^{-1}(U)$ contains $e$. Conversely, let $V$ be an ultrafilter with $e \in V$, and let $U$ be the set of the $a$ with $(a, 0) \in V$. If $(a, b) \in V$, then $(a, 0) = (a, b) \wedge e \in V$. So $U$ is a proper filter, and $U \ni a$ or $U \ni a'$, since $(a, 0) \vee (a', 0) = e \in V$ and $V$ is prime. So $U$ is an ultrafilter (@prop:bool-ultrafilter-char). Then $V \subseteq p^{-1}(U)$, so $V = p^*(U)$. Thus the image of $p^*$ is $\widehat{e}$, and in the same way the image of $q^*$ is $\widehat{e'}$.
:::

For a filter $F$, the closed set $\bigcap_{a \in F} \widehat{a}$ is the set of the ultrafilters that contain $F$. A principal filter $\mathord{\uparrow} a$ gives the clopen set $\widehat{a}$. @fig:stn-dictionary collects the dictionary. Some entries are proved later, in @exr:stn-atoms, @exr:stn-finite, @exr:stn-metrizable and @exr:stn-subalgebras, and in @sec:stn-complete.

::: figure fig:stn-dictionary {fig=a14-stn-dictionary width=0.9}
The dictionary of Stone duality. Each entry on the left is a notion for a Boolean algebra $A$. The entry on the right is the matching notion for the Stone space $S(A)$.
:::

::: check chk:stn-maps

1. Let $h \colon \{0, 1\} \to B$ be the only homomorphism. What is $h^*$?
2. Which closed set belongs to the filter $\{1\}$, and which to the filter $A$?
:::
