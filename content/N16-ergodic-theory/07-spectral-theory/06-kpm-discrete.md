---
title: Systems with a basis of eigenfunctions
---

For an irrational rotation the waves are a basis of eigenfunctions. We now find all ergodic systems with such a basis.

::: definition def:kpm-discrete (Discrete spectrum)
A system has **discrete spectrum** if the linear span of its eigenfunctions is dense in $L^2(\mu)$.
:::

Eigenfunctions of different eigenvalues are orthogonal, so $L^2(\mu)$ then has an orthonormal basis of eigenfunctions. Let the system be ergodic. By @prop:wmx-eigenvalue-group the eigenvalues form a group $\Lambda$, each eigenspace has the dimension $1$, and each eigenfunction has a constant modulus. If $L^2(\mu)$ is separable, then $\Lambda$ is countable.

::: theorem thm:kpm-halmos-von-neumann (Halmos and von Neumann)
Let two ergodic systems on standard spaces have discrete spectrum. They are isomorphic modulo null sets exactly if they have the same eigenvalues. Each such system is isomorphic modulo null sets to a rotation $R_a$ of a compact abelian metric group with its Haar measure.
:::

The systems are not assumed to be invertible, but the theorem says that they are. The proof builds the group from $\Lambda$. First we choose eigenfunctions that multiply like the eigenvalues.

::: lemma lem:kpm-choice (Eigenfunctions that multiply)
Let a system be ergodic with a countable group $\Lambda$ of eigenvalues. There are eigenfunctions $g_\lambda$ for $\lambda \in \Lambda$ with values of modulus $1$ and with
$$ g_\lambda \circ T = \lambda g_\lambda , \qquad g_\lambda g_\kappa = g_{\lambda\kappa} \qquad \text{almost everywhere, for all } \lambda, \kappa \in \Lambda . $$ {#eq:kpm-choice}
:::

::: proof
Choose an eigenfunction $f_\lambda$ for each $\lambda$. We may assume $\lvert f_\lambda \rvert = 1$ everywhere, after a change on a null set and a division by a constant. The function $f_\lambda f_\kappa$ is an eigenfunction for $\lambda\kappa$. This eigenvalue is simple, so $f_\lambda f_\kappa = c(\lambda, \kappa) f_{\lambda\kappa}$ almost everywhere with a constant $c(\lambda, \kappa)$. There are countably many pairs, so some point $x_0$ satisfies all these equations. Let $g_\lambda = f_\lambda / f_\lambda(x_0)$. If we divide the equation by its value at $x_0$, we get $g_\lambda g_\kappa = g_{\lambda\kappa}$ almost everywhere.
:::

*The group.* Let $\mathbb{S}^1 = \{ z \in \mathbb{C} : \lvert z \rvert = 1 \}$, and let $G_\Lambda$ be the set of all homomorphisms $y : \Lambda \to \mathbb{S}^1$. It is a group with the product $(yz)(\lambda) = y(\lambda)z(\lambda)$. The equations $y(\lambda\kappa) = y(\lambda)y(\kappa)$ define a closed subset of the product $(\mathbb{S}^1)^\Lambda$ of countably many circles, which is compact (@thm:tych-tychonoff) and metrizable (@thm:metz-countable-product). So $G_\Lambda$ is a compact abelian metric group. The inclusion $\lambda \mapsto \lambda$ is an element of it, which we call $a$.

::: lemma lem:kpm-map (The map to the group)
In the situation of @lem:kpm-choice the map $\theta(x) = (g_\lambda(x))_{\lambda \in \Lambda}$ is a factor map to the rotation $R_a$ of $G_\Lambda$ with a Haar measure $\nu$. The rotation $R_a$ is uniquely ergodic.
:::

::: proof
Let $X'$ be the set of the points $x$ such that the equations @eq:kpm-choice hold at $T^nx$ for all $n \ge 0$, all $\lambda$ and all $\kappa$. It has the measure $1$, and $TX' \subseteq X'$. For $x \in X'$ the list $\theta(x)$ is a homomorphism, and $\theta(Tx) = (\lambda g_\lambda(x))_\lambda = a \, \theta(x)$. The map $\theta$ is measurable because its coordinates are. Let $\nu = \theta_*\mu$. Then $\theta$ is a factor map from $T$ to $R_a$ with the measure $\nu$.

For $\lambda \in \Lambda$ let $\chi_\lambda(y) = y(\lambda)$, a continuous function on $G_\Lambda$. Let $E$ be the span of these functions. It contains $\chi_1 = 1$ and is closed under products and conjugates, since $\chi_\lambda \chi_\kappa = \chi_{\lambda\kappa}$ and $\overline{\chi_\lambda} = \chi_{\lambda^{-1}}$. It separates the points of $G_\Lambda$. By @thm:sw-complex $E$ is dense in $C(G_\Lambda)$.

For $\lambda \ne 1$ we have $\int \chi_\lambda \, d\nu = \int g_\lambda \, d\mu = 0$, because $g_\lambda$ is orthogonal to the constants. For $b \in G_\Lambda$ also $\int \chi_\lambda(by) \, d\nu(y) = b(\lambda) \int \chi_\lambda \, d\nu = 0$. So the translation by $b$ changes no integral of a function in $E$, and by density and @thm:rmk-riesz it keeps $\nu$. The rotation $R_a$ is ergodic for $\nu$, as a factor of an ergodic system. So @thm:uqe-group-rotation applies: $R_a$ is uniquely ergodic, and $\nu$ is the Haar measure.
:::

::: proof (of @thm:kpm-halmos-von-neumann)
The space $L^2(\mu)$ is separable, so $\Lambda$ is countable and $\theta$ exists.

*One-to-one.* The map $F \mapsto F \circ \theta$ is an isometry from $L^2(\nu)$ to $L^2(\mu)$. Its range is closed and contains each $g_\lambda = \chi_\lambda \circ \theta$, so it is $L^2(\mu)$. Let $B_1, B_2, \dots$ be Borel sets that separate the points of $X$. For each $n$ there is a Borel function $F_n$ on $G_\Lambda$ with $F_n \circ \theta = 1_{B_n}$ almost everywhere. Let $X_0 \subseteq X'$ be the set where all these equations hold. If $\theta(x) = \theta(x')$ for $x, x' \in X_0$, then $x$ and $x'$ lie in the same sets $B_n$, so $x = x'$.

*The inverse.* By @lem:mps-inverse there is a Borel set $X_1 \subseteq X_0$ of measure $1$ such that $\theta(X_1)$ is a Borel set and $\theta^{-1}$ is measurable on it. Let $X_2 = \bigcap_{n \ge 0} T^{-n}X_1$. The set $Y_2 = \theta(X_2)$ is a Borel set as a preimage under $\theta^{-1}$, and $\nu(Y_2) = 1$ because $\theta^{-1}(Y_2) \supseteq X_2$. Also $aY_2 = \theta(TX_2) \subseteq Y_2$. So $\theta : X_2 \to Y_2$ is an isomorphism modulo null sets in the sense of @eq:kpm-isomorphic.

*Two systems.* Isomorphic systems have the same eigenvalues by @prop:kpm-spectral-properties. Conversely, let both have the group $\Lambda$. The rotation $R_a$ of $G_\Lambda$ depends only on $\Lambda$, and by @lem:kpm-map so does $\nu$, as its only invariant probability measure. Let $\theta : X_2 \to Y_2$ and $\theta' : X_2' \to Y_2'$ be the maps for the two systems. The set $Y = Y_2 \cap Y_2'$ has the measure $1$ and $aY \subseteq Y$. So $(\theta')^{-1} \circ \theta$ is an isomorphism from $\theta^{-1}(Y)$ to $(\theta')^{-1}(Y)$.
:::

So for ergodic standard systems with discrete spectrum the operator knows everything. For the shifts of @pit:kpm-spectral it does not.

::: example ex:kpm-discrete (Which systems have discrete spectrum)
1. An irrational rotation has $\Lambda = \{ e^{2\pi i n\alpha} : n \in \mathbb{Z} \}$. A homomorphism $y$ of $\Lambda$ is given by $y(e^{2\pi i\alpha}) \in \mathbb{S}^1$, which can be any number. So $G_\Lambda$ is the circle, and $\theta$ is the wave $e_1$.
2. The rotation of $\mathbb{T}^2$ by $(\alpha, \beta)$ with $1, \alpha, \beta$ linearly independent over $\mathbb{Q}$ is ergodic (@ex:uqe-torus). Its eigenvalues are the numbers $e^{2\pi i(k\alpha + l\beta)}$ with $k, l \in \mathbb{Z}$. They are dense in the circle (@fig:kpm-group). The word discrete refers to the measures $\sigma_f$, which are sums of point masses.
3. The odometer in base $2$ has the roots of unity of the orders $2^k$ as eigenvalues (@exr:kpm-odometer).
4. The doubling map, the Bernoulli shifts and the cat map are weakly mixing. Their eigenfunctions are constant, so they do not have discrete spectrum.
:::

::: figure fig:kpm-group {fig=n16-kpm-group width=0.95}
Eigenvalues $e^{2\pi i(k\alpha + l\beta)}$ of the rotation of $\mathbb{T}^2$ by $(\alpha, \beta) = (\sqrt2, \sqrt3)$. Left: the pairs $(k, l)$ with $\lvert k \rvert, \lvert l \rvert \le 3$. Right: the $49$ eigenvalues on the circle. One marked point is the product of the two others: $(2, 1) + (-1, 1) = (1, 2)$.
:::

::: check chk:kpm-discrete
1. Show that $T$ and $T^{-1}$ are isomorphic modulo null sets if $T$ is ergodic on a standard space with discrete spectrum.
2. Which group belongs to the cyclic system on $q$ points with equal weights?
3. Where does the proof use that the space is standard?
:::
