---
title: The Jacobian
---

The period vectors of the closed paths form a lattice. The quotient of $\mathbb{C}^g$ by this lattice is a torus of complex dimension $g$, the Jacobian. Integration from a base point maps the surface into it.

## The period lattice

Let $X$ be a compact Riemann surface of genus $g$ and $\omega_1, \dots, \omega_g$ a basis of $\Omega(X)$. For a class $c \in H_1(X, \mathbb{Z})$ let $\Pi(c) = \big( \int_c \omega_1, \dots, \int_c \omega_g \big) \in \mathbb{C}^g$. The set
$$ \Lambda = \{ \Pi(c) : c \in H_1(X, \mathbb{Z}) \} \subset \mathbb{C}^g $$ {#eq:ajac-lattice}
is a subgroup of $\mathbb{C}^g$. A *lattice* in $\mathbb{C}^g$ is a subgroup $\mathbb{Z} v_1 + \dots + \mathbb{Z} v_{2g}$, where $v_1, \dots, v_{2g}$ are linearly independent over $\mathbb{R}$.

::: theorem thm:ajac-lattice (The period lattice)
The set $\Lambda$ is a lattice in $\mathbb{C}^g$, and $\Pi \colon H_1(X, \mathbb{Z}) \to \Lambda$ is an isomorphism. If $\omega_1, \dots, \omega_g$ is the normalized basis of a canonical homology basis with the period matrix $Z$, then $\Lambda = \mathbb{Z}^g + Z \mathbb{Z}^g$.
:::

::: proof
Let $c_1, \dots, c_{2g}$ be a basis of $H_1(X, \mathbb{Z})$. The vectors $\Pi(c_i)$ generate $\Lambda$. Suppose that $\sum_i r_i \Pi(c_i) = 0$ with $r_i \in \mathbb{R}$. Then $\sum_i r_i \int_{c_i} \omega = 0$ for all $\omega \in \Omega(X)$. The $r_i$ are real, so the same holds for $\bar\omega$, and so for each sum $\alpha + \bar\beta$ with $\alpha, \beta \in \Omega(X)$. By part 3 of @thm:hodg-dimension there is such a sum with $\int_{c_i} (\alpha + \bar\beta) = r_i$ for all $i$. So $\sum_i r_i^2 = 0$, and all $r_i$ are $0$.

In the normalized basis $\Pi(a_k) = (\delta_{k1}, \dots, \delta_{kg})$ is a unit vector, and $\Pi(b_k) = (Z_{k1}, \dots, Z_{kg})$ is the row $k$ of $Z$. By @prop:ajac-symmetric it is also the column $k$.
:::

The independence over $\mathbb{R}$ is stronger than independence over $\mathbb{Z}$. The numbers $1$ and $\sqrt{2}$ are independent over $\mathbb{Z}$, but they do not generate a discrete subgroup of $\mathbb{C}$.

## The Jacobian and the map into it

::: definition def:ajac-jacobian (Jacobian)
The **Jacobian of a compact Riemann surface** $X$ is the quotient group
$$ \operatorname{Jac} X = \mathbb{C}^g / \Lambda . $$ {#eq:ajac-jacobian}
It is also called the Jacobian variety of $X$.
:::

As a real Lie group, $\operatorname{Jac} X \cong \mathbb{R}^{2g}/\mathbb{Z}^{2g}$, so it is compact and connected. Small balls in $\mathbb{C}^g$ map injectively to $\operatorname{Jac} X$, and their inverse maps are charts whose changes are translations by elements of $\Lambda$. So $\operatorname{Jac} X$ is a complex manifold of dimension $g$, and the group operations are holomorphic. The quotient map $\mathbb{C}^g \to \operatorname{Jac} X$ is a covering map. Another basis of $\Omega(X)$ changes $\mathbb{C}^g$ by an invertible linear map that takes the old lattice to the new one, so the Jacobians for the two bases are isomorphic as complex Lie groups. For $g = 0$ the Jacobian is one point.

::: definition def:ajac-abel-jacobi (Abel-Jacobi map)
Let $p_0 \in X$. The **Abel-Jacobi map of a Riemann surface** $X$ with the base point $p_0$ is
$$ A \colon X \to \operatorname{Jac} X , \qquad A(p) = \Big( \int_{p_0}^p \omega_1 , \dots , \int_{p_0}^p \omega_g \Big) \bmod \Lambda , $$ {#eq:ajac-abel-jacobi}
where all $g$ integrals use the same path. For a divisor $D = \sum_p n_p \, p$ on $X$ put $A(D) = \sum_p n_p A(p)$.
:::

The value $A(p)$ does not depend on the path, since two paths from $p_0$ to $p$ differ by a closed path, whose vector lies in $\Lambda$. The map $D \mapsto A(D)$ is a homomorphism $\operatorname{Div}(X) \to \operatorname{Jac} X$. If we replace $p_0$ by $p_1$, then $A(p)$ changes by the constant $-A(p_1)$, and $A(D)$ by $- \deg(D) \, A(p_1)$. So on divisors of degree $0$ the map $A$ does not depend on the base point.

If $D$ has degree $0$, we can write $D = \sum_k (p_k - q_k)$ with points that may repeat, and choose paths $\gamma_k$ from $q_k$ to $p_k$. Then
$$ A(D) = \sum_k \Pi(\gamma_k) \bmod \Lambda , \qquad \Pi(\gamma) = \Big( \int_\gamma \omega_1, \dots, \int_\gamma \omega_g \Big) . $$ {#eq:ajac-chain}

In a chart $z$ on a disc around $p$ let $\omega_j = h_j(z) \, dz$, and let $H_j$ be a primitive of $h_j$. There $A$ is the map $z \mapsto (H_1(z), \dots, H_g(z))$ plus a constant, modulo $\Lambda$. So $A$ is holomorphic, and its derivative at $p$ is the vector
$$ \big( h_1(p), \dots, h_g(p) \big) . $$ {#eq:ajac-derivative}
If $g \geq 1$, some holomorphic differential is not $0$ at $p$ (@prop:rroc-canonical), so this vector is not $0$. A holomorphic map from a Riemann surface to a complex manifold is an *immersion* if its derivative is nowhere $0$. So for $g \geq 1$ the Abel-Jacobi map is an immersion.

::: proposition prop:ajac-torus-period (The torus)
Let $\operatorname{Im} \tau > 0$, let $X = \mathbb{C}/(\mathbb{Z} + \tau\mathbb{Z})$ and let $a$ and $b$ be the classes of the paths $t \mapsto [t]$ and $t \mapsto [t\tau]$, $0 \leq t \leq 1$. Then $a, b$ is a canonical homology basis, $dz$ is the normalized basis of $\Omega(X)$, and $Z = (\tau)$. The Jacobian of $X$ is $X$, and $A(p) = p - p_0$.
:::

::: proof
Write $z = s + t \tau$ with $s, t \in \mathbb{R}$. The forms $ds$ and $dt$ are closed on $X$, and $\int_X ds \wedge dt = 1$, since $\operatorname{Im} \tau > 0$. For $\eta_a = - dt$ and $\eta_b = ds$ we have $\int_X \eta_a \wedge ds = 1 = \int_a ds$ and $\int_X \eta_a \wedge dt = 0 = \int_a dt$, and in the same way $\int_X \eta_b \wedge \theta = \int_b \theta$ for $\theta = ds, dt$. Each closed form is a combination of $ds$, $dt$ and an exact form, so these are the forms of @eq:ajac-dual-form. Hence $a \cdot b = \int_a \eta_b = \int_a ds = 1$. By part 2 of @prop:ajac-intersection, $a, b$ is a basis, and it is canonical. Now $\int_a dz = 1$ and $\int_b dz = \tau$. The lattice of the periods is $\mathbb{Z} + \tau\mathbb{Z}$, and the last statement is @eq:ajac-torus-map.
:::

::: figure fig:ajac-lattice {fig=g6-ajac-lattice width=0.95}
Period lattices. (a) The lattice $\mathbb{Z} + \tau\mathbb{Z}$ of a torus in $\mathbb{C}$. (b) For $Z = \left( \begin{smallmatrix} \tau_1 & 0 \\ 0 & \tau_2 \end{smallmatrix} \right)$ the lattice $\mathbb{Z}^2 + Z\mathbb{Z}^2$ in $\mathbb{C}^2$ is a product. Its projections to the two coordinates are the lattices $\mathbb{Z} + \tau_1\mathbb{Z}$ and $\mathbb{Z} + \tau_2\mathbb{Z}$, and a point of the lattice is a pair of points, one from each.
:::

@fig:ajac-lattice shows the lattice in genus $1$, and in $\mathbb{C}^2$ the lattice of a product of two tori. The matrix @eq:ajac-fifth-matrix is not diagonal, so for $y^2 = x^5 - 1$ the lattice is not given to us as a product. We do not study here which lattices in $\mathbb{C}^g$ are period lattices of surfaces.

::: example ex:ajac-two-torsion (Points of order 2)
Let $X$ be the surface $y^2 = x^5 - 1$, with the base point $p_0 = \infty$, and let $\sigma(x, y) = (x, -y)$. Since $\sigma^* \omega_j = - \omega_j$ and $\sigma(\infty) = \infty$, we have $A(\sigma(p)) = - A(p)$. A ramification point $w_k = (\zeta^k, 0)$ is fixed by $\sigma$, so $2 A(w_k) = 0$ in $\operatorname{Jac} X$. By @ex:ajac-half-periods, $A(w_1) - A(w_0)$ is the class of half a vector $\Pi(\pm c_1)$ of the lattice. Since $c_1$ is an element of a basis of $H_1(X, \mathbb{Z})$, half its vector is not in $\Lambda$, and $A(w_1) \neq A(w_0)$. The function $y$ has the divisor $w_0 + \dots + w_4 - 5\infty$. If the answer to the second question of Section 7.1 is yes, the sum $A(w_0) + \dots + A(w_4)$ must be $0$. The next section proves this.
:::

::: check chk:ajac-jacobian
1. Where does the proof of @thm:ajac-lattice use that the coefficients $r_i$ are real?
2. Let $X$ have genus $g \geq 1$. How many points $x \in \operatorname{Jac} X$ have $2x = 0$?
3. Let $D = p + q$ on a surface of genus $1$. How does $A(D)$ change if the base point changes from $p_0$ to $p_1$?
:::
