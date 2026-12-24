---
title: Loops with a given mean
---

Suppose that a derivative must stay in a set $\Omega$, and that we want it to look like a vector $g$ outside $\Omega$ on average. Then we need a loop in $\Omega$ with the mean $g$. When does such a loop exist, and can it depend smoothly on parameters?

## The mean of a loop

A *loop* in $\mathbb{R}^n$ is a continuous map $\gamma \colon \mathbb{R} \to \mathbb{R}^n$ with $\gamma(s + 1) = \gamma(s)$. It starts at $\gamma(0)$, and its *mean* is $\overline{\gamma} = \int_0^1 \gamma(s) \, ds$. For a set $S \subseteq \mathbb{R}^n$ we write $\operatorname{conv} S$ for its convex hull.

The mean of a loop in an open set $\Omega$ lies in $\operatorname{conv} \Omega$. Otherwise a hyperplane separates it from the open convex set $\operatorname{conv} \Omega$. So there is a linear function $\ell$ with $\ell(\overline{\gamma}) \geq \ell(w)$ for all $w \in \operatorname{conv} \Omega$, and this is $>$ since the set is open. Then the integral of $\ell(\overline{\gamma}) - \ell(\gamma(s)) > 0$ over $[0, 1]$ is positive, but it is $0$. A loop also stays in one component of $\Omega$. The result of this section is that there is no other condition.

::: example ex:hpri-line-complement (Around a line)
Let $\Omega \subset \mathbb{R}^3$ be the complement of the third axis. The loop
$$ \gamma(s) = (\cos 2\pi s, \ \sin 2\pi s, \ 5 \cos 2\pi s) $$
lies in $\Omega$, since the first two coordinates are on the unit circle. It starts at $(1, 0, 5)$ and its mean is $\mathbf{0}$, a point of the axis. The convex hull of $\Omega$ is $\mathbb{R}^3$. By the lemma below every point of $\mathbb{R}^3$ is the mean of a loop in $\Omega$ from $(1, 0, 5)$.

The complement of a plane in $\mathbb{R}^3$ is different. It has two components, and each is convex. So no loop in it has its mean on the plane. @fig:hpri-loop shows a set in the plane with holes.
:::

::: figure fig:hpri-loop {fig=g9-hpri-loop width=0.95}
A set $\Omega$ in the plane with two holes, and a point $g$ in one of the holes. (a) A path from $b$ through three points of $\Omega$ whose triangle contains $g$ in its interior. The loop runs along the path and back. (b) The speed of the loop is changed: thick parts are slow. Now the mean of the loop is $g$.
:::

The picture shows the plan. First we find a loop that goes around $g$. Then we change its speed: if the loop spends more time near a point, the mean moves to this point. A loop $\gamma$ *surrounds* $g$ if $g$ lies in the interior of $\operatorname{conv} \gamma(\mathbb{R})$. If a loop contains a loop that surrounds $g$ as a part, it surrounds $g$ too. This is why loops for different parameters can be glued.

::: example ex:hpri-slow (Changing the speed)
The loop $\gamma(s) = e^{2\pi i s}$ surrounds each $g$ in the open unit disc. Let $0 \leq a < 1$ and $\varphi(s) = 1 + a \cos 2\pi s$. This is a positive density on $[0, 1]$ with integral $1$, and
$$ \int_0^1 \gamma \varphi \, ds = \int_0^1 (\cos 2\pi s + i \sin 2\pi s)(1 + a \cos 2\pi s) \, ds = \frac{a}{2} . $$
Let $F(s) = \int_0^s \varphi$. The loop $\gamma \circ F^{-1}$ runs through the same points, and the substitution $s = F(\sigma)$ shows that its mean is $a/2$. With other densities we reach all other points of the disc.
:::

## The lemma

For $\Omega \subseteq X \times \mathbb{R}^n$ and $x \in X$ let $\Omega_x = \{w : (x, w) \in \Omega\}$ be the *slice* at $x$.

::: lemma lem:hpri-loop (Loops with a given mean) {lean="none: Mathlib has convex hulls and integrals over an interval, but no lemma on families of loops; the Lean project on the sphere eversion has one outside of Mathlib"}
Let $X$ be a manifold without boundary and let $\Omega \subseteq X \times \mathbb{R}^n$ be open. Let $b, g \colon X \to \mathbb{R}^n$ be smooth maps. For each $x \in X$ let $b(x) \in \Omega_x$, and let $g(x) \in \operatorname{conv} \Omega_x^b$, where $\Omega_x^b$ is the component of $\Omega_x$ that contains $b(x)$. Let $C \subseteq X$ be closed with $g = b$ on a neighbourhood of $C$.

Then there is a smooth map $\gamma \colon X \times \mathbb{R} \to \mathbb{R}^n$, written $\gamma_x(s)$, such that for each $x$

1. $\gamma_x$ is a loop in $\Omega_x^b$ with $\gamma_x(0) = b(x)$ and $\overline{\gamma_x} = g(x)$;
2. $\gamma_x$ is constant, equal to $b(x)$, for all $x$ in a neighbourhood of $C$.
:::

::: proof
*Plan.* We build a loop that surrounds $g(x)$ near each point (Step 1). A gluing gives one family over $X$ (Step 2). A change of speed corrects the mean (Step 3). Near $C$ the loops are small, and we contract them at the end (Step 4).

*Preparation near $C$.* Let $V$ be an open neighbourhood of $C$ with $g = b$ on $V$. Choose a closed neighbourhood $C' \subseteq V$ of $C$.

*Step 1, near one point.* Let $x_0 \in X$. We construct an open neighbourhood $U$ of $x_0$ and a smooth map $\Gamma \colon U \times [0, 1] \times \mathbb{R} \to \mathbb{R}^n$ such that $\Gamma_x^\tau = \Gamma(x, \tau, \cdot)$ is a loop in $\Omega_x^b$, equal to $b(x)$ near $\mathbb{Z}$. The loop $\Gamma_x^0$ is constant, and $\Gamma_x^1$ surrounds $g(x)$.

Since $\Omega_{x_0}^b$ is open, its convex hull is open. So the hull contains a small cube with the centre $g(x_0)$. Each corner of the cube is a convex combination of finitely many points of $\Omega_{x_0}^b$. Let $q_1, \dots, q_r$ be all these points. Then $g(x_0)$ is in the interior of $\operatorname{conv}\{q_1, \dots, q_r\}$. The set $\Omega_{x_0}^b$ is open and connected, so a polygon in it leads from $b(x_0)$ through $q_1, \dots, q_r$. If we stop smoothly at each corner, with the step $h$ of @eq:pou-step, the polygon becomes a smooth path $\kappa \colon [0, 1] \to \Omega_{x_0}^b$. Let $\beta \colon \mathbb{R} \to [0, 1]$ be smooth with period $1$, equal to $0$ near $\mathbb{Z}$, and with $\beta(1/2) = 1$. Put
$$ \Gamma_x^\tau(s) = \kappa(\tau \beta(s)) + b(x) - b(x_0) . $$ {#eq:hpri-there-and-back}
For $x = x_0$ and $\tau = 1$ this loop runs through $\kappa$ and back. The set of the values $\kappa(\tau\beta(s))$ is compact, and $\Omega$ is open. So for $x$ in a small neighbourhood $U$ all values of $\Gamma_x^\tau$ lie in $\Omega_x$. They lie in $\Omega_x^b$, since decreasing $\tau$ to $0$ joins them to $b(x)$. The loop $\Gamma_x^1$ passes through the points $q_i + b(x) - b(x_0)$, and $g(x)$ is in the interior of their convex hull for $x$ near $x_0$.

We choose $U$ as follows. If $x_0 \notin V$, let $U \cap C' = \varnothing$. If $x_0 \in V$, let $U \subseteq V$. In this case $g(x_0) = b(x_0)$, and we take $\kappa$ inside a small ball around $b(x_0)$. For a small $U$ all loops $\Gamma_x^\tau$ then lie in a ball with the centre $b(x)$ that is contained in $\Omega_x$. We call these loops *small*.

*Step 2, one family over $X$.* The neighbourhoods $U$ of Step 1 cover $X$. Let $(\psi_i)$ be a smooth [[smooth-partition-of-unity|partition of unity]] subordinate to this cover. The supports are locally finite, so only countably many $\psi_i$ are not $0$, and we number them by $i = 1, 2, \dots$. The sets $W_i = \{x : \psi_i(x) = \max_j \psi_j(x)\}$ are closed, they cover $X$, and $\psi_i > 0$ on $W_i$. By @prop:pou-cutoff there are smooth $\chi_i \colon X \to [0, 1]$ with $\chi_i = 1$ on $W_i$ and support in the open set $\{\psi_i > 0\} \subseteq U_i$. The supports are locally finite too. Let $\Gamma_{i,x}^\tau$ be the loops over $U_i$. Put $\gamma_x(0) = b(x)$ and
$$ \gamma_x(s) = \Gamma_{i,x}^{\chi_i(x)}(2^i s - 1) \qquad \text{for } 2^{-i} \leq s \leq 2^{1 - i} \text{ and } x \in U_i , $$ {#eq:hpri-concatenation}
and $\gamma_x(s) = b(x)$ for these $s$ if $x \notin U_i$. So the loop $\gamma_x$ first waits and then runs through infinitely many loops, of which only finitely many are not constant. Extend it with period $1$. All pieces are $b(x)$ near their ends. In a neighbourhood of a point of $X$ only finitely many $\chi_i$ are not $0$, so there $\gamma_x(s) = b(x)$ for $0 \leq s \leq \varepsilon$. So $\gamma$ is smooth. If $x \in W_i$, then $\chi_i(x) = 1$, and $\gamma_x$ contains the loop $\Gamma_{i,x}^1$. So $\gamma_x$ surrounds $g(x)$.

*Step 3, the right mean.* We look for a smooth function $\varphi \colon X \times \mathbb{R} \to (0, \infty)$ with period $1$ in $s$ such that
$$ \int_0^1 \varphi_x(s) \, ds = 1 \quad \text{and} \quad \int_0^1 \gamma_x(s) \varphi_x(s) \, ds = g(x) \qquad \text{for each } x . $$ {#eq:hpri-density}
Suppose that we have it. Let $F_x(s) = \int_0^s \varphi_x$. Then $(x, s) \mapsto (x, F_x(s))$ is a diffeomorphism of $X \times \mathbb{R}$, with $F_x(s + 1) = F_x(s) + 1$ and $F_x(0) = 0$. Replace $\gamma_x$ by $\gamma_x \circ F_x^{-1}$. This is a loop with the same points and the same start, and its mean is $\int_0^1 \gamma_x \varphi_x = g(x)$.

*The density near a point $x_0$.* As in Step 1 there are finitely many numbers $s_1, \dots, s_r$ such that $g(x_0)$ is in the interior of the convex hull of the points $\gamma_{x_0}(s_i)$. For each $i$ take a smooth density $\varphi_i > 0$ with period $1$ and $\int_0^1 \varphi_i = 1$ that has almost all its mass near $s_i$. Let $z_i(x) = \int_0^1 \gamma_x \varphi_i$. If the masses are concentrated enough, $g(x_0)$ is still in the interior of $\operatorname{conv}\{z_1(x_0), \dots, z_r(x_0)\}$. We need smooth functions $\lambda_i > 0$ near $x_0$ with $\sum \lambda_i = 1$ and $\sum \lambda_i z_i = g$. Then $\varphi_x = \sum \lambda_i(x) \varphi_i$ has the properties @eq:hpri-density.

At $x_0$ such numbers exist. Let $e$ be the mean of the $z_i(x_0)$. For small $\varepsilon > 0$ the point $g(x_0) + \varepsilon (g(x_0) - e)$ is still in the hull. So $g(x_0)$ is $\frac{1}{1 + \varepsilon}$ times this point plus $\frac{\varepsilon}{1 + \varepsilon} e$, and all weights $\lambda_i^0$ of this combination are positive. Now let $L(x)$ be the matrix with the $r$ columns $(z_i(x), 1) \in \mathbb{R}^{n+1}$. The points $z_i(x_0)$ do not lie in a hyperplane, so $L(x_0)$ has the rank $n + 1$, and $L(x)L(x)^{\mathsf{T}}$ is invertible for $x$ near $x_0$. The vector
$$ \lambda(x) = \lambda^0 + L(x)^{\mathsf{T}} \bigl( L(x) L(x)^{\mathsf{T}} \bigr)^{-1} \Bigl( \bigl( g(x), 1 \bigr) - L(x) \lambda^0 \Bigr) $$ {#eq:hpri-weights}
is smooth in $x$, it solves $L(x)\lambda(x) = (g(x), 1)$, and $\lambda(x_0) = \lambda^0$. So its entries are positive near $x_0$.

*The density over $X$.* The conditions @eq:hpri-density and $\varphi_x > 0$ are convex: if two densities satisfy them at $x$, every convex combination does. So we glue the local densities with a smooth partition of unity on $X$.

*Step 4, near $C$.* The neighbourhoods $U_i$ that meet $C'$ lie in $V$. So for $x \in C'$ all pieces of $\gamma_x$ are small loops, and each point of $\gamma_x$ lies in a ball with the centre $b(x)$ inside $\Omega_x$. Let $\theta \colon X \to [0, 1]$ be smooth, equal to $1$ near $C$ and with support in the interior of $C'$. Replace $\gamma_x$ by $b(x) + (1 - \theta(x)) (\gamma_x - b(x))$. For $x \notin C'$ nothing changes. For $x \in C'$ the new loop stays in the balls, so in $\Omega_x^b$. Its mean is $b(x) + (1 - \theta(x))(g(x) - b(x)) = b(x) = g(x)$. Near $C$ it is constant.
:::

Look at the role of the convex conditions. In Step 2 we could not take convex combinations of loops, since $\Omega_x$ is not convex. So we put the loops one after another. In Step 3 the loops are fixed and only the speed varies, and there averages are allowed.

::: check chk:hpri-loops
1. Is there a loop in $\Omega = \mathbb{C} \setminus \{0\}$ from $1$ with the mean $10$? Give one.
2. Let $\Omega = \{w \in \mathbb{R}^2 : |w| > 1\}$. Which points are means of loops in $\Omega$?
3. In Step 2, why does the loop @eq:hpri-concatenation use the numbers $\chi_i(x)$ and not only the loops $\Gamma_{i,x}^1$?
:::
