---
title: Jacobi inversion
---

Abel's theorem describes the kernel of the map $A$ on divisors of degree $0$. This section finds the image: it is the whole Jacobian, and already the effective divisors of degree $g$ are enough. We first give these divisors the structure of a complex manifold.

## The symmetric power

Let $d \geq 1$. The symmetric group $S_d$ acts on $X^d$ by permutations of the coordinates. An orbit is a list of $d$ points without order, with repetitions allowed. This is the same as an effective divisor $p_1 + \dots + p_d$ of degree $d$.

::: definition def:ajac-symmetric-power (Symmetric power)
The **symmetric power of a surface** $X$ of order $d$ is the quotient space
$$ \operatorname{Sym}^d X = X^d / S_d , $$ {#eq:ajac-symmetric-power}
with the quotient topology. Its points are the effective divisors of degree $d$ on $X$.
:::

At a point with two equal entries the quotient map $X^d \to \operatorname{Sym}^d X$ is not locally injective, and the coordinates of $X^d$ do not give charts. For $X = \mathbb{C}$ and $d = 2$ the unordered pair $\{z_1, z_2\}$ is known when $z_1 + z_2$ and $z_1 z_2$ are known. This idea works in general.

Let $D = m_1 p_1 + \dots + m_r p_r$ with different points $p_i$ and $m_i \geq 1$. Choose disjoint chart discs $U_i$ around $p_i$ with charts $z_i$. Let $\mathcal{U}$ be the set of the divisors in $\operatorname{Sym}^d X$ with exactly $m_i$ points in $U_i$ for each $i$. If $x_1, \dots, x_{m_i}$ are the points of such a divisor $E$ in $U_i$, put
$$ P_i(T) = \prod_{k=1}^{m_i} \big( T - z_i(x_k) \big) = T^{m_i} - s_{i1} T^{m_i - 1} + \dots + (-1)^{m_i} s_{i m_i} . $$ {#eq:ajac-symmetric-chart}
The numbers $s_{i1}, \dots, s_{i m_i}$ are the elementary symmetric functions of the coordinates. For all $i$ together these are $d$ numbers.

::: proposition prop:ajac-symmetric-power (The symmetric power is a manifold)
1. $\operatorname{Sym}^d X$ is a compact, connected Hausdorff space. The maps $E \mapsto (s_{ik})$ of the sets $\mathcal{U}$ are charts that make it a complex manifold of dimension $d$. The quotient map $X^d \to \operatorname{Sym}^d X$ is holomorphic.
2. The map $A_d \colon \operatorname{Sym}^d X \to \operatorname{Jac} X$, $A_d(p_1 + \dots + p_d) = A(p_1) + \dots + A(p_d)$, is holomorphic.
:::

::: proof
*The space.* The quotient $\operatorname{Sym}^d X$ is compact and connected, as $X^d$ is. Two different orbits are disjoint finite sets in the Hausdorff space $X^d$. They have disjoint open neighbourhoods, and the intersections of the images of these neighbourhoods under all permutations are disjoint, open and invariant. So the quotient is Hausdorff.

*The charts are homeomorphisms.* The set of the points of $X^d$ with $m_i$ coordinates in $U_i$ is open, so $\mathcal{U}$ is open. It is the product of the spaces $U_i^{m_i}/S_{m_i}$. So consider one disc $U = \{ |z| < 1 \}$ and one number $m$. The map $s \colon \mathbb{C}^m \to \mathbb{C}^m$ that sends $(z_1, \dots, z_m)$ to its elementary symmetric functions is continuous. It is onto, since each monic polynomial is a product of linear factors, and its fibres are the orbits of $S_m$. The roots of a polynomial are bounded in terms of its coefficients, so the preimage of a compact set is compact. Hence $s$ is a closed map, and it gives a homeomorphism $\mathbb{C}^m/S_m \to \mathbb{C}^m$. The set $U^m$ is open and invariant, so its image is open, and $s$ restricts to a homeomorphism from $U^m/S_m$ onto this image.

*The changes are holomorphic.* Let $F$ be a function that is holomorphic on a neighbourhood of a point $q \in U_i$, and let $V \subset U_i$ be a small disc around $q$ on whose closure $F$ is holomorphic. For all divisors $E'$ near a given $E$, with no point of $E$ on the circle $\partial V$, the residue theorem gives
$$ \sum_{x \in E', \, x \in V} F(x) = \frac{1}{2 \pi i} \int_{\partial V} F(z) \, \frac{P_i'(z)}{P_i(z)} \, dz , $$ {#eq:ajac-power-sum}
where a point is repeated according to its multiplicity, and $z = z_i$. The coefficients of $P_i$ are the coordinates $\pm s_{ik}$ of $E'$, and $P_i$ has no zero on $\partial V$. So the right side is a holomorphic function of these coordinates. Now let $z'_j$ be a chart of a second system on $U'_j$. Let $E$ be a divisor that lies in both systems, and take small discs $V$ around the points of $E$ in $U'_j$. The sum of @eq:ajac-power-sum over these $V$, with $F = (z'_j)^n$, shows that the power sums of the coordinates $z'_j$ of the points in $U'_j$ are holomorphic functions of the old coordinates near $E$. By Newton's identities the elementary symmetric functions are polynomials in the power sums. So the change of charts is holomorphic.

*The two maps.* In the charts the quotient map is given by the polynomials $s_{ik}$. For $A_d$, let $H_i$ be the vector of the primitives of $\omega_1, \dots, \omega_g$ on $U_i$ with $A = H_i \bmod \Lambda$. Then $A_d(E') = \sum_i \sum_{x \in E', \, x \in U_i} H_i(x) \bmod \Lambda$ near $E$, and the sum is holomorphic by @eq:ajac-power-sum.
:::

@fig:ajac-symmetric-square shows the case $d = 2$. If the points of $D$ are different, all $m_i$ are $1$, and the coordinates of the chart are the numbers $z_i(x_i)$ themselves.

::: figure fig:ajac-symmetric-square {fig=g6-ajac-symmetric-square width=0.9}
The symmetric square. (a) The product of a curve with itself, drawn as a square with real coordinates. The pairs $(x_1, x_2)$ and $(x_2, x_1)$ lie at mirror positions, and the diagonal is fixed. (b) The image in the coordinates $s_1 = x_1 + x_2$ and $s_2 = x_1 x_2$. The diagonal goes to the parabola $s_1^2 = 4 s_2$. Over the real numbers the image ends there. Over the complex numbers a point beyond the parabola is a pair of conjugate points, and there is no edge.
:::

## The theorem

::: theorem thm:ajac-inversion (Jacobi inversion theorem)
Let $X$ be a compact Riemann surface of genus $g \geq 1$. The map $A_g \colon \operatorname{Sym}^g X \to \operatorname{Jac} X$ is onto. So for each $x \in \operatorname{Jac} X$ there are points $p_1, \dots, p_g \in X$ with
$$ A(p_1) + \dots + A(p_g) = x . $$ {#eq:ajac-inversion}
:::

This is the **Jacobi inversion theorem**.

::: proof
*Step 1. General points.* We choose points $p_1, \dots, p_g$ such that no nonzero $\omega \in \Omega(X)$ vanishes at all of them. Let $\Omega_k$ be the space of all $\omega \in \Omega(X)$ that vanish at $p_1, \dots, p_k$, with $\Omega_0 = \Omega(X)$. If $\Omega_k \neq 0$, choose a nonzero form in it and a point $p_{k+1}$ where it is not $0$. The values at $p_{k+1}$ in a chart are a nonzero linear map $\Omega_k \to \mathbb{C}$, so $\dim \Omega_{k+1} = \dim \Omega_k - 1$. Hence $\Omega_g = 0$. The points are different, since the form chosen for $p_{k+1}$ vanishes at the earlier points.

*Step 2. An open set in the image.* Let $D_0 = p_1 + \dots + p_g$. Near $D_0$ the coordinates of $\operatorname{Sym}^g X$ are $(z_1, \dots, z_g)$ with charts $z_i$ at $p_i$. Let $\omega_j = h_{ij}(z_i) \, dz_i$ near $p_i$. By @eq:ajac-derivative the derivative of the component $j$ of $A_g$ with respect to $z_i$ at $D_0$ is $h_{ij}(p_i)$. A vector $t$ with $\sum_j h_{ij}(p_i) \, t_j = 0$ for all $i$ gives a form $\sum_j t_j \omega_j \in \Omega_g = 0$, so $t = 0$. So the matrix is invertible, and by @thm:inverse-function the image of $A_g$ contains an open set $W$ with $A_g(D_0) \in W$.

*Step 3. All points.* Let $x \in \operatorname{Jac} X$ be the class of $v \in \mathbb{C}^g$. For a large integer $N$ the point $A_g(D_0) + (v/N \bmod \Lambda)$ lies in $W$. So it is $A_g(D_1)$ for an effective divisor $D_1$ of degree $g$. The divisor
$$ E = N (D_1 - D_0) + g \, p_0 $$
has degree $g$, and $A(E) = N \cdot (v/N \bmod \Lambda) = x$, since $A(p_0) = 0$. By @thm:rroc-riemann-roch, $l(E) \geq g + 1 - g = 1$. A nonzero $f \in L(E)$ gives the effective divisor $D = E + \operatorname{div} f$ of degree $g$. By @thm:ajac-abel, $A(\operatorname{div} f) = 0$, so $A_g(D) = A(E) = x$.
:::

::: proposition prop:ajac-classes (Divisor classes and the Jacobian)
Let $X$ be a compact Riemann surface. The map $A$ induces an isomorphism of groups $\operatorname{Cl}^0(X) \cong \operatorname{Jac} X$. For $g \geq 1$ and an effective divisor $D$ of degree $g$, the fibre of $A_g$ through $D$ is the linear system $|D|$. It has more than one point if and only if some nonzero $\omega \in \Omega(X)$ vanishes on $D$, that is, $\operatorname{div} \omega \geq D$.
:::

::: proof
By @thm:ajac-abel, $A$ is well defined and injective on $\operatorname{Cl}^0(X)$. For $g = 0$ both groups are trivial. For $g \geq 1$ and $x \in \operatorname{Jac} X$ take $D$ with $A_g(D) = x$. Then $D - g \, p_0$ has degree $0$ and the image $x$. Two effective divisors of degree $g$ have the same image under $A_g$ exactly when they are linearly equivalent. If $l(D) = 1$, then $|D| = \{D\}$. If $l(D) \geq 2$, then $|D|$ has more than one point, since two functions with the same divisor differ by a constant factor. By @thm:rroc-riemann-roch, $l(D) = 1 + l(K - D)$, and $l(K - D)$ is the dimension of the space of the $\omega \in \Omega(X)$ with $\operatorname{div} \omega \geq D$, together with $0$.
:::

So $A_g$ is onto, and it is injective near a general divisor, but it need not be injective. For $g = 2$ the effective canonical divisors form the system $|K|$, a copy of $\mathbb{P}^1$ in $\operatorname{Sym}^2 X$, since $l(K) = 2$. The map $A_2$ sends all of $|K|$ to one point. On $y^2 = x^5 - 1$ this copy consists of the pairs $p + \sigma(p)$.

## Genus 1

::: theorem thm:ajac-genus-one (Surfaces of genus 1 are tori)
Let $X$ be a compact Riemann surface of genus $1$ with a nonzero $\omega \in \Omega(X)$ and its lattice $\Lambda$ of periods. The Abel-Jacobi map $A \colon X \to \mathbb{C}/\Lambda$ is biholomorphic.
:::

::: proof
$A$ is holomorphic and injective by @thm:ajac-embedding. It is not constant, so it is onto by @prop:rsurf-onto. Its derivative is nowhere $0$, so the inverse map is holomorphic.
:::

N5 constructed the tori $\mathbb{C}/\Lambda$. The theorem says that there are no other compact surfaces of genus $1$. By @eq:ajac-change the numbers $\tau$ of all canonical bases of $X$ form one orbit of $\operatorname{SL}_2(\mathbb{Z})$. A biholomorphic map takes canonical bases to canonical bases, so this orbit is the same for biholomorphic surfaces. Conversely, $X \cong \mathbb{C}/(\mathbb{Z} + \tau\mathbb{Z})$ is determined by $\tau$. So two surfaces of genus $1$ are biholomorphic if and only if they have the same orbit. The theorem also gives a lattice for each cubic.

::: example ex:ajac-cubic (The lattice of a cubic)
Let $a, b \in \mathbb{C}$ be such that $4x^3 - ax - b$ has distinct roots, let $X$ be the compact surface $y^2 = 4x^3 - ax - b$, and take $\omega = dx/y$ and $p_0 = \infty$. Let $\Lambda$ be the lattice of the periods of $\omega$ and $z$ the coordinate of $\mathbb{C}/\Lambda$. By @thm:ajac-genus-one, $x$ and $y$ are functions of $z$ on $\mathbb{C}/\Lambda$, and $A^* dz = \omega$ gives $x'(z) = y$. So $x'^2 = 4x^3 - ax - b$. The function $x$ has one pole, of order $2$, at $z = 0$. It is even, since $\sigma(x, y) = (x, -y)$ has $\sigma^* \omega = - \omega$ and fixes $\infty$. Put $x = c z^{-2} + k + O(z^2)$ with $c \neq 0$ into the equation. The terms with $z^{-6}$ give $4c^2 = 4c^3$, so $c = 1$. The terms with $z^{-4}$ give $0 = 12 k$. So $x - \wp$ has no pole and the value $0$ at $z = 0$. It is $0$, and
$$ x = \wp(z) , \qquad y = \wp'(z) , \qquad a = g_2(\Lambda) , \qquad b = g_3(\Lambda) $$ {#eq:ajac-cubic}
by @thm:ell-differential-equation. So each such cubic is parametrized by the function $\wp$ of a lattice. The inverse of the parametrization is the elliptic integral $z = \int_\infty^{(x, y)} dx/y$, up to periods.
:::

::: check chk:ajac-inversion
1. Which divisor of $\operatorname{Sym}^3 \mathbb{C}$ has the coordinates $s_1 = 3$, $s_2 = 3$, $s_3 = 1$? Is the quotient map $\mathbb{C}^3 \to \operatorname{Sym}^3 \mathbb{C}$ injective near a point over it?
2. In Step 3 of the proof of @thm:ajac-inversion, why do we not take $D = E$?
3. On $y^2 = x^5 - 1$ with $p_0 = \infty$, find all effective divisors $D$ of degree $2$ with $A_2(D) = 0$.
:::
