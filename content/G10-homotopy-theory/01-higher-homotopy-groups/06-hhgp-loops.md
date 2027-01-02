---
title: Loop spaces and suspensions
---

A map of the square $I \times I$ that sends the boundary to $x_0$ is a family of loops, one loop $t \mapsto F(t, s)$ for each $s$. So an element of $\pi_2(X, x_0)$ is a loop in the space of loops of $X$. This section makes that idea exact. It gives a space $\Omega X$ with $\pi_n(\Omega X) \cong \pi_{n+1}(X)$, and a space $\Sigma X$ that does the same job from the other side.

## The loop space and the reduced suspension

::: definition def:hhgp-loop-space (Loop space) {lean="none: math3-lean has no tie to this label yet"}
Let $X$ be a space with a point $x_0$. The **loop space** $\Omega X$ is the set of paths $\gamma \colon I \to X$ with $\gamma(0) = \gamma(1) = x_0$, as a subspace of $C(I, X)$ with the compact-open topology (@def:fsp-compact-open). Its base point is the constant loop $c$.
:::

::: definition def:hhgp-reduced-suspension (Reduced suspension) {lean="none: math3-lean has no tie to this label yet"}
Let $X$ be a space with a point $x_0$. The **reduced suspension** $\Sigma X$ is the quotient of $I \times X$ that collapses the set $\partial I \times X \cup I \times \{ x_0 \}$ to one point, the base point of $\Sigma X$. We write $t \wedge x$ for the image of $(t, x)$. A based map $f \colon X \to Y$ gives the based map $\Sigma f(t \wedge x) = t \wedge f(x)$.
:::

Hatcher [@hatcher2002, Example 0.10] writes $X \times I$ in place of $I \times X$. The swap of the two factors is a homeomorphism, so the two quotients are homeomorphic. We put the new coordinate first because the sum in @eq:hhgp-sum uses the first coordinate. @fig:hhgp-suspension shows the collapsed set.

::: figure fig:hhgp-suspension {fig=g10-hhgp-suspension width=0.85}
(a) The cylinder $I \times X$ for $X = S^1$. The two end circles and the segment $I \times \{ x_0 \}$, in colour, are the collapsed set. (b) The quotient $\Sigma S^1$, a sphere. The dot is its base point, the image of the collapsed set.
:::

The first example is the sphere. By @lem:htpy-quotient-product, with the two factors in the other order, the map $I \times I^n \to I \times (I^n / \partial I^n)$ is a quotient map. Follow it by the quotient map onto $\Sigma(I^n / \partial I^n)$. The composite is a quotient map, and it collapses exactly $\partial I \times I^n \cup I \times \partial I^n = \partial I^{n+1}$ to one point. The map $\varphi_{n+1}$ does the same by @lem:hhgp-cube-sphere. So by @thm:spq-quotient-universal, applied in both directions, there is a homeomorphism
$$ h_n \colon \Sigma S^n \to S^{n+1} , \qquad h_n \bigl( t \wedge \varphi_n(s) \bigr) = \varphi_{n+1}(t, s) . $$ {#eq:hhgp-sphere-suspension}

## Maps out of a suspension and maps into loops

::: theorem thm:hhgp-suspension-loop (Suspension and loops) {lean="none: math3-lean has no tie to this label yet"}
Let $X$ and $Y$ be spaces with base points $x_0$ and $y_0$. For a based map $f \colon \Sigma X \to Y$ let $f^\sharp(x)(t) = f(t \wedge x)$. The rule $[f] \mapsto [f^\sharp]$ is a bijection
$$ [\Sigma X, Y]_* \to [X, \Omega Y]_* . $$
:::

The proof has three steps. Step 1 shows that $f^\sharp$ is a based map into $\Omega Y$. Step 2 builds the inverse rule on maps. Step 3 does the same for homotopies, so that both rules pass to classes. Each step uses the exponential law (@thm:fsp-exponential-law) with the factor $I$, which is a locally compact Hausdorff space.

::: proof
*Step 1.* Let $q \colon I \times X \to \Sigma X$ be the quotient map and $g(x, t) = f(q(t, x))$. Then $g \colon X \times I \to Y$ is continuous, so $x \mapsto g(x, \cdot)$ is a continuous map $X \to C(I, Y)$ by part 1 of @thm:fsp-exponential-law. This map is $f^\sharp$. For $t \in \partial I$ the point $t \wedge x$ is the base point, so $f^\sharp(x) \in \Omega Y$. Also $f^\sharp(x_0) = c$. A map into a subspace is continuous when it is continuous into the whole space, so $f^\sharp \colon X \to \Omega Y$ is a based map.

*Step 2.* Let $k \colon X \to \Omega Y$ be a based map. The map $X \to C(I, Y)$ given by $k$ is continuous, so $\check{k}(x, t) = k(x)(t)$ is continuous on $X \times I$ by part 2 of @thm:fsp-exponential-law. It takes the value $y_0$ when $t \in \partial I$, since $k(x)$ is a loop, and when $x = x_0$, since $k(x_0) = c$. So $(t, x) \mapsto \check{k}(x, t)$ is constant on the collapsed set, and it gives a map $k^\flat \colon \Sigma X \to Y$ with $k^\flat(t \wedge x) = k(x)(t)$ by @thm:spq-quotient-universal. The map $k^\flat$ is based. From the formulas, $(f^\sharp)^\flat = f$ and $(k^\flat)^\sharp = k$.

*Step 3.* Let $F \colon \Sigma X \times I \to Y$ be a based homotopy from $f$ to $f'$. The map $(x, u, t) \mapsto F(t \wedge x, u)$ is continuous on $(X \times I) \times I$. As in step 1, $K(x, u) = F(\,\cdot \wedge x, u)$ is a continuous map $X \times I \to \Omega Y$. It is a based homotopy from $f^\sharp$ to $f'^\sharp$. Conversely, let $K \colon X \times I \to \Omega Y$ be a based homotopy from $k$ to $k'$. Then $(t, x, u) \mapsto K(x, u)(t)$ is continuous on $(I \times X) \times I$ by part 2 of @thm:fsp-exponential-law. The map $q \times \mathrm{id} \colon (I \times X) \times I \to \Sigma X \times I$ is a quotient map by @lem:htpy-quotient-product, and the map above is constant on each of its fibres. So it gives a based homotopy $\Sigma X \times I \to Y$ from $k^\flat$ to $k'^\flat$. Hence both rules respect based homotopy, and they give inverse bijections of the sets of classes.
:::

The bijection is natural. For based maps $a \colon X' \to X$ and $b \colon Y \to Y'$ we have $(b \circ f \circ \Sigma a)^\sharp = \Omega b \circ f^\sharp \circ a$, where $\Omega b(\gamma) = b \circ \gamma$. The map $\Omega b$ is continuous by part 1 of @thm:fsp-exponential-law, applied to $(\gamma, t) \mapsto b(\gamma(t))$, which is continuous by @thm:fsp-evaluation.

## Homotopy groups of the loop space

The same argument, with cubes in place of $X$, shifts the homotopy groups. We write the points of $I^{n+1} = I \times I^n$ as $(t, s)$.

::: corollary cor:hhgp-loop-shift (Loops shift homotopy groups) {lean="none: math3-lean has no tie to this label yet"}
Let $n \ge 0$. The rule that sends a map $G \colon (I^n, \partial I^n) \to (\Omega X, c)$ to the map $F(t, s) = G(s)(t)$ gives a bijection $\pi_n(\Omega X, c) \to \pi_{n+1}(X, x_0)$. For $n \ge 1$ it is an isomorphism of groups.
:::

::: proof
For $n = 0$ we read $I^0$ as a point with empty boundary. Then a map $G$ is a point of $\Omega X$, and a homotopy of such maps is a path in $\Omega X$.

By parts 1 and 2 of @thm:fsp-exponential-law, $G \mapsto F$ is a bijection from the maps $I^n \to \Omega X$ onto the maps $F \colon I \times I^n \to X$ with $F(t, s) = x_0$ for $t \in \partial I$. In this bijection $G(s) = c$ exactly when $F(t, s) = x_0$ for all $t$. So $G$ sends $\partial I^n$ to $c$ exactly when $F$ sends $\partial I^{n+1}$ to $x_0$. The same argument with $I^n \times I$ in place of $I^n$ matches the homotopies of maps $(I^n, \partial I^n) \to (\Omega X, c)$ with the homotopies of maps $(I^{n+1}, \partial I^{n+1}) \to (X, x_0)$. So the rule is a bijection of classes. For $n = 0$ it matches the path components of $\Omega X$ with the classes of loops.

Let $n \ge 1$. The sum $G + G'$ of @eq:hhgp-sum uses the coordinate $s_1$. The map that corresponds to $G + G'$ is $F$ on $s_1 \le \frac12$ and $F'$ on $s_1 \ge \frac12$, with $s_1$ doubled. This is the sum $F +_2 F'$ in the second coordinate $s_1$ of $I^{n+1}$. Since $n + 1 \ge 2$, part 2 of @prop:hhgp-abelian gives $[F +_2 F'] = [F] + [F']$. So the bijection is a homomorphism.
:::

The two sums use different coordinates: the sum in $\pi_n(\Omega X)$ uses $s_1$, and the sum in $\pi_{n+1}(X)$ uses $t$. Part 2 of @prop:hhgp-abelian is what makes them agree. For $n = 0$ the set $\pi_0(\Omega X)$ gets a group law from $\pi_1(X)$, and this law is the product of loops.

## The suspension map

The map $\kappa_X \colon X \to \Omega \Sigma X$, $\kappa_X(x)(t) = t \wedge x$, is the map $f^\sharp$ of @thm:hhgp-suspension-loop for $f = \mathrm{id}$, so it is a based map.

::: definition def:hhgp-suspension-map (The suspension homomorphism) {lean="none: math3-lean has no tie to this label yet"}
Let $i \ge 0$. The **suspension homomorphism** $E \colon \pi_i(X, x_0) \to \pi_{i+1}(\Sigma X)$ sends the class of $f \colon (I^i, \partial I^i) \to (X, x_0)$ to the class of $(t, s) \mapsto t \wedge f(s)$. For $i = 0$ it is a map of pointed sets, and for $i \ge 1$ it is a homomorphism, as the next paragraph shows.
:::

The map $(\kappa_X)_*$ sends $[f]$ to the class of $s \mapsto (t \mapsto t \wedge f(s))$, and @cor:hhgp-loop-shift sends that class to $E[f]$. So $E$ is the composite of $(\kappa_X)_*$ and the bijection of @cor:hhgp-loop-shift. For $i \ge 1$ both are homomorphisms (@prop:hhgp-induced), so $E$ is a homomorphism. The construction also shows that $E$ is well defined. In terms of spheres, $E[f] = [\Sigma f]$ after the identification of @eq:hhgp-sphere-suspension. For the identity of $S^n$, @eq:hhgp-sphere-suspension gives
$$ (h_n)_* \, E \iota_n = \iota_{n+1} . $$

## The reduced and the unreduced suspension

The suspension $S X$ of G5 is the quotient of $X \times [-1, 1]$ that collapses $X \times \{ 1 \}$ to one point and $X \times \{ -1 \}$ to another. The rule $[x, u] \mapsto \frac{u + 1}{2} \wedge x$ gives a based map $p \colon S X \to \Sigma X$, by @thm:spq-quotient-universal. It collapses the segment $\{ x_0 \} \times [-1, 1]$.

::: proposition prop:hhgp-reduced-unreduced (Reduced and unreduced suspension) {lean="none: math3-lean has no tie to this label yet"}
Let $X$ be a CW complex and let $x_0$ be a $0$-cell. Then the map $p \colon S X \to \Sigma X$ is a homotopy equivalence.
:::

::: proof
The interval $[-1, 1]$ is a CW complex with the $0$-cells $\pm 1$ and one $1$-cell. Since it is compact, $X \times [-1, 1]$ is a CW complex with the products of cells as cells [@hatcher2002, Theorem A.6]. The sets $X \times \{ 1 \}$, $X \times \{ -1 \}$ and $\{ x_0 \} \times [-1, 1]$ are subcomplexes. A quotient of a CW complex by a subcomplex is a CW complex, as G5 shows after @prop:cw-quotient-contractible. Collapse $X \times \{ 1 \}$ and then the image of $X \times \{ -1 \}$. So $S X$ is a CW complex, and the image $A$ of $\{ x_0 \} \times [-1, 1]$ is a subcomplex with two $0$-cells and one $1$-cell between them. The characteristic map $[-1, 1] \to A$ of that cell is a bijective quotient map, so $A$ is homeomorphic to $[-1, 1]$ and is contractible. By @prop:cw-quotient-contractible the quotient map $S X \to S X / A$ is a homotopy equivalence.

The maps $X \times [-1, 1] \to S X \to S X / A$ and $X \times [-1, 1] \to I \times X \to \Sigma X$, with $(x, u) \mapsto (\frac{u + 1}{2}, x)$ as the second map, are composites of quotient maps. So both are quotient maps. Both collapse the set $X \times \{ \pm 1 \} \cup \{ x_0 \} \times [-1, 1]$ to one point, and both are injective on the rest. By @thm:spq-quotient-universal in both directions, $p$ induces a homeomorphism $S X / A \to \Sigma X$. So $p$ is the composite of a homotopy equivalence and a homeomorphism.
:::

For a CW complex $X$ with a $0$-cell as base point, @prop:exc-suspension now gives $\tilde{H}_{k+1}(\Sigma X) \cong \tilde{H}_k(X)$ for each $k$.

::: check chk:hhgp-loops
1. Write the element of $\pi_1(\Omega X)$ that corresponds to $[F] \in \pi_2(X)$.
2. Why does @cor:hhgp-loop-shift need part 2 of @prop:hhgp-abelian, and why is this no problem for $n = 0$?
3. Let $X = \{ x_0, x_1 \}$ be the space of two points. What are $\Sigma X$ and $S X$?
:::
