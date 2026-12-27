---
title: Examples and operations
---

We now have a test, and we use it to build many domains of holomorphy from a few.

::: definition def:dhol-polyhedron (Analytic polyhedron) {lean="none: not in Mathlib"}
Let $\Omega \subseteq \mathbb{C}^n$ be open and $f_1, \ldots, f_m \in \mathcal{O}(\Omega)$. An **analytic polyhedron** in $\Omega$ is an open set $P$ that is a union of components of
$$ N = \{ z \in \Omega : \lvert f_j(z) \rvert < 1 \text{ for } j = 1, \ldots, m \} $$ {#eq:dhol-polyhedron}
and whose closure is a compact subset of $\Omega$.
:::

Polydiscs are the first example, with $f_j = \frac{z_j - a_j}{r_j}$. In @fig:dhol-polyhedron the functions are $\frac{z}{1.4}$ and $\frac{z^2 - 1}{1.2}$ on $\mathbb{C}$.

::: figure fig:dhol-polyhedron {fig=n15-dhol-polyhedron width=0.95 panels=2}
Left: the plane set $\lvert z^2 - 1 \rvert < 1.2$ and $\lvert z \rvert < 1.4$ is an analytic polyhedron. Its boundary has arcs of two curves, one for each function. Right: for the bound 0.9 in place of 1.2 the set has two components. Each component is an analytic polyhedron too.
:::

::: proposition prop:dhol-operations (Operations) {lean="none: not in Mathlib"}
1. Each convex open set is a domain of holomorphy.
2. Let $\Omega_\alpha$ be domains of holomorphy in $\mathbb{C}^n$. Then the interior of $\bigcap_\alpha \Omega_\alpha$ is one. In particular the intersection of finitely many domains of holomorphy is one.
3. An open set is a domain of holomorphy if and only if each of its components is.
4. Let $\Omega \subseteq \mathbb{C}^n$ and $D \subseteq \mathbb{C}^m$ be domains of holomorphy and let $F \colon \Omega \to \mathbb{C}^m$ be holomorphic. Then $F^{-1}(D)$ is a domain of holomorphy.
5. If $\Omega$ is a domain of holomorphy and $F \colon \Omega \to \Omega'$ is biholomorphic, then $\Omega'$ is a domain of holomorphy.
6. Each analytic polyhedron $P$ in an open set $\Omega$ is a domain of holomorphy. The set $\Omega$ itself need not be one.
:::

::: proof
By @thm:dhol-cartan-thullen we may use the hulls. Let $K$ be a nonempty compact subset of the set in question.

*Part 1.* Let $\Omega$ be convex. There is $\varepsilon > 0$ such that $B(z, \varepsilon) \subseteq \Omega$ for all $z \in K$. Let $C_\varepsilon$ be the set of all $z$ with $B(z, \varepsilon) \subseteq \Omega$. It is convex, because each point of $B((1-t)z + tw, \varepsilon)$ is $(1-t)z' + tw'$ with $z' \in B(z, \varepsilon)$ and $w' \in B(w, \varepsilon)$. It is closed: if $z_k \to z$ and $\zeta \in B(z, \varepsilon)$, then $\zeta \in B(z_k, \varepsilon)$ for large $k$. So $C_\varepsilon$ contains the closed convex hull $A$ of $K$. The set $A$ is closed, bounded and contained in $C_\varepsilon \subseteq \Omega$. By @prop:dhol-hull $\hat K_\Omega \subseteq A$ is compact.

*Part 2.* Let $\Omega$ be the interior of the intersection, let $\delta_\Omega$ and $\delta_\alpha$ be the functions $\delta_r$ of $\Omega$ and $\Omega_\alpha$ for $r = (1, \ldots, 1)$, and let $z \in \Omega$. An open polydisc lies in $\Omega$ exactly if it lies in all $\Omega_\alpha$, so $\delta_\Omega(z) = \inf_\alpha \delta_\alpha(z)$. The functions in $\mathcal{O}(\Omega_\alpha)$ restrict to $\Omega$. So $\hat K_\Omega$ lies in the hull of $K$ in $\Omega_\alpha$. By @cor:dhol-radius $\delta_\alpha \ge \delta_\alpha(K) \ge \delta_\Omega(K)$ on $\hat K_\Omega$ for all $\alpha$. Take the infimum. This gives $\delta_\Omega(\hat K_\Omega) \ge \delta_\Omega(K)$. As we said after the theorem, this inequality for one $r$ is enough.

*Part 3.* Here the definition is more direct. Let all components of $\Omega$ be domains of holomorphy, and suppose that there are $V$ and $W$ to which all functions on $\Omega$ extend. Take $C$ from @lem:dhol-boundary. It lies in one component $\Omega'$ of $\Omega$. A function on $\Omega'$ becomes a function on $\Omega$ if we put it to 0 elsewhere. So $V$ and $C$ show that $\Omega'$ is not a domain of holomorphy, a contradiction. Conversely let $\Omega'$ be a component of $\Omega$ to which $V$ and $W$ belong as in @def:dhol-domain, such that all functions on $\Omega'$ extend. If $V \subseteq \Omega$, then the connected set $V$ would lie in $\Omega'$, because it meets $\Omega'$. So $V \not\subseteq \Omega$, and all functions on $\Omega$ extend. Then $\Omega$ is not a domain of holomorphy.

*Part 4.* The set $\Omega' = F^{-1}(D)$ is open. Let $K \subset \Omega'$ be compact, and let $L$ be the hull of the compact set $F(K)$ in $D$. Let $z$ be in the hull of $K$ in $\Omega'$. For $g \in \mathcal{O}(D)$ the function $g \circ F$ is holomorphic on $\Omega'$, so $\lvert g(F(z)) \rvert \le \max_{F(K)} \lvert g \rvert$. This means that $F(z) \in L$. By restriction from $\Omega$ we have also $z \in \hat K_\Omega$. So the hull lies in $\hat K_\Omega \cap F^{-1}(L)$. Here $\hat K_\Omega$ and $L$ are compact. The intersection is closed in $\hat K_\Omega$, so it is compact, and it lies in $\Omega'$. Use part 3 of @prop:dhol-hull.

*Part 5.* Composition with $F$ is a bijection between $\mathcal{O}(\Omega')$ and $\mathcal{O}(\Omega)$. So $F$ maps the hull of $F^{-1}(K)$ onto the hull of $K$. The continuous image of a compact set is compact.

*Part 6.* On $K \subset P$ we have $\lvert f_j \rvert \le q$ for all $j$ with one number $q < 1$. So the hull of $K$ in $P$ lies in
$$ Q = \{ z \in \overline P : \lvert f_j(z) \rvert \le q \text{ for all } j \} . $$
The set $Q$ is compact, since $\overline P \subset \Omega$ is compact. We show that $Q \subseteq P$. A point $z \in Q$ belongs to the set $N$ of @eq:dhol-polyhedron. The component of $N$ that contains $z$ is a neighborhood of $z$, and $z \in \overline P$, so this component meets $P$. Since $P$ is a union of components, it contains the whole component. So $z \in P$.
:::

Part 4 gives many sets at once. If $\Omega$ is a domain of holomorphy and $f, f_1, \ldots, f_m \in \mathcal{O}(\Omega)$, then the sets
$$ \{ z \in \Omega : \lvert f_j(z) \rvert < 1 \text{ for all } j \} , \qquad \{ z \in \Omega : f(z) \ne 0 \} $$ {#eq:dhol-by-functions}
are domains of holomorphy, with $D = \Delta^m$ and $D = \mathbb{C} \setminus \{0\}$. The complement of the zeros of one function is always good. The complement of a point in $\mathbb{C}^2$ is not.

Analytic polyhedra are not special examples only. Each domain of holomorphy is filled by them.

::: corollary cor:dhol-polyhedra (Polyhedra around a hull) {lean="none: not in Mathlib"}
Let $\Omega \subseteq \mathbb{C}^n$ be open, let $K \subset \Omega$ be compact with $\hat K_\Omega = K$, and let $U \subseteq \Omega$ be open with $K \subseteq U$. Then there is an analytic polyhedron $P$ in $\Omega$ with $K \subseteq P \subseteq U$. In particular each compact subset of a domain of holomorphy $\Omega$ lies in an analytic polyhedron in $\Omega$.
:::

::: proof
For $K = \emptyset$ take $P = \emptyset$, with the function $f_1 = 2$. Let $K \ne \emptyset$. We make $U$ smaller, so that $\overline U$ is a compact subset of $\Omega$. For each $p \in \partial U$ we have $p \in \Omega \setminus \hat K_\Omega$. So there is $f \in \mathcal{O}(\Omega)$ with $\lvert f \rvert < 1$ on $K$ and $\lvert f(p) \rvert > 1$. This inequality stays true near $p$. The set $\partial U$ is compact, so finitely many functions $f_1, \ldots, f_m$ of this kind are enough: at each point of $\partial U$ one of them has an absolute value larger than 1. Let $N$ be the set @eq:dhol-polyhedron for them, and let $P = N \cap U$. The set $N$ does not meet $\partial U$. So each component of $N$ lies in $U$ or does not meet $U$, and $P$ is a union of components of $N$. We have $K \subseteq P$, and $\overline P \subseteq \overline U$ is a compact subset of $\Omega$.

The last claim is the case $U = \Omega$ with $\hat K_\Omega$ in place of $K$.
:::

## Unions and neighborhoods

Unions behave badly. The Hartogs figure @eq:dhol-figure is the union of
$$ \{ \lvert z \rvert < a , \lvert w \rvert < 1 \} \quad \text{and} \quad \{ \lvert z \rvert < 1 , b < \lvert w \rvert < 1 \} . $$
Both are products of plane sets, so they are domains of holomorphy. Their union is not. For an increasing sequence of domains of holomorphy the union is again one. This is a theorem of Behnke and Stein, and it is proved in Section 6.4.

A closed ball has small neighborhoods that are domains of holomorphy, namely larger balls. We could expect the same for the closure of each bounded domain of holomorphy. The next example shows that this is false.

::: example ex:dhol-triangle (The Hartogs triangle)
The **Hartogs triangle** is the domain
$$ T = \{ (z, w) \in \mathbb{C}^2 : \lvert z \rvert < \lvert w \rvert < 1 \} . $$ {#eq:dhol-triangle}
In the plane of $\lvert z \rvert$ and $\lvert w \rvert$ it is a triangle (@fig:dhol-triangle). The map $(z, w) \mapsto (\frac zw, w)$ is biholomorphic from $T$ to $\Delta \times (\Delta \setminus \{0\})$. Its inverse is $(u, w) \mapsto (uw, w)$. So $T$ is a domain of holomorphy by @prop:dhol-first and part 5 of @prop:dhol-operations. The function $\frac1w$ on $T$ does not extend to 0.

*Claim.* Let $f$ be holomorphic on an open set $U \supseteq \overline T$. Then there is $F \in \mathcal{O}(\Delta^2)$ with $F = f$ on $T$.

The point 0 lies in $\overline T$, so $U$ contains a bidisc $\{ \lvert z \rvert < \varepsilon, \lvert w \rvert < \varepsilon \}$ with $\varepsilon < 1$. For $\varepsilon \le c < 1$ let
$$ H_c = \{ (z, w) : \lvert z \rvert < c , \ \lvert w \rvert < 1 , \ \lvert z \rvert < \varepsilon \text{ or } \lvert w \rvert > c \} . $$
Then $H_c \subseteq U$. A point of $H_c$ with $\lvert z \rvert < \lvert w \rvert$ is in $T$. The other points of $H_c$ have $\lvert w \rvert \le \lvert z \rvert < c$. So $\lvert z \rvert < \varepsilon$ and $\lvert w \rvert < \varepsilon$, and they lie in the small bidisc. By @thm:hart-figure there is a function $F_c$, holomorphic for $\lvert z \rvert < c$ and $\lvert w \rvert < 1$, with $F_c = f$ on $H_c$. The set $T_c = \{ (z, w) \in T : \lvert z \rvert < c \}$ is connected: from each of its points $(z, w)$ a segment leads to $(0, w)$, and the points $(0, w)$ with $0 < \lvert w \rvert < 1$ form a connected set. So $F_c = f$ on $T_c$ by @thm:hsev-identity. For $c < c'$ the functions $F_c$ and $F_{c'}$ agree on $T_c$, and so where both are defined. Together they give $F$ on $\Delta^2$.

It follows that each domain of holomorphy $U \supseteq \overline T$ contains $\Delta^2$: otherwise $V = \Delta^2$ and $W = T$ contradict @def:dhol-domain. So no domain of holomorphy lies between $\overline T$ and a small neighborhood of $\overline T$.
:::

::: figure fig:dhol-triangle {fig=n15-dhol-triangle width=0.95 panels=2}
Left: the Hartogs triangle in the plane of $\lvert z \rvert$ and $\lvert w \rvert$. Right: a neighborhood of its closure contains a small bidisc with center 0, and so the darker Hartogs figure $H_c$, here with $\varepsilon = 0.25$ and $c = 0.6$. The function extends to the bidisc $\lvert z \rvert < c$, $\lvert w \rvert < 1$.
:::

::: check chk:dhol-examples
1. Show with @eq:dhol-by-functions that $\{ (z, w) : \lvert z \rvert < 1, \lvert zw - 1 \rvert < 1 \}$ is a domain of holomorphy.
2. Is $\{ (z, w) : zw \ne 1 \}$ a domain of holomorphy? What about $\{ (z, w) : (z, w) \ne (1, 1) \}$?
3. In part 6 of @prop:dhol-operations we need $\overline P \subset \Omega$. Let $\Omega = \Delta^2 \setminus \{0\}$, $f_1 = z$ and $f_2 = w$. What is $N$, and is $N$ an analytic polyhedron in $\Omega$?
:::
