---
title: Solutions
---

## Check yourself

::: answer chk:lvpb-opening
1. The function $\frac{1}{z - p}$. It is holomorphic on $\mathbb{C} \setminus \{ p \}$, and $p \notin \Omega$, so it is a function on all of $\Omega$.
2. It is 0 where $\chi$ is constant: near $p$ and outside the support of $\chi$. The support of $\bar\partial\chi$ surrounds $p$, so it meets $\partial\Omega$. In general it is not a compact subset of $\Omega$.
:::

::: answer chk:lvpb-separate
1. In step 3. Without the pole we do not know $u(a)$. So $F(a) = 1 - u(a)$ need not be 1, and it could be 0.
2. On the right side there is the factor $\lvert \bar\partial\chi \rvert^2$, which is 0 near $a$. On its support $S$ the function $\lvert z - a \rvert^{-2n}$ is bounded.
3. The hull $\hat K_\Omega$ is the closed unit disc, and it contains 0. Take $\Omega' = \mathbb{C} \setminus \{ 0 \}$ and $a = 0.1$. The functions $z$ and $1/z$ show that the hull of $K$ in $\Omega'$ is $K$, so the lemma applies to $a$.
:::

::: answer chk:lvpb-theorem
1. Suppose that $V$ and $W$ are as in @def:dhol-domain, and take $C$ and $p \in V \cap \partial C$ from @lem:dhol-boundary. The function $\frac{1}{z - p}$ is not bounded on $C$ near $p$, so it has no extension to $V$.
2. No. It is the set $\lvert w \rvert < e^{-v(z)}$ with $v = - \log(1 + \lvert z \rvert^2)$. The function $-v$ is strictly subharmonic, so $v$ is not subharmonic.
3. By @prop:plsh-narasimhan there is a neighborhood $U$ of $p$ such that $\Omega \cap U$ is biholomorphic to a convex set. So $\Omega \cap U$ is a domain of holomorphy. By @thm:lvpb-levi all of $\Omega$ is one, also if other boundary points are weak.
:::

::: answer chk:lvpb-consequences
1. Yes, by part 2 of @prop:dhol-operations. This is from Chapter 3, and we need nothing from this chapter.
2. Let $U$ be a neighborhood of $p$. By part 2 of @cor:hart-isolated each function in $\mathcal{O}(\Omega \cap U)$ extends to $p$, so it is bounded near $p$. So the new hypothesis fails at $p$. This agrees with the fact that $\Omega$ is not a domain of holomorphy.
3. It is the disc $\{ (z, 0) : \lvert z \rvert \le 1 \}$ for each $k$. The function $w$ is 0 on $K$ and $z$ has absolute value 1 there, so the hull lies in the disc. The disc lies in $\Omega_k$, and the maximum principle on it gives the other inclusion. It does not depend on $k$.
:::

::: answer chk:lvpb-runge
1. Yes, by the functions $z$ and $1/z$. The theorem says that $f$ is a uniform limit on $K$ of functions that are holomorphic on $\mathbb{C} \setminus \{ 0 \}$. Here the partial sums of the Taylor series of $f$ at 0 are such functions.
2. For $\bar\partial(\chi f) = f \, \bar\partial\chi$ we need $\bar\partial f = 0$ on the support of $\chi$, and this support is a compact subset of $U$ that contains $\{ p \le 0 \}$.
3. Yes. By @thm:hsev-taylor the partial sums of the Taylor series at 0 converge uniformly on each compact subset of $\Omega_1$, and they are polynomials.
:::

::: answer chk:lvpb-cousin
1. The form $g$ has the factor $1/z_n$. If $\chi = 1$ only on $E_1$, then $\bar\partial\chi / z_n$ need not be bounded or smooth near $E_1$. If $\chi = 1$ near $E_1$, then $g = 0$ there.
2. Mittag-Leffler's theorem. Let $a_j$ be the poles, a set without limit points, and $q_j$ the principal part at $a_j$. Let $U_j$ be $\mathbb{C}$ without all the poles except $a_j$, and $m_j = q_j$ on $U_j$.
3. The weight is $\lvert (z, w) \rvert^{-6}$. By @lem:lvpb-jet the function and its first derivatives must be 0 at the origin, and @eq:lvpb-jet-sum shows that this is sufficient. So the integral is finite for $zw$ and for $w^2$ only.
4. The form $g$ is 0 near each $a_j$, and only finitely many $a_j$ lie in the compact set. Outside these neighborhoods $e^{-\psi}$ is continuous.
:::

::: answer chk:lvpb-cousin-two
1. The function $\beta_i$ is only continuous. So $\bar\partial\beta_i$ is a distribution and need not be a smooth form, and part 2 of @thm:dbar-smooth does not apply.
2. For both pieces the function $w - z - 1$ is a solution. Its number $n_h$ grows by 1 at $\theta = \frac{2\pi}3$ and falls by 1 at $\theta = \frac{4\pi}3$. After a full turn it has its first value again.
3. $f = z - \frac32$.
:::

::: answer chk:lvpb-limits
1. In the $j$-th derivative the term with the number $k$ is at most $2^{jk} 2^{-k^2}$ for $\lvert z \rvert \le 1$. The sum over $k$ converges, so the differentiated series converges uniformly.
2. The step with $- \log d_{\Omega_k}$. The distance to the boundary is defined with the norm of $\mathbb{C}^n$, and the domains must lie in one space $\mathbb{C}^n$.
3. Here $q = 0$, and $h_1 = f/g_1$ where $g_1 \ne 0$. The theorem says: if $\int \lvert f/g_1 \rvert^2 e^{-\psi}$ is finite, then $f/g_1$ extends holomorphically over the zeros of $g_1$.
:::

::: solution exr:lvpb-five
1. Yes. It is the intersection of $B$ with the preimage of $\mathbb{C} \setminus \{ 0 \}$ under $z$. Use parts 1, 2 and 4 of @prop:dhol-operations.
2. No. By part 2 of @cor:hart-isolated each holomorphic function extends to $B$.
3. Yes. It is the preimage of $\Delta$ under $w e^{-z}$. We can also use @prop:plsh-hartogs-domain with $v = - \operatorname{Re} z$.
4. No. By part 1 of @cor:hart-isolated each holomorphic function extends to the ball of radius 2.
5. No. It is a complete Reinhardt domain, and its image under the logarithm is $\{ s < 0 \text{ or } t < 0 \}$. This set contains $(2, -1)$ and $(-1, 2)$, but not the midpoint $(\frac12, \frac12)$. Use @thm:dhol-reinhardt.
:::

::: solution exr:lvpb-ball-point
Let $\ell(z) = \lvert a \rvert^{-2} \sum_j z_j \bar a_j$. Then $\ell(a) = 1$, and $\lvert \ell \rvert \le 1/\lvert a \rvert$ on $K$ by the inequality of Cauchy and Schwarz. So $F = \ell^m$ has $\lvert F \rvert \le \lvert a \rvert^{-m}$ on $K$, and we take $m$ large.

For $\lvert a \rvert = 2$ we need $2^{-m} \le 0.001$. Since $2^{-9} \approx 0.00195$ and $2^{-10} \approx 0.00098$, the degree is $m = 10$.
:::

::: solution exr:lvpb-integer-poles
Let $U_n = \mathbb{C} \setminus \{ k \in \mathbb{Z} : k \ne n \}$ and $m_n = \frac{1}{z - n}$ on $U_n$. These sets are open and cover $\mathbb{C}$. For $n \ne k$ the set $U_n \cap U_k$ contains no integer, so $m_n - m_k$ is holomorphic there.

One solution is $\pi \cot \pi z = \pi \cos \pi z / \sin \pi z$. Its poles are the integers, and near $n$ the quotient is $\frac{1}{z - n}$ plus a holomorphic function, since $\sin \pi z = (-1)^n \pi (z - n) + \cdots$ and $\cos \pi z = (-1)^n + \cdots$ with no linear term.

The difference of two solutions is holomorphic on each $U_n$, so it is entire. All solutions are $\pi \cot \pi z + h$ with $h$ entire.
:::

::: solution exr:lvpb-plane-pairs
1. Yes, by the partial sums of the Taylor series at 0.
2. Yes, by the partial sums of the Laurent series at 0. They are holomorphic on $\mathbb{C} \setminus \{ 0 \}$ and converge uniformly on compact subsets of the annulus.
3. No. Let $f = \frac1z$ and $K = \{ \lvert z \rvert = \frac32 \}$. For $F$ holomorphic on $\{ \lvert z \rvert < 2 \}$ the integral of $F$ over $K$ is 0, but the integral of $f$ is $2\pi i$. The length of $K$ is $3\pi$, so $\max_K \lvert F - f \rvert \ge \frac23$.
:::

::: solution exr:lvpb-convex-hull
Polynomials are functions in $\mathcal{O}(\Omega)$, so $\hat K_\Omega \subseteq \hat K$.

Let $L$ be the closed convex hull of $K$. It is compact and lies in $\Omega$, and by Section 3.8 it is polynomially convex. So $\hat K \subseteq \hat L = L \subset \Omega$. Let $a \in \hat K$ and $f \in \mathcal{O}(\Omega)$. By the Oka-Weil theorem there are polynomials $P_j \to f$ uniformly on $L$. From $\lvert P_j(a) \rvert \le \max_K \lvert P_j \rvert$ we get $\lvert f(a) \rvert \le \max_K \lvert f \rvert$ in the limit. So $a \in \hat K_\Omega$.
:::

::: solution exr:lvpb-two-functions
The functions $\phi_j$ are smooth, since the denominator has no zeros, and $\phi_1 f_1 + \phi_2 f_2 = 1$. For each function $u$ the functions $a_1 = \phi_1 - u f_2$ and $a_2 = \phi_2 + u f_1$ satisfy $a_1 f_1 + a_2 f_2 = 1$. They are holomorphic if
$$ f_2 \, \bar\partial u = \bar\partial \phi_1 \qquad \text{and} \qquad f_1 \, \bar\partial u = - \bar\partial \phi_2 . $$

Put $\theta = \phi_2 \, \bar\partial\phi_1 - \phi_1 \, \bar\partial\phi_2$. From $\phi_1 f_1 + \phi_2 f_2 = 1$ we get $f_1 \, \bar\partial\phi_1 + f_2 \, \bar\partial\phi_2 = 0$. So
$$ f_2 \, \theta = \phi_2 f_2 \, \bar\partial\phi_1 + \phi_1 f_1 \, \bar\partial\phi_1 = \bar\partial\phi_1 , \qquad f_1 \, \theta = - \phi_2 f_2 \, \bar\partial\phi_2 - \phi_1 f_1 \, \bar\partial\phi_2 = - \bar\partial\phi_2 . $$

The first equation gives $f_2 \, \bar\partial\theta = 0$ and the second one $f_1 \, \bar\partial\theta = 0$. Since $f_1$ and $f_2$ have no common zero, $\bar\partial\theta = 0$. By part 2 of @thm:dbar-smooth there is a smooth $u$ with $\bar\partial u = \theta$.
:::

::: solution exr:lvpb-two-sets
The functions $f_1, \ldots, f_k, g_1, \ldots, g_l$ have no common zero. By @exr:lvpb-more-functions there are $a_j, b_j \in \mathcal{O}(\Omega)$ with $\sum_j a_j f_j + \sum_j b_j g_j = 1$. Let $F = \sum_j a_j f_j$. On $Z$ all $f_j$ are 0, so $F = 0$. On $Z'$ all $g_j$ are 0, so $F = 1$.
:::

::: solution exr:lvpb-two-balls
If one of the sets is empty, the other one is convex, and we are done by Section 3.8. Two disjoint compact convex sets are separated by a real hyperplane. So there are a complex linear function $\ell$ and $c \in \mathbb{R}$ with $\operatorname{Re} \ell < c$ on $K_1$ and $\operatorname{Re} \ell > c$ on $K_2$. The sets $L_j = \ell(K_j)$ are compact and convex, and they are disjoint.

*The plane set.* The complement of $L = L_1 \cup L_2$ is connected. Through each point outside $L_1$ with $\operatorname{Re} \zeta \le c$ goes a line that does not meet $L_1$. We go to infinity along this line, in a direction in which $\operatorname{Re} \zeta$ does not grow, and we do not meet $L$. The same is true on the other side, and outside a large disc everything is connected. By @cor:lvpb-runge-plane $L$ is polynomially convex.

*The hull.* Let $K = K_1 \cup K_2$ and $a \in \hat K$. For each polynomial $q$ in one variable, $q \circ \ell$ is a polynomial. So $\ell(a) \in \hat L = L$, say $\ell(a) \in L_1$. Suppose that $a \notin K_1$. Since $K_1$ is polynomially convex, there is a polynomial $P$ with $P(a) = 1$ and $\lvert P \rvert \le \frac14$ on $K_1$, after division by $P(a)$ and a power. Let $M = \max_{K_2} \lvert P \rvert$.

The function that is 1 near $L_1$ and 0 near $L_2$ is holomorphic near $L$. So by @cor:lvpb-runge-plane there is a polynomial $q$ with $\lvert q - 1 \rvert \le \eta$ on $L_1$ and $\lvert q \rvert \le \eta$ on $L_2$, where $\eta > 0$ is as small as we like. For $F = P \cdot (q \circ \ell)$ we have $\lvert F(a) \rvert \ge 1 - \eta$, but $\lvert F \rvert \le \frac14 (1 + \eta)$ on $K_1$ and $\lvert F \rvert \le M \eta$ on $K_2$. For small $\eta$ this contradicts $a \in \hat K$. So $a \in K_1$.
:::

::: solution exr:lvpb-cousin-ball
A homeomorphism from $\Omega$ to $\mathbb{R}^{2n}$ carries the cover and the continuous functions $g_{ij}$ to $\mathbb{R}^{2n}$. For the ball we can take $z \mapsto z/(1 - \lvert z \rvert)$. A *solution* on $X \subseteq \mathbb{R}^{2n}$ is a family of continuous $c_i \colon U_i \cap X \to \mathbb{C} \setminus \{ 0 \}$ with $c_i = g_{ij} c_j$.

1. On a box $Q \subseteq U_k$ take $c_i = g_{ik}$. Then $c_i = g_{ij} \, g_{jk} = g_{ij} c_j$.
2. Let the hyperplane cut $Q$ into $Q'$ and $Q''$ with the common face $E$, and let $c'$ and $c''$ be solutions there. On $U_i \cap E$ the quotient $c_i'/c_i''$ does not depend on $i$, so it is one continuous function $r \colon E \to \mathbb{C} \setminus \{ 0 \}$. By @lem:lvpb-log $r = e^\gamma$ with $\gamma$ continuous on $E$. Let $\pi \colon Q'' \to E$ be the orthogonal projection, and replace $c_i''$ by $c_i'' \, e^{\gamma \circ \pi}$. This is a solution on $Q''$ again, and on $E$ it agrees with $c'$. Together they are a solution on $Q$, continuous because $Q'$ and $Q''$ are closed. Now cut $[-m, m]^{2n}$ into small equal cubes so that each lies in one $U_k$. This is possible by Lebesgue's covering lemma. Join the cubes to rows, the rows to layers, and so on, with one common face in each step.
3. Let $c^m$ be a solution on $Q_m = [-m, m]^{2n}$. On $Q_m$ the quotient $c_i^m / c_i^{m+1}$ is one continuous function $e^\gamma$ with $\gamma$ continuous on $Q_m$. Let $\pi \colon Q_{m+1} \to Q_m$ be the map to the nearest point, which is continuous. Replace $c_i^{m+1}$ by $c_i^{m+1} e^{\gamma \circ \pi}$. Then it extends $c^m$. We do this for $m = 1, 2, \ldots$ and get one solution on $\mathbb{R}^{2n}$.

So the problem is solvable with continuous functions, and @thm:lvpb-cousin-two gives a holomorphic solution.
:::

::: solution exr:lvpb-logarithm
Fix $a \in \Omega$ and $h_0$ with $e^{h_0} = f(a)$. For $z \in \Omega$ let $\gamma$ be a path in $\Omega$ from $a$ to $z$. By @lem:lvpb-log on $[0, 1]$ there is exactly one continuous $\beta$ with $e^\beta = f \circ \gamma$ and $\beta(0) = h_0$. Put $h(z) = \beta(1)$.

*The choice of the path.* Let $\gamma_1$ be a second path from $a$ to $z$. By hypothesis the closed curve from $\gamma$ and the reversed $\gamma_1$ is homotopic to a constant curve, and so $\gamma$ and $\gamma_1$ are homotopic with fixed end points. Let $H \colon [0, 1]^2 \to \Omega$ be such a homotopy, where $s$ is its parameter and $t$ the parameter of the paths. By the lemma $f \circ H = e^B$ with a continuous $B$ and $B(0, 0) = h_0$. For $t = 0$ and for $t = 1$ the function $f \circ H$ does not depend on $s$, so $B(s, 0)$ and $B(s, 1)$ are constant in $s$. So both paths give the same $h(z)$.

*Holomorphic.* On a ball $B_0 \subseteq \Omega$ with center $z_0$ we use a path to $z_0$ and then a segment. So on $B_0$ the function $h$ is the continuous logarithm of $f$ with the value $h(z_0)$ at $z_0$. Near each point $f$ has a holomorphic logarithm, and it differs from $h$ by a constant. So $h \in \mathcal{O}(\Omega)$ and $e^h = f$.

We did not use that $\Omega$ is pseudoconvex.
:::

::: solution exr:lvpb-arc
1. On $K_\alpha$ we have $\lvert z \rvert = 1$, so $\lvert \frac1z - P(z) \rvert = \lvert 1 - z P(z) \rvert$. For each $P$ of degree at most $m$ the integral of $\lvert 1 - z P \rvert^2 w$ is at most $\max_{K_\alpha} \lvert 1 - z P \rvert^2$. So the least value of the integral is at most $E_m(\alpha)^2$.
2. The program `examples/N15/levi-problem` makes the functions $z, z^2, \ldots, z^{m+1}$ orthonormal for the weight and projects the function 1. It stops when the largest error is at most $0.1$ percent above the lower bound. It gives the table of @ex:lvpb-arc. For $m = 10$ and $m = 20$ the values there agree with $(1 + \cos\frac\alpha2) (\sin\frac\alpha2)^{m+1}$ in all digits shown. This is an observation and not a proof. For example $\alpha = \frac\pi2$ and $m = 20$ gives $1.7071 \cdot 0.7071^{21} \approx 0.00118$.
:::

::: solution exr:lvpb-more-functions
1. The rule for $\iota$ gives $\iota(e_j \wedge g) = f_j \, g - e_j \wedge \iota g$ for each $j$. So $\iota(\phi \wedge g) = \sum_j \phi_j f_j \, g - \phi \wedge \iota g = g$ if $\iota g = 0$. For $p = 0$ we have $\iota g = 0$ always.
2. For $q = n + 1$ there are only the forms $g = 0$, and we take $h = 0$. Let the statement be true for $q + 1$ and all $p$. Let $g \in L_{p,q}$ with $\bar\partial g = 0$ and $\iota g = 0$. The element $h_0 = \phi \wedge g$ of $L_{p+1,q}$ satisfies $\iota h_0 = g$. The functions $\phi_j$ are smooth, so $\bar\partial h_0 = \sum_j e_j \wedge (\bar\partial\phi_j \wedge g)$ is in $L_{p+1,q+1}$. The $f_j$ are holomorphic, so $\bar\partial$ and $\iota$ commute, and $\iota(\bar\partial h_0) = \bar\partial g = 0$. By induction there is $k \in L_{p+2,q+1}$ with $\bar\partial k = 0$ and $\iota k = \bar\partial h_0$. By @cor:dbar-local, applied to each coefficient, there is $v \in L_{p+2,q}$ with $\bar\partial v = k$. For $q + 1 > n$ we have $k = 0$ and take $v = 0$. Let $h = h_0 - \iota v$. Since $\iota \iota = 0$, we get $\iota h = g$. Further $\bar\partial h = \bar\partial h_0 - \iota k = 0$.
3. Let $g = f$, an element of $L_{0,0}$ with $\bar\partial f = 0$. Part 2 gives $h = \sum_j h_j e_j$ with $h_j \in L^2_{\mathrm{loc}}(\Omega)$, $\bar\partial h_j = 0$ and $\sum_j f_j h_j = f$ almost everywhere. By @lem:dbar-weyl we may take $h_j \in \mathcal{O}(\Omega)$. Then the equation holds everywhere, because both sides are continuous.
:::

::: solution exr:lvpb-peak
1. Take $U$, $\Psi$, $B$ and $\tilde\rho$ from @prop:plsh-narasimhan, and let $\zeta_0 = \Psi(p)$. Let $h(z) = 2 \sum_j \partial_j \tilde\rho(\zeta_0) \, (\Psi_j(z) - \zeta_{0,j})$. The real part of $h$ at $\zeta = \Psi(z)$ is the linear part of $\tilde\rho$ at $\zeta_0$. Since $\tilde\rho$ is strictly convex, $\tilde\rho(\zeta) > \tilde\rho(\zeta_0) + \operatorname{Re} h$ for $\zeta \ne \zeta_0$. For $z \in \overline\Omega \cap U$ we have $\tilde\rho(\Psi(z)) \le 0 = \tilde\rho(\zeta_0)$. So $\operatorname{Re} h(z) < 0$ for $z \ne p$.
2. Let $N$ be a neighborhood of $\overline\Omega$. By part 2 of @lem:plsh-strong there is a strictly plurisubharmonic $\rho$ near $\partial\Omega$ that is a defining function. Let $W' \subset N$ be a compact neighborhood of $\partial\Omega$ on which $\rho$ is defined and is positive exactly outside $\overline\Omega$. The set $\partial W' \setminus \Omega$ is compact and does not meet $\partial\Omega$, so $\rho \ge 2\delta$ on it for some $\delta > 0$. Let $\Omega'$ be the union of $\Omega$ and the set of the interior points of $W'$ with $\rho < \delta$. It is open, contains $\overline\Omega$ and lies in $N$. A boundary point $b$ of $\Omega'$ is not in $\overline\Omega$, so it is a limit of points of $W'$ with $\rho < \delta$. Hence $\rho(b) \le \delta$, and $b$ is an interior point of $W'$. Near $b$ the set $\Omega'$ is $\{ \rho < \delta \}$. By part 5 of @prop:plsh-operations its intersection with a small ball around $b$ is pseudoconvex. So $\Omega'$ is pseudoconvex by @cor:plsh-local.
3. Let $\chi \in C^\infty_c(U)$ with $\chi = 1$ near $p$, and let $S$ be the support of $\bar\partial\chi$. On the compact set $S \cap \overline\Omega$ we have $\operatorname{Re} h < 0$. So the set of the points of $S$ with $\operatorname{Re} h \ge 0$ is compact and does not meet $\overline\Omega$. By part 2 there is a pseudoconvex $\Omega' \supset \overline\Omega$ that does not meet it. On $\Omega'$ the form $\bar\partial\chi / h$, continued by 0, is smooth and closed. Let $u \in C^\infty(\Omega')$ with $\bar\partial u = \bar\partial\chi / h$, and let $M = \max_{\overline\Omega} \lvert u \rvert$. The function $G = \chi/h - u$ is holomorphic near each point of $\overline\Omega \setminus \{ p \}$, and there $\operatorname{Re} G \le M$, because $\operatorname{Re} \frac1h < 0$ and $\chi \ge 0$.

Now let $c = M + 1$ and $H = \frac{1}{G - c}$. On $\overline\Omega \setminus \{ p \}$ we have $\operatorname{Re}(G - c) \le -1$. So $H$ is holomorphic near these points, and $\operatorname{Re} H < 0$ there. Near $p$ we have $\chi = 1$, so $u$ is holomorphic and $H = h / (1 - (u + c) h)$. This is holomorphic near $p$ with $H(p) = 0$. So $F = e^H$ has $F(p) = 1$ and $\lvert F \rvert < 1$ on $\overline\Omega \setminus \{ p \}$.
:::

::: solution exr:lvpb-converse-n
1. Let $E_1$, $E_2$ and $\chi$ be as in the proof of @thm:lvpb-hyperplane, let $\pi(z) = z'$ on $\{ z' \in \omega \}$, and let $f$ be a smooth closed $(0, q)$-form on $\omega$ with $0 \le q \le n - 2$. The form $g = \frac{1}{z_n} \bar\partial\chi \wedge \pi^* f$, continued by 0, is smooth of type $(0, q + 1)$ on $\Omega$. Outside $E_1 \cup E_2$ it is $\bar\partial(\chi \, \pi^* f / z_n)$, so it is closed. Since $q + 1 \le n - 1$, there is $u$ with $\bar\partial u = g$. Let $F = \chi \, \pi^* f - z_n u$. Then $\bar\partial F = \bar\partial\chi \wedge \pi^* f - z_n g = 0$. Let $\iota(z') = (z', 0)$ be the inclusion of $\omega$. Near $E_1$ we have $\chi = 1$, and $\iota^*(z_n u) = 0$. So $\iota^* F = f$. For $1 \le q \le n - 2$ there is $v$ with $\bar\partial v = F$ on $\Omega$, and then $f = \iota^* \bar\partial v = \bar\partial(\iota^* v)$. So $\omega$ satisfies the hypothesis with $n - 1$ in the place of $n$.
2. The hypothesis does not change under an affine change of coordinates. So let $L$ be the $z_1$-axis. For $k = n, n - 1, \ldots, 1$ let $\omega_k \subseteq \mathbb{C}^k$ be the set of all $(z_1, \ldots, z_k)$ with $(z_1, \ldots, z_k, 0, \ldots, 0) \in \Omega$. By part 1 each $\omega_k$ with $k \ge 2$ satisfies the hypothesis for $k$, and in particular (D). By @thm:lvpb-hyperplane each holomorphic function on $\omega_{k-1}$ extends to $\omega_k$. So we go from $\omega_1 = \Omega \cap L$ to $\omega_n = \Omega$ in $n - 1$ steps.
3. In the proof of @prop:lvpb-converse the dimension 2 was used only for the extension of $\frac1z$ from $\Omega \cap L$ to $\Omega$. Part 2 gives this extension for all $n$. The rest of the proof does not change.
:::

::: solution exr:lvpb-cousin-domain
Let $\omega = \{ z : (z, 0) \in \Omega \}$ and $f \in \mathcal{O}(\omega)$. Let $U_1 = \{ (z, w) \in \Omega : z \in \omega \}$ and $U_2 = \{ (z, w) \in \Omega : w \ne 0 \}$. These sets are open and cover $\Omega$. Let $m_1 = f(z)/w$ on $U_1$ and $m_2 = 0$ on $U_2$. On $U_1 \cap U_2$ the difference $f(z)/w$ is holomorphic. By hypothesis there is a meromorphic $m$ on $\Omega$ with $m - f(z)/w = a_1 \in \mathcal{O}(U_1)$ and $m \in \mathcal{O}(U_2)$.

Let $F = w m$. It is holomorphic on $U_2$, and on $U_1$ it is $f(z) + w \, a_1(z, w)$. So $F \in \mathcal{O}(\Omega)$ and $F(z, 0) = f(z)$. Hence each holomorphic function on the slice extends to $\Omega$. An affine change of coordinates carries first Cousin problems to first Cousin problems, so this is true for each complex line. The proof of @prop:lvpb-converse used condition (D) only for this extension.
:::

::: solution exr:lvpb-division
1. Let $N = \lvert g \rvert^2$. For $w \in \mathbb{C}^n$ put $x_j = \partial g_j(w)$. The Levi form of $\log N$ is $N^{-2} \bigl( N \sum_j \lvert x_j \rvert^2 - \lvert \sum_j \bar g_j x_j \rvert^2 \bigr)$. By Lagrange's identity the bracket is $\lvert g_2 x_1 - g_1 x_2 \rvert^2 = \lvert \eta(w) \rvert^2$. In @exr:lvpb-two-functions let $\phi_j = \bar g_j / N$. In $\phi_2 \, \bar\partial\phi_1 - \phi_1 \, \bar\partial\phi_2$ the terms with derivatives of $N$ cancel, and $N^{-2} (\bar g_2 \, \bar\partial \bar g_1 - \bar g_1 \, \bar\partial \bar g_2) = \bar\eta / N^2$ remains. This is $\theta$.
2. Let $\beta = \alpha - 1 > 0$. The weight $\varphi = \psi + \beta \log N$ is smooth and plurisubharmonic. The left side of @eq:dbar-h-condition for the form $f \theta$ is $\lvert f \rvert^2 \lvert \eta(w) \rvert^2 N^{-4}$. The Levi form of $\varphi$ is at least $\beta \lvert \eta(w) \rvert^2 N^{-2}$. So the condition holds with $H = \lvert f \rvert^2 N^{-2} / \beta$. The form $f\theta$ is closed. By @cor:dbar-degenerate there is $u$ with $\bar\partial u = f \theta$ and
$$ \int_\Omega \lvert u \rvert^2 N^{-\beta} e^{-\psi} \, d\lambda \le \frac1\beta \int_\Omega \lvert f \rvert^2 N^{-2 - \beta} e^{-\psi} \, d\lambda . $$
By part 1 of @thm:dbar-smooth $u$ is smooth, after a change on a set of measure 0.
3. The functions $h_1 = f \phi_1 - u g_2$ and $h_2 = f \phi_2 + u g_1$ satisfy $h_1 g_1 + h_2 g_2 = f$. By the equations of @exr:lvpb-two-functions $\bar\partial h_1 = f g_2 \theta - g_2 f \theta = 0$, and in the same way $\bar\partial h_2 = 0$. The vectors $\bar g$ and $(-g_2, g_1)$ are orthogonal in $\mathbb{C}^2$. So $\lvert h \rvert^2 = \lvert f \rvert^2 N^{-1} + \lvert u \rvert^2 N$. We multiply by $N^{-\alpha} e^{-\psi}$ and integrate. Since $N^{1 - \alpha} = N^{-\beta}$ and $N^{-1-\alpha} = N^{-2-\beta}$,
$$ \int_\Omega \lvert h \rvert^2 N^{-\alpha} e^{-\psi} \, d\lambda \le \Bigl( 1 + \frac1\beta \Bigr) \int_\Omega \lvert f \rvert^2 N^{-\alpha - 1} e^{-\psi} \, d\lambda . $$
Here $1 + \frac1\beta = \frac{\alpha}{\alpha - 1}$. This is the bound @eq:lvpb-skoda for $q = 1$.
:::

::: solution exr:lvpb-three
The exercise is ours. By part 2 of @cor:hart-isolated each function in $\mathcal{O}(\Omega)$ extends to $\mathbb{C}^3$, so $\Omega$ is not a domain of holomorphy.

1. The set $U_1 \cap U_2$ is a Reinhardt domain, and it contains points with $z_3 = 0$. So by part 2 of @thm:hart-laurent the series of $g_{12}$ has only exponents with $\nu_3 \ge 0$. In the same way $g_{23}$ has only exponents with $\nu_1 \ge 0$, and $g_{31}$ only those with $\nu_2 \ge 0$. Write $c_\nu(g)$ for the coefficients. On $U_1 \cap U_2 \cap U_3$ the sum of the three functions is 0, so by part 4 of the theorem $c_\nu(g_{12}) + c_\nu(g_{23}) + c_\nu(g_{31}) = 0$ for all $\nu$. Let $\nu$ have $\nu_1 < 0$ and $\nu_2 < 0$. Then the second and the third coefficient are 0, so $c_\nu(g_{12}) = 0$. The same argument works for $g_{23}$ and $g_{31}$.
2. For a Laurent series $g$ let $g^j$ be the sum of its terms with $\nu_j < 0$ and the other two exponents $\ge 0$, and let $g^0$ be the sum of the terms with all exponents $\ge 0$. By part 1
$$ g_{12} = g_{12}^0 + g_{12}^1 + g_{12}^2 , \qquad g_{23} = g_{23}^0 + g_{23}^2 + g_{23}^3 , \qquad g_{31} = g_{31}^0 + g_{31}^3 + g_{31}^1 . $$
The sum of the three is 0, so $g_{12}^1 = - g_{31}^1$, $g_{23}^2 = - g_{12}^2$, $g_{31}^3 = - g_{23}^3$ and $g_{12}^0 + g_{23}^0 + g_{31}^0 = 0$. Let
$$ a_1 = g_{12}^0 + g_{12}^1 , \qquad a_2 = g_{23}^2 , \qquad a_3 = - g_{23}^0 + g_{31}^3 . $$
Then $a_1 - a_2 = g_{12}^0 + g_{12}^1 + g_{12}^2 = g_{12}$. Next $a_2 - a_3 = g_{23}^2 + g_{23}^0 + g_{23}^3 = g_{23}$, and $a_3 - a_1 = g_{31}^0 + g_{31}^3 + g_{31}^1 = g_{31}$.

*Convergence.* Consider $g_{12}^1$ on a compact set $K \subset U_1$. There are $\varepsilon, R > 0$ with $\lvert z_1 \rvert \ge \varepsilon$ and $\lvert z_2 \rvert, \lvert z_3 \rvert \le R$ on $K$. For $\nu_1 < 0$ and $\nu_2, \nu_3 \ge 0$ we have $\lvert z^\nu \rvert \le \varepsilon^{\nu_1} R^{\nu_2 + \nu_3}$ on $K$. This is the value of $\lvert z^\nu \rvert$ at the point $(\varepsilon, R, R)$ of $U_1 \cap U_2$, where the series of $g_{12}$ converges absolutely. So $g_{12}^1$ converges normally on $K$, and it is in $\mathcal{O}(U_1)$. The other parts work in the same way, and the parts with the index 0 converge on all of $\mathbb{C}^3$.

3. Let $(V_k)$ be an open cover of $\Omega$ with data $m_k$. The set $U_j$ is a domain of holomorphy, as the preimage of $\mathbb{C} \setminus \{ 0 \}$ under $z_j$. So by @thm:lvpb-cousin-one there is a meromorphic $\mu_j$ on $U_j$ such that $\mu_j - m_k$ is holomorphic on $U_j \cap V_k$ for all $k$. Then $g_{ij} = \mu_i - \mu_j$ is holomorphic on $U_i \cap U_j$, and the three functions satisfy the hypothesis of part 1. With $a_j$ from part 2 the functions $\mu_j - a_j$ agree on the overlaps. Together they are a solution $m$, since $U_1$, $U_2$ and $U_3$ cover $\Omega$.

Now let $f$ be a smooth closed $(0, 1)$-form on $\Omega$. By part 2 of @thm:dbar-smooth there is $u_j \in C^\infty(U_j)$ with $\bar\partial u_j = f$. The differences $g_{ij} = u_i - u_j$ are holomorphic. The functions $u_j - a_j$ agree on the overlaps, and together they are a smooth solution on $\Omega$.
:::

::: solution exr:lvpb-lean
Let $M$ be a bound for $\lvert z \rvert$ on $K$ and $C = \lvert M \rvert + \lvert a \rvert + 1$. We take $\varepsilon = \frac{1}{2C}$. If $P$ is closer than $\varepsilon$ to $\frac{1}{z - a}$ on $K$, then $\lvert 1 - (z - a) P(z) \rvert \le \frac12$ on the boundary of $U$. By the maximum principle this holds at $a$, where the value is 1.

```lean
import Mathlib.Analysis.Complex.AbsMax
import Mathlib.Analysis.Calculus.Deriv.Polynomial

open Polynomial

theorem pole_in_hole {K U : Set ℂ} (hK : IsCompact K) (hU : IsOpen U)
    (hb : Bornology.IsBounded U) (hUK : frontier U ⊆ K) {a : ℂ} (ha : a ∈ U) :
    ∃ ε > 0, ∀ P : ℂ[X], ∃ z ∈ K, ε ≤ ‖(z - a)⁻¹ - P.eval z‖ := by
  obtain ⟨M, hM⟩ := hK.isBounded.exists_norm_le
  have hMa : 0 < |M| + ‖a‖ + 1 := by positivity
  refine ⟨1 / (2 * (|M| + ‖a‖ + 1)), by positivity, fun P => ?_⟩
  by_contra hcon
  push Not at hcon
  have hd : Differentiable ℂ (fun z : ℂ => 1 - (z - a) * P.eval z) := by
    have := P.differentiable
    fun_prop
  have hbound : ∀ z ∈ frontier U, ‖1 - (z - a) * P.eval z‖ ≤ 1 / 2 := by
    intro z hz
    have hzK := hUK hz
    have hza : z - a ≠ 0 := by
      intro h
      rw [sub_eq_zero] at h
      rw [hU.frontier_eq] at hz
      exact hz.2 (h ▸ ha)
    have h1 : 1 - (z - a) * P.eval z = (z - a) * ((z - a)⁻¹ - P.eval z) := by
      field_simp
    have h2 : ‖z - a‖ ≤ |M| + ‖a‖ + 1 := by
      have := norm_sub_le z a
      have := hM z hzK
      have := le_abs_self M
      linarith
    rw [h1, norm_mul]
    calc ‖z - a‖ * ‖(z - a)⁻¹ - P.eval z‖
        ≤ (|M| + ‖a‖ + 1) * (1 / (2 * (|M| + ‖a‖ + 1))) :=
          mul_le_mul h2 (hcon z hzK).le (norm_nonneg _) hMa.le
      _ = 1 / 2 := by field_simp
  have h := Complex.norm_le_of_forall_mem_frontier_norm_le hb hd.diffContOnCl hbound
    (subset_closure ha)
  norm_num at h
```
:::
