---
title: Solutions
---

## Check yourself

::: answer chk:gmor-opening
The graph $\mathsf{y}(E)$ has the vertices $\mathbb{G}(V, E) = \{s, t\}$ and the one edge $1_E$. So $\operatorname{ev}_V X = \{s, t\}$ and $\operatorname{ev}_E X = \{1_E\}$, with $\sigma_X(1_E) = 1_E \cdot s = s$ and $\tau_X(1_E) = t$. The graph $i_\ast \{a, b\} = K(\{a, b\})$ has the vertices $a$ and $b$ and one edge for each ordered pair: the loops $(a, a)$ and $(b, b)$ and the edges $(a, b)$ and $(b, a)$.
:::

::: answer chk:gmor-definition
The inverse image is $u^\ast$, which sends $P$ to $P(c)$, so it is $\operatorname{ev}_c$. The arrow $g$ gives the maps $P(c) \to P(d)$, $x \mapsto x \cdot g$, natural in $P$. This is a transformation $\operatorname{ev}_c \Rightarrow \operatorname{ev}_d$ of inverse images, so it goes from the morphism for $c$ to the morphism for $d$, against the direction of $g$.
:::

::: answer chk:gmor-flat
By @eq:gmor-tensor-relation with $A = 1$, the set $X \otimes A$ is the sum of $X(V)$ and $X(E)$ modulo $x \cdot f \sim x$. This identifies each edge with its source and its target, so the classes are the components. The graph $\mathsf{y}(E)$ is connected, so $\mathsf{y}(E) \otimes A = 1$. The product $\mathsf{y}(E) \times \mathsf{y}(E)$ has the vertices $\{s, t\}^2$ and one edge from $(s, s)$ to $(t, t)$, so it has $3$ components. Thus $- \otimes A$ does not keep products, and $A$ is not flat.
:::

::: answer chk:gmor-filtering
(F1) and (F2) hold for $1$: two elements at $V$ and $E$ come from $V$ by $1_V$ and $s$, and two at the same object come from that object. (F3) fails at $s, t \colon V \to E$ and the element of $A(V)$: the only arrow into $V$ is $1_V$, and $s 1_V \neq t 1_V$. For $\mathbb{G}(E, -)$, (F1) holds since $A(E) = \{1_E\}$. (F2) needs only the pair $(1_E, 1_E)$, which comes from $E$. (F3) holds: for $s, t$ the equalizer lies in $A(V) = \varnothing$, and for a pair of equal arrows $h = 1$ works.
:::

::: answer chk:gmor-continuous
A frame map keeps $0$ and $1$, so it is fixed by the value at $m$. Both values work: $m \mapsto 0$ and $m \mapsto 1$ keep meets and joins in a chain. They are ordered by $\varphi_0 \leq \varphi_1$. By @prop:gmor-frames, the Sierpiński space has two points up to isomorphism: the point $0$ for $\varphi_0$ and the point $1$ for $\varphi_1$. There is one transformation from $0$ to $1$ and none back.
:::

::: answer chk:gmor-points
The space is the Sierpiński space with $a$ as the open point. It is sober, and its points are $a$ and $b$. The smallest open set around $b$ is $X$, so $F_b = F(X) = \{1, 2\}$, and $F_a = F(\{a\}) = \{1\}$. As $b \in \overline{\{a\}} = X$, there is one transformation from the stalk at $b$ to the stalk at $a$, the restriction $1, 2 \mapsto 1$. As $a \notin \overline{\{b\}} = \{b\}$, there is none back. The other transformations are identities.
:::

::: answer chk:gmor-enough-points
For $p = \operatorname{ev}_1$ we have $A_p = P(1, -)$, so $A_p(1) = \{1_1\}$ and $A_p(0) = P(1, 0) = \varnothing$. The sieve $\{0\}$ on $1$ consists of the arrow $0 \to 1$, and its image in $A_p(1)$ is empty. So $S_p \neq A_p(1)$, and by condition 2 the sieve does not cover.
:::

::: answer chk:gmor-deligne
The poset is finite, has the meet $\min$ and the top $1$, so the site is coherent. A point is a filter $F$ such that each covering sieve on a member of $F$ meets $F$. The empty sieve covers $0$, so $0 \notin F$. The filters $\{a, 1\}$ and $\{1\}$ remain, and both are continuous. For the sieve $\{0\}$ on $a$ and the point $\{a, 1\}$, the set $A_p(a)$ has one element and $A_p(0) = \varnothing$. So $S_p \neq A_p(a)$, and indeed the sieve does not cover.
:::

::: answer chk:gmor-torsors
$\mathsf{Set}/\{a, b\}$ is equivalent to pairs of sets $(T_a, T_b)$. Epis, products, sums and isomorphisms are taken in each place. So a torsor is a pair of torsors in $\mathsf{Set}$, that is, two sets with two elements and the swap. Each is trivial, so all torsors are isomorphic, and there is one map $\mathcal{E} \to \mathsf{PSh}(G)$ up to isomorphism.
:::

::: solution exr:gmor-constant-inverse
The functor $f^\ast$ is a left adjoint, so it keeps sums, and it is lex, so $f^\ast 1 \cong 1$. Thus $f^\ast(\coprod_S 1) \cong \coprod_S f^\ast 1 \cong \coprod_S 1$. In $\mathsf{Sh}(Y)$ the constant sheaf with value $S$ is $\mathbf{a} \Delta S$, and $\Delta S = \coprod_S 1$ in presheaves. The left adjoint $\mathbf{a}$ keeps sums and $1$, so the constant sheaf is $\coprod_S 1$. By @ex:gmor-examples, $h^{-1}$ is the inverse image of a geometric morphism, so it sends $\coprod_S 1$ to $\coprod_S 1$, the constant sheaf on $X$.
:::

::: solution exr:gmor-points-slice-set
Let $p$ be a point of $\mathsf{Set}/I$. By @prop:gmor-to-sets, $\pi_I p \cong 1_{\mathsf{Set}}$. Choose an isomorphism $\gamma$. Then $(p, \gamma)$ is an object of $\mathsf{Geom}_{\mathsf{Set}}(\mathsf{Set}, \mathsf{Set}/I)$ for $f = 1$. Each transformation $\alpha \colon p^\ast \Rightarrow p'^\ast$ is an arrow $(p, \gamma) \to (p', \gamma')$: the two transformations $\gamma$ and $\gamma' \circ \alpha I^\ast$ from $p^\ast I^\ast$ to $1$ differ by an endomorphism of the identity of $\mathsf{Set}$, and that is the identity by @prop:gmor-to-sets. So forgetting $\gamma$ is an equivalence, and $\mathsf{Pt}(\mathsf{Set}/I)$ is equivalent to the set $\mathsf{Set}(1, I) = I$ with only identity arrows, by @prop:gmor-slice-maps.
:::

::: solution exr:gmor-finite-discrete
$\mathsf{Sh}(m)$ is $\mathsf{Sh}(\mathcal{P}(m))$, with the frame of all subsets. Let $\varphi \colon \mathcal{P}(n) \to \mathcal{P}(m)$ be a frame map. For $i \in m$, $m = \varphi(n) = \bigcup_j \varphi(\{j\})$ puts $i$ in some $\varphi(\{j\})$, and $\varphi(\{j\}) \cap \varphi(\{j'\}) = \varphi(\varnothing) = \varnothing$ for $j \neq j'$ makes $j$ unique. Call it $h(i)$. Then $\varphi(U) = \bigcup_{j \in U} \varphi(\{j\}) = h^{-1}(U)$. Conversely each $h^{-1}$ is a frame map. If $h^{-1} \leq k^{-1}$, then $i \in h^{-1}\{h(i)\} \subseteq k^{-1}\{h(i)\}$, so $h = k$. So the order is discrete, and @prop:gmor-frames gives a bijection between the isomorphism classes of geometric morphisms and the functions $m \to n$.
:::

::: solution exr:gmor-indiscrete
The open sets are $\varnothing$ and $X$. A sieve on $X$ with join $X$ contains $X$, so only the maximal sieve covers $X$, and the empty sieve covers $\varnothing$. So a sheaf has $F(\varnothing) = 1$ and any set $F(X)$, and $F \mapsto F(X)$ is an equivalence with $\mathsf{Set}$. By @prop:gmor-to-sets, $\mathsf{Geom}(\mathsf{Set}, \mathsf{Set})$ is equivalent to $1$, so there is one point up to isomorphism. The set $X$ is irreducible and closed, and $\overline{\{p\}} = \overline{\{q\}} = X$. Two points have the same closure, so $X$ is not sober.
:::

::: solution exr:gmor-composite
By @prop:adj-compose, $g^\ast f^\ast \dashv f_\ast g_\ast$, and a composite of lex functors is lex. The stalk point at $x$ is the morphism of $x \colon 1 \to X$, with the direct image $x_\ast$. Direct images compose: $(h x)_\ast G (V) = G((h x)^{-1} V) = G(x^{-1} h^{-1} V) = (h_\ast x_\ast G)(V)$. So $(h x)^{-1}$ and $x^{-1} h^{-1}$ are left adjoints of the same functor, and they are isomorphic (@thm:adj-unique). The morphism of $h x$ is the stalk point at $h(x)$.
:::

::: solution exr:gmor-presheaf-test
For $p = \operatorname{ev}_d$, $A_p = \mathcal{C}(d, -)$. For a sieve $S$ on $c$, $S_p$ is the set of the $f g$ with $f \in S$ and $g \colon d \to \operatorname{dom} f$. A sieve is closed under such composites, and each $f \in S$ with domain $d$ is $f 1_d$. So $S_p$ is the set of the arrows $d \to c$ in $S$. Thus $S_p = A_p(c)$ for all $d$ exactly when $S$ holds all arrows into $c$, that is, when $S$ is maximal. This is condition 2 for the trivial topology.
:::

::: solution exr:gmor-finite-poset
Let $F$ be a filter. It is not empty and finite. Two members have a lower bound in $F$, so by induction all members have one, $b$. As $F$ is closed upward, $F = {\uparrow} b$, and $b$ is least. By item 2 of @ex:gmor-points-examples, each point is isomorphic to some $\operatorname{ev}_b$. By @prop:gmor-points-presheaf, $c \mapsto \operatorname{ev}_c$ is full and faithful on $P^{\mathrm{op}}$, so it is an equivalence $P^{\mathrm{op}} \simeq \mathsf{Pt}(\mathsf{PSh}(P))$.
:::

::: solution exr:gmor-monoid-points
1. An arrow $(z) \to (a)$ of $\operatorname{el}(A)$ is an $n$ with $\sigma^n z = a$. By Section 7.4, $A$ is flat exactly when $\operatorname{el}(A)$ is cofiltered. The three conditions of cofiltered say: $T \neq \varnothing$; two elements $a, b$ have $z$ with $a = \sigma^m z$ and $b = \sigma^n z$; and for arrows $m, n \colon (t) \to (t')$ some $k \colon (z) \to (t)$ has $m + k = n + k$, that is, $m = n$.
2. If $\sigma a = \sigma b$, write $a = \sigma^m z$ and $b = \sigma^n z$. Then $\sigma^{m+1} z = \sigma^{n+1} z$, so $m = n$ and $a = b$. If some $r$ is not in the image of $\sigma$, then for each $a$ the element $z$ with $r = \sigma^m z$ must be $r$ with $m = 0$, so $a = \sigma^n r$. The map $\mathbb{N} \to T$, $n \mapsto \sigma^n r$, is onto, and one to one by the third condition. Otherwise $\sigma$ is a bijection. Fix $t_0$ and send $k \in \mathbb{Z}$ to $\sigma^k t_0$. From $a = \sigma^m z$ and $t_0 = \sigma^n z$ we get $a = \sigma^{m - n} t_0$, so the map is onto. If $\sigma^k t_0 = \sigma^l t_0$ with $k < l$, then $t_0 = \sigma^{l - k} t_0$, against the third condition. So $T \cong \mathbb{Z}$. The two are not isomorphic, since $\sigma$ is onto only for $\mathbb{Z}$. The point $\mathbb{N}$ is $M(\ast, -)$, the point $\operatorname{ev}$.
3. A transformation is a map that commutes with $\sigma$, so it is fixed by the image $k$ of $0$. From $\mathbb{N}$ to $\mathbb{N}$: $n \mapsto n + k$ for $k \in \mathbb{N}$. From $\mathbb{N}$ to $\mathbb{Z}$: $n \mapsto n + k$ for $k \in \mathbb{Z}$. From $\mathbb{Z}$ to $\mathbb{Z}$: the translations, all invertible. From $\mathbb{Z}$ to $\mathbb{N}$ there is none: the image $n_j$ of $-j$ would satisfy $n_j + j = k$, which fails for $j > k$.
:::

::: solution exr:gmor-discrete-flat
The only arrows are identities. So (F2) for $a \in A(i)$ and $b \in A(j)$ asks for an element with arrows to both, which forces $i = j$ and $a = b$. With (F1), exactly one $A(i)$ is not empty, and it has one element. (F3) holds, since parallel arrows are equal. So the flat functors are the functors $\delta_i$ that are $1$ at $i$ and empty elsewhere. A transformation $\delta_i \Rightarrow \delta_j$ needs a map $1 \to \delta_j(i)$, so it exists only for $i = j$. This is the answer of @exr:gmor-points-slice-set, since $\mathsf{PSh}(\mathcal{C}) = \mathsf{Set}^I \simeq \mathsf{Set}/I$.
:::

::: solution exr:gmor-lean-stalk
From left to right, $V \leq U$ sends $x \in V$ to $x \in U$. From right to left, take $V = U$. In Mathlib the order on `Opens X` is inclusion, so `hV hx` is a proof of `x ∈ U`.

```lean
import Mathlib.Topology.Sets.Opens

open TopologicalSpace

example {X : Type*} [TopologicalSpace X] (x : X) (U : Opens X) :
    (∃ V : Opens X, x ∈ V ∧ V ≤ U) ↔ x ∈ U :=
  ⟨fun ⟨_, hx, hV⟩ => hV hx, fun h => ⟨U, h, le_rfl⟩⟩
```
:::

::: solution exr:gmor-finite-sober
The closure of a point is irreducible: an open set that meets $\overline{\{x\}}$ contains $x$. So if two points have the same closure, that closure has two generic points, and the space is not sober. Conversely, let distinct points have distinct closures, and let $C$ be irreducible and closed. An irreducible closed set is not the union of two smaller closed sets $C_1$ and $C_2$: otherwise $X \setminus C_1$ and $X \setminus C_2$ meet $C$, and their intersection misses $C$. Now $C = \bigcup_{x \in C} \overline{\{x\}}$ is a finite union, so by induction $C = \overline{\{x\}}$ for some $x$, and $x$ is unique by the hypothesis. The space of @exr:gmor-indiscrete is finite and not sober.
:::

::: solution exr:gmor-cofinite-sober
Two nonempty cofinite subsets of the infinite set $Z$ meet, and their intersection is cofinite. So the sets $U \cup \{\omega\}$ are closed under finite intersections, and under unions, and $Z^+$ is a space. The map $\varnothing \mapsto \varnothing$, $U \mapsto U \cup \{\omega\}$ is a bijection $\mathsf{Open}(Z) \to \mathsf{Open}(Z^+)$ that keeps the order, so it is an isomorphism of frames, and $\mathsf{Sh}(Z) \simeq \mathsf{Sh}(Z^+)$. The closed sets of $Z^+$ are $Z^+$ and the finite subsets of $Z$. A finite set with at least two points is the union of two smaller closed sets, so it is not irreducible. The irreducible closed sets are the $\{x\} = \overline{\{x\}}$ and $Z^+$. Each nonempty open set contains $\omega$, so $\overline{\{\omega\}} = Z^+$, and no $x \in Z$ has this closure. So $Z^+$ is sober.
:::

::: solution exr:gmor-nno
By @prop:etop-nno-grothendieck, $L \mathbb{N}$ with $L(0)$ and $L(s)$ is a natural numbers object of $\mathcal{E}$. As $L$ keeps sums and $1$, $L \mathbb{N} = \coprod_{n} 1$, with $L(0)$ the summand $0$ and $L(s)$ the map that sends the summand $n$ to the summand $n + 1$. The functor $f^\ast$ keeps sums and $1$. So $f^\ast L \mathbb{N} \cong \coprod_n 1$ in $\mathcal{F}$, with the same summand maps, which is the natural numbers object of $\mathcal{F}$ by the same proposition. A natural numbers object is unique up to a unique isomorphism, so $f^\ast$ sends each one to a natural numbers object.
:::

::: solution exr:gmor-torsor-section
Pullbacks distribute over sums (@lem:gira-sum-pullback). So the pullback of $m$ along $(t, 1) \colon T \to T \times T$ is the sum over $g$ of the pullbacks $P_g$ of $(1, g \cdot -)$ along $(t, 1)$. A generalized element of $P_g$ is a pair $(u, v)$ with $u = t$ and $v = g \cdot u$, so $P_g \cong 1$, and its map to $T$ is $g \cdot t$. As $m$ is an isomorphism, so is its pullback $\coprod_g 1 \to T$, whose component on the summand $g$ is $g \cdot t$. It respects the action: $h \cdot (g \cdot t) = (h g) \cdot t$, and $h$ sends the summand $g$ to the summand $h g$. So $T$ is isomorphic to the trivial torsor. Conversely, the trivial torsor has the global element of the summand $1$.
:::

::: solution exr:gmor-retracts
1. By Section 7.4, $\operatorname{el}(A)$ is cofiltered. Let $b_1, \dots, b_k$ be distinct elements of $A(d)$. Common lower bounds give one $(e, a)$ with arrows $f_i \colon e \to d$ and $A(f_i) a = b_i$. The $f_i$ are distinct, so $k \leq |\mathcal{C}(e, d)|$. So each $A(d)$ is finite, and $\operatorname{el}(A)$ has finitely many objects and arrows.
2. A finite cofiltered category has a cone over its whole diagram (the dual of @lem:lim-finite-cocone). So there are $(c, a)$ and arrows $\nu_X \colon (c, a) \to X$ for all objects $X$ of $\operatorname{el}(A)$ with $k \nu_X = \nu_Y$ for each arrow $k \colon X \to Y$. Define $r \colon \mathcal{C}(c, -) \to A$ by $r(h) = A(h) a$, and $i \colon A \to \mathcal{C}(c, -)$ by $i(b) = \nu_{(d, b)}$ for $b \in A(d)$. For $g \colon d \to d'$, $g$ is an arrow $(d, b) \to (d', A(g) b)$, so $\nu_{(d', A(g) b)} = g \nu_{(d, b)}$, and $i$ is natural. Then $r(i(b)) = A(\nu_{(d, b)}) a = b$, since $\nu_{(d, b)}$ is an arrow of $\operatorname{el}(A)$ from $(c, a)$ to $(d, b)$. So $r i = 1$, and $A$ is a retract of $\mathcal{C}(c, -)$. The idempotent $i r$ is composition with $e = \nu_{(c, a)}$, and $e e = e$ by the cone condition at $k = \nu_{(c, a)}$. For the monoid $\{1, e\}$ and $A = 1$, the set $\{e\}$ is the retract of $\mathcal{C}(\ast, -) = \{1, e\}$.
:::

::: solution exr:gmor-binary-words
A flat functor on a poset is a filter (item 2 of @ex:gmor-points-examples). Here a filter $F$ is closed under prefixes, and two members have a common extension in $F$, so they are prefixes one of the other. So $F$ is a chain of words closed under prefixes, the set of prefixes of a finite or infinite word $\alpha$. Conversely each such set is a filter. A filter is continuous when each covering sieve $S$ on a member $v$ meets $F$, since $A(v) = 1$ must be the union of the images of $A(w)$, $w \in S$. Let $v \in F$. If $\alpha$ is infinite, let $S$ be the words that begin with $v$ and are not prefixes of $\alpha$. It is a sieve. It is dense below $v$: a word $u$ that begins with $v$ is in $S$, or is a prefix of $\alpha$, and then $u 0$ or $u 1$ is in $S$. It misses $F$. If $\alpha$ is finite, take $v = \alpha$ and $S$ the words longer than $\alpha$ that begin with $\alpha$, which is dense below $\alpha$ and misses $F$. So no filter is continuous, and by @thm:gmor-continuous there is no point. The empty sieve on $\varepsilon$ is not dense, so it does not cover, and $\mathbf{a}(\varnothing \to \mathsf{y}(\varepsilon))$ is not an isomorphism (@prop:shfs-local-iso). So the initial sheaf is not terminal, and the topos is not trivial.
:::

::: solution exr:gmor-circle-conjugacy
We use @exr:gmor-torsor-section: a torsor with a section over $W$ is trivial over $W$. The sections of $\Delta G$ over a connected open set are the elements of $G$, since a locally constant function on a connected set is constant. So on a connected $W$ two sections $t, t'$ of a torsor satisfy $t' = g \cdot t$ for exactly one $g$.

1. Call an open interval good if the torsor has a section over it. Each point has a good open interval around it, since $T \to 1$ is an epi. If $J$ and $J'$ are good and $J \cap J'$ is a nonempty interval, then $J \cup J'$ is good: sections $t$ on $J$ and $t'$ on $J'$ satisfy $t' = g \cdot t$ on $J \cap J'$, and $g \cdot t$ and $t'$ glue. A compact interval $[a, b]$ is covered by finitely many good intervals, and a minimal such cover, ordered by left ends, has consecutive members that meet in an interval. So an open interval around $[a, b]$ is good. Write the open interval $I$ as an increasing union of such intervals $I_n$ with sections $t_n$. On $I_n$, $t_{n+1} = g_n \cdot t_n$; replace $t_{n+1}$ by $g_n^{-1} \cdot t_{n+1}$, step by step. The new sections agree on overlaps and glue to a section on $I$.
2. Let $U_1 = S^1 \setminus \{1\}$ and $U_2 = S^1 \setminus \{-1\}$, with $U_1 \cap U_2 = W_+ \sqcup W_-$, the open half circles. By part 1, a torsor $T$ has sections $t_1$ on $U_1$ and $t_2$ on $U_2$. On $W_\pm$, $t_2 = g_\pm \cdot t_1$. Other choices are $a \cdot t_1$ and $b \cdot t_2$, and they change $g_\pm$ to $b g_\pm a^{-1}$. So $g_+^{-1} g_-$ changes to $a (g_+^{-1} g_-) a^{-1}$, and its conjugacy class is fixed by $T$. An isomorphism of torsors carries sections to sections, so isomorphic torsors give the same class. Let $T$ and $T'$ give the same class. For both, replace $t_2$ by $g_+^{-1} \cdot t_2$, so that $g_+ = 1$. The changes with $b = a$ keep $g_+ = 1$ and conjugate $g_-$, so we can reach $g_- = g'_-$. The maps $g \cdot t_i \mapsto g \cdot t'_i$ on $U_i$ agree on $W_\pm$ and glue to an isomorphism. Every class $[c]$ occurs: glue $\Delta G$ on $U_1$ and $\Delta G$ on $U_2$ by the identity on $W_+$ and by $x \mapsto x c^{-1}$ on $W_-$. This gives $g_+ = 1$ and $g_- = c$. Right multiplication respects the left action, and with two sets there is no condition on triple intersections.
3. The trivial group has one class, so one torsor. $\mathbb{Z}/2$ has two classes, the trivial torsor and the double cover of @ex:gmor-circle-torsors. $S_3$ has three classes: the identity, the three transpositions and the two $3$-cycles. So it has three torsors.
:::

::: solution exr:gmor-zariski-points
Recall that an arrow $R \to A$ of the site is a ring map $A \to R$, and that the covering sieves are those that contain a Zariski cover. Each point of this topos has the form of part 1 [@maclanemoerdijk1992]. We do not prove this, and nothing below rests on it.

1. Finite limits in $\mathsf{CRing}_{\mathrm{fp}}^{\mathrm{op}}$ are finite colimits of rings, and $\mathsf{CRing}(-, L)$ sends colimits to limits. So $A_L$ is lex, and flat by @thm:gmor-lex-extension. Let $(f_1, \dots, f_n) = R$, say $\sum a_i f_i = 1$, and let $\varphi \colon R \to L$. In the local ring $L$ the nonunits form an ideal, so some $\varphi(f_i)$ is a unit, and $\varphi$ factors through $R \to R[1/f_i]$. For $n = 0$ the ring is $0$, and $\mathsf{CRing}(0, L) = \varnothing$, since $L \neq 0$. So the images of each Zariski cover fill $A_L(R)$, and so do those of each covering sieve. By @thm:gmor-continuous, $A_L$ is a point.
2. If $S$ covers, it contains a cover $R \to R[1/f_i]$ with $(f_i) = R$, and the $f_i$ lie in $F$. If $F$ generates the unit ideal, finitely many $f_i \in F$ do, and their cover lies in $S$, so $S$ covers.
3. Let $\varphi \colon R \to R_{\mathfrak{p}}$ be the localization, and suppose that $\varphi = \psi g$ with $g \colon R \to R'$ in $S$ and $\psi \colon R' \to R_{\mathfrak{p}}$. Now $R_{\mathfrak{p}}$ is the filtered colimit of the $R[1/f]$ with $f \notin \mathfrak{p}$. As $R'$ is finitely presented, $\psi$ factors through some $R' \to R[1/f]$. The two maps $R \to R[1/f]$, the localization and the composite through $R'$, agree in $R_{\mathfrak{p}}$. As $R$ is finitely presented, they agree in some $R[1/f f']$ with $f' \notin \mathfrak{p}$. So $R \to R[1/f f']$ factors through $g$, and it is in $S$. Then $f f' \in F \subseteq \mathfrak{p}$, but $f f' \notin \mathfrak{p}$, since $\mathfrak{p}$ is prime.
4. Let $\mathcal{P}$ be the points $A_{R_{\mathfrak{p}}}$. If $S$ covers, then $S_p = A_p(R)$ by continuity. If $S$ does not cover, then $(F) \neq R$ by part 2, and a prime $\mathfrak{p} \supseteq F$ exists, by Zorn's lemma. By part 3, $\varphi \in A_p(R) \setminus S_p$ for $p = A_{R_{\mathfrak{p}}}$. So condition 2 of @prop:gmor-enough-points holds, and $\mathcal{P}$ separates maps.
:::
