---
title: Solutions
---

## Check yourself

::: answer chk:fibr-opening
1. The point $(z, w)$ lies over $[1 : 1]$ exactly when $z = w$. Then $|z|^2 + |w|^2 = 1$ gives $|z| = 1 / \sqrt{2}$. So the fibre is $\{ (\lambda, \lambda) / \sqrt{2} : |\lambda| = 1 \}$. The map $\lambda \mapsto (\lambda, \lambda) / \sqrt{2}$ from $S^1$ onto the fibre is continuous and bijective, and $(z, w) \mapsto \sqrt{2} \, z$ is its continuous inverse. So the fibre is a circle.
2. The path $\gamma(t) = [1 : t]$ lies in $U_0$, since its first coordinate is $1$. The rule for $U_0$ gives the lift $\sigma_0(\gamma(t)) = (1, t) / \sqrt{1 + t^2}$, which starts at $(1, 0)$. The point $(i, 0)$ is $i \, \sigma_0(\gamma(0))$, so the lift from it is $(i, i t) / \sqrt{1 + t^2}$.
3. The group $\pi_2(S^2)$. The terms $\pi_2(S^3)$ and $\pi_1(S^3)$ are trivial, so the sequence gives $\pi_2(S^2) \cong \pi_1(S^1) \cong \mathbb{Z}$.
:::

::: answer chk:fibr-fibrations
1. Let $h \colon E \to B \times F$ be the homeomorphism and $p = \mathrm{pr}_1 \circ h$. Let $G \colon Y \times I \to B$ be a homotopy and $\tilde{g}_0$ a lift of $g_0$. Then $h \circ \tilde{g}_0 = (g_0, \varphi)$ for a map $\varphi \colon Y \to F$. Put $\tilde{G}(y, t) = h^{-1}(G(y, t), \varphi(y))$. It is continuous, $p \circ \tilde{G} = G$, and $\tilde{G}(y, 0) = \tilde{g}_0(y)$.
2. The faces of the cubes of side $\frac12$ in $I$ are the vertices $0$, $\frac12$, $1$ and the edges $[0, \frac12]$, $[\frac12, 1]$. The proof lifts over the three vertices first, and then over the two edges.
3. Here $f^* E = \{ (a, e) : p(e) = b \}$, which is the set $A \times p^{-1}(b)$. The subspace topology from $A \times E$ on this set is the product topology of $A$ and the subspace $p^{-1}(b)$. So $f^* E = A \times p^{-1}(b)$ as spaces.
:::

::: answer chk:fibr-long-exact
1. Since $E$ is contractible, $\pi_k(E, x)$ is trivial for each $k \ge 0$ and each base point $x$, by part 2 of @prop:hhgp-homotopy-invariance. For $n \ge 2$ the terms $\pi_n(E)$ and $\pi_{n-1}(E)$ around $\partial$ are trivial, so $\partial$ is an isomorphism. For $n = 1$, exactness at $\pi_0(F)$ says that the image of $\partial$ is the preimage of the base point of $\pi_0(E)$. This set has one element, so $\partial$ is onto.
2. The lift of $\omega^2$ that ends at $0$ is $t \mapsto 2 t - 2$. It starts at $-2$, so $\partial [\omega^2] = -2$.
3. The projection is a trivial bundle with fibre $S^3$, so it is a Serre fibration. Its sequence contains $\pi_2(S^3) \to \pi_2(S^3 \times S^1) \to \pi_2(S^1)$. The ends are trivial by @prop:hhgp-spheres and @ex:hhgp-circle-torus-rp, so $\pi_2(S^3 \times S^1)$ is trivial.
:::

::: answer chk:fibr-hopf
1. The point $(z_0, z_1)$ lies over $0$ exactly when $z_0 = 0$. So the fibre is $\{ (0, w) : |w| = 1 \}$, a copy of $S^7$.
2. The map $S^3 \to SO(3)$ of @prop:fibr-so3 is a covering map, so $\pi_2(SO(3)) \cong \pi_2(S^3)$ by @prop:hhgp-covering. This group is trivial by @prop:hhgp-spheres. In the sequence $\pi_2(SO(3)) \to \pi_2(SO(4)) \to \pi_2(S^3)$ both ends are trivial, so $\pi_2(SO(4))$ is trivial.
3. By part 2 of @prop:fibr-homogeneous, $V_2(\mathbb{R}^3) \to S^2$, $(v_1, v_2) \mapsto v_2$, is a bundle with fibre $V_1(\mathbb{R}^2) = S^1$.
:::

::: answer chk:fibr-replacement
1. By @prop:hhgp-homotopy-invariance, $f_* \colon \pi_n(A, a_0) \to \pi_n(B, b_0)$ is an isomorphism for $n \ge 1$, and a bijection for $n = 0$. So each map $\partial \colon \pi_{n+1}(B) \to \pi_n(F_f)$ is trivial, since its image is the kernel of the injective map that follows. Then exactness at $\pi_n(F_f)$ says that $j$ is injective, and its image is the kernel of $f_*$, which is trivial. So $\pi_n(F_f)$ is trivial for $n \ge 1$.
2. Here $F_f = \{ (1, \gamma) : \gamma(0) = 1, \ \gamma(1) = 1 \}$, a copy of $\Omega S^1$. By @ex:fibr-loops-circle its path components are the sets of loops of one degree, one for each integer. Each of them is contractible, since $\Omega S^1 \simeq \mathbb{Z}$.
3. By the definition, $\gamma^{[t]}(1) = \gamma(t + 1 - t) = \gamma(1) = b_0$.
:::

::: answer chk:fibr-transport
1. The lift of $(n, t) \mapsto \omega(t)$ that starts at the inclusion of $\mathbb{Z}$ is $(n, t) \mapsto n + t$. So $L_\omega(n) = n + 1$. The action is $[\omega] \cdot n = L_{\bar{\omega}}(n) = n - 1$.
2. The path $\delta$ starts at $x_0$, and $\gamma$ ends at $x_0$. So $\delta \cdot \gamma$ starts at $x_0$, and its end point is $p(\delta \cdot \gamma) = \gamma(1) = x_0$.
3. Let $\varphi$ and $\psi$ be the maps over $A$. They map the fibre over $a$ into the fibre over $a$. The homotopies $\psi \varphi \simeq \mathrm{id}$ and $\varphi \psi \simeq \mathrm{id}$ are over $A$, so they keep each fibre in itself. Restricted to the fibres over $a$, they show that the restrictions of $\varphi$ and $\psi$ are inverse homotopy equivalences.
:::

::: answer chk:fibr-cofibration
1. The rule $[0, a] \sim f(a)$ collapses the base of $C A$ to the point $B$. So $C_f$ is $C A$ with its base collapsed, which is $\Sigma A$. The map $q$ sends $[s, a]$ to $s \wedge a$, so it is the identity of $\Sigma A$.
2. The map $\nu(t \wedge x) = (1 - t) \wedge x$ becomes $t \mapsto 1 - t$ on $I / \partial I$. So $[f \circ \nu]$ is the class of the reversed loop $t \mapsto f(1 - t)$, the inverse in $\pi_1(Z, z_0)$.
3. The map $q$ is defined by $q(b) = *$ for each $b \in B$. So $q(i(b)) = *$ for each $b$.
:::

::: answer chk:fibr-fibre-sequence
1. A path in a point is constant. So $F_f = \{ (e, c) : e \in E \}$, a copy of $E$, and $\pi$ is a homeomorphism. The loop space $\Omega(\mathrm{pt})$ is a point, and $\iota$ maps it to the base point $(e_0, c)$. Part 1 says that $[Z, \Omega(\mathrm{pt})]_* \to [Z, F_f]_* \to [Z, E]_* \to [Z, \mathrm{pt}]_*$ is exact. This is true with no work, since $\pi_*$ is a bijection and $[Z, \mathrm{pt}]_*$ is a point.
2. At the base point, $e = e_0$, $\gamma = c_{b_0}$ and $\eta = c_{e_0}$. Then $\eta(u) = e_0$, the path $\overline{f \circ \eta_{\le u}} \cdot \gamma$ is constant at $b_0$, and $\eta^{[u]} = c_{e_0}$. So $K_u$ maps the base point to itself for each $u$.
3. The sign is $(-1)^2 = +1$. For $n = 2$ the map is $P(t, s_1) = (s_1, 1 - t)$. It is the reversal of one coordinate followed by one exchange of two coordinates.
:::

::: answer chk:fibr-computing
1. Only $Sp(2)$. By @prop:fibr-low-degrees, $\pi_1(SO(5)) \cong \mathbb{Z}/2$ and $\pi_1(U(3)) \cong \mathbb{Z}$, while $\pi_1(Sp(2))$ is trivial.
2. No. We have $\Phi(q, C)(1) = L_q(1) = q$. But $\Phi(1, C) \Phi(q, I)(1) = \operatorname{diag}(C, 1)(q)$, which moves the imaginary part of $q$ by $C$. For $q = i$ and a rotation $C$ that moves $i$, the two values differ.
3. The stretch has one unknown term. Rule (d) gives the rank $0 - 0 = 0$, and the order $2 \cdot 3 = 6$. Six is not $1$ and not a prime, so the rule sets no group. In fact $X \cong \mathbb{Z}/6$, since each abelian group of order $6$ is cyclic.
:::

## Exercises

::: solution exr:fibr-covering
1. Let $G \colon Y \times I \to X$ be a homotopy and $\tilde{g}_0$ a lift of $g_0$. By @thm:covr-homotopy-lifting there is a lift $\tilde{G}$ of $G$ with $\tilde{G}(y, 0) = \tilde{g}_0(y)$. This holds for every space $Y$, so $p$ is a Hurewicz fibration. In Mathlib the lift is `IsCoveringMap.liftHomotopy`, with the properties `liftHomotopy_lifts` and `liftHomotopy_zero`.
2. Let $U$ be an evenly covered neighbourhood of $x_0$. Each sheet over $U$ meets $F$ in one point, since $p$ maps the sheet bijectively onto $U$. So each point of $F$ is open in $F$, and $F$ is discrete. For $n \ge 1$ the cube $I^n$ is connected, so each map $I^n \to F$ is constant. So $\pi_n(F, \tilde{x}_0)$ has one element.
3. The sequence contains $\pi_n(F) \to \pi_n(\tilde{X}) \to \pi_n(X) \to \pi_{n-1}(F)$. For $n \ge 2$ both ends are trivial by part 2, so $p_*$ is injective and onto. For $n = 1$ the left end is trivial, so the homomorphism $p_*$ has a trivial kernel. For $n \ge 2$ this is @prop:hhgp-covering again.
:::

::: solution exr:fibr-composite
1. Let $G \colon Y \times I \to C$ be a homotopy, and let $\tilde{g}_0 \colon Y \to E$ satisfy $q p \tilde{g}_0 = g_0$. The map $p \circ \tilde{g}_0$ lifts $g_0$ along $q$. So there is $H \colon Y \times I \to B$ with $q \circ H = G$ and $H(y, 0) = p \tilde{g}_0(y)$. Now $\tilde{g}_0$ lifts $H(\cdot, 0)$ along $p$, so there is $\tilde{G}$ with $p \circ \tilde{G} = H$ and $\tilde{G}(y, 0) = \tilde{g}_0(y)$. Then $q p \tilde{G} = q H = G$. For Serre fibrations, take $Y = I^n$ in the same argument.
2. Let $G = (G_1, G_2) \colon Y \times I \to B \times B'$ and $\tilde{g}_0 = (a, a')$ with $p a = G_1(\cdot, 0)$ and $p' a' = G_2(\cdot, 0)$. Lift $G_1$ along $p$ from $a$, and $G_2$ along $p'$ from $a'$. The pair of the two lifts is a lift of $G$ that starts at $\tilde{g}_0$.
:::

::: solution exr:fibr-sphere-infinite
1. The set $f(I^n)$ is compact by @thm:tcpt-image. By @thm:cw-compact-finite it lies in a skeleton of $S^\infty$. With two cells in each dimension, the $k$-skeleton is $S^k$. So $f(I^n) \subseteq S^k$ for some $k$, and then $f(I^n) \subseteq S^m$ for $m = \max(k, n + 1)$.
2. A set $C \subseteq S^m$ closed in $S^m$ meets each $S^k$ in a closed set, so it is closed in $S^\infty$. So $S^m$ carries the subspace topology, and a map into $S^\infty$ with image in $S^m$ is continuous into $S^m$. Let $n \ge 1$ and $f \colon (I^n, \partial I^n) \to (S^\infty, e_1)$. By part 1, $f$ maps into some $S^m$ with $m > n$, and $e_1 \in S^m$. By @prop:hhgp-spheres, $\pi_n(S^m, e_1)$ is trivial, so $f$ is homotopic rel $\partial I^n$ to the constant map in $S^m$, and so in $S^\infty$. For $n = 0$, each point lies in some $S^m$ with $m \ge 1$, which is path-connected and contains $e_1$.
3. Let $d(x, y) = \max_i |x_i - y_i|$. Its restriction to each $S^m$ gives the usual topology of $S^m$. So each $d$-open set meets each $S^m$ in an open set, and it is open in $S^\infty$. Disjoint $d$-balls separate two points, so $S^\infty$ is Hausdorff. The action is free, since $-x \ne x$. By @lem:covr-finite-free it is a covering space action, and by part 1 of @thm:covr-orbit the quotient map $S^\infty \to \mathbb{R}P^\infty$ is a covering map. By @prop:hhgp-covering and part 2, $\pi_n(\mathbb{R}P^\infty) \cong \pi_n(S^\infty)$ is trivial for $n \ge 2$.
:::

::: solution exr:fibr-cp-infinite
1. The spaces $I^n$ and $I^n \times I$ are compact, so their images are compact by @thm:tcpt-image. By @thm:cw-compact-finite each image lies in a skeleton of $\mathbb{C}P^\infty$. The skeleta are the spaces $\mathbb{C}P^m$. As in @exr:fibr-sphere-infinite, $\mathbb{C}P^m$ carries the subspace topology, so the maps are continuous into $\mathbb{C}P^m$.
2. Let $\varphi(z) = (z, 0)$ and $\beta([z]) = [z : 0]$. Then $q \circ \varphi = \beta \circ q$, and both keep the base points. Over the base point both fibres are the circle $\{ (\lambda, 0, \dots, 0) : |\lambda| = 1 \}$, and $\varphi_F$ is its identity. In the sequence $\pi_2(S^{2m+1}) \to \pi_2(\mathbb{C}P^m) \to \pi_1(S^1) \to \pi_1(S^{2m+1})$ the ends are trivial by @prop:hhgp-spheres, since $2m + 1 \ge 3$. So $\partial$ is an isomorphism, and so is $\partial'$ for $m + 1$. By @prop:fibr-les-natural, $\partial = (\varphi_F)_* \partial = \partial' \beta_*$. So $\beta_* = (\partial')^{-1} \partial$ is an isomorphism.
3. Let $j_m \colon \mathbb{C}P^m \to \mathbb{C}P^\infty$ be the inclusion. By part 1, each class in $\pi_n(\mathbb{C}P^\infty)$ is $(j_m)_* a$ for some $m$ and $a$, and we may make $m$ larger. If $(j_m)_* a$ is trivial, the null-homotopy lies in some $\mathbb{C}P^{m'}$ with $m' \ge m$, so $a$ maps to $0$ in $\pi_n(\mathbb{C}P^{m'})$. Let $n \ne 2$. Each $\mathbb{C}P^m$ is path-connected, so $\mathbb{C}P^\infty$ is. For $n = 1$ or $n \ge 3$ take $m$ with $2 m \ge n$. Then $\pi_n(\mathbb{C}P^m)$ is trivial by @cor:fibr-cpn, since $\pi_n(S^{2m+1})$ is trivial for $n < 2m + 1$. So $\pi_n(\mathbb{C}P^\infty)$ is trivial. For $n = 2$, the inclusions induce isomorphisms $\pi_2(\mathbb{C}P^1) \to \pi_2(\mathbb{C}P^m)$ by part 2. So $(j_1)_*$ is onto, and it is one to one by the remark on null-homotopies. So $\pi_2(\mathbb{C}P^\infty) \cong \pi_2(\mathbb{C}P^1) \cong \mathbb{Z}$.
:::

::: solution exr:fibr-fibres-isomorphic
1. Let $\gamma$ be a path from $b_0$ to $b_1$. The map $E_p \to B$ is a Hurewicz fibration by part 1 of @prop:fibr-path-fibration, and its fibre over $b$ is the homotopy fibre $F_p(b)$. By part 3 of @prop:fibr-transport, $L_\gamma \colon F_p(b_0) \to F_p(b_1)$ is a homotopy equivalence. So it gives a bijection on $\pi_0$ and isomorphisms $\pi_n(F_p(b_0), y) \to \pi_n(F_p(b_1), L_\gamma(y))$, by @prop:hhgp-homotopy-invariance. By part 2 of @prop:fibr-fibre-homotopy-fibre, at $b_0$ and at $b_1$, the inclusions $i \colon F_b \to F_p(b)$ give bijections on $\pi_0$ and isomorphisms on $\pi_n$. The composite of the three bijections on $\pi_0$ is the first claim. Let $x_0 \in F_{b_0}$ and $y = i(x_0)$. The point $L_\gamma(y)$ lies in the path component of $i(x_1)$ for some $x_1 \in F_{b_1}$, by the bijection on $\pi_0$. A path between them gives an isomorphism by @prop:hhgp-change-basepoint. The chain of isomorphisms gives $\pi_n(F_{b_0}, x_0) \cong \pi_n(F_{b_1}, x_1)$.
2. The base $S$ is connected by @prop:mcon-sine-curve. Let $H \colon Y \times I \to S$ be a homotopy and $\tilde{h}_0$ a lift of $h_0$. Put $\tilde{H}(y, t) = (H(y, t), \mathrm{pr}_2 \tilde{h}_0(y))$, a continuous map into $S \times S^2$ with $p \circ \tilde{H} = H$ and $\tilde{H}(y, 0) = \tilde{h}_0(y)$. It maps into $E$. Indeed, the path $t \mapsto H(y, t)$ stays in $J$ or in $G$, since no path joins $J$ to $G$. If it stays in $J$, then $\tilde{H}(y, t) \in J \times S^2$. If it stays in $G$, then $\tilde{h}_0(y) \in G \times \{ y_0 \}$, so $\mathrm{pr}_2 \tilde{h}_0(y) = y_0$ and $\tilde{H}(y, t) \in G \times \{ y_0 \}$. So $p$ is a Hurewicz fibration. Its fibres are copies of $S^2$ over $J$ and points over $G$. They are not homotopy equivalent, since $\pi_2(S^2) \cong \mathbb{Z}$ by @cor:fibr-hopf-s2. So part 1 needs a path, and connectedness of the base is not enough.
:::

::: solution exr:fibr-compute-so4
1. The function returns the table below, with tabs between the columns.

```text
G       pi_1    pi_2    pi_3
SO(1)   0       0       0
SO(2)   Z       0       0
SO(3)   Z/2     0       Z
SO(4)   Z/2     0       ?
```

2. The group $SO(4)$ is path-connected and $\pi_2(SO(4))$ is trivial by @prop:fibr-low-degrees. Part 1 of @cor:fibr-classical-groups gives $\pi_1(SO(4)) \cong \mathbb{Z}/2$. Part 2 of @prop:fibr-pi3 gives $\pi_3(SO(4)) \cong \pi_3(S^3)^2$, which is $\mathbb{Z}^2$ by the degree isomorphism of Section 3.5. The program sees the sequence $\pi_4(S^3) \to \mathbb{Z} \to \pi_3(SO(4)) \to \mathbb{Z} \to 0$. The term $\pi_4(S^3)$ is unknown, so no stretch from $0$ to $0$ has one unknown term, and no rule applies. The text uses the section $q \mapsto L_q$, a map that the rules cannot see (@ex:fibr-solver).
3. A test in the package does the steps.

```go file=examples/G10/fibrations/fibrations_test.go region=so5
func TestSO5(t *testing.T) {
    known := Known{}
    start("SO", 3, known)
    so := func(n int) Space { return group("SO", n) }
    seq, err := Solve(BundleSequence(Bundle{F: so(3), E: so(4), B: SphereSpace(3), FibreConnected: true}, 4, known))
    if err != nil {
        t.Fatal(err)
    }
    Record(seq, known)
    known["pi_3(SO(4))"] = NewGroup(2)
    seq, err = Solve(BundleSequence(Bundle{F: so(4), E: so(5), B: SphereSpace(4), FibreConnected: true}, 4, known))
    if err != nil {
        t.Fatal(err)
    }
    for _, x := range seq {
        t.Log(x)
    }
}
```

On our test machine it printed the terms below, one to a line.

```text
pi_4(SO(4)) = ?
pi_4(SO(5)) = ?
pi_4(S^4) = Z
pi_3(SO(4)) = Z^2
pi_3(SO(5)) = ?
pi_3(S^4) = 0
pi_2(SO(4)) = 0
pi_2(SO(5)) = 0
pi_2(S^4) = 0
pi_1(SO(4)) = Z/2
pi_1(SO(5)) = Z/2
pi_1(S^4) = 0
pi_0(SO(4)) = 0
```

So the program finds $\pi_2(SO(5)) = 0$ by rule (a) and $\pi_1(SO(5)) \cong \mathbb{Z}/2$ by rule (b). Around $\pi_3(SO(5))$ the sequence is $\pi_4(SO(5)) \to \mathbb{Z} \to \mathbb{Z}^2 \to \pi_3(SO(5)) \to 0$. The term $\pi_4(SO(5))$ is unknown, so again no rule applies. The answer depends on the image of the map $\partial \colon \mathbb{Z} \to \mathbb{Z}^2$, which the rules cannot see. @exr:fibr-pi3-so finds this image.
:::

::: solution exr:fibr-loops-real-line
1. The homotopy $H(\gamma, s) = \gamma(s)$ on $P S^1 \times I$ is continuous by fact 1 of Section 2.5, and it starts at the constant map $1$. By @thm:covr-homotopy-lifting it has a lift $\tilde{H}$ with $\tilde{H}(\gamma, 0) = 0$. By the uniqueness of lifted paths, $\tilde{H}(\gamma, \cdot) = \hat{\gamma}$. So $\Lambda(\gamma) = \tilde{H}(\gamma, 1)$ is continuous, and $e(\Lambda(\gamma)) = \gamma(1) = p(\gamma)$. On the fibre $\Omega S^1$ it takes values in $e^{-1}(1) = \mathbb{Z}$, and $\Lambda(\gamma) = \deg \gamma$ as in @ex:fibr-loops-circle.
2. The map $e$ is a Hurewicz fibration by @exr:fibr-covering, and $\Lambda$ and $\mathrm{id}_{S^1}$ form a map of fibrations with $\Lambda(c) = 0$. Since $\mathbb{Z}$ is discrete, $\pi_0(\mathbb{Z}) = \mathbb{Z}$, and the restriction of $\Lambda$ induces $\deg$ on $\pi_0$. By @prop:fibr-les-natural, $\deg \circ \partial = \partial'$. The space $P S^1$ is contractible, so exactness at $\pi_0(\Omega S^1)$ shows that $\partial$ is onto. By @ex:fibr-les-covering, $\partial'[\gamma] = -\deg \gamma$, so $\partial'$ is a bijection. So $\partial$ is one to one as well, and $\deg = \partial' \circ \partial^{-1}$ is a bijection.
3. Use the sequence of $P S^1 \to S^1$ with the point $\gamma$ of the fibre as base point. It contains $\pi_{n+1}(S^1) \to \pi_n(\Omega S^1, \gamma) \to \pi_n(P S^1, \gamma)$. For $n \ge 1$ the left end is trivial by @ex:hhgp-circle-torus-rp, and the right end is trivial since $P S^1$ is contractible. So $\pi_n(\Omega S^1, \gamma)$ is trivial.
:::

::: solution exr:fibr-path-lifting-only
Let $B_0 = I \times \{ 0 \}$ and $B_1 = \{ (x, x) : x \in I \}$, so that $E = B_0 \cup B_1$ and $B_0 \cap B_1 = \{ (0, 0) \}$. The maps $s_0(x) = (x, 0)$ and $s_1(x) = (x, x)$ are inverse to $p$ on $B_0$ and on $B_1$.

1. Let $\gamma$ be a path in $I$ and $e \in B_k$ a point with $p(e) = \gamma(0)$. Then $e = s_k(\gamma(0))$, and $s_k \circ \gamma$ is a lift of $\gamma$ that starts at $e$.
2. Let $g_0(s) = \frac12 |2 s - 1|$. Put $\tilde{g}_0(s) = s_0(g_0(s))$ for $s \le \frac12$ and $\tilde{g}_0(s) = s_1(g_0(s))$ for $s \ge \frac12$. Both rules give $(0, 0)$ at $s = \frac12$, so $\tilde{g}_0$ is continuous, and it has the required ends. Suppose that $\tilde{G}$ is a lift of $G$ with $\tilde{G}(\cdot, 0) = \tilde{g}_0$. On $Q = I \times (0, 1]$ we have $G \ge \frac{t}{2} > 0$. So $\tilde{G}(Q)$ lies in $E' = E \setminus \{ (0, 0) \}$. The set $E'$ is the union of the disjoint sets $B_0 \setminus \{ (0, 0) \}$ and $B_1 \setminus \{ (0, 0) \}$. They are open in $E'$, as the parts where $y < \frac{x}{2}$ and $y > \frac{x}{2}$. The set $Q$ is connected, so $\tilde{G}(Q)$ lies in one of them, say in $B_k$. Since $Q$ is dense in $I \times I$ and $B_k$ is closed, $\tilde{G}$ maps $I \times I$ into $B_k$. But $\tilde{G}(0, 0) = (\frac12, 0)$ is not in $B_1$, and $\tilde{G}(1, 0) = (\frac12, \frac12)$ is not in $B_0$. This is a contradiction.
3. Part 2 shows that $p$ has no homotopy lifting property for the cube $I^1$, so $p$ is not a Serre fibration. The fibre over $0$ is one point, and the fibre over each $x > 0$ has two points. So fibres over one path component are not homotopy equivalent. Part 3 of @prop:fibr-transport shows again that $p$ is not a Hurewicz fibration, and part 1 of @exr:fibr-fibres-isomorphic shows again that it is not a Serre fibration. So the lifting of paths does not make a map a fibration of either kind.
:::

::: solution exr:fibr-lean-path-lift
Part 1 is `IsCoveringMap.exists_path_lifts`, with the path, the point and the equation as its arguments. Part 2 is `IsCoveringMap.eq_of_comp_eq`, for the connected space $I$ and the point $0$. It gives equality of the underlying functions, and `DFunLike.coe_injective` turns this into equality in `C(I, E)`. Both examples compile against the Mathlib of this handbook.

```lean
import Mathlib.Topology.Homotopy.Lifting

open unitInterval

variable {E X : Type*} [TopologicalSpace E] [TopologicalSpace X] {p : E → X}

/-- Part 1: a path in the base lifts from each point over its start. -/
example (hp : IsCoveringMap p) (γ : C(I, X)) (e : E) (h : γ 0 = p e) :
    ∃ Γ : C(I, E), p ∘ Γ = γ ∧ Γ 0 = e :=
  hp.exists_path_lifts γ e h

/-- Part 2: two lifts of the same path with the same start are equal. -/
example (hp : IsCoveringMap p) (Γ₁ Γ₂ : C(I, E)) (h : p ∘ Γ₁ = p ∘ Γ₂)
    (h0 : Γ₁ 0 = Γ₂ 0) : Γ₁ = Γ₂ :=
  DFunLike.coe_injective (hp.eq_of_comp_eq Γ₁.continuous Γ₂.continuous h 0 h0)
```
:::

::: solution exr:fibr-pi3-s2
1. By @cor:fibr-hopf-s2, $\eta_* \colon \pi_3(S^3) \to \pi_3(S^2)$ is an isomorphism. By the fact from Section 3.5, $\pi_3(S^3) \cong \mathbb{Z}$, generated by $\iota_3$, since $\deg \iota_3 = 1$. So $\pi_3(S^2)$ is infinite cyclic, generated by $\eta_* \iota_3 = [\eta \circ \varphi_3] = [\eta]$.
2. By @ex:hhgp-hopf-ab, $g_{a, b} = \eta \circ k_{a, b}$ with $k_{a, b}(s_0) = s_0$ and $\deg k_{a, b} = a b$. So $[k_{a, b}] = a b \, \iota_3$, since the degree is an isomorphism. Then $[g_{a, b}] = \eta_* [k_{a, b}] = a b \, [\eta]$.
3. By parts 1 and 2 the based maps $g_{a, b}$ and $g_{a', b'}$ are based homotopic exactly when $a b \, [\eta] = a' b' \, [\eta]$, that is when $a b = a' b'$. The sphere $S^2$ is simply connected by @prop:hhgp-spheres. So by part 2 of @prop:hhgp-free-classes, free homotopy classes of maps $S^3 \to S^2$ are the based classes, and the claim holds for free homotopy too.
:::

::: solution exr:fibr-stiefel-two
1. For an orthonormal pair in $\mathbb{R}^3$ the vector $v_1 \times v_2$ is a unit vector orthogonal to $v_1$ and $v_2$. The determinant of the three columns is $\langle v_1 \times v_2, v_1 \times v_2 \rangle = 1$. So the map goes into $SO(3)$, and it is continuous. Conversely, for $A \in SO(3)$ the third column is a unit vector orthogonal to the first two, so it is $\pm A e_1 \times A e_2$. The determinant $1$ fixes the sign $+$. So $A \mapsto (A e_1, A e_2)$ is the continuous inverse.
2. On $\mathbb{H}$ we have $\langle x, y \rangle = \operatorname{Re}(\bar{x} y)$, as a check on the basis $1, i, j, k$ shows. Let $q \in S^3$ and $u \in S^2$. Then $|q u| = 1$ and $\langle q, q u \rangle = \operatorname{Re}(\bar{q} q u) = \operatorname{Re}(u) = 0$. So $(q u, q) \in V_2(\mathbb{R}^4)$. For $(v_1, v_2) \in V_2(\mathbb{R}^4)$ put $u = \bar{v}_2 v_1$. Then $|u| = 1$ and $\operatorname{Re}(u) = \langle v_2, v_1 \rangle = 0$, so $u \in S^2$. The maps $(q, u) \mapsto (q u, q)$ and $(v_1, v_2) \mapsto (v_2, \bar{v}_2 v_1)$ are continuous. Their composites are $(q, \bar{q} q u) = (q, u)$ and $(v_2 \bar{v}_2 v_1, v_2) = (v_1, v_2)$.
3. By part 1 and @prop:covr-so3, $\pi_1(V_2(\mathbb{R}^3)) \cong \mathbb{Z}/2$, and $\pi_2(V_2(\mathbb{R}^3)) \cong \pi_2(SO(3))$ is trivial by @prop:fibr-low-degrees. By part 2 and @prop:hhgp-product, $\pi_i(V_2(\mathbb{R}^4)) \cong \pi_i(S^3) \times \pi_i(S^2)$. So $\pi_1$ is trivial and $\pi_2 \cong \mathbb{Z}$, by @prop:hhgp-spheres and @cor:fibr-hopf-s2. Part 4 of @cor:fibr-classical-groups says that $V_2(\mathbb{R}^3)$ is path-connected and $V_2(\mathbb{R}^4)$ is simply connected. This agrees, and in both cases the next group is not trivial.
:::

::: solution exr:fibr-hpn
1. The orbit of $z$ under the right action is $z S^3$, and it is the fibre $q^{-1}([z])$. The map $\lambda \mapsto z \lambda$ is continuous and onto $z S^3$. It is one to one, since $z_a \lambda = z_a \mu$ with $z_a \ne 0$ gives $\lambda = \mu$. It goes from a compact space to a Hausdorff space, so it is a homeomorphism by @thm:tcpt-homeomorphism.
2. The space $\mathbb{H}P^n$ is the image of the path-connected sphere, so it is path-connected. The sequence contains $\pi_i(S^{4n+3}) \to \pi_i(\mathbb{H}P^n) \to \pi_{i-1}(S^3) \to \pi_{i-1}(S^{4n+3})$. For $1 \le i \le 4n + 2$ both ends are trivial by @prop:hhgp-spheres. For $i = 1$, exactness at $\pi_1(\mathbb{H}P^n)$ says that the preimage of the base point of $\pi_0(S^3)$ is the image of a trivial group. That preimage is all of $\pi_1(\mathbb{H}P^n)$, so this group is trivial. For $2 \le i \le 4n + 2$ the map $\partial$ is a homomorphism with trivial kernel and full image, so $\pi_i(\mathbb{H}P^n) \cong \pi_{i-1}(S^3)$. For $i = 2, 3$ the group $\pi_{i-1}(S^3)$ is trivial.
3. Section 2.4 shows that $\mathbb{H}P^1 \cong S^4$. For $n = 1$ we have $4 n + 2 = 6$, so part 2 gives $\pi_i(S^4) \cong \pi_{i-1}(S^3)$ for $2 \le i \le 6$.
:::

::: solution exr:fibr-puppe-eta
1. The sequence is $S^3 \xrightarrow{\eta} S^2 \xrightarrow{i} C_\eta \xrightarrow{q} \Sigma S^3 \xrightarrow{- \Sigma \eta} \Sigma S^2 \xrightarrow{- \Sigma i} \Sigma C_\eta$. By @eq:hhgp-sphere-suspension, $\Sigma S^3 \cong S^4$ and $\Sigma S^2 \cong S^3$. So the spaces are $S^3$, $S^2$, $C_\eta$, $S^4$, $S^3$ and $\Sigma C_\eta$.
2. Let $M = S^2 \cup_\eta D^4$ be the quotient of $S^2 \sqcup D^4$ that glues $y \in S^3 = \partial D^4$ to $\eta(y)$. By part 2 of @prop:cw-projective, $\mathbb{C}P^2$ comes from $\mathbb{C}P^1 = S^2$ by attaching a $4$-cell along the quotient map, which is $\eta$. So $M \cong \mathbb{C}P^2$. Write the points of $D^4$ as $(1 - t) y$. As in Section 2.7, $C_\eta$ is $M$ with the radius $\sigma = \{ (1 - t) s_0 : t \in I \}$ collapsed to a point. Give $S^2$ the cells $\eta(s_0)$ and $S^2 \setminus \{ \eta(s_0) \}$. The centre of $D^4$ is a $0$-cell, the open radius to $s_0$ is a $1$-cell, and the points $(1 - t) y$ with $0 < t < 1$ and $y \ne s_0$ form a $4$-cell. Its characteristic map comes from $I$ times a characteristic map of $S^3 \setminus \{ s_0 \}$, and it maps the boundary into the union of the lower cells. So $M$ is a finite CW complex, and $\sigma$ is a subcomplex, an arc, so it is contractible. By @prop:cw-quotient-contractible, $M \to M / \sigma = C_\eta$ is a homotopy equivalence. So $C_\eta \simeq \mathbb{C}P^2$.
3. Part 1 of @thm:fibr-cofibre-exact with $Z = S^2$ gives the exact sequence $[C_\eta, S^2]_* \xrightarrow{i^*} [S^2, S^2]_* \xrightarrow{\eta^*} [S^3, S^2]_*$. If $r \circ i \simeq \mathrm{id}$, then $[\mathrm{id}] = i^*[r]$, so $\eta^*[\mathrm{id}] = [\eta]$ is the base point. So $\eta$ is null-homotopic. But $[\eta] = \eta_* \iota_3$ is not trivial, since $\eta_*$ is an isomorphism by @cor:fibr-hopf-s2 and $\deg \iota_3 = 1$. Section 1.8 gives a second proof, with $H(\eta) = 1$. There is also a direct route. The map $i \circ \eta$ is null-homotopic, so $\eta \simeq r \circ i \circ \eta$ is null-homotopic.
:::

::: solution exr:fibr-principal-action
We use the two facts of G1 from Section 2.5: evaluation is continuous, and a map $Y \times I \to Z$ is continuous exactly when the map $Y \to Z^I$ is continuous.

1. The path $\omega \cdot \delta$ runs through $\omega$ on $[0, \frac12]$ and through $\delta$ on $[\frac12, 1]$. It starts at $y_0$ and ends at $\delta(1) = \varphi(x)$, so $(x, \omega \cdot \delta) \in E_\varphi$. The map $(\omega, x, \delta, s) \mapsto (\omega \cdot \delta)(s)$ is $\omega(2 s)$ for $s \le \frac12$ and $\delta(2 s - 1)$ for $s \ge \frac12$. Each piece is continuous by the first fact, and they agree at $s = \frac12$, since $\omega(1) = y_0 = \delta(0)$. By @thm:tmap-pasting and the second fact, the action is continuous. It keeps $x$, so it is a map over $X$.
2. Let $\theta(s) = 2 s$ on $[0, \frac14]$, $\theta(s) = s + \frac14$ on $[\frac14, \frac12]$ and $\theta(s) = \frac{s + 1}{2}$ on $[\frac12, 1]$. A check on the three intervals shows $(\alpha \cdot \beta) \cdot \delta = (\alpha \cdot (\beta \cdot \delta)) \circ \theta$. Put $K_u(\omega', \omega, (x, \delta)) = (x, (\omega' \cdot (\omega \cdot \delta)) \circ \theta_u)$ with $\theta_u(s) = (1 - u) s + u \theta(s)$. Since $\theta_u(0) = 0$ and $\theta_u(1) = 1$, each path ends at $\varphi(x)$, so $K_u$ maps into $E_\varphi$, over $X$. It is continuous by the two facts. It runs from $\omega' * (\omega * e)$ to $(\omega' \cdot \omega) * e$. In the same way $c \cdot \delta = \delta \circ \theta'$ with $\theta'(s) = \max(0, 2 s - 1)$, and $(x, \delta \circ ((1 - u) \theta' + u \, \mathrm{id}))$ is a homotopy over $X$ from $c * e$ to $e$.
3. Let $f(\omega) = (x, \omega \cdot \delta)$ and $g(x, \delta') = \delta' \cdot \bar{\delta}$, a loop at $y_0$. Then $g f(\omega) = (\omega \cdot \delta) \cdot \bar{\delta}$, and $f g(x, \delta') = (x, (\delta' \cdot \bar{\delta}) \cdot \delta)$. The laws of @prop:fgrp-path-laws give homotopies rel the ends $(\omega \cdot \delta) \cdot \bar{\delta} \simeq \omega \cdot (\delta \cdot \bar{\delta}) \simeq \omega \cdot c \simeq \omega$. Each of them is a change of parameter as in part 2, or the homotopy $\delta_{\le 1 - u} \cdot \overline{\delta_{\le 1 - u}}$ from $\delta \cdot \bar{\delta}$ to $c$, where $\delta_{\le v}(s) = \delta(v s)$. These formulas are continuous in all variables, so they give $g f \simeq \mathrm{id}$. The same laws for $\delta'$ in place of $\omega$ give $f g \simeq \mathrm{id}$. These homotopies keep the ends $y_0$ and $\varphi(x)$, so they stay in $F_x$.
:::

::: solution exr:fibr-product-action
1. Let $H \colon Y \times I \to B$ be a homotopy and $\tilde{h}_0 = (h_0, \varphi)$ a lift of $h_0$. Then $\tilde{H}(y, t) = (H(y, t), \varphi(y))$ is a lift that starts at $\tilde{h}_0$. So the projection is a Hurewicz fibration. For the homotopy $(x, t) \mapsto \gamma(t)$ on the fibre $\{ b_0 \} \times F$, the map $((b_0, x), t) \mapsto (\gamma(t), x)$ is a lift that starts at the inclusion. So $L_\gamma(b_0, x) = (b_1, x)$, which is $\mathrm{id}_F$. For a loop $\gamma$ at $b_0$ this gives $L_{\bar{\gamma}} = \mathrm{id}$. By part 1 of @prop:fibr-transport every transport is homotopic to it. So $[\gamma] \cdot [g] = [g]$ and $[\gamma] \cdot a = a$.
2. Let $\tilde{G}$ and $\tilde{G}'$ be the lifts that define $L_\gamma$ and $L'_\gamma$. On $Y = F_{b_0}$ let $\Gamma(x, t, u) = \gamma(t)$. Let $L$ be $\varphi_{b_0}(x)$ at $t = 0$, $\varphi(\tilde{G}(x, t))$ at $u = 0$, and $\tilde{G}'(\varphi_{b_0}(x), t)$ at $u = 1$. These agree at $t = 0$, and $p' \circ L = \Gamma$, since $p' \circ \varphi = p$. By @lem:fibr-square-lift for $p'$ there is a lift $\tilde{\Gamma}$ that extends $L$. On $t = 1$ it lies over $b_1$, so $(x, u) \mapsto \tilde{\Gamma}(x, 1, u)$ is a homotopy in $F'_{b_1}$ from $\varphi_{b_1} L_\gamma$ to $L'_\gamma \varphi_{b_0}$. Now let $\varphi \colon E \to B \times F$ be a fibre homotopy equivalence with inverse $\psi$. As in the answer to check question 3 of Section 2.6, $\varphi_{b_0}$ is a homotopy equivalence with the homotopy inverse $\psi_{b_0}$. For a loop $\gamma$ at $b_0$, part 1 gives $\varphi_{b_0} L_{\bar{\gamma}} \simeq L'_{\bar{\gamma}} \varphi_{b_0} \simeq \varphi_{b_0}$. So $L_{\bar{\gamma}} \simeq \psi_{b_0} \varphi_{b_0} L_{\bar{\gamma}} \simeq \psi_{b_0} \varphi_{b_0} \simeq \mathrm{id}$. By @thm:shom-homotopy-invariance, $(L_{\bar{\gamma}})_* = \mathrm{id}$ on $H_k(F_{b_0})$.
3. The covering $p(z) = z^2$ is a Hurewicz fibration by @exr:fibr-covering, with the fibre $\{ 1, -1 \}$ over $1$. Let $\omega(t) = e^{2 \pi i t}$. The lifts of $\bar{\omega}$ from $1$ and from $-1$ are $e^{- \pi i t}$ and $- e^{- \pi i t}$, so $L_{\bar{\omega}}$ exchanges $1$ and $-1$. A homotopy of maps into the discrete fibre is constant, so every transport along $\bar{\omega}$ does the same. So $[\omega]$ exchanges the two basis elements of $H_0(\{ 1, -1 \}) \cong \mathbb{Z}^2$. By part 2, $p$ is not fibre homotopy equivalent to any product, in particular not to $S^1 \times \{ 1, -1 \}$.
:::

::: solution exr:fibr-image
1. Let $b = p(e)$, and let $\beta$ be a path from $b$ to a point $b'$. The homotopy lifting property for the cube $I^0$, a point, lifts $\beta$ to a path that starts at $e$. Its end lies over $b'$, so $b' \in p(E)$. So $p(E)$ contains the path component of each of its points. The image of $p_*$ is the set of classes $[p(e)]$, that is, the set of path components that meet $p(E)$.
2. If $B$ is path-connected, it is its only path component. If $E$ is not empty, this component meets $p(E)$, so $p(E) = B$ by part 1.
3. Let $H \colon Y \times I \to S$ be a homotopy with a lift $\tilde{h}_0 \colon Y \to G$ of $h_0$. For each $y$ the path $t \mapsto H(y, t)$ starts in $G$. No path joins $G$ to $J$ (@prop:mcon-sine-curve), and $S$ is the disjoint union of $G$ and $J$. So the path stays in $G$. So $H$ maps into $G$, and it is continuous for the subspace topology. It is the required lift. The same argument works for $J$. The image $J$ is not open in $S$, since the points $(\frac{1}{2 \pi k + \pi / 2}, 1)$ of $G$ converge to $(0, 1) \in J$. The same sequence shows that the image $G$ is not closed.
4. Let $B$ be locally path-connected. By part 2 of @thm:tcon-open-path-connected, with $U = B$, each path component of $B$ is open. So $p(E)$ is open, as a union of path components. Its complement is also a union of path components, by part 1, so it is open, and $p(E)$ is closed.
:::

::: solution exr:fibr-so4-cover
1. The map $\Pi(p, q)$ is $\mathbb{R}$-linear, and $|p x \bar{q}| = |x|$. So $\Pi(p, q) \in O(4)$. Its entries are polynomials in the coordinates of $p$ and $q$, so $\Pi$ is continuous. The determinant of $\Pi(p, q)$ is $\pm 1$, it depends continuously on $(p, q)$, and it is $1$ at $(1, 1)$. Since $S^3 \times S^3$ is connected, $\Pi$ maps into $SO(4)$. From $\overline{q q'} = \bar{q}' \bar{q}$ we get $\Pi(p p', q q') x = p (p' x \bar{q}') \bar{q}$, so $\Pi$ is a homomorphism. If $p x \bar{q} = x$ for all $x$, then $x = 1$ gives $p = q$. Then $p x = x p$ for all $x$. A check on $x = i$ and $x = j$ shows that $p$ is real, so $p = \pm 1$. So the kernel is $\{ (1, 1), (-1, -1) \}$.
2. Let $A \in SO(4)$ and $a = A(1) \in S^3$. Let $B = \Pi(\bar{a}, 1) A$, so $B(1) = \bar{a} a = 1$. The orthogonal map $B$ fixes $1$, so it maps the imaginary quaternions to themselves, by a rotation $C$ with $\det C = \det B = 1$. The proof of @prop:covr-so3 identifies $S^3 / \{ \pm 1 \}$ with $SO(3)$, so $\rho$ is onto, and $C = \rho(q)$ for some $q \in S^3$. Both $B$ and $\Pi(q, q)$ fix $1$ and act on the imaginary part by $v \mapsto q v \bar{q}$. So $B = \Pi(q, q)$, and $A = \Pi(a, 1) \Pi(q, q) = \Pi(a q, q)$.
3. The group $\{ \pm (1, 1) \}$ acts freely on the Hausdorff space $S^3 \times S^3$ by $(p, q) \mapsto (-p, -q)$. By @lem:covr-finite-free and part 1 of @thm:covr-orbit, the quotient map onto the orbit space is a covering map with two sheets. By parts 1 and 2, $\Pi$ induces a continuous bijection from the orbit space onto $SO(4)$. The orbit space is compact and $SO(4)$ is Hausdorff, so this is a homeomorphism by @thm:tcpt-homeomorphism. So $\Pi$ is a covering map with two sheets. The space $S^3 \times S^3$ is simply connected by @prop:hhgp-product and @prop:hhgp-spheres, and it is locally path-connected. So $\pi_1(SO(4)) \cong \mathbb{Z}/2$ by part 3 of @thm:covr-orbit. For $i \ge 2$, @prop:hhgp-covering and @prop:hhgp-product give $\pi_i(SO(4)) \cong \pi_i(S^3) \times \pi_i(S^3)$. This agrees with part 2 of @prop:fibr-pi3, since $\pi_i(SO(3)) \cong \pi_i(S^3)$ for $i \ge 2$ by the covering $\rho$.
:::

::: solution exr:fibr-pi3-so
This route is our own, and we did not take it from a source. It follows the plan of part 5 of @prop:fibr-pi3: it finds the image of $\partial$. On $\mathbb{H}$ we use $\langle x, y \rangle = \operatorname{Re}(x \bar{y})$. Degrees of classes at other base points are taken after a rotation to $s_0$. A rotation lies in the path-connected group $SO(m + 1)$, so it has degree $1$ by part 2 of @thm:cell-degree-properties.

1. A reflection is orthogonal with determinant $-1$, so $\Theta(v) \in SO(5)$, and $\Theta$ is continuous. Since $(1, 0) \perp e_5$, we get $p \Theta(v) = r_v(e_5) = e_5 - 2 v_5 v$. With $v = (w, v_5)$ this is $(- 2 v_5 w, 1 - 2 v_5^2)$. On $\partial D$, where $v_5 = 0$, the value is $e_5$. Let $y = (y', y_5) \in S^4$ with $y \ne e_5$. The equation $p \Theta(v) = y$ with $v_5 > 0$ has the one solution $v_5 = \sqrt{(1 - y_5) / 2}$ and $w = - y' / (2 v_5)$. This $v$ lies in $D$, since $|w|^2 + v_5^2 = \frac{1 + y_5}{2} + \frac{1 - y_5}{2} = 1$, using $|y'|^2 = 1 - y_5^2$. So $p \Theta$ maps the interior of $D$ bijectively onto $S^4 \setminus \{ e_5 \}$. The induced map $D / \partial D \to S^4$ is a continuous bijection from a compact space to a Hausdorff space, so it is a homeomorphism.
2. The vectors $(w, 0)$ and $(1, 0)$ are orthogonal to $e_5$, so $\Theta(w, 0)$ fixes $e_5$. On $\mathbb{H}$ we have $r_1(x) = x - 2 \operatorname{Re}(x) = - \bar{x}$. We claim $r_w(y) = - w \bar{y} w$. For $y = w$ both sides are $-w$. For $y \perp w$, $y \bar{w}$ is imaginary, so $y \bar{w} = - w \bar{y}$, and $- w \bar{y} w = y \bar{w} w = y$. Both sides are linear, so the claim holds. So $\Theta(w, 0)(x) = r_w(- \bar{x}) = w x w$.
3. Let $R \in SO(4)$ map $s_0$ to $1$, and let $\lambda = R \circ \varphi_3 \colon I^3 \to S^3$. It maps $\partial I^3$ to $1$ and induces a homeomorphism $I^3 / \partial I^3 \to S^3$ (@lem:hhgp-cube-sphere). The maps $R$ with $R(s_0) = 1$ form a coset of a copy of $SO(3)$, which is path-connected. So the class $[\phi \circ \lambda]$ does not depend on $R$. Let $c(s', s_4) = (1 - s_4) \lambda(s') + s_4$ in the closed unit ball $D^4$ of $\mathbb{H}$, and let $h(x) = (x, \sqrt{1 - |x|^2})$, a homeomorphism $D^4 \to D$. Put $\kappa = h \circ c$. On the face $I^3 \times 0$ we have $\kappa = (\lambda(s'), 0) \in \partial D$. On $J^3$ we have $c = 1$, so $\kappa = (1, 0)$. Each point of the open ball lies on exactly one open chord from $1$ to a point of $S^3 \setminus \{ 1 \}$. So $c$ maps the interior of $I^4$ bijectively onto the open ball, and $\kappa$ maps it bijectively onto the interior of $D$. Let $f = p \circ \Theta \circ \kappa$. By part 1 it induces a continuous bijection $I^4 / \partial I^4 \to S^4$, which is a homeomorphism. So $\deg [f] = \pm 1$ by part 4 of @thm:cell-degree-properties, and $[f]$ generates $\pi_4(S^4, e_5)$ by the fact from Section 3.5. The map $\Theta \circ \kappa$ lifts $f$, and it sends $J^3$ to $\Theta(1, 0) = I$. By @eq:fibr-boundary, $\partial [f]$ is the class of $s' \mapsto \Theta(\lambda(s'), 0)$, which is $\phi \circ \lambda$ by part 2. So the image of $\partial$ is generated by $[\phi \circ \lambda]$.
4. The inverse of $\Phi$ is $\Psi(B) = (B(1), L_{\overline{B(1)}} B)$. For $B = \phi(w)$ we get $B(1) = w^2$ and $L_{\bar{w}^2} \phi(w)(x) = \bar{w} x w$. This is $\operatorname{diag}(\rho(\bar{w}), 1)$, with $\rho(q) v = q v \bar{q}$ as in G5. So $\Psi \circ \phi \circ \lambda = (\lambda^2, \rho \circ \chi \circ \lambda)$, where $\lambda^2(s) = \lambda(s)^2$ and $\chi(w) = \bar{w}$. By @cor:hhgp-h-space-sum for the group $S^3$, $[\lambda^2] = 2 [\lambda]$. The map $\chi$ is the restriction of a linear map that reverses three coordinates, so it has degree $(-1)^3 = -1$, by parts 1 and 6 of @thm:cell-degree-properties. So $[\chi \circ \lambda] = - [\lambda]$, by the degree isomorphism for $m = 3$. Let $a = [\lambda]$, a generator of $\pi_3(S^3)$, and $b = \rho_* a$, a generator of $\pi_3(SO(3))$ by @prop:hhgp-covering. By @prop:hhgp-product, the class of $\phi$ is $(2 a, - b)$, which is $(2, -1)$ in $\mathbb{Z}^2$.
5. By part 5 of @prop:fibr-pi3, $\pi_3(SO(5)) \cong \mathbb{Z}^2 / \langle (2, -1) \rangle$. The homomorphism $(m, n) \mapsto m + 2 n$ from $\mathbb{Z}^2$ to $\mathbb{Z}$ is onto, and its kernel is $\{ (- 2 n, n) \} = \langle (2, -1) \rangle$. So $\pi_3(SO(5)) \cong \mathbb{Z}$, and $\pi_3(SO(n)) \cong \mathbb{Z}$ for all $n \ge 5$ by the same part. The class of $q \mapsto L_q = \Phi(q, I)$ is $(1, 0)$, and it maps to a generator. The inclusion $C \mapsto \operatorname{diag}(C, 1) = \Phi(1, C)$ of $SO(3)$ sends $b$ to $(0, 1)$, which maps to $2$. So a generator of $\pi_3(SO(3))$ maps to twice a generator of $\pi_3(SO(5))$, up to sign.
:::
