---
title: Values on a hyperplane, poles, and values at points
---

For the first three results of this section we need no bounds. We need only that the equation has a solution.

::: definition def:lvpb-condition-d (Condition (D)) {lean="none: not in Mathlib"}
An open set $\Omega \subseteq \mathbb{C}^n$ satisfies *condition (D)* if each $(0, 1)$-form $f$ on $\Omega$ with smooth coefficients and $\bar\partial f = 0$ is $\bar\partial u$ for some $u \in C^\infty(\Omega)$.
:::

By part 2 of @thm:dbar-smooth each pseudoconvex $\Omega$ satisfies (D). A biholomorphic map carries (D) from one set to the other, since by part 3 of @prop:hsev-dbar pullback commutes with $\bar\partial$.

## Extension from a hyperplane

Write $z = (z', z_n)$ with $z' \in \mathbb{C}^{n-1}$. The *slice* of $\Omega$ is the open set $\omega = \{ z' \in \mathbb{C}^{n-1} : (z', 0) \in \Omega \}$. It can be empty, and it need not be connected if $\Omega$ is.

::: theorem thm:lvpb-hyperplane (Extension from a hyperplane) {lean="none: not in Mathlib"}
Let $n \ge 2$, let $\Omega \subseteq \mathbb{C}^n$ be an open set that satisfies (D), for example a pseudoconvex one, and let $\omega = \{ z' \in \mathbb{C}^{n-1} : (z', 0) \in \Omega \}$. Then for each $f \in \mathcal{O}(\omega)$ there is $F \in \mathcal{O}(\Omega)$ with $F(z', 0) = f(z')$ for all $z' \in \omega$.
:::

The function $f(z')$, which does not depend on $z_n$, is an extension already, but only at the points above and below the slice. We cut it off and correct it with a term that has the factor $z_n$.

::: proof
*Two closed sets.* Let $E_1 = \Omega \cap \{ z_n = 0 \}$ and $E_2 = \{ z \in \Omega : z' \notin \omega \}$. The first set is closed in $\Omega$. The second is closed in $\Omega$ too, since it is the preimage of the closed set $\mathbb{C}^n \setminus \Omega$ under the continuous map $z \mapsto (z', 0)$. A point of $E_1$ has $z' \in \omega$, so $E_1 \cap E_2 = \emptyset$.

*The cut-off function.* The open sets $\Omega \setminus E_2$ and $\Omega \setminus E_1$ cover $\Omega$. Let $\chi$ and $1 - \chi$ be a smooth partition of unity with supports in these two sets, by @thm:pou-partition-exists. Then $\chi = 1$ near $E_1$ and $\chi = 0$ near $E_2$. So $\chi(z) f(z')$, continued by 0 to $E_2$, is a smooth function on $\Omega$.

*The error.* Put
$$ g(z) = \frac{f(z')}{z_n} \, \bar\partial\chi(z) , $$ {#eq:lvpb-hyperplane}
and $g = 0$ near $E_1$ and near $E_2$. This is a smooth form on all of $\Omega$: the factor $1/z_n$ does no harm, because $\bar\partial\chi = 0$ near $E_1$. Outside $E_1 \cup E_2$ we have $g = \bar\partial(\chi f / z_n)$, so $\bar\partial g = 0$. By (D) there is $u \in C^\infty(\Omega)$ with $\bar\partial u = g$. Let
$$ F(z) = \chi(z) f(z') - z_n u(z) . $$
Then $\bar\partial F = f \, \bar\partial\chi - z_n g = 0$, so $F \in \mathcal{O}(\Omega)$. For $z_n = 0$ we have $\chi = 1$ and $F(z', 0) = f(z')$.
:::

The theorem gives no bound for $F$. Chapter 12 finds an extension with an $L^2$ bound.

::: example ex:lvpb-slice (A slice without extension)
Let $H$ be the Hartogs figure @eq:dhol-figure, the set of all $(z, w) \in \Delta^2$ with $\lvert z \rvert < a$ or $\lvert w \rvert > b$. Its slice for $w = 0$ is the disc $\lvert z \rvert < a$. The function $f(z) = \frac{1}{z - a}$ is holomorphic on the slice. Suppose that $F \in \mathcal{O}(H)$ satisfies $F(z, 0) = f(z)$. By @thm:hart-figure $F$ extends to $\Delta^2$, so $F(z, 0)$ is bounded near $z = a$. But $f$ is not bounded there. So $f$ has no extension, and $H$ does not satisfy (D). @fig:lvpb-slice shows the slice.
:::

::: figure fig:lvpb-slice {fig=n15-lvpb-slice width=0.95 panels=2}
Left: the Hartogs figure with $a = 0.4$ and $b = 0.6$ in the plane of $\lvert z \rvert$ and $\lvert w \rvert$. The slice $w = 0$ is the thick segment, and it ends at a point $(a, 0)$ that is not in $H$. Right: the proof of @prop:lvpb-converse. The segment from $v$ to $p$ leaves $\Omega$ at $q$. The function on the line through $v$ and $q$ has its pole at $q$.
:::

The argument of the example works for each open set that is not a domain of holomorphy. This is the converse that we named in Section 6.4.

::: proposition prop:lvpb-converse (From the equation to the domain) {lean="none: not in Mathlib"}
Let $\Omega \subseteq \mathbb{C}^2$ be open and satisfy (D). Then $\Omega$ is a domain of holomorphy.
:::

::: proof
Suppose that $\Omega$ is not a domain of holomorphy. Then there are $V$ and $W$ as in @def:dhol-domain such that for each $f \in \mathcal{O}(\Omega)$ there is $g \in \mathcal{O}(V)$ with $g = f$ on $W$. Let $C$ be a component of $V \cap \Omega$ that meets $W$. By @lem:dhol-boundary $g = f$ on $C$, and there is a point $p \in V \cap \partial C$ with $p \notin \Omega$.

*A line with a pole.* Let $B \subseteq V$ be a ball with center $p$, and choose $v \in B \cap C$. On the segment from $v$ to $p$ let $q$ be the first point that is not in $\Omega$. It exists, since the complement of $\Omega$ is closed and contains $p$, and $q \ne v$. The segment from $v$ to $q$ without $q$ lies in $B \cap \Omega \subseteq V \cap \Omega$. It is connected and contains $v \in C$, so it lies in $C$.

*The function.* After an affine change of coordinates we have $q = (0, 0)$, and the complex line through $v$ and $q$ is $\{ w = 0 \}$. Condition (D) is still true. The slice $\omega$ does not contain 0. So $\frac1z$ is holomorphic on $\omega$, and by @thm:lvpb-hyperplane there is $F \in \mathcal{O}(\Omega)$ with $F(z, 0) = \frac1z$. Let $g \in \mathcal{O}(V)$ be the function with $g = F$ on $W$, and so on $C$. Since $q \in V$, the function $g$ is bounded near $q$. But on the segment, which lies in $C$, we have $g = F = \frac1z$, and this goes to $\infty$ at $q$. This is a contradiction.
:::

So for open sets in $\mathbb{C}^2$ condition (D) is equivalent to pseudoconvexity. For $n \ge 3$ this is false. @exr:lvpb-three shows it for $\mathbb{C}^3 \setminus \{ (0, 0, 0) \}$, and @exr:lvpb-converse-n has a condition for each $n$ that is sufficient.

## The first problem of Cousin

In one variable we can prescribe the poles of a function together with its principal parts. In several variables the poles are not isolated, and a principal part is not a finite sum. So we prescribe the function itself near each point, up to a holomorphic function.

A *meromorphic function* on an open set $U \subseteq \mathbb{C}^n$ is given near each point as a quotient $g/h$ of holomorphic functions, where $h$ is 0 on no nonempty open set. Two quotients $g/h$ and $g_1/h_1$ are the same if $g h_1 = g_1 h$.

::: definition def:lvpb-cousin-one (First Cousin problem) {lean="none: not in Mathlib"}
Let $(U_i)$ be an open cover of the open set $\Omega \subseteq \mathbb{C}^n$. Let $m_i$ be meromorphic functions on $U_i$ such that $m_i - m_j$ is holomorphic on $U_i \cap U_j$ for all $i, j$. The **first Cousin problem** for these data asks for a meromorphic function $m$ on $\Omega$ such that $m - m_i$ is holomorphic on $U_i$ for all $i$.
:::

::: theorem thm:lvpb-cousin-one (First Cousin problem) {lean="none: not in Mathlib"}
Let $\Omega \subseteq \mathbb{C}^n$ be an open set that satisfies (D), for example a pseudoconvex one. Then each first Cousin problem on $\Omega$ has a solution.
:::

::: proof
Let $g_{ij} = m_i - m_j \in \mathcal{O}(U_i \cap U_j)$. Then $g_{ii} = 0$, and on $U_i \cap U_j \cap U_k$, as in @fig:lvpb-cover,
$$ g_{ij} + g_{jk} + g_{ki} = 0 , \qquad g_{ij} = - g_{ji} . $$ {#eq:lvpb-cocycle}
We look for holomorphic $a_i$ on $U_i$ with $a_i - a_j = g_{ij}$. Then $m_i - a_i = m_j - a_j$ on $U_i \cap U_j$, and these functions together are the solution $m$.

*Smooth solution.* Let $(\phi_k)$ be a smooth partition of unity with the support of $\phi_k$ in $U_k$, by @thm:pou-partition-exists. On $U_i$ let
$$ h_i = \sum_k \phi_k \, g_{ik} , $$ {#eq:lvpb-split}
where $\phi_k g_{ik}$ is 0 at the points of $U_i$ outside the support of $\phi_k$. The sum is locally finite, so $h_i \in C^\infty(U_i)$. By @eq:lvpb-cocycle $g_{ik} - g_{jk} = g_{ij}$, and so $h_i - h_j = \sum_k \phi_k g_{ij} = g_{ij}$ on $U_i \cap U_j$.

*Holomorphic solution.* Since $g_{ij}$ is holomorphic, $\bar\partial h_i = \bar\partial h_j$ on $U_i \cap U_j$. So there is one smooth form $f$ on $\Omega$ with $f = \bar\partial h_i$ on each $U_i$, and $\bar\partial f = 0$. Let $u \in C^\infty(\Omega)$ with $\bar\partial u = f$, and put $a_i = h_i - u$. Then $a_i \in \mathcal{O}(U_i)$ and $a_i - a_j = h_i - h_j = g_{ij}$.
:::

::: figure fig:lvpb-cover {fig=n15-lvpb-cover width=0.95 panels=2}
Left: three sets of a cover. On each overlap there is a holomorphic difference, and on the triple overlap the three differences have the sum 0. Right: the smooth functions $h_1$ and $h_2$ for two intervals and the difference $g_{12} = 1$. The function $\phi_1$ goes from 1 to 0 inside the overlap.
:::

The smooth functions $h_i$ have the right differences, and they exist on each open set. Only the last step uses (D).

::: example ex:lvpb-cousin-fails (Two pieces of data on the punctured space)
Let $\Omega = \mathbb{C}^2 \setminus \{ (0, 0) \}$, $U_1 = \{ z \ne 0 \}$ and $U_2 = \{ w \ne 0 \}$, with $m_1 = \frac{1}{zw}$ and $m_2 = 0$. The difference $g_{12} = \frac{1}{zw}$ is holomorphic on $U_1 \cap U_2$.

*The proof in this case.* Let $N = \lvert z \rvert^2 + \lvert w \rvert^2$. In the place of a partition of unity we take $\phi_1 = \lvert z \rvert^2 / N$ and $\phi_2 = \lvert w \rvert^2 / N$. Then $h_1 = \frac{\bar w}{zN}$ and $h_2 = - \frac{\bar z}{wN}$. By @eq:hart-first and @eq:hart-second both have the same image under $\bar\partial$, the form of @eq:hart-form. By @prop:hart-punctured this form is not $\bar\partial u$ on $\Omega$.

*No solution.* So the proof stops here, and in fact there is no solution. Suppose that $a_1 - a_2 = \frac{1}{zw}$ with $a_i \in \mathcal{O}(U_i)$. The set $U_1$ contains points with $w = 0$. By part 2 of @thm:hart-laurent the Laurent series of $a_1$ has no negative powers of $w$. The series of $a_2$ has no negative powers of $z$. So the coefficient of $z^{-1} w^{-1}$ in $a_1 - a_2$ is 0, and not 1.
:::

## Values at points

The last problem of this section needs weights again, now with poles. A pole of order $n + k$ kills all derivatives up to the order $k$.

::: lemma lem:lvpb-jet (Zeros of higher order from the weight) {lean="none: not in Mathlib"}
Let $k \ge 0$ be an integer, and let $u$ be holomorphic on a neighborhood $U$ of $a \in \mathbb{C}^n$ with
$$ \int_U \lvert u \rvert^2 \, \lvert z - a \rvert^{-2(n + k)} \, d\lambda < \infty . $$ {#eq:lvpb-jet}
Then all derivatives $\partial^\nu u(a)$ with $\lvert \nu \rvert \le k$ are 0.
:::

::: proof
We may take $a = 0$. Let $B$ be a ball with center 0 and radius $r$ whose closure lies in a polydisc $P$ with center 0 and $\overline P \subset U$. By @thm:hsev-taylor $u = \sum_j P_j$ on $P$, where $P_j$ is the part of the Taylor series of degree $j$. The series converges uniformly on $\overline B$.

*Orthogonality.* Let $0 < \varrho \le r$ and let $S_\varrho$ be the sphere of radius $\varrho$ with its surface measure $\sigma$. The map $z \mapsto e^{i\theta} z$ preserves $\sigma$. It multiplies $P_j \overline{P_l}$ by $e^{i(j - l)\theta}$. So $\int_{S_\varrho} P_j \overline{P_l} \, d\sigma = 0$ for $j \ne l$. The uniform convergence allows us to integrate term by term, and
$$ \int_{S_\varrho} \lvert u \rvert^2 \, d\sigma = \sum_{j=0}^\infty \int_{S_\varrho} \lvert P_j \rvert^2 \, d\sigma = \sum_{j=0}^\infty c_j \, \varrho^{2j + 2n - 1} , \qquad c_j = \int_{S_1} \lvert P_j \rvert^2 \, d\sigma . $$

*The integral.* All terms are $\ge 0$, so by @thm:mct-monotone we may exchange the sum and the integral over $\varrho$. In polar coordinates, @thm:cvar-polar,
$$ \int_B \lvert u \rvert^2 \lvert z \rvert^{-2(n + k)} \, d\lambda = \sum_{j=0}^\infty c_j \int_0^r \varrho^{2j - 2k - 1} \, d\varrho . $$ {#eq:lvpb-jet-sum}
For $j \le k$ the integral on the right is $\infty$. So $c_j = 0$ for these $j$. Then $P_j = 0$ on $S_1$, and since $P_j$ is homogeneous, $P_j = 0$.
:::

For $k = 0$ this is @lem:dbar-vanish for holomorphic $u$.

::: theorem thm:lvpb-interpolation (Values and derivatives at points) {lean="none: not in Mathlib"}
Let $\Omega \subseteq \mathbb{C}^n$ be pseudoconvex. Let $\{ a_j : j \in J \} \subset \Omega$ be a set of distinct points that has no limit point in $\Omega$. For each $j$ let $k_j \ge 0$ be an integer and $P_j$ a polynomial of degree at most $k_j$. Then there is $F \in \mathcal{O}(\Omega)$ with
$$ \partial^\nu F(a_j) = \partial^\nu P_j(a_j) \qquad \text{for all } j \in J \text{ and all } \nu \text{ with } \lvert \nu \rvert \le k_j . $$ {#eq:lvpb-interpolation}
:::

The numbers $k_j$ may be unbounded. With $k_j = 0$ we prescribe values only.

::: proof
We correct a smooth solution, with a weight that has a pole of the right order at each $a_j$.

**Step 1: small balls.** Let $4 r_j$ be the minimum of 1, of the distance from $a_j$ to the other points, and of the distance from $a_j$ to $\mathbb{C}^n \setminus \Omega$. Then $r_j > 0$. The closed balls $B_j$ with center $a_j$ and radius $r_j$ lie in $\Omega$ and are disjoint. Each compact $K \subset \Omega$ meets only finitely many of them. Otherwise infinitely many $a_j$ have a distance at most $r_j \le 1$ to $K$, and they have a limit point $a \in \mathbb{C}^n$. By hypothesis $a \notin \Omega$. So $r_j \to 0$ along a sequence with $a_j \to a$, and then $a \in K$, a contradiction.

**Step 2: a smooth solution.** Let $\theta_j$ be smooth with compact support in the interior of $B_j$, with $0 \le \theta_j \le 1$ and $\theta_j = 1$ near $a_j$. Then $G = \sum_j \theta_j P_j$ is smooth on $\Omega$ and satisfies @eq:lvpb-interpolation. The form $g = \bar\partial G$ is closed, and it is 0 near each $a_j$.

**Step 3: the weight.** Let
$$ \psi(z) = \sum_j 2 (n + k_j) \, \theta_j(z) \log \lvert z - a_j \rvert . $$ {#eq:lvpb-poles}
It is smooth outside the points $a_j$, and near $a_j$ it is equal to $2(n + k_j) \log \lvert z - a_j \rvert$. The Levi form of $\psi$ is $\ge 0$ near the points $a_j$, except at the points themselves. Outside these neighborhoods it is $\ge -M(z) \lvert w \rvert^2$ with a continuous $M \ge 0$. Let $p$ be the function of @thm:plsh-exhaustion for $K = \emptyset$. It has a minimum. As in step 2 for @thm:dbar-hormander, we choose $\chi$ convex, increasing and smooth, and so fast that
$$ \chi'(p) \, L_p(z; w) \ge M \lvert w \rvert^2 \qquad \text{and} \qquad \int_\Omega \lvert g \rvert^2 e^{-\psi - \chi(p)} \, d\lambda < \infty . $$ {#eq:lvpb-fast}
This is possible, because $M$, $\lvert g \rvert^2 e^{-\psi}$ and the inverse of the least eigenvalue of $L_p$ are bounded on each compact set $\{ p \le m \}$. The function $\varphi = \psi + \chi(p)$ is plurisubharmonic on $\Omega$: outside the $a_j$ by its Levi form, and near $a_j$ as a sum of two plurisubharmonic functions.

**Step 4: the correction.** By part 3 of @thm:dbar-smooth there is $u \in C^\infty(\Omega)$ with $\bar\partial u = g$ and a finite integral of $\lvert u \rvert^2 e^{-\varphi} (1 + \lvert z \rvert^2)^{-2}$. Near $a_j$ we have $g = 0$, so $u$ is holomorphic there. The factor of $\lvert u \rvert^2$ is at least a positive constant times $\lvert z - a_j \rvert^{-2(n + k_j)}$. By @lem:lvpb-jet the derivatives of $u$ of order at most $k_j$ are 0 at $a_j$. So $F = G - u$ is holomorphic and has the right derivatives.
:::

::: example ex:lvpb-growth (Fast growth along a sequence)
The points $(m, 0) \in \mathbb{C}^2$, $m = 0, 1, 2, \ldots$, have no limit point. So there is an entire function $F$ on $\mathbb{C}^2$ with $F(m, 0) = m!$ for all $m$. One such function is
$$ F(z, w) = \frac{\sin \pi z}{\pi} \biggl( \frac1z + \sum_{m=1}^\infty \frac{(-1)^m \, m!}{z - m} \Bigl( \frac zm \Bigr)^{2m} \biggr) . $$ {#eq:lvpb-factorial}
On a disc $\lvert z \rvert \le R$ the factor $m! \, \lvert z/m \rvert^{2m} \le (R^2/m)^m$ makes the series converge. The poles at the integers $m \ge 0$ are removed by the zeros of the sine, and near $z = m$ we have $\frac1\pi \sin \pi z \approx (-1)^m (z - m)$. So $F(m, w) = m!$. Between the integers it is not $\int_0^\infty t^z e^{-t} \, dt$: we have $F(\frac12, w) \approx 0.794$, but the integral is $\frac12 \sqrt\pi \approx 0.886$ for $z = \frac12$.
:::

The theorem gives a second proof that $\Omega$ is holomorphically convex. If $\hat K_\Omega$ were not compact, it would contain a sequence without a limit point in $\Omega$. A function with the value $j$ at the $j$-th point is not bounded on the hull, but it is bounded on $K$.

::: check chk:lvpb-cousin
1. In the proof of @thm:lvpb-hyperplane, why is it not sufficient that $\chi = 1$ on $E_1$ only? Where do we need $\chi = 1$ near $E_1$?
2. Let $\Omega = \mathbb{C}$. Which theorem on one variable is @thm:lvpb-cousin-one? How do we get the cover from a list of poles and principal parts?
3. Let $n = 2$ and $k = 1$. For which of the functions $u = z$, $u = zw$, $u = w^2$, $u = z + w^3$ is the integral @eq:lvpb-jet near 0 finite?
4. In step 3 for @thm:lvpb-interpolation, why does the integral of $\lvert g \rvert^2 e^{-\psi}$ over a compact set converge although $e^{-\psi}$ has poles?
:::
