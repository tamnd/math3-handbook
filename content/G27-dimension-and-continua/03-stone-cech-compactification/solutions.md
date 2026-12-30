---
title: Solutions
---

## Check yourself

::: answer chk:stch-opening
1. Suppose that $g$ is continuous on $[0, 1]$ and $g = f$ on $(0, 1)$. The points $s_n = 1/(2 \pi n + \pi/2)$ and $t_n = 1/(2 \pi n + 3 \pi/2)$ tend to $0$, with $f(s_n) = 1$ and $f(t_n) = -1$. Continuity at $0$ gives $g(0) = 1$ and $g(0) = -1$, which is false.
2. Take $f(t) = t$. It extends to $[0, 1]$ by the same formula. Both ends $t \to 0$ and $t \to 1$ approach the point $(1, 0)$ of the circle, so an extension $g$ to $S^1$ would have $g(1, 0) = \lim_{t \to 0} t = 0$ and $g(1, 0) = \lim_{t \to 1} t = 1$.
3. Each neighbourhood of $\infty$ contains all but finitely many $n$. So a continuous extension $\bar{a}$ has $a_n \to \bar{a}(\infty)$. The sequence $(-1)^n$ does not converge.
:::

::: answer chk:stch-compactifications
1. Let $g \colon [0, 1] \to S^1$ be a homeomorphism with $g \circ e_1 = e_2$. It maps $e_1((0, 1))$ onto $e_2((0, 1))$, so it maps the remainder $\{ 0, 1 \}$ bijectively onto the remainder, which has one point. This is false.
2. $Z(\sin \pi x) = \mathbb{Z}$, and $Z(\max(-x, 0)) = [0, \infty)$.
3. Suppose that $\{ \omega_1 \} = Z(f)$. Then $\{ \omega_1 \} = \bigcap_n U_n$ with $U_n = \{ \lvert f \rvert < \frac1n \}$ open. Each $U_n$ contains an interval $(\alpha_n, \omega_1]$ with $\alpha_n < \omega_1$. The supremum $\alpha$ of the $\alpha_n$ is countable, so $\alpha + 1 < \omega_1$. But $\alpha + 1$ lies in each $(\alpha_n, \omega_1]$, so in $\bigcap_n U_n$. This is false.
:::

::: answer chk:stch-z-ultrafilters
1. $X = Z(0)$ is in $p_x$, and $\varnothing$ is not. If $x \in Z_1$ and $x \in Z_2$, then $x \in Z_1 \cap Z_2$; if $x \in Z \subseteq Z'$, then $x \in Z'$. If $x \in Z_1 \cup Z_2$, then $x \in Z_1$ or $x \in Z_2$, so $p_x$ is prime.
2. $\bar{f}(p) = 1$. Let $S_k = \{ 1/(2 \pi n + \pi/2) : n \ge k \}$. Then $f = 1$ on $S_k$, so for each $\varepsilon > 0$ the zero set $f^{-1}([1 - \varepsilon, 1 + \varepsilon])$ contains $S_k \in p$, and it is in $p$. By the uniqueness in @thm:stch-z-construction, part 3, $\bar{f}(p) = 1$.
3. Each set is a zero set, so $X \setminus Z$ is one. A z-ultrafilter $p$ contains $X = Z \cup (X \setminus Z)$, so it contains $Z$ or $X \setminus Z$ (@lem:stch-z-ultra, part 3), and not both, since they are disjoint. So the complement of $\hat{Z}$ is the closed set $(X \setminus Z)^{\wedge}$, and $\hat{Z}$ is open.
:::

::: answer chk:stch-c-star
1. In $\beta \mathbb{R}$ they do not meet: the sets $A = \mathbb{N}$ and $B = \{ n + \frac{1}{n+2} : n \in \mathbb{N} \}$ are closed and disjoint in the normal space $\mathbb{R}$, so they are completely separated (@thm:ury-urysohn), and @thm:stch-c-star, part 3, gives $\overline{A} \cap \overline{B} = \varnothing$. In $[-\infty, \infty]$ both closures contain $+\infty$, since both sequences tend to $+\infty$.
2. In a discrete space each set is closed, so the closure of an open set is the set itself, which is open. In $\mathbb{R}$ the closure of the open set $(0, 1)$ is $[0, 1]$, which is not open.
3. No. Its terms are distinct, so it is not eventually constant, and @prop:stch-no-sequences says that it does not converge.
:::

::: answer chk:stch-beta-n-size
1. Let $k_1, \dots, k_n$ and $l_1, \dots, l_m$ be distinct. For each $N$ larger than all of them, the number $2^{k_1} + \dots + 2^{k_n} + 2^N$ has bits $k_i$ equal to $1$ and bits $l_j$ equal to $0$. These numbers are distinct, so the Boolean combination is infinite.
2. With $F = \{ 0, 1 \}$: the pair $(F, \{ \{ 0 \}, \{ 1 \} \})$ is in $X_A \cap X_B$, since $A \cap F = \{ 0 \}$ and $B \cap F = \{ 1 \}$. The pair $(F, \{ \{ 0 \} \})$ is in $X_A \setminus X_B$.
3. The points of $\mathbb{N}^*$ are the free ultrafilters. An ultrafilter that contains the cofinite sets contains no finite set, since the complement of a finite set is cofinite, so it is free. Without the cofinite sets, the filter could lie in a principal ultrafilter, which is a point of $\mathbb{N}$.
:::

::: answer chk:stch-half-line
1. Let $E$ and $O$ be the even and the odd numbers. The sets $\hat{E}$ and $\hat{O}$ are open, disjoint and cover $\beta \mathbb{N}$, so $\hat{E} \cap \mathbb{N}^*$ and $\hat{O} \cap \mathbb{N}^*$ are open in $\mathbb{N}^*$, disjoint, and cover it. Each is not empty: $E$ and the cofinite sets have the finite intersection property, so they lie in a free ultrafilter, and so does $O$.
2. The set $[0, n)$ is open in $H$, and $H$ is open in $\beta H$, since $H$ is locally compact. An open set of an open subspace is open in the whole space.
3. The map $t \mapsto t / (1 - t)$ is a homeomorphism $h$ of $[0, 1)$ onto $H$. Then $(\beta H, \iota \circ h)$ has the extension property for $[0, 1)$: a map $f$ on $[0, 1)$ extends as the extension of $f \circ h^{-1}$. By @thm:tych-stone-cech the remainder of $\beta [0, 1)$ is homeomorphic to $H^*$, which is a Hausdorff continuum by @prop:stch-half-line.
:::

::: answer chk:stch-wallman
1. A closed ultrafilter $p$ is a family of closed sets with the finite intersection property, so by @thm:tcpt-fip there is $x \in \bigcap p$. Then $p \subseteq \iota(x)$, and $\iota(x)$ is a closed filter, so $p = \iota(x)$ by maximality.
2. If $g \colon [0, \omega_1] \to W$ is continuous with $g = \mathrm{id}$ on $W$, then $g([0, \omega_1]) = W$ is compact. But $W$ is not compact (@prop:tcpt-omega-one). There is no contradiction: the extension property of @def:tych-stone-cech is only for maps into compact Hausdorff spaces, and $W$ is not compact.
3. By @thm:stch-omega-one, part 1, $f$ is constant on $[\alpha, \omega_1)$ for some $\alpha$. The set $[0, \alpha]$ is closed in the compact space $[0, \omega_1]$, so it is compact, and $f$ is bounded on it.
:::

::: answer chk:stch-set-theory
1. The sets $\hat{A} \cap \mathbb{N}^*$ with $A \subseteq \mathbb{N}$ form a base of $\mathbb{N}^*$, since the sets $\hat{A}$ form a base of $\beta \mathbb{N}$. There are $\mathfrak{c}$ sets $A$.
2. Let $\sigma(n) = n + 1$ and let $h$ be the induced homeomorphism. If $E \in p$, then $\sigma(E)$ is a set of odd numbers, so $O \in h(p)$. If $O \in p$, then $\sigma(O)$ is a set of even numbers, so $E \in h(p)$. Each $p \in \mathbb{N}^*$ contains exactly one of $E$ and $O$, and $h(p)$ contains the other one, so $h(p) \ne p$. As $h$ is a bijection of $\mathbb{N}^*$ that maps each of the two sets into the other, it maps $\hat{E} \cap \mathbb{N}^*$ onto $\hat{O} \cap \mathbb{N}^*$.
:::

::: answer chk:stch-next
1. The sets $X \setminus U$ and $X \setminus V$ are closed, and they are disjoint since $U \cup V = X$. As $X$ is normal, @thm:stch-c-star, part 4, gives that the intersection of their closures is the closure of $\varnothing$, which is empty.
:::

## Exercises

::: solution exr:stch-zero-g-delta
$Z(f) = f^{-1}(\{ 0 \})$ is closed, since $\{ 0 \}$ is closed. A point $x$ is in $Z(f)$ exactly when $\lvert f(x) \rvert < \frac1n$ for all $n \ge 1$, and each set $\{ \lvert f \rvert < \frac1n \}$ is open. Taking complements, the cozero set $X \setminus Z(f)$ is the union of the closed sets $\{ \lvert f \rvert \ge \frac1n \}$.
:::

::: solution exr:stch-metric-zero
For $x, y \in X$ and $z \in F$ we have $d(x, F) \le d(x, z) \le d(x, y) + d(y, z)$. Taking the infimum over $z$ gives $d(x, F) \le d(x, y) + d(y, F)$, and by symmetry $\lvert d(x, F) - d(y, F) \rvert \le d(x, y)$. So the map is continuous. It is $0$ at $x$ exactly when there are $z_k \in F$ with $d(x, z_k) \to 0$, that is, when $x \in \overline{F} = F$. The empty set is $Z(1)$.

If $A$ and $B$ are disjoint, closed and not empty, then $d(x, A) + d(x, B) > 0$ for each $x$, since otherwise $x \in A \cap B$. So $h$ is continuous, with values in $[0, 1]$, $h = 0$ on $A$ and $h = 1$ on $B$. If $A = \varnothing$, take $h = 1$; if $B = \varnothing$, take $h = 0$.
:::

::: solution exr:stch-compact
The identity is an embedding with dense image, and $X$ is compact and Hausdorff. A continuous $f \colon X \to K$ is its own extension, and it is the only one, since an extension must agree with $f$ on all of $X$. So $(X, \mathrm{id})$ satisfies @def:tych-stone-cech.

Let $(K, e)$ be a compactification. The set $e(X)$ is compact, so it is closed in the Hausdorff space $K$, and it is dense, so $e(X) = K$. Then $e$ is a continuous bijection of a compact space onto a Hausdorff space, so it is a homeomorphism (@thm:tcpt-homeomorphism), and it shows that $(K, e)$ is equivalent to $(X, \mathrm{id})$.
:::

::: solution exr:stch-n-in-r
Given $a \colon \mathbb{N} \to \mathbb{R}$, let $g(x) = a_0$ for $x \le 0$ and $g(x) = a_n + (x - n)(a_{n+1} - a_n)$ for $n \le x \le n + 1$. The formulas agree at the integers, and each point has a neighbourhood that meets at most two of the closed pieces. So $g$ is continuous, and $g = a$ on $\mathbb{N}$. Thus $\mathbb{N}$ is C-embedded, and in particular C*-embedded. The space $\mathbb{R}$ is metric, so it is Tychonoff, and @cor:stch-closure-beta says that $\overline{\mathbb{N}} \subseteq \beta \mathbb{R}$ is a Stone-Čech compactification of $\mathbb{N}$.
:::

::: solution exr:stch-discrete-z
For $A \subseteq X$ the indicator function $\chi$ of $X \setminus A$ is continuous, since $X$ is discrete, and $Z(\chi) = A$. So $\mathcal{Z}(X)$ is the family of all subsets, and @def:stch-z-filter becomes the definition of a filter. The maximal z-filters are then the maximal filters, which are the ultrafilters, and $p_x = \{ A : x \in A \}$ is the principal ultrafilter of $x$.

For $X = \mathbb{N}$ the set $\hat{A}$ is the same in both models. In the topology of @thm:tych-beta-n each $\hat{A}$ is closed, so each intersection of sets $\hat{A}$ is closed there: each closed set of the z-topology is closed in G1's topology. Conversely, each ultrafilter contains exactly one of $A$ and $\mathbb{N} \setminus A$, so the complement of $\hat{A}$ is $(\mathbb{N} \setminus A)^{\wedge}$, which is closed in the z-topology. So $\hat{A}$ is open in the z-topology, and so is each union of sets $\hat{A}$, which is each open set of G1's topology. The two topologies are equal, and the two maps $n \mapsto p_n$ are equal.
:::

::: solution exr:stch-beta-q
The map $j$ is the composite of the embedding $\mathbb{Q} \to \mathbb{R}$ and the embedding $\iota \colon \mathbb{R} \to \beta \mathbb{R}$, so it is an embedding. Since $\iota$ is continuous, $\iota(\mathbb{R}) = \iota(\overline{\mathbb{Q}}) \subseteq \overline{j(\mathbb{Q})}$, and $\iota(\mathbb{R})$ is dense. So $j(\mathbb{Q})$ is dense, and $(\beta \mathbb{R}, j)$ is a compactification of $\mathbb{Q}$.

The function $f$ is bounded. It is continuous on $\mathbb{Q}$, since $\sqrt{2} \notin \mathbb{Q}$: on the set of rationals $r$ with $\lvert r - q \rvert < \lvert q - \sqrt{2} \rvert$ it is constant. Suppose that $g \colon \beta \mathbb{R} \to \mathbb{R}$ is continuous with $g \circ j = f$. Then $g \circ \iota$ is continuous on $\mathbb{R}$ and equal to $f$ on $\mathbb{Q}$. For rationals $q_k \uparrow \sqrt{2}$ and $r_k \downarrow \sqrt{2}$ we get $g(\iota(\sqrt{2})) = \lim f(q_k) = 0$ and $g(\iota(\sqrt{2})) = \lim f(r_k) = 1$. This is false. So $j(\mathbb{Q})$ is not C*-embedded in $\beta \mathbb{R}$, and by @prop:stch-c-star-criterion $(\beta \mathbb{R}, j)$ is not a Stone-Čech compactification of $\mathbb{Q}$. By @prop:stch-order, part 2, $(\beta \mathbb{Q}, \iota) \ge (\beta \mathbb{R}, j)$, and the two are not equivalent, since $(\beta \mathbb{R}, j)$ is not a Stone-Čech compactification of $\mathbb{Q}$.
:::

::: solution exr:stch-wallman-n
In a discrete space each set is closed. So a closed filter is a filter, a closed ultrafilter is an ultrafilter, $w \mathbb{N}$ is the set $\beta \mathbb{N}$ of the ultrafilters, and $F^w = \{ p : F \in p \} = \hat{F}$. Also $\iota(n) = \{ F : n \in F \}$ is the principal ultrafilter of $n$. The closed sets of $w \mathbb{N}$ are the intersections of sets $\hat{F}$. As in the solution of @exr:stch-discrete-z, these are exactly the closed sets of the topology of @thm:tych-beta-n, since the complement of $\hat{F}$ is $(\mathbb{N} \setminus F)^{\wedge}$.
:::

::: solution exr:stch-countable-discrete
1. Since $P_n$ is infinite, $P_n$ and the cofinite sets have the finite intersection property. So they lie in an ultrafilter (@thm:club-ultrafilter-exists), which is free and contains $P_n$. Thus $\hat{P}_n \cap \mathbb{N}^*$ is not empty. The sets $\hat{P}_n$ are disjoint, since an ultrafilter contains no two disjoint sets, so the points $d_n$ are distinct. Each $\hat{P}_n$ is open and meets $D$ only in $d_n$, so $D$ is discrete.

2. Since $d_n$ is isolated in $D$ and the sets $\hat{A}$ form a base, there is $A_n \subseteq \mathbb{N}$ with $\hat{A}_n \cap D = \{ d_n \}$: so $A_n \in d_n$, and $A_n \notin d_m$ for $m \ne n$. Put $B_n = A_n \setminus (A_1 \cup \dots \cup A_{n-1})$. For $k < n$ we have $A_k \notin d_n$, so $\mathbb{N} \setminus A_k \in d_n$, and $B_n \in d_n$. For $k < n$ the set $B_n$ misses $A_k \supseteq B_k$, so the sets $B_n$ are disjoint.

Let $g \colon D \to [a, b]$ be a function; it is continuous, since $D$ is discrete. Define $h \colon \mathbb{N} \to [a, b]$ by $h(m) = g(d_n)$ for $m \in B_n$, and $h(m) = a$ when $m$ is in no $B_n$. Let $\bar{h} \colon \beta \mathbb{N} \to [a, b]$ be its continuous extension (@thm:tych-beta-n). Each basic neighbourhood $\hat{C}$ of $d_n$ has $C \cap B_n \in d_n$, so $C \cap B_n$ is not empty, and $\hat{C}$ contains a point of $B_n$. So $d_n$ is in the closure of $B_n$. The closed set $\bar{h}^{-1}(g(d_n))$ contains $B_n$, so it contains $d_n$: $\bar{h}(d_n) = g(d_n)$. Thus $\bar{h}$ restricted to $\overline{D}$ extends $g$, and $D$ is C*-embedded in $\overline{D}$.

The set $\overline{D}$ is closed in $\beta \mathbb{N}$, so it is compact and Hausdorff. The map $e(n) = d_n$ is a bijection of the discrete space $\mathbb{N}$ onto the discrete space $D$, so it is an embedding, and its image is dense in $\overline{D}$. By @prop:stch-c-star-criterion, $(\overline{D}, e)$ is a Stone-Čech compactification of $\mathbb{N}$.

3. By @thm:tych-stone-cech, $\overline{D}$ is homeomorphic to $\beta \mathbb{N}$. As $\mathbb{N}^*$ is closed (@thm:stch-beta-n-size, part 3) and contains $D$, it contains $\overline{D}$.
:::

::: solution exr:stch-independent-kappa
Let $[\kappa]^n$ be the set of the subsets of $\kappa$ with $n$ elements. Each one is the set of values of a map $n \to \kappa$, so $\lvert [\kappa]^n \rvert \le \kappa^n = \kappa$ for $n \ge 1$, by Hessenberg's theorem $\kappa \cdot \kappa = \kappa$ (@thm:crd-hessenberg) and induction. By the union bound (@thm:crd-union-bound) the set of finite subsets has at most $\aleph_0 \cdot \kappa = \kappa$ elements, and the singletons show that it has at least $\kappa$.

Let $P_\kappa$ be the set of the pairs $(F, \mathcal{A})$ with $F$ a finite subset of $\kappa$ and $\mathcal{A}$ a family of subsets of $F$. For each $F$ there are finitely many $\mathcal{A}$, so $\lvert P_\kappa \rvert = \kappa$. For $A \subseteq \kappa$ put $X_A = \{ (F, \mathcal{A}) \in P_\kappa : A \cap F \in \mathcal{A} \}$. The proof of @thm:stch-beta-n-size, part 1, works word for word. For distinct $A_1, \dots, A_n, B_1, \dots, B_m$ choose a finite set $F_0$ with a point of each symmetric difference. For each finite $F \supseteq F_0$ the pair $(F, \{ A_1 \cap F, \dots, A_n \cap F \})$ lies in each $X_{A_i}$ and in no $X_{B_j}$, and there are infinitely many such $F$. So the $2^\kappa$ sets $X_A$ are distinct and form an independent family on $P_\kappa$, and a bijection moves it to $\kappa$.

For each $\varphi \colon \mathcal{P}(\kappa) \to \{ 0, 1 \}$, the sets $X_A$ with $\varphi(A) = 1$ and $P_\kappa \setminus X_A$ with $\varphi(A) = 0$ have the finite intersection property, so they lie in an ultrafilter $u_\varphi$ (@thm:club-ultrafilter-exists). Different maps give different ultrafilters, as in part 2 of the theorem. So there are at least $2^{2^\kappa}$ ultrafilters. Each ultrafilter is a subset of $\mathcal{P}(\kappa)$, so there are at most $2^{2^\kappa}$, and the Schröder-Bernstein theorem gives equality.
:::

::: solution exr:stch-first-countable
Suppose that $V_1, V_2, \dots$ form a base of neighbourhoods at $p \in \mathbb{N}^*$. Each $V_n$ contains a basic set $\hat{C}_n$ with $C_n \in p$. Put $A_n = C_1 \cap \dots \cap C_n$. Then $A_n \in p$ and $\hat{A}_n \subseteq V_n$, so the decreasing sets $\hat{A}_n$ also form a base at $p$. Each $A_n$ is infinite, since $p$ is free. Choose numbers $a_1 < a_2 < \cdots$ with $a_n \in A_n$. For each $k$ and each $n \ge k$ we have $a_n \in A_n \subseteq A_k$, so $a_n \in \hat{A}_k$. Thus the sequence $(a_n)$ converges to $p$. It is not eventually constant, which contradicts @prop:stch-no-sequences.

At a point $n \in \mathbb{N}$ the set $\{ n \}$ is open, so $\beta \mathbb{N}$ is first countable exactly at the points of $\mathbb{N}$.
:::

::: solution exr:stch-patterns-compute
1. `Pairs(n)` gives $2, 6, 26, 318$ pairs for $n = 0, 1, 2, 3$. A set $F$ with $k$ elements has $2^k$ subsets and $2^{2^k}$ families $\mathcal{A}$, and there are $\binom{n}{k}$ such $F$. For $n = 3$ this is $2 + 3 \cdot 4 + 3 \cdot 16 + 256 = 318$.
2. The program finds $2, 4, 16, 256$ patterns, which is $2^{2^n}$, the most that $2^n$ sets allow. A pattern is given by the family $\mathcal{A}$ of the sets $A$ whose answer is "yes". The pair $(\{ 0, \dots, n - 1 \}, \mathcal{A})$ realizes it, since $A \cap F = A$ for these $A$.
3. `Witness` returns $F_0 = \{ 0, 1 \}$ and $\mathcal{A} = \{ \{ 0 \}, \{ 1 \} \}$ (in the code, `Pair{F: 3, Fam: 6}`), with `ok` true. By hand: the least points of the symmetric differences $A \triangle B = \{ 0, 1 \}$, $A \triangle C = \{ 1 \}$ and $B \triangle C = \{ 0 \}$ are $0, 1, 0$. The traces of $A$ and $B$ on $F_0$ are $\{ 0 \}$ and $\{ 1 \}$, which are in $\mathcal{A}$, and the trace $\{ 0, 1 \}$ of $C$ is not.
4. Let $Y_1, \dots, Y_m$ be independent on a finite set $S$. For each $\varepsilon \in \{ 0, 1 \}^m$ let $S_\varepsilon$ be the intersection of the sets $Y_i$ with $\varepsilon_i = 1$ and $S \setminus Y_i$ with $\varepsilon_i = 0$. These $2^m$ sets are not empty and are disjoint, so $\lvert S \rvert \ge 2^m$. On $S = \{ 0, \dots, 2^m - 1 \}$ the sets $Y_i = \{ s : \text{bit } i \text{ of } s \text{ is } 1 \}$ are independent, and each $S_\varepsilon$ is one point. So $2^m$ is the least size. For $n = 3$ we have $m = 8$ and the least size is $256$. The $256$ pairs with $F = \{ 0, 1, 2 \}$ already realize all patterns, by part 2, and the other $62$ pairs add none.
:::

::: solution exr:stch-two-components
Let $P = [1, \infty)$ and $N = (-\infty, -1]$. The closure of a finite union is the union of the closures, and $[-1, 1]$ is compact, so closed in $\beta \mathbb{R}$. So $\beta \mathbb{R} = \overline{N} \cup [-1, 1] \cup \overline{P}$. Also $\overline{P} \cap \mathbb{R}$ is the closure of $P$ in $\mathbb{R}$, which is $P$, and in the same way $\overline{N} \cap \mathbb{R} = N$. So $\mathbb{R}^*$ is the union of $\overline{P} \setminus P = \overline{P} \cap \mathbb{R}^*$ and $\overline{N} \setminus N = \overline{N} \cap \mathbb{R}^*$. These two sets are closed in $\mathbb{R}^*$, and they are disjoint by @thm:stch-c-star, part 4, since $P$ and $N$ are disjoint closed sets of the normal space $\mathbb{R}$. So each is open and closed in $\mathbb{R}^*$.

By @cor:stch-closure-beta, $\overline{P}$ is a Stone-Čech compactification of $P$. The map $t \mapsto t + 1$ is a homeomorphism of $H$ onto $P$, so, as in the answer to the third question of the check of Section 3.6, $\overline{P}$ is a Stone-Čech compactification of $H$. By @thm:tych-stone-cech there is a homeomorphism of $\beta H$ onto $\overline{P}$ that maps $H$ onto $P$, so it maps $H^*$ onto $\overline{P} \setminus P$. In the same way, with $t \mapsto -1 - t$, $\overline{N} \setminus N$ is a copy of $H^*$. By @prop:stch-half-line both sets are connected and not empty.

A component that meets $\overline{P} \setminus P$ contains this connected set, and it lies in it, since the set is open and closed in $\mathbb{R}^*$. The same holds for $\overline{N} \setminus N$. So these two sets are the components.
:::

::: solution exr:stch-connected
1. If $X$ is connected, so is $\iota(X)$, and so is its closure $\beta X$ (@thm:tcon-closure). Conversely, let $X = U \cup V$ with $U, V$ disjoint, open and not empty. The indicator function $\chi$ of $U$ is continuous, since the preimage of each set is one of $\varnothing, U, V, X$. Its extension $\bar{\chi} \colon \beta X \to [0, 1]$ is continuous and takes values in $\{ 0, 1 \}$ on the dense set $\iota(X)$, so $\bar{\chi}(\beta X) \subseteq \overline{\{ 0, 1 \}} = \{ 0, 1 \}$. Both values are taken. So $\bar{\chi}^{-1}(0)$ and $\bar{\chi}^{-1}(1)$ are disjoint, closed, not empty, and cover $\beta X$, and $\beta X$ is not connected.
2. The set $e(X)$ is connected, and $K$ is its closure.
3. Let $X = (0, 1) \cup (1, 2)$ and $K = [0, 2]$ with the inclusion. Then $K$ is connected and $X$ is not. The indicator function of $(0, 1)$ is bounded and continuous on $X$, but it has no continuous extension to $K$: at $1$ it would need the values $1$ and $0$. Part 1 needs this extension, which exists in $\beta X$ and not in $K$.
:::

::: solution exr:stch-no-g-delta
Let $p \in G$. The sets $\hat{C} \cap \mathbb{N}^*$ form a base of $\mathbb{N}^*$, so there are $C_n \in p$ with $\hat{C}_n \cap \mathbb{N}^* \subseteq U_n$. Put $A_n = C_1 \cap \dots \cap C_n$. Then $A_n \in p$, $A_1 \supseteq A_2 \supseteq \cdots$, $\hat{A}_n \cap \mathbb{N}^* \subseteq U_n$, and each $A_n$ is infinite, since $p$ is free. Choose $b_1 < b_2 < \cdots$ with $b_n \in A_n$, and put $B = \{ b_1, b_2, \dots \}$. For $k \ge n$ we have $b_k \in A_k \subseteq A_n$, so $B \setminus A_n \subseteq \{ b_1, \dots, b_{n-1} \}$ is finite.

Let $q \in \hat{B} \cap \mathbb{N}^*$. It is free, so it contains $B$ minus a finite set, and so $B \cap A_n \in q$ and $A_n \in q$. Thus $\hat{B} \cap \mathbb{N}^* \subseteq \hat{A}_n \cap \mathbb{N}^* \subseteq U_n$ for each $n$, and the open set $\hat{B} \cap \mathbb{N}^*$ of $\mathbb{N}^*$ lies in $G$. Split $B$ into the infinite disjoint sets $B_1 = \{ b_2, b_4, \dots \}$ and $B_2 = \{ b_1, b_3, \dots \}$. Each $B_i$ lies in a free ultrafilter $q_i$, as in the answer to the first question of the check of Section 3.6, and $q_1 \ne q_2$, since $B_1 \cap B_2 = \varnothing$. Both are in $\hat{B} \cap \mathbb{N}^*$.

If $\{ p \}$ were a $G_\delta$ set of $\mathbb{N}^*$, then $G = \{ p \}$ would contain two points. If $\{ p \} = \bigcap_n V_n$ with $V_n$ open in $\beta \mathbb{N}$, then $\{ p \} = \bigcap_n (V_n \cap \mathbb{N}^*)$ is a $G_\delta$ set of $\mathbb{N}^*$. Both are false.
:::

::: solution exr:stch-sine-fibres
Fix $r$ and let $s = \arcsin r \in [-\frac{\pi}{2}, \frac{\pi}{2}]$. Put $t_k = s + 2 \pi (k + 1)$ for $k \in \mathbb{N}$. Then $t_k \in H$, $\sin t_k = r$, and $T = \{ t_k \}$ is closed and discrete in $H$, since each bounded interval contains finitely many $t_k$. The space $H$ is metric, so it is normal, and by @cor:stch-closure-beta $\overline{T}$ is a Stone-Čech compactification of $T$. The map $k \mapsto t_k$ is a homeomorphism of $\mathbb{N}$ onto $T$, so $\overline{T}$ is a Stone-Čech compactification of $\mathbb{N}$. By @thm:tych-stone-cech there is a homeomorphism of $\beta \mathbb{N}$ onto $\overline{T}$ that maps $\mathbb{N}$ onto $T$ and $\mathbb{N}^*$ onto $\overline{T} \setminus T$. As $T$ is closed in $H$, $\overline{T} \cap H = T$, so $\overline{T} \setminus T = \overline{T} \cap H^*$ is closed in $H^*$. The closed set $\bar{f}^{-1}(r)$ contains $T$, so it contains $\overline{T}$. Thus $\overline{T} \setminus T$ is a closed copy of $\mathbb{N}^*$ in $\bar{f}^{-1}(r) \cap H^*$.

The fibres $\bar{f}^{-1}(r) \cap H^*$, $r \in [-1, 1]$, are $\mathfrak{c}$ disjoint closed sets with union $H^*$. Each contains a copy of $\mathbb{N}^*$, so it has at least $2^{\mathfrak{c}}$ points (@thm:stch-beta-n-size), and at most $\lvert H^* \rvert = 2^{\mathfrak{c}}$ (@prop:stch-half-line).
:::

::: solution exr:stch-extend-lean
The lemma `stoneCechExtend_stoneCechUnit` says that `stoneCechExtend hg (stoneCechUnit x) = g x`. We have not run this proof.

```lean
import Mathlib

example (M : ℝ) (a : ℕ → Set.Icc (-M) M) (n : ℕ) :
    stoneCechExtend (continuous_of_discreteTopology (f := a)) (stoneCechUnit n) = a n :=
  stoneCechExtend_stoneCechUnit _ n
```
:::
