---
title: Cofibrations and the Puppe sequence
---

A fibration lifts homotopies of maps into its base. The dual notion extends homotopies of maps out of a subspace. Section 2.5 turned each map into a fibration with a space of paths. This section turns each map into a cofibration with the mapping cylinder of G5. Then it builds, from a based map $f \colon A \to B$, a sequence of spaces that goes to the right, $A \to B \to C_f \to \Sigma A \to \Sigma B \to \cdots$. Based maps out of this sequence into a fixed space give an exact sequence of pointed sets, and of groups from the fourth term on.

## Cofibrations

::: definition def:fibr-cofibration (Cofibration) {lean="none: Mathlib has no cofibrations of topological spaces"}
A map $i \colon A \to X$ is a **cofibration** when it has the homotopy extension property for all spaces. That is, for each space $Z$, each map $F_0 \colon X \to Z$ and each homotopy $h \colon A \times I \to Z$ with $h(a, 0) = F_0(i(a))$, there is a homotopy $F \colon X \times I \to Z$ with $F(x, 0) = F_0(x)$ and $F(i(a), t) = h(a, t)$.
:::

For the inclusion of a subspace $A \subseteq X$ this is the homotopy extension property of the pair $(X, A)$ in @def:htpy-hep. So the inclusion of a subcomplex $A$ of a CW complex $X$ is a cofibration, by @thm:cw-hep. Compare the two definitions. A fibration $E \to B$ must lift homotopies from all spaces into $B$. A cofibration $A \to X$ must extend homotopies from $A$ into all spaces.

G5 turned each map into the inclusion of a subspace, up to homotopy equivalence. Let $f \colon X \to Y$ be a map and $M_f$ its [[mapping-cylinder|mapping cylinder]] (@def:htpy-mapping-cylinder). It is $X \times I$ with the top $X \times \{ 1 \}$ glued to $Y$ by $f$, and we write $[x, s]$ for the point of $(x, s)$. The map $j(x) = [x, 0]$ puts $X$ in $M_f$ as the bottom. The retraction $r([x, s]) = f(x)$, $r(y) = y$, is a homotopy equivalence by @thm:htpy-mapping-cylinder, and $f = r \circ j$. The next proposition says that $j$ is a cofibration. So each map is a cofibration followed by a homotopy equivalence, as each map is a homotopy equivalence followed by a fibration in @thm:fibr-replacement.

::: proposition prop:fibr-cylinder-cofibration (The mapping cylinder gives a cofibration) {lean="none: Mathlib has no mapping cylinder"}
Let $f \colon X \to Y$ be a map. Then the map $j \colon X \to M_f$, $j(x) = [x, 0]$, is a cofibration.
:::

::: proof
First we need a map of the square. Let $r_0 \colon I \times I \to I \times 0 \cup 0 \times I$ be the projection from the point $(2, 2)$:
$$ r_0(s, u) = \begin{cases} \bigl( 2 - \frac{2 (2 - s)}{2 - u} , 0 \bigr) & \text{if } s \ge u , \\ \bigl( 0 , 2 - \frac{2 (2 - u)}{2 - s} \bigr) & \text{if } u \ge s . \end{cases} $$
Both lines give $(0, 0)$ when $s = u$, so $r_0$ is continuous. For $s \ge u$ the first coordinate lies between $0$ and $2 - (2 - s) = s$, and the same holds for the second line. The map $r_0$ fixes each point of $I \times 0$ and of $0 \times I$. Let $\rho = r_0 \circ \sigma$ with $\sigma(s, u) = (s, (1 - s) u)$. Then $\rho$ is a retraction of $I \times I$ onto $I \times 0 \cup 0 \times I$, and $\rho(1, u) = r_0(1, 0) = (1, 0)$ for all $u$.

Define $R \colon M_f \times I \to M_f \times 0 \cup j(X) \times I$ by
$$ R([x, s], u) = ([x, \rho_1(s, u)], \rho_2(s, u)) , \qquad R(y, u) = (y, 0) , $$
where $\rho = (\rho_1, \rho_2)$. At $s = 1$ the first rule gives $([x, 1], 0) = (f(x), 0)$, which is the value of the second rule at $y = f(x)$. The space $M_f \times I$ is a quotient of $(X \times I \sqcup Y) \times I$ by @lem:htpy-quotient-product, so $R$ is continuous. Since $\rho$ takes values in $I \times 0 \cup 0 \times I$, the map $R$ takes values in $M_f \times 0 \cup j(X) \times I$, and it fixes each point of this set.

Now let $F_0 \colon M_f \to Z$ be a map and $h \colon X \times I \to Z$ a homotopy with $h(x, 0) = F_0(j(x))$. The map $j$ is a homeomorphism onto $j(X)$, since the quotient map is one to one on the open saturated set $X \times [0, 1)$. So $h$ gives a map on $j(X) \times I$. It agrees with $F_0$ on $j(X) \times 0$, and both $M_f \times 0$ and $j(X) \times I$ are closed. So $F_0$ and $h$ together give a map $G$ on the union by @thm:tmap-pasting. Then $F = G \circ R$ is the homotopy that the definition asks for.
:::

## The mapping cone

From now on all spaces have base points, and maps and homotopies keep them. We write $[X, Z]_*$ for the set of based homotopy classes of based maps $X \to Z$, as in Section 1.2. It is a pointed set, with the class of the constant map as its base point.

Let $A$ be a space with the base point $a_0$. The reduced cone $C A$ is the quotient of $I \times A$ that collapses $1 \times A \cup I \times a_0$ to one point, the base point. We write $[s, a]$ for the image of $(s, a)$, with the cone coordinate first as in @def:hhgp-reduced-suspension. The map $a \mapsto [0, a]$ puts $A$ in $C A$ as its base. The cone is contractible, by the based homotopy $[s, a] \mapsto [(1 - u) s + u, a]$, which is well defined by @cor:htpy-quotient-homotopy.

::: definition def:fibr-mapping-cone (Mapping cone) {lean="none: Mathlib has no mapping cone of topological spaces"}
Let $f \colon A \to B$ be a based map. The **mapping cone** $C_f = B \cup_f C A$ is the quotient of $B \sqcup C A$ by the rule $[0, a] \sim f(a)$ for $a \in A$. Its base point is the image of $b_0$, which is also the apex of the cone. We write $i \colon B \to C_f$ for the inclusion and $q \colon C_f \to \Sigma A$ for the map with $q(b) = *$ and $q([s, a]) = s \wedge a$.
:::

The map $q$ is well defined: it sends both $[0, a]$ and $f(a)$ to the base point. It collapses $B$ to a point, and $C_f / B$ is $\Sigma A$. The unreduced mapping cone, with the unreduced cone of G5, is the quotient $M_f / j(A)$. Collapse the segment over $a_0$ as well and use $1 - s$ as the cone coordinate, and you get $C_f$. The space $C_f$ is a quotient of $B \sqcup I \times A$, and it is a composite of quotient maps. So a map or a homotopy on $C_f$ is continuous when it is continuous on $B$ and on $I \times A$, by @cor:htpy-quotient-homotopy.

The map $i \circ f$ is null-homotopic, by the based homotopy $(a, u) \mapsto [u, a]$. At $u = 0$ it is $[0, a] = i(f(a))$, and at $u = 1$ it is the apex. The next lemma says that a map out of $C_f$ is a map out of $B$ together with a null-homotopy of its composite with $f$.

::: lemma lem:fibr-cone-exact (Maps out of a mapping cone) {lean="none: Mathlib has no mapping cone of topological spaces"}
Let $f \colon A \to B$ be a based map and $Z$ a based space. Then the sequence of pointed sets
$$ [C_f, Z]_* \xrightarrow{i^*} [B, Z]_* \xrightarrow{f^*} [A, Z]_* $$
is exact. That is, a class $[g] \in [B, Z]_*$ lies in the image of $i^*$ if and only if $g \circ f$ is null-homotopic by a based homotopy.
:::

::: proof
If $g = k \circ i$, then $g \circ f = k \circ (i \circ f)$, and $i \circ f$ is null-homotopic. Conversely, let $H \colon A \times I \to Z$ be a based homotopy from $g \circ f$ to the constant map. Define $k \colon C_f \to Z$ by $k(b) = g(b)$ and $k([s, a]) = H(a, s)$. At $s = 0$ we get $H(a, 0) = g(f(a))$, which matches the rule $[0, a] \sim f(a)$. At $s = 1$ and at $a = a_0$ we get the base point of $Z$. So $k$ is a well defined based map, and $k \circ i = g$.
:::

## Suspensions and the sign

Let $X$ be a based space. The reflection $\nu \colon \Sigma X \to \Sigma X$, $\nu(t \wedge x) = (1 - t) \wedge x$, reverses the suspension coordinate. For a based map $g \colon X \to Y$ we write
$$ - \Sigma g = \Sigma g \circ \nu , \qquad (- \Sigma g)(t \wedge x) = (1 - t) \wedge g(x) . $$ {#eq:fibr-minus-suspension}
Since $\nu \circ \Sigma g = \Sigma g \circ \nu$, we have $- \Sigma (g \circ g') = \Sigma g \circ (- \Sigma g') = (- \Sigma g) \circ \Sigma g'$. A based homotopy $g_u$ gives the based homotopy $\Sigma g_u$, by @cor:htpy-quotient-homotopy. So $\Sigma$ and $- \Sigma$ carry homotopic maps to homotopic maps, and based homotopy equivalences to based homotopy equivalences.

::: proposition prop:fibr-suspension-group (Maps out of a suspension form a group) {lean="none: Mathlib has no reduced suspension of a topological space"}
Let $X$ and $Z$ be based spaces. For based maps $f, g \colon \Sigma X \to Z$ let
$$ (f + g)(t \wedge x) = \begin{cases} f(2 t \wedge x) & \text{if } t \le \frac12 , \\ g((2 t - 1) \wedge x) & \text{if } t \ge \frac12 . \end{cases} $$ {#eq:fibr-suspension-sum}

1. This sum makes $[\Sigma X, Z]_*$ a group. The identity is the class of the constant map, and the inverse of $[f]$ is $[f \circ \nu]$.
2. For based maps $a \colon X' \to X$ and $b \colon Z \to Z'$, the maps $(\Sigma a)^*$ and $b_*$ are homomorphisms.
3. The group $[\Sigma^2 X, Z]_*$ is abelian.
:::

::: proof
1. The two lines agree at $t = \frac12$, where both give the base point. So $f + g$ is a based map by @thm:tmap-pasting and @thm:spq-quotient-universal. For each $x$, the map $t \mapsto f(t \wedge x)$ is a loop, and $f + g$ is the product of the two loops at each $x$. The homotopies in the proof of @prop:fgrp-path-laws are formulas in the path coordinate and the time. Apply the same formulas for each $x$. The result is continuous on $I \times X \times I$ and constant on the collapsed set at each time, so it is a based homotopy on $\Sigma X$ by @cor:htpy-quotient-homotopy. This gives the associative law, the identity and the inverse $f \circ \nu$, since $f(\nu(t \wedge x))$ is the reverse loop. Homotopies of $f$ and $g$ give a homotopy of $f + g$ in the same way, so the sum is well defined on classes.
2. From the formula, $(f + g) \circ \Sigma a = f \circ \Sigma a + g \circ \Sigma a$ and $b \circ (f + g) = b \circ f + b \circ g$, as maps.
3. The space $\Sigma^2 X = \Sigma(\Sigma X)$ is a quotient of $I \times I \times X$, by @lem:htpy-quotient-product, with the points $t_1 \wedge t_2 \wedge x$. The sum of part 1 uses $t_1$. The same formula in $t_2$ gives a second sum, with the same identity, and the interchange law holds for the two sums as maps. The argument of part 2 of @prop:hhgp-abelian then shows that the two sums agree and are commutative.
:::

::: lemma lem:fibr-two-flips (Two reflections) {lean="none: Mathlib has no reduced suspension of a topological space"}
Let $X$ be a based space. On $\Sigma^2 X$ the map $t_1 \wedge t_2 \wedge x \mapsto (1 - t_1) \wedge (1 - t_2) \wedge x$ is homotopic to the identity by a based homotopy. So the reflection of $t_2$ is homotopic to $\nu$, the reflection of $t_1$.
:::

::: proof
Let $c = (\frac12, \frac12)$ and $h \colon I \times I \to D^2$, $h(v) = \frac{|v - c|_\infty}{|v - c|} \cdot 2 (v - c)$ for $v \ne c$, $h(c) = 0$. Here $|w|_\infty = \max(|w_1|, |w_2|)$. This map is a homeomorphism that sends the boundary of the square onto the circle, and $h(2c - v) = - h(v)$. Let $\theta_u$ be the rotation of $D^2$ by the angle $\pi u$, and $R_u = h^{-1} \circ \theta_u \circ h$. Then $R_u$ maps the boundary of the square onto itself, $R_0 = \mathrm{id}$, and $R_1(v) = 2c - v$. So $(t_1 \wedge t_2 \wedge x, u) \mapsto R_u(t_1, t_2) \wedge x$ is a based homotopy from the identity to the map of the lemma. For the second claim, compose the map of the lemma with $\nu$.
:::

So on $[\Sigma^2 X, Z]_*$ the reflection of either coordinate acts as the inverse of the group. It follows that $- \Sigma (- \Sigma g) \simeq \Sigma^2 g$ for each based map $g$.

## The Puppe sequence

Let $f \colon A \to B$ be a based map. Attach a cone on $B$ to $C_f$ along $i$. The result is the mapping cone $C_i = C_f \cup_i C B$ of $i$. It contains the cone $C A$ and the cone $C B$, glued along $B$ by $f$. Let $i' \colon C_f \to C_i$ be the inclusion and $q_i \colon C_i \to \Sigma B$ the map of @def:fibr-mapping-cone for $i$. Let $\psi \colon C_i \to \Sigma A$ be the map that is $q$ on $C_f$ and sends $C B$ to the base point.

::: lemma lem:fibr-cone-inclusion (The cone of the inclusion) {lean="none: Mathlib has no mapping cone of topological spaces"}
Let $f \colon A \to B$ be a based map. Then $\psi \colon C_i \to \Sigma A$ is a based homotopy equivalence, $\psi \circ i' = q$, and $q_i \simeq (- \Sigma f) \circ \psi$.
:::

::: proof
The space $C_i$ is a quotient of $B \sqcup I \times A \sqcup I \times B$, with the points $b$, $[s, a] \in C A$ and $[s, b] \in C B$. The rules are $[0, a] \sim f(a)$ and $[0, b] \sim b$. As for $C_f$, maps and homotopies on $C_i$ are continuous when they are continuous on the three pieces. The equation $\psi \circ i' = q$ holds by the definition, and $\psi$ is well defined since $q(b)$ is the base point.

Define $\varphi \colon \Sigma A \to C_i$ by
$$ \varphi(s \wedge a) = \begin{cases} [1 - 2 s, f(a)] \in C B & \text{if } s \le \frac12 , \\ [2 s - 1, a] \in C A & \text{if } s \ge \frac12 . \end{cases} $$
At $s = \frac12$ the two lines give $[0, f(a)] \in C B$ and $[0, a] \in C A$, and both are the point $f(a)$ of $B$. At $s = 0$, $s = 1$ and $a = a_0$ the value is an apex, which is the base point. So $\varphi$ is a based map.

The composite $\psi \varphi$ sends $s \wedge a$ to the base point for $s \le \frac12$ and to $(2s - 1) \wedge a$ for $s \ge \frac12$. So $\psi \varphi(s \wedge a) = \lambda(s) \wedge a$, with $\lambda(s) = \max(0, 2s - 1)$. The maps $\lambda_u(s) = (1 - u) \lambda(s) + u s$ fix $0$ and $1$, so $(s \wedge a, u) \mapsto \lambda_u(s) \wedge a$ is a based homotopy from $\psi \varphi$ to the identity.

For $\varphi \psi$, define $H_u$ on the three pieces of $C_i$ by
$$ H_u(b) = [u, b] \in C B , \qquad H_u([s, b]) = [(1 - u) s + u, b] \in C B , $$
$$ H_u([s, a]) = \begin{cases} [u - 2 s, f(a)] \in C B & \text{if } 2 s \le u , \\ \bigl[ \frac{s - u/2}{1 - u/2}, a \bigr] \in C A & \text{if } 2 s \ge u . \end{cases} $$
The rules agree where the pieces meet. At $[0, b] \sim b$ both give $[u, b]$. At $[0, a] \sim f(a)$ both give $[u, f(a)]$. At $2s = u$ the two lines give $[0, f(a)] \sim [0, a]$. The apexes and the segments over the base points go to the base point. At $u = 0$ each rule is the identity. At $u = 1$ the points of $C B$ and of $B$ go to the apex of $C B$, and $[s, a]$ goes to $\varphi(s \wedge a)$. This is $\varphi \psi$. So $\varphi \psi \simeq \mathrm{id}$, and $\psi$ is a based homotopy equivalence with the inverse $\varphi$.

Last, $q_i$ collapses $C_f$ and sends $[s, b] \in C B$ to $s \wedge b$. So $q_i \varphi(s \wedge a) = \mu(s) \wedge f(a)$, with $\mu(s) = \max(0, 1 - 2s)$. The maps $(1 - u) \mu(s) + u (1 - s)$ send $0$ to $1$ and $1$ to $0$, so they give a based homotopy from $q_i \varphi$ to $- \Sigma f$. Then $q_i \simeq q_i \varphi \psi \simeq (- \Sigma f) \circ \psi$.
:::

@fig:fibr-puppe shows the spaces of the lemma. In $C_i$ the cone $C B$ is contractible, and collapsing it leaves $C A$ with its base collapsed, which is $\Sigma A$. The sign comes from the direction of the two cones. In $\varphi$ the suspension coordinate runs down $C B$ and then up $C A$, and $q_i$ sees only the part in $C B$.

::: figure fig:fibr-puppe {fig=g10-fibr-puppe width=0.95}
Left, the mapping cone $C_f$: the space $B$ with the cone $C A$ attached along $f$. Middle, the mapping cone $C_i$ of the inclusion $i \colon B \to C_f$, with a second cone $C B$ on $B$. Right, the suspension $\Sigma A$, which is $C_i$ with the cone $C B$ collapsed to a point. The arrow along the middle picture is the path $s \mapsto \varphi(s \wedge a)$: it runs down $C B$ from its apex to $f(a)$, then up $C A$ to the other apex.
:::

Now repeat the construction. Let $X_0 = A$, $X_1 = B$, $X_2 = C_f$ and $X_{k + 3} = \Sigma X_k$ for $k \ge 0$. Let $g_1 = f$, $g_2 = i$, $g_3 = q$ and $g_{k + 3} = - \Sigma g_k$. Then $g_k \colon X_{k - 1} \to X_k$ for $k \ge 1$. The sequence
$$ A \xrightarrow{f} B \xrightarrow{i} C_f \xrightarrow{q} \Sigma A \xrightarrow{- \Sigma f} \Sigma B \xrightarrow{- \Sigma i} \Sigma C_f \xrightarrow{- \Sigma q} \Sigma^2 A \to \cdots $$ {#eq:fibr-puppe}
is the **Puppe sequence** of $f$. After @lem:fibr-two-flips, the map $g_7 = - \Sigma (- \Sigma f)$ is homotopic to $\Sigma^2 f$.

::: theorem thm:fibr-puppe (The Puppe sequence) {lean="none: Mathlib has no mapping cone of topological spaces"}
Let $f \colon A \to B$ be a based map. Define spaces $Y_k$ and maps $e_k \colon Y_{k - 1} \to Y_k$ by $Y_0 = A$, $Y_1 = B$, $e_1 = f$, and for $k \ge 1$ by $Y_{k + 1} = C_{e_k}$, with $e_{k + 1}$ the inclusion of $Y_k$ in $C_{e_k}$. Then there are based homotopy equivalences $v_k \colon Y_k \to X_k$ for $k \ge 0$ with these properties.

1. $Y_2 = C_f$, and $v_0$, $v_1$ and $v_2$ are identity maps.
2. For each $k \ge 1$, $g_k \circ v_{k - 1} \simeq v_k \circ e_k$ by a based homotopy.

So each term of the Puppe sequence is homotopy equivalent to the mapping cone of the map before it. The equivalences carry the maps to the maps up to homotopy. The map after $q$ is $- \Sigma f$.
:::

*Plan of the proof.* The sequence $(Y_k)$ takes the cone of an inclusion again and again. @lem:fibr-cone-inclusion compares the cone of the inclusion after each map with the suspension of its source. These comparisons, suspended, define $v_k$ by induction. The squares commute up to homotopy by induction, with the sign of the lemma at each step.

::: proof
For $k \ge 0$ apply @lem:fibr-cone-inclusion to the map $e_{k + 1} \colon Y_k \to Y_{k + 1}$. Its mapping cone is $Y_{k + 2}$, the inclusion is $e_{k + 2}$, and the cone of $e_{k + 2}$ is $Y_{k + 3}$, with the inclusion $e_{k + 3}$. The lemma gives a based homotopy equivalence $\psi_k \colon Y_{k + 3} \to \Sigma Y_k$ with
$$ \psi_k \circ e_{k + 3} = q_{e_{k + 1}} , \qquad q_{e_{k + 2}} \simeq (- \Sigma e_{k + 1}) \circ \psi_k , $$ {#eq:fibr-psi}
where $q_{e}$ is the map of @def:fibr-mapping-cone for $e$. Let $v_0$, $v_1$, $v_2$ be identity maps, and $v_{k + 3} = \Sigma v_k \circ \psi_k$. By induction each $v_k$ is a based homotopy equivalence.

Part 2 holds with equality for $k = 1, 2$, since $g_1 = e_1 = f$ and $g_2 = e_2 = i$. For $k = 3$, $v_3 \circ e_3 = \psi_0 \circ e_3 = q_{e_1} = q = g_3 \circ v_2$ by @eq:fibr-psi. Let $m \ge 0$, and assume part 2 for $k = m + 1$. By @eq:fibr-psi for $m + 1$ and for $m$,
$$ v_{m + 4} e_{m + 4} = \Sigma v_{m + 1} \circ \psi_{m + 1} e_{m + 4} = \Sigma v_{m + 1} \circ q_{e_{m + 2}} \simeq \Sigma v_{m + 1} \circ (- \Sigma e_{m + 1}) \circ \psi_m . $$
The right side is $- \Sigma (v_{m + 1} e_{m + 1}) \circ \psi_m$. By the assumption, it is homotopic to $- \Sigma (g_{m + 1} v_m) \circ \psi_m = (- \Sigma g_{m + 1}) \circ \Sigma v_m \circ \psi_m = g_{m + 4} \circ v_{m + 3}$. This is part 2 for $k = m + 4$, and the induction is complete.
:::

May [@may1999b, Chapter 8, Section 4] states the theorem with the same sign, and proves the comparison for a cofibration $i$ by a different route. The formulas above need no condition on $A$ and $B$. For a CW pair the third term has a simpler form.

::: remark
Let $(X, A)$ be a CW pair, with a $0$-cell $a_0$ of $A$ as base point, and let $f$ be the inclusion. Then $C_f = X \cup C A$ is a CW complex, and the reduced cone $C A$ is a contractible subcomplex. By @prop:cw-quotient-contractible the quotient map $C_f \to C_f / C A = X / A$ is a homotopy equivalence. So, up to homotopy equivalence, the Puppe sequence of the inclusion reads $A \to X \to X / A \to \Sigma A \to \Sigma X \to \cdots$.
:::

## Exact sequences of maps out

::: theorem thm:fibr-cofibre-exact (Maps out of the Puppe sequence) {lean="none: Mathlib has no mapping cone of topological spaces"}
Let $f \colon A \to B$ be a based map and $Z$ a based space.

1. The sequence of pointed sets
$$ \cdots \to [\Sigma C_f, Z]_* \to [\Sigma B, Z]_* \to [\Sigma A, Z]_* \xrightarrow{q^*} [C_f, Z]_* \xrightarrow{i^*} [B, Z]_* \xrightarrow{f^*} [A, Z]_* , $$
with the maps $g_k^*$ of @eq:fibr-puppe, is exact at each term except the last.
2. The terms $[X_k, Z]_*$ for $k \ge 3$ are groups, and abelian for $k \ge 6$.
3. The sequence stays exact when each $g_k$ with $k \ge 4$ is replaced by $\Sigma^m g_r$, where $k = 3m + r$ with $r \in \{ 1, 2, 3 \}$. After this change, each map between two groups is a homomorphism.
:::

::: proof
1. In the sequence $(Y_k)$ each space is the mapping cone of the map before it. So @lem:fibr-cone-exact, applied to $e_k$, gives exactness of $[Y_{k + 1}, Z]_* \to [Y_k, Z]_* \to [Y_{k - 1}, Z]_*$ for each $k \ge 1$. Each $v_k^* \colon [X_k, Z]_* \to [Y_k, Z]_*$ is a bijection that keeps the base point, since $v_k$ is a based homotopy equivalence. By part 2 of @thm:fibr-puppe, $e_k^* \circ v_k^* = v_{k - 1}^* \circ g_k^*$. A ladder of such bijections carries images and preimages of base points onto each other, so the sequence of the $X_k$ is exact where the sequence of the $Y_k$ is.
2. This is @prop:fibr-suspension-group, since $X_k$ is a suspension for $k \ge 3$ and a double suspension for $k \ge 6$.
3. By @eq:fibr-minus-suspension, $g_{3m + r}$ is $\Sigma^m g_r$ composed with reflections of suspension coordinates on its source, one for each step of the recursion. Each reflection acts on $[\Sigma^m X, Z]_*$ as the inverse map of the group. For the first coordinate this is part 1 of @prop:fibr-suspension-group. For the coordinate $t_j$ with $j \ge 2$, apply $\Sigma^{j - 2}$ to the homotopy of @lem:fibr-two-flips: the reflection of $t_j$ is homotopic to the reflection of $t_{j - 1}$, and so on down to $t_1$. So $g_k^*$ and $(\Sigma^m g_r)^*$ differ by a power of the inverse map after them. The inverse map carries the image of a homomorphism onto itself and keeps the identity. Hence the two maps have the same image and the same preimage of the base point. The maps $(\Sigma^m g_r)^*$ between groups are homomorphisms by part 2 of @prop:fibr-suspension-group.
:::

Part 1 is the dual of the exact sequence of a fibration: there the maps go into the spaces, and here they go out. @exr:fibr-puppe-eta treats the Puppe sequence of the Hopf map $\eta \colon S^3 \to S^2$.

::: check chk:fibr-cofibration
1. Let $B$ be a point and $f \colon A \to B$ the constant map. What is $C_f$, and what is $q$?
2. Let $X = S^0$, with base point $1$. Then $\Sigma S^0 = I / \partial I$, and $[\Sigma S^0, Z]_* = \pi_1(Z, z_0)$. What does the inverse $[f \circ \nu]$ of @prop:fibr-suspension-group become?
3. Why does the composite $q \circ i \colon B \to \Sigma A$ equal the constant map, with no homotopy needed?
:::
