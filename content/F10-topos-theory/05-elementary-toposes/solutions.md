---
title: Solutions
---

## Check yourself

::: answer chk:etop-axioms
1. $\chi(1) = \chi(3) = \bot$ and $\chi(2) = \chi(4) = \top$. The name is $\rho(a) = \{1, 2\}$ and $\rho(b) = \varnothing$.
2. $\aleph_1$ is no strong limit cardinal, since $2^{\aleph_0} \geq \aleph_1$. The power object of $\mathbb{N}$ fails to exist. A power object $P$ would be a countable set, with countably many maps $1 \to P$. These maps name the subobjects of $1 \times \mathbb{N}$. Monos are injective, so these subobjects are the uncountably many subsets of $\mathbb{N}$.
3. The graph $\mathsf{y}(V) \times \mathsf{y}(V)$ is one vertex, with $2$ subgraphs. The graph $\mathsf{y}(E) \times \mathsf{y}(V)$ is two vertices without an edge, with $4$ subgraphs. So $P(\mathsf{y}(V))$ has $2$ vertices and $4$ edges.
:::

::: answer chk:etop-exponentials
1. $\Delta_1$ is all of $1 \times 1$, so $\{\}_1$ names the largest subobject of $1 \times 1$. By @prop:etop-p1, $\top$ is the mono $\in_1$, so the inverse image of $\in_1$ along $\top \times 1_1$ is also all of $1 \times 1$. Names are unique, so $\{\}_1 = \top$.
2. $A \times B$ has $6$ elements, so $P(A \times B)$ has $64$. The graphs of functions are $3^2 = 9$ of them.
3. In three places: the map $g$ of the test is unique, so $\operatorname{ev}$ is unique, and $\{\}_B \operatorname{ev}(v \times 1_A) = \{\}_B g$ gives $\operatorname{ev}(v \times 1_A) = g$.
:::

::: answer chk:etop-colimits
1. $\exists_m(S) = S$ and $Pm(T) = T \cap \{1\}$. So $Pm \, \exists_m(S) = S$. But $\exists_m Pm(\{2\}) = \varnothing$, so $\exists_m Pm \neq 1$.
2. Let $X = \{1, 2, 3\}$ and $R = \Delta_X \cup \{(1, 2)\}$, with the two projections $R \to X$. The diagonal $x \mapsto (x, x)$ is a common section. The coequalizer is $X \to \{\{1, 2\}, \{3\}\}$.
3. They are monos since $r f = r g = 1_X$. @lem:etop-beck-chevalley needs a mono: it gives $Pg \, \exists_f = \exists_e \, Pe$ and $Pf \, \exists_f = 1_{PX}$ for the mono $f$.
:::

::: answer chk:etop-slices
1. The fiber over $b$ is $X_b \times Y_b$.
2. $f^* Y = (A \times Y, \pi_1)$, and $\Pi_f(A \times Y, \pi_1) = Y^A$, the product of $A$ copies of $Y$.
3. Let $I = \{0, 1\}$, $X = \{x\}$ and $p(x) = 0$. The fiber over $1$ is empty, so $p$ has no section.
:::

::: answer chk:etop-images
1. The pushout is $C = \{1, 2, 2'\}$, with $u(2) = 2$, $v(2) = 2'$ and $u(1) = v(1) = 1$. The equalizer of $u$ and $v$ is $\{1\}$.
2. It is no epi. Let $A \leq \mathsf{y}(E)$ be the subgraph of the two vertices. The maps $\chi_A$ and $\top \, !$ from $\mathsf{y}(E)$ to the finite graph $\Omega$ differ at the edge, and they agree after the inclusion of the two vertices. It is a mono, so by part 2 of @thm:etop-image its image is itself: two vertices without an edge.
3. By part 1, the map $1 \to 0$ is an isomorphism. Each $X$ then has a map $X \to 1 \cong 0$, so $X \cong 0$ by part 1 again.
:::

::: answer chk:etop-omega
1. $\leq_\Omega = \{(\bot, \bot), (\bot, \top), (\top, \top)\}$. The values are $\top \Rightarrow \top = \top$, $\top \Rightarrow \bot = \bot$, $\bot \Rightarrow \top = \top$ and $\bot \Rightarrow \bot = \top$.
2. $\neg s = s \Rightarrow 0 = t$, so $s \vee \neg s = st \neq 1$.
3. $\neg \top = \Rightarrow (\top, \bot)$ classifies the inverse image of $\leq_\Omega$ along $(\top, \bot)$. A map $T \to 1$ factors through it when $\wedge(\top \, !_T, \bot \, !_T) = \top \, !_T$. The left side classifies the pullback of $(\top, \top)$ along $(\top \, !_T, \bot \, !_T)$. This is the pullback of $0 \rightarrowtail 1$ along $!_T$, that is, $T \times 0$, which is initial (@prop:etop-exactness). So the equation holds only for initial $T$. Thus the inverse image is $0$, and $\neg \top = \bot$.
:::

::: answer chk:etop-numbers
1. $h(n) = 0$ for even $n$ and $h(n) = 1$ for odd $n$.
2. Take $A = 1$, $X = N$, $g = s \, 0$ and $f = \mathrm{add} \, (\pi_N, \pi_N) \colon N \times 1 \to N$. In short form, $h(0) = s \, 0$ and $h(s k) = \mathrm{add}(h(k), h(k))$.
3. $[0, s] \colon 1 + \{0, 1, 2\} \to \{0, 1, 2\}$ goes from $4$ elements to $3$, so it is no isomorphism.
:::

::: answer chk:etop-etcs
1. No. A map $1 \to G$ is a fixed point, and $G$ acting on itself has none. So $G$ is not initial and has no global element, against part 1 of @prop:etop-well-pointed.
2. By part 3 of @prop:etop-well-pointed, $f$ is a mono and an epi. A topos is balanced, so $f$ is an isomorphism.
3. The natural numbers object is $\mathbb{N}$, and it lies in $\mathsf{Set}_{<\beth_\omega}$ since $\aleph_0 = \beth_0 < \beth_\omega$. For $\mathsf{Set}_{<\aleph_0} = \mathsf{FinSet}$, condition 3 fails (@sec:etop-numbers).
:::

## Exercises

::: solution exr:etop-perm-classifier
Subobjects are invariant subsets. So $\Omega = P1 = \{\varnothing, 1\}$, with the identity permutation, and $\top = 1$. The classifying map sends the point of $C_1$ to $\top$ and the two points of $C_2$ to $\bot$. It respects the permutations, since both parts are invariant.
:::

::: solution exr:etop-posets
Injective monotone maps are monos. Let $D = \{a, b\}$ without order and $C = \{a < b\}$, and let $e \colon D \to C$ be the identity on points. It is a mono. It is an epi, since a monotone map out of $C$ is determined by its values on points. It is no isomorphism, since its inverse is not monotone. So the category is not balanced, and by @prop:etop-balanced it has no subobject classifier.
:::

::: solution exr:etop-composite-graph
A map $(x, y, z) \colon T \to A \times B \times C$ factors through $R$ exactly when $y = f x$ and $z = g y$. So $(1, f, g f) \colon A \to R$ is an isomorphism, and the composite $A \to R \to A \times C$ is $(1_A, g f) = \Gamma_{g f}$. This is a mono, so by part 2 of @thm:etop-image its image is itself.
:::

::: solution exr:etop-nno-slice
The terminal object is $(I, 1_I)$. Let $(X, q)$ be over $I$, with a section $x$ of $q$ and a map $f \colon X \to X$ over $I$. Put $h(i, n) = f^n(x(i))$. Then $q h(i, n) = i$, so $h$ is a map over $I$, and $h 0 = x$, $h s = f h$. If $h'$ is a second such map, then $h'(i, n) = h(i, n)$ by induction on $n$.
:::

::: solution exr:etop-poset-topos
In a poset each map is a mono and an epi. A topos is balanced, so each map is an isomorphism, and $x \leq y$ gives $x = y$. A topos has an initial object $0$ (@cor:etop-finite-colimits), and $0 \leq x$ gives $0 = x$ for each $x$. So $P = \{0\}$.
:::

::: solution exr:etop-monoids
An injective homomorphism is a mono. Let $u, v \colon \mathbb{Z} \to M$ agree on $\mathbb{N}$. Then $u(-1) = u(-1) \, v(1) \, v(-1) = u(-1) \, u(1) \, v(-1) = v(-1)$. Each negative number is a power of $-1$, so $u = v$. So the inclusion is an epi. It is no isomorphism. Monoids have finite limits, formed in sets, so by @prop:etop-balanced they have no subobject classifier.
:::

::: solution exr:etop-omega-injective
Let $\phi$ classify $U \rightarrowtail A$, and let $\psi$ classify the composite $m(U) \rightarrowtail X$. Then $\psi m$ classifies $m^{-1}(m(U))$, which is $U$, since $m$ is a mono. So $\psi m = \phi$. For $PB$, let $\phi \colon A \to PB$ name $R \rightarrowtail A \times B$, and let $\psi$ name $(m \times 1_B)(R)$. By naturality of names, $\psi m$ names $(m \times 1_B)^{-1}((m \times 1_B)(R)) = R$, as $m \times 1_B$ is a mono. So $\psi m = \phi$.
:::

::: solution exr:etop-embed-injective
The singleton map $\{\}_X \colon X \to PX$ is a mono by @lem:etop-singleton, and $PX$ is injective by @exr:etop-omega-injective.
:::

::: solution exr:etop-degenerate
Each object $X$ has a map $X \to 1 \cong 0$, so $X$ is initial, as $0$ is strict (@prop:etop-exactness). So each set of maps has exactly one element. The functor to the category with one object and one arrow is then full, faithful and surjective on objects, so it is an equivalence.
:::

::: solution exr:etop-vertex-logical
The functor $V$ is evaluation at $V$, so it preserves finite limits (@thm:lim-pointwise). By @prop:pshf-power, $V(PX) = \operatorname{Sub}(\mathsf{y}(V) \times X)$. The graph $\mathsf{y}(V) \times X$ is the set $V(X)$ without edges, so its subgraphs are the subsets of $V(X)$. Under this bijection $V(\in_X)$ is the set of the pairs $(S, x)$ with $x \in S$. So $V(PX)$ with $V(\in_X)$ is the power object of $V(X)$ in $\mathsf{FinSet}$.
:::

::: solution exr:etop-subtraction
By @def:etop-nno with $X = N \times N$, $x = (0, 0)$ and $f = (\pi_2, s \pi_2)$, the map $q$ exists. Then $\pi_2 q 0 = 0$ and $\pi_2 q s = s \pi_2 q$, so $\pi_2 q = 1_N$ by uniqueness. Put $p = \pi_1 q$. Then $p 0 = 0$ and $p s = \pi_1 (\pi_2, s \pi_2) q = \pi_2 q = 1_N$. The map $\mathrm{sub}$ comes from @prop:etop-recursion with $A = N$, $g = 1_N$ and $f = p \pi_1$. In sets, $p(n) = \max(n - 1, 0)$ and $\mathrm{sub}(k, a) = \max(a - k, 0)$.
:::

::: solution exr:etop-sub-one
Let $G$ have two elements. The terminal $G$-set is one point, so its subobjects are $\varnothing$ and $1$. The $G$-set $G$ is not initial and has no fixed point, so it has no global element. By part 1 of @prop:etop-well-pointed, the topos is not well-pointed.
:::

::: solution exr:etop-finset-etcs
$\varnothing \neq 1$. Two different functions differ at a point. A surjection between finite sets has a section: pick a preimage of each of the finitely many points, with no axiom of choice. Condition 3 fails by @sec:etop-numbers.
:::

::: solution exr:etop-partial-maps
For $u \colon Y \to PB$, let $R_u \rightarrowtail Y \times B$ be the relation that $u$ names. Then $(u \times 1 \times 1)^{-1}(K)$ holds the $(y, b, c)$ with $(y, b), (y, c) \in R_u$. As in the test in the proof of @thm:etop-ccc, with part 3 of @prop:etop-internal-heyting, $u$ factors through $\tilde{B}$ exactly when this subobject lies in $Y \times \Delta_B$. That is, $R_u$ is *single-valued*: two maps $(t, b), (t, c)$ through $R_u$ have $b = c$.

Let $m \colon U \rightarrowtail X$ and $g \colon U \to B$. The map $(m, g)$ is a mono, and its subobject $R$ is single-valued, since $m a = m a'$ gives $a = a'$. So its name factors through $\tilde{B}$. Conversely, let $R = R_u$ be single-valued for $u \colon X \to \tilde{B}$. Then $\pi_1 \colon R \to X$ is a mono: maps with the same first coordinate have the same second one. So $R$ is a subobject $U$ of $X$ with $g = \pi_2$. The two passages are inverse. Both are natural in $X$, by naturality of names. In sets, $\tilde{B}$ is the set of the subsets of $B$ with at most one element, that is, $B$ with one extra point $\varnothing$.
:::

::: solution exr:etop-infinity
The set $N_0$ is closed under $f$. Let $Y$, $y_0 \in Y$ and $g \colon Y \to Y$ be given. Let $H$ be the least subset of $N_0 \times Y$ that contains $(x_0, y_0)$ and is closed under $F(n, z) = (f n, g z)$. Let $M$ be the set of the $n$ with exactly one $z$ such that $(n, z) \in H$.

Call $z$ a partner of $n$ if $(n, z) \in H$. Each $n \in N_0$ has a partner, since the set of the $n$ with a partner contains $x_0$ and is closed under $f$. If $(x_0, z) \in H$ with $z \neq y_0$, then $H$ without $(x_0, z)$ is again closed, since $x_0$ is not a value of $f$. So $x_0 \in M$. Let $n \in M$ with partner $z$, and let $(f n, w) \in H$ with $w \neq g z$. Then $H$ without $(f n, w)$ is again closed. Indeed, $F(m, u) = (f n, w)$ would give $m = n$, as $f$ is injective, then $u = z$ and $w = g z$. So $f n \in M$, and $M = N_0$.

Thus $H$ is the graph of a function $h$ with $h(x_0) = y_0$ and $h(f n) = g(h(n))$. If $h'$ is a second one, its graph contains $(x_0, y_0)$ and is closed under $F$, so it contains $H$, and $h' = h$.
:::

::: solution exr:etop-filtered-union
A logical inclusion preserves finite limits and monos. Let $D$ be a finite diagram in $\mathcal{E}$. Its finitely many objects lie in one $\mathcal{E}_k$, since $I$ is not empty and any two of the subcategories lie in a third. Its maps lie there too, as $\mathcal{E}_k$ is full. Let $L$ be its limit in $\mathcal{E}_k$. A cone from $Z \in \mathcal{E}_j$ lies in some $\mathcal{E}_m$ that contains $\mathcal{E}_j$ and $\mathcal{E}_k$. There $L$ is still a limit, so the cone factors through $L$ in exactly one way. So $L$ is a limit in $\mathcal{E}$. In the same way, a map of $\mathcal{E}_k$ is a mono in $\mathcal{E}$ if and only if it is a mono in $\mathcal{E}_k$. Let $X \in \mathcal{E}_k$ with power object $PX$ in $\mathcal{E}_k$. A subobject $R \rightarrowtail Y \times X$ in $\mathcal{E}$ lies in some $\mathcal{E}_m$ that contains $\mathcal{E}_k$. There $PX$ is a power object, so $R$ has exactly one name. So $PX$ is a power object in $\mathcal{E}$.
:::

::: solution exr:etop-pi-partial
*1.* Maps $Y \to \tilde{X}^A$ are maps $Y \times A \to \tilde{X}$ (@def:mcc-cartesian-closed), and these are partial maps by @exr:etop-partial-maps. Composing with $h \colon Y' \to Y$ pulls the partial map back along $h \times 1_A$.

*2.* As in the proof of @thm:etop-ccc, $y$ factors through $\forall(S)$ exactly when $\chi_S (y \times 1_A) = \top \, !_{Y \times A}$. That is, $(y \times 1_A)^{-1}(S)$ is all of $Y \times A$.

*4.* Let $y = (q, v)$, and let $(D_v, g_v)$ be the partial map of $v$. By step 1, $(y \times 1_A)^{-1}$ takes $(D, g)$ to $(D_v, g_v)$ and $Q$ to the equalizer $Q_v$ of $p g_v$ and $\pi_A$. It takes $E$ to $Y \times_B A$, the object of $f^*(Y, q)$. Inverse images keep $\wedge$ and $\Rightarrow$ (@prop:etop-internal-heyting). So by step 2, $y$ factors through $W$ exactly when $D_v = Y \times_B A$ and $D_v \leq Q_v$, that is, when $g_v$ is a map $f^*(Y, q) \to (X, p)$ over $A$. Maps over $B$ into $(W, \pi_B)$ are such $y$, and the bijection is natural in $(Y, q)$. By the dual of @thm:adj-universal-arrows, $f^*$ has the right adjoint $\Pi_f$ with $\Pi_f(X, p) = (W, \pi_B)$.
:::

::: solution exr:etop-lean-balanced
Each mono is regular, by the instance `HasSubobjectClassifier.isRegularMonoCategory`, and a regular mono that is an epi is an isomorphism. The function `regularMonoOfMono` gives the data of a regular mono for each mono.

```lean
import Mathlib.CategoryTheory.Subobject.Classifier.Defs

open CategoryTheory Limits

example {C : Type*} [Category C] [HasSubobjectClassifier C] : Balanced C where
  isIso_of_mono_of_epi f _ _ := isIso_of_regularMono_of_epi f (regularMonoOfMono f)
```
:::
