---
title: Solutions
---

## Check yourself

::: answer chk:ajac-torus
1. The condition is $\frac{1}{2} + \frac{i}{2} - 2a \in \Lambda$. So $a \in \frac{1}{4}(1 + i) + \frac{1}{2}\Lambda$, which gives four points of the torus.
2. A new base point $p_1$ adds $\int_{p_1}^{p_0} dz$ to each integral. The sum changes by $\deg D$ times this number. So for degree $0$ nothing changes, and for degree $1$ the sum changes by the constant $\int_{p_1}^{p_0} dz$.
3. There is none. Since $2q - 2p$ is principal, $5q - 5p$ is linearly equivalent to $q - p$, and $q - p$ is not principal.
:::

::: answer chk:ajac-homology-basis
1. $2 \, a \cdot a + 2 \, a \cdot b + b \cdot a + b \cdot b = 2 - 1 = 1$. They form a basis, by part 2 of @prop:ajac-intersection.
2. $0$. The two crossings give $1$ and $-1$ in the proof of the lemma.
3. $a_1 = c_1$, $b_1 = c_2$, $a_2 = c_1 + c_3$, $b_2 = c_4$, $a_3 = c_1 + c_3 + c_5$, $b_3 = c_6$. Then $a_3 \cdot b_2 = c_3 \cdot c_4 + c_5 \cdot c_4 = 1 - 1 = 0$.
:::

::: answer chk:ajac-bilinear
1. The left side is $\int dz \wedge d\bar z = -2i \operatorname{Im} \tau$, since $dz \wedge d\bar z = -2i \, dx \wedge dy$. The right side is $1 \cdot \bar\tau - \tau \cdot 1 = -2i \operatorname{Im} \tau$.
2. It cannot have only real periods, since then the left side of @eq:ajac-positivity would be $0$. The A-periods can all be real: $\omega_1$ of the normalized basis has the A-periods $1, 0, \dots, 0$.
3. $\operatorname{Im} Z$ has the entry $-1$ on the diagonal, so it is not positive definite.
:::

::: answer chk:ajac-jacobian
1. The relation $\sum_i r_i \int_{c_i} \omega = 0$ is conjugated to get the same relation for $\bar\omega$. This needs $\bar r_i = r_i$.
2. $\operatorname{Jac} X \cong (\mathbb{R}/\mathbb{Z})^{2g}$ as a group, so there are $2^{2g}$ such points.
3. By $-2 A(p_1)$, where $A$ has the base point $p_0$.
:::

::: answer chk:ajac-abel
1. $\wp$ is even of degree $2$. So $\wp^*[t] = [z] + [-z]$ for some $z$, and the sum of these points is $0$ for all $t$.
2. The integrals $\int_X \eta \wedge \omega$ are $2 \pi i$ times $\sum_{k \geq 1} \int_{\gamma_k} \omega$. These are periods, but they need not be $0$. Then there is no $G$ with $\bar\partial G = \eta$.
3. $f$ has one pole, of order $2$, so its degree is $2$. For $g \geq 2$ the surface $X$ is hyperelliptic, and $p$ and $q$ are ramification points of $f$.
:::

::: answer chk:ajac-inversion
1. $T^3 - 3T^2 + 3T - 1 = (T - 1)^3$, so it is $3 \cdot 1$, the point $1$ three times. The map is not injective near $(1, 1, 1)$, since $(1 + \varepsilon, 1, 1)$ and $(1, 1 + \varepsilon, 1)$ have the same image.
2. $E$ need not be effective. The Riemann-Roch theorem replaces it by an effective divisor in the same class.
3. $A_2(D) = 0$ means $D \sim 2 \infty$, by @thm:ajac-abel. $2 \infty$ is a canonical divisor. So the solutions are the divisors $p + \sigma(p)$, among them $2 \infty$ and $2 w_k$ for the ramification points $w_k$.
:::

::: answer chk:ajac-theta
1. By @prop:ajac-theta-periodicity with $m = 2$, $\theta(z + 1 + 2\tau, \tau) = e^{-4 \pi i \tau - 4 \pi i z} \, \theta(z, \tau)$.
2. All terms $e^{\pi i n^2 \tau}$ have the absolute value $1$, so they do not tend to $0$.
3. $e = \frac{1}{2}(1 + i)$, or this number plus an element of $\Lambda$. For the function take $a_1 = \frac{1}{2}$, $a_2 = \frac{1}{2} - 1$ and $b_1 = b_2 = 0$, so that the sums are equal. By the period $1$ both factors of the numerator in @eq:ajac-theta-quotient agree, and $f(z) = \big( \theta(z - \frac{i}{2}, i) / \theta(z - \frac{1}{2}(1 + i), i) \big)^2$.
:::

## Exercises

::: solution exr:ajac-torus-matrix
1. The map $z \mapsto z/\omega_1$ is biholomorphic onto $\mathbb{C}/(\mathbb{Z} + \tau\mathbb{Z})$ with $\tau = \omega_2/\omega_1$. By @prop:ajac-torus-period the paths $t \mapsto [t\omega_1]$ and $t \mapsto [t\omega_2]$ are a canonical basis, $dz/\omega_1$ is normalized, and $Z = (\omega_2/\omega_1)$.
2. The periods of $dz$ along $a'$ and $b'$ are $1 + i$ and $i$, so $\tau' = i/(1 + i) = \frac{1}{2}(1 + i)$. This agrees with @eq:ajac-change for $p = q = s = 1$ and $r = 0$.
:::

::: solution exr:ajac-torus-intersection
1. $a \cdot a = b \cdot b = 0$ and $a \cdot b = 1 = - b \cdot a$, so bilinearity gives $ps - qr$.
2. $3s - 5r = 1$ has the solution $s = 2$, $r = 1$, so $d = a + 2b$.
3. If $\gcd(p, q) = 1$, there are $r, s$ with $ps - qr = 1$, and by @prop:ajac-intersection the classes $pa + qb$ and $ra + sb$ form a basis. If a prime divides $p$ and $q$, it divides the determinant of $pa + qb$ and each other class in the basis $a, b$, so the determinant is not $\pm 1$. The case $p = q = 0$ is clear.
:::

::: solution exr:ajac-sphere
1. $\Omega(\mathbb{P}^1) = 0$, so $\operatorname{Jac} \mathbb{P}^1 = \mathbb{C}^0$ is a point, and $A$ is constant.
2. $f(z) = z^2 (z - 1)/(z - i)^3$. At infinity it has the value $1$, so it has no zero or pole there. All other solutions are $cf$ with $c \neq 0$.
3. The function with the divisor $p - q$ exists, as $(z - p)/(z - q)$ for finite $p$ and $q$. It has degree $1$, and for $\mathbb{P}^1$ this is no contradiction. $A$ is not an immersion either, since no holomorphic differential is nonzero at $p$.
:::

::: solution exr:ajac-bilinear-check
$\theta \wedge \eta = (ps - qr) \, dz \wedge d\bar z$, so the left side is $-2i (ps - qr) \operatorname{Im} \tau$. The periods are $A(\theta) = p + q$, $B(\theta) = p\tau + q\bar\tau$, $A(\eta) = r + s$ and $B(\eta) = r\tau + s\bar\tau$. So
$$ (p + q)(r\tau + s\bar\tau) - (p\tau + q\bar\tau)(r + s) = ps \, (\bar\tau - \tau) + qr \, (\tau - \bar\tau) = -2i \, (ps - qr) \operatorname{Im} \tau . $$
:::

::: solution exr:ajac-symmetric
1. Part 2 of @thm:ajac-bilinear for $\omega'_i$ and $\omega'_j$ says $\sum_k (\mathcal{A}_{ki} \mathcal{B}_{kj} - \mathcal{B}_{ki} \mathcal{A}_{kj}) = 0$, that is, $\mathcal{A}^{\mathsf T} \mathcal{B} = \mathcal{B}^{\mathsf T} \mathcal{A} = (\mathcal{A}^{\mathsf T} \mathcal{B})^{\mathsf T}$. The matrix $\mathcal{A}$ is invertible by @prop:ajac-normalized. For $M = \mathcal{A}^{-1}$ the matrix $M^{\mathsf T} (\mathcal{A}^{\mathsf T} \mathcal{B}) M = \mathcal{B} \mathcal{A}^{-1}$ is symmetric.
2. $a'_k \cdot b'_l = - b_k \cdot a_l = \delta_{kl}$, and the other products are $0$. The classes form a basis. For the old normalized differentials the new matrices are $\mathcal{A}' = Z$ and $\mathcal{B}' = -I$. So the new period matrix is $\mathcal{B}' \mathcal{A}'^{-1} = -Z^{-1}$.
:::

::: solution exr:ajac-torus-inverse
1. A closed path on $X$ corresponds to a closed path on $\mathbb{C}/\Lambda$, and the integral of $\omega$ is the integral of $dz$. So the periods of $\omega$ are the elements of $\Lambda$. For $p = \psi([z])$ take the image of a path from $[0]$ to $[z]$. Then $A(p) = [z]$, so $A = \psi^{-1}$.
2. The function $f = y - mx - c$ has only one pole, at $\infty$, of order $3$. Its zeros are $p, q, r$ with multiplicity, so $\operatorname{div} f = p + q + r - 3 \infty$. By @thm:ajac-abel, $A(p) + A(q) + A(r) = 3 A(\infty) = 0$.
:::

::: solution exr:ajac-sym-sphere
1. The three numbers are the coefficients of $(aS + bT)(cS + dT)$. Each nonzero form $\alpha S^2 + \beta ST + \gamma T^2$ over $\mathbb{C}$ is a product of two linear forms, unique up to order and scalars. So the map is well defined and bijective. On the pairs of finite points $(z_1 : 1), (z_2 : 1)$ it is $(z_1 z_2 : z_1 + z_2 : 1)$. The numbers $s_1 = z_1 + z_2$ and $s_2 = z_1 z_2$ are the chart @eq:ajac-symmetric-chart and also the affine coordinates of $\mathbb{P}^2$, so the map is biholomorphic there. For another pair choose an invertible linear map of $\mathbb{C}^2$ that makes both points finite. It acts on the coefficients of the quadratic forms by an invertible linear map, so it acts on $\mathbb{P}^2$ by a biholomorphic map, and the first case applies.
2. The diagonal goes to the forms that are squares. This is the conic $\beta^2 = 4 \alpha\gamma$. For a fixed point $(a : b)$ the image is linear in $(c, d)$, so it is a line. It meets the conic only in the image of $2 (a : b)$, so it is a tangent line.
:::

::: solution exr:ajac-theta-heat
1. For $\operatorname{Im} \tau \geq \lambda > 0$ the term with the index $n$ has absolute value at most $e^{- \pi \lambda n^2 + 2 \pi |n| |\operatorname{Im} z|}$. The sum of these numbers is finite. So the series converges uniformly on each half-plane $\operatorname{Im} \tau \geq \lambda$, and the limit is holomorphic.
2. Locally uniform limits of holomorphic functions may be differentiated term by term. On the term $e^{\pi i n^2 \tau + 2 \pi i n z}$ the operator $\partial/\partial\tau$ is multiplication by $\pi i n^2$, and $\partial^2/\partial z^2$ is multiplication by $-4 \pi^2 n^2 = 4 \pi i \cdot \pi i n^2$.
:::

::: solution exr:ajac-involution
1. For $c \in \mathbb{C}$ the function $x - c$ has the divisor $p + \sigma(p) - \infty_1 - \infty_2$, where $p$ is a point over $c$. By @thm:ajac-abel, $A(p) + A(\sigma(p)) = A(\infty_1) + A(\infty_2)$ for all $p$ with finite $x$. For $p = \infty_1$ it holds since $\sigma(\infty_1) = \infty_2$.
2. Let $w$ be the base point. Then $A(w) + A(\sigma(w)) = 0$, so the constant is $0$. A ramification point $w_k$ is fixed by $\sigma$, so $2A(w_k) = 0$. The images are different by @thm:ajac-embedding. The function $y$ has the divisor $\sum_k w_k - (g + 1)(\infty_1 + \infty_2)$, and $A(\infty_1) + A(\infty_2) = 0$, so $\sum_k A(w_k) = 0$.
:::

::: solution exr:ajac-fibres
1. The function $x - c$ has the divisor $p + \sigma(p) - 2\infty$, so $A(p) + A(\sigma(p)) = 0$. Conversely, $A(p) + A(q) = 0$ gives $A(q) = A(\sigma(p))$, and $A$ is injective.
2. By @thm:ajac-inversion there is such a $D$. Let $D \neq D'$ have the same image. By @prop:ajac-classes some nonzero $\omega \in \Omega(X)$ vanishes on $D$. Since $\deg D = 2 = \deg K$, $D = \operatorname{div} \omega$ is canonical. So is $2\infty = \operatorname{div}(dx/y)$, and $A_2(D) = A_2(2\infty) = 0$. This is excluded for $x \neq 0$. The divisor of $-x$ is $\sigma(p) + \sigma(q)$.
:::

::: solution exr:ajac-cut-open
1. $P$ is convex and $\kappa^* \theta$ is closed on a neighbourhood of $P$, which we may take convex, so $\kappa^* \theta = dF$ there. The curves have area $0$ in $X$, so $\int_X \theta \wedge \eta$ is the integral of $dF \wedge \kappa^* \eta = d(F \kappa^* \eta)$ over $P$. Stokes's theorem on the polygon gives the integral over $\partial P$, counterclockwise.
2. Let $x$ on $a_i$ and $x'$ on $a_i^{-1}$ have the same image. Then $F(x') - F(x)$ is the integral of $\kappa^* \theta$ along the boundary from $x$ to $x'$. The rest of $a_i$ after $x$ and the part of $a_i^{-1}$ before $x'$ cancel, so $F(x') - F(x) = B_i(\theta)$. The two sides give
$$ \int_{a_i} F \eta - \int_{a_i} (F + B_i(\theta)) \, \eta = - B_i(\theta) A_i(\eta) . $$
For $y$ on $b_i$ and $y'$ on $b_i^{-1}$ the path from $y$ to $y'$ contains all of $a_i^{-1}$, so $F(y') - F(y) = - A_i(\theta)$. The two sides give $A_i(\theta) B_i(\eta)$. Sum over $i$.
:::

::: solution exr:ajac-reciprocity
1. By @thm:hodg-singularities there is a differential with these poles and residues. Subtract $\sum_i r_i \omega_i$, where $r_i$ is its integral along $a_i$. The difference of two solutions is holomorphic with all A-periods $0$, so it is $0$ by @prop:ajac-normalized.
2. Let $\kappa^* \omega_i = dF_i$ on $P$, and write $\theta = \theta_{pq}$. On the boundary $\theta$ is smooth, and the computation in part 2 of @exr:ajac-cut-open uses only the boundary. For the pair $\omega_i, \theta$ it gives
$$ \int_{\partial P} F_i \, \kappa^* \theta = \sum_j \Big( \delta_{ij} \int_{b_j} \theta - Z_{ji} \int_{a_j} \theta \Big) = \int_{b_i} \theta . $$
In the interior $F_i \theta$ is a meromorphic differential with the poles $p$ and $q$ and the residues $F_i(p)$ and $-F_i(q)$. By Stokes's theorem the boundary integral is $2 \pi i (F_i(p) - F_i(q)) = 2 \pi i \int_q^p \omega_i$.
3. Let $\Theta = \sum_k \theta_{p_k q_k}$. Since $A(D) = 0$, there are integers $m_i, n_i$ with $\sum_k \int_{q_k}^{p_k} \omega_i = m_i + \sum_j Z_{ij} n_j$ for all $i$. Put $\Theta' = \Theta - 2 \pi i \sum_j n_j \omega_j$. Then
$$ \int_{a_i} \Theta' = - 2 \pi i \, n_i , \qquad \int_{b_i} \Theta' = 2 \pi i \Big( m_i + \sum_j Z_{ij} n_j \Big) - 2 \pi i \sum_j n_j Z_{ij} = 2 \pi i \, m_i . $$
The polygon $P$ without the poles can be deformed to its boundary together with small circles around the poles that are joined to the boundary by segments. So each closed path that avoids the poles is homologous to a sum of curves $a_i, b_i$ and small circles. The residues of $\Theta'$ are integers, so its integral along each closed path is in $2 \pi i \mathbb{Z}$. Then $f = \exp \int \Theta'$ is well defined away from the poles, and $df/f = \Theta'$. Near a pole with the residue $n$ and a chart $z$, $f = z^n u$ with $u$ holomorphic and not $0$. At all other points $f$ is holomorphic and not $0$. So $\operatorname{div} f = D$.
:::

::: solution exr:ajac-necessity
1. Near a point $p$ both $f$ and $\psi$ are $z^{D(p)}$ times a smooth function without zeros, with $D = \operatorname{div} f$. So $u$ extends. Locally $du/u = d \log u$ is closed. For a closed path $c$ the integral $\int_c du/u = \int_{u \circ c} dw/w$ is $2 \pi i$ times a winding number about $0$.
2. $\omega$ has type $(1, 0)$, so only the part of type $(0, 1)$ of $du/u$ counts. Since $\bar\partial f = 0$, this part is $-\bar\partial\psi/\psi$. Now use @eq:ajac-weak-integral.
3. The form $\theta = \frac{1}{2 \pi i} du/u$ has integer periods. Put $c = \sum_j (A_j(\theta) \, b_j - B_j(\theta) \, a_j)$. By @thm:ajac-bilinear, $\int_X \theta \wedge \omega = \int_c \omega$. With part 2, $\sum_k \int_{\gamma_k} \omega = - \int_c \omega$ for all $\omega$, so $A(D) = 0$ by @eq:ajac-chain.
:::

::: solution exr:ajac-inversion-two
1. Let $p = (x_1, y_1)$ and $q = (x_2, y_2)$ with $x_1 \neq x_2$ and $y_1 y_2 \neq 0$. With $x$ as a chart at both points, the derivative of $A_2$ for $\omega_1 = dx/y$, $\omega_2 = x \, dx/y$ has the rows $(1/y_1, x_1/y_1)$ and $(1/y_2, x_2/y_2)$. Its determinant is $(x_2 - x_1)/(y_1 y_2) \neq 0$. By @thm:inverse-function, $H$ contains an open set. Since $\sigma^* \omega_j = - \omega_j$ and $\sigma(\infty) = \infty$, we have $-A(p) = A(\sigma(p))$, so $-H = H$.
2. Let $u$ be the polynomial of degree at most $3$ with $u(x(p_i)) = y(p_i)$ for $i = 1, \dots, 4$. The function $y - u(x)$ is not $0$. Its only pole is $\infty$, of order at most $6$, since $y$ has order $5$ and $x$ has order $2$ there. So its divisor is $p_1 + \dots + p_4 + r_1 + r_2 - 6\infty$, where $r_1, r_2$ may be $\infty$. By the necessity in @thm:ajac-abel, $A(p_1) + \dots + A(p_4) = - A(r_1) - A(r_2) = A_2(\sigma(r_1) + \sigma(r_2)) \in H$.
3. The lists $(p_1, \dots, p_4)$ of part 2 are dense in $X^4$, the sum is continuous, and $H$ is compact, so it is closed. So $A(p_1) + \dots + A(p_4) \in H$ for all lists, that is, $H + H \subseteq H$. Also $0 = A_2(2\infty) \in H$ and $-H = H$. So $H$ is a subgroup. It contains an open set, so it is open, and its cosets are open too. $\operatorname{Jac} X$ is connected, so $H = \operatorname{Jac} X$.
:::

::: solution exr:ajac-jacobi
1. The $(N + 1)^3$ sums $\sum_i n_i v_i$ with $0 \leq n_i \leq N$ are different and lie in a disc of radius $CN$, where $C = \sum_i |v_i|$. Cover the disc by $4N^2$ squares of side $C$, and divide each into $M^2$ equal squares, where $M^2 \leq N/5 < (M + 1)^2$. These are fewer than $(N + 1)^3$ squares, so two sums lie in one of them. Their difference is a nonzero period of length at most $2C/M$, which tends to $0$. So there are nonzero periods $w_n \to 0$. If $f$ is holomorphic at $z_0$, then $f(z_0 + w_n) = f(z_0)$ for all large $n$, and $f$ is constant by the identity theorem.
2. By @ex:ajac-fifth-periods the periods are $P_1 \mathbb{Z}[\zeta]$ with $P_1 \neq 0$. The ring $\mathbb{Z}[\zeta]$ contains $\zeta + \zeta^{-1} = \frac{1}{2}(\sqrt{5} - 1)$, which is irrational. So it contains a dense subset $S$ of $\mathbb{R}$, and $S + \zeta S$ is dense in $\mathbb{R} + \zeta\mathbb{R} = \mathbb{C}$.
3. $U$ is open, since $A(X)$ is compact and so closed. Let $(u, v) \in U$ and $D = p_1 + p_2$. This divisor is unique by @exr:ajac-fibres, since $0 = A(\infty)$ is excluded. Neither point is $\infty$, and $p_2 \neq \sigma(p_1)$. We show that $A_2$ has an invertible derivative at $D$. If $p_1 \neq p_2$, a vector in the kernel, as in Step 2 of @thm:ajac-inversion, is a form $\omega = t_1 \omega_1 + t_2 \omega_2$ with zeros at $p_1$ and $p_2$. If $p_1 = p_2$, let $\omega_j = (h_{j0} + h_{j1} z + \cdots) \, dz$ in a chart $z$. In the coordinates $s_1, s_2$ the component $j$ of $A_2$ is $h_{j0} s_1 + \frac{1}{2} h_{j1} (s_1^2 - 2s_2) + \cdots$, and the omitted terms have derivative $0$ at $s = 0$. So the derivative has the rows $(h_{j0}, -h_{j1})$, and a relation between them is a form $\omega$ with a zero of order at least $2$ at $p_1$. In both cases $\omega \neq 0$ would give $D = \operatorname{div} \omega$, a canonical divisor with $A_2(D) = 0$. This is excluded. So $A_2$ has a holomorphic inverse near $(u, v) \bmod \Lambda$ (@thm:inverse-function), which gives the divisors near $D$. By @eq:ajac-power-sum with $F = x$ and $F = x^2$ the sums $x(p_1) + x(p_2)$ and $x(p_1)^2 + x(p_2)^2$ are holomorphic functions of the divisor, and so is the product $x(p_1) \, x(p_2)$. The functions depend only on the class of $(u, v)$, so they are invariant under $\Lambda$.
:::

::: solution exr:ajac-riemann-zeros
Let $\varepsilon_i$ be the unit vectors of $\mathbb{C}^g$, and write $d\Theta/\Theta = \beta$.

1. By @exr:ajac-cut-open for $\theta = \omega_j$: if $x$ on $a_i$ and $x'$ on $a_i^{-1}$ have the same image, then $F(x') = F(x) + Z\varepsilon_i$. If $y$ on $b_i$ and $y'$ on $b_i^{-1}$ have the same image, then $F(y') = F(y) - \varepsilon_i$. By @prop:ajac-theta-periodicity,
$$ \Theta(x') = e^{- \pi i Z_{ii} - 2 \pi i (F_i(x) - e_i)} \, \Theta(x) , \qquad \Theta(y') = \Theta(y) . $$
So $\beta(x') = \beta(x) - 2 \pi i \, dF_i(x)$ and $\beta(y') = \beta(y)$.
2. $\Theta$ is holomorphic for the complex structure of $X$, and $\beta$ has a simple pole at each zero, with the order as residue. So $\int_{\partial P} \beta$ is $2 \pi i$ times the number of zeros. The sides $b_i$ and $b_i^{-1}$ cancel. The sides $a_i$ and $a_i^{-1}$ give $2 \pi i \int_{a_i} dF_i = 2 \pi i$. The sum over $i$ is $2 \pi i g$.
3. By the residues of $F_j \beta$, $2 \pi i \sum_k F_j(w_k) = \int_{\partial P} F_j \beta$. Let $n_i = \frac{1}{2 \pi i} \int_{a_i} \beta$. This is an integer, since $F$ changes by $\varepsilon_i$ along $a_i$, so that $\Theta$ has the same value at both ends. The sides $a_i$ and $a_i^{-1}$ give
$$ \int_{a_i} \big( F_j \beta - (F_j + Z_{ij})(\beta - 2 \pi i \, dF_i) \big) = 2 \pi i \Big( \int_{a_i} F_j \, dF_i - Z_{ij} n_i + Z_{ij} \Big) . $$
The sides $b_i$ and $b_i^{-1}$ give $\delta_{ij} \int_{b_i} \beta$. Let $y_j$ be the first point of the side $b_j$. Along $b_j$ the vector $F$ changes by $Z\varepsilon_j$, so $\int_{b_j} \beta = - \pi i Z_{jj} - 2 \pi i (F_j(y_j) - e_j) + 2 \pi i \, n'_j$ with an integer $n'_j$. Hence
$$ \sum_k F_j(w_k) = e_j + \kappa_{0, j} + n'_j + \sum_i Z_{ji} (1 - n_i) , \qquad \kappa_{0, j} = \sum_i \int_{a_i} F_j \, dF_i - \tfrac{1}{2} Z_{jj} - F_j(y_j) . $$
The last two terms of the first formula form a vector in $\Lambda$, and $\kappa_0$ does not depend on $e$.
:::

::: solution exr:ajac-compute
1. To six digits
$$ Z = \begin{pmatrix} -0.333333 + 0.942809 \, i & -0.333333 - 0.471405 \, i \\ -0.333333 - 0.471405 \, i & 0.666667 + 0.942809 \, i \end{pmatrix} , $$
which suggests $\frac{1}{3} \left( \begin{smallmatrix} -1 + 2\sqrt{2} \, i & -1 - \sqrt{2} \, i \\ -1 - \sqrt{2} \, i & 2 + 2\sqrt{2} \, i \end{smallmatrix} \right)$. The matrix is symmetric, and $\operatorname{Im} Z$ has the eigenvalues $\frac{1}{3}\sqrt{2}$ and $\sqrt{2}$.
2. The largest error of an entry is about $7 \cdot 10^{-4}$, $4 \cdot 10^{-7}$, $3 \cdot 10^{-10}$ and $2 \cdot 10^{-13}$. Eight more nodes divide it by more than $1000$, so the error falls geometrically.
3. Six values are $0$, up to rounding. They are the points for which $p^{\mathsf T} q$ is odd. The pairing of $n$ with $-q - n$ shows as in @prop:ajac-theta-zero that these six values are exactly $0$.
:::

::: solution exr:ajac-lean
The first lemma replaces the derivative of $\wp$ by the function that Mathlib calls `derivWeierstrassP`, and the second is the differential equation.

```lean
import Mathlib.Analysis.SpecialFunctions.Elliptic.Weierstrass

example (L : PeriodPair) (z : ℂ) (hz : z ∉ L.lattice) :
    deriv L.weierstrassP z ^ 2 =
      4 * L.weierstrassP z ^ 3 - L.g₂ * L.weierstrassP z - L.g₃ := by
  rw [L.deriv_weierstrassP, L.derivWeierstrassP_sq z hz]
```
:::
