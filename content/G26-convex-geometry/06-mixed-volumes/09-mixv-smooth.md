---
title: Smooth bodies
---

When the support function has second derivatives, the mixed area measures have densities, and the volume is an integral over the sphere. We use the facts after @def:cbod-smooth-body: if $h$ is the support function of a body and is of class $C^2$ on $\mathbb{R}^n \setminus \{0\}$, then $D^2 h(u) u = 0$. Since $D^2 h(u)$ is symmetric, $\langle D^2 h(u) w, u \rangle = \langle w, D^2 h(u) u \rangle = 0$, so $D^2 h(u)$ maps $u^\perp$ into $u^\perp$. We write $H_K(u)$ for the restriction of $D^2 h_K(u)$ to $u^\perp$, a symmetric linear map of $u^\perp$. Since $h_K$ is convex, $H_K(u)$ is positive semidefinite.

For the ball $rB$ we have $h = r|x|$ and $H(u) = rI$, so $\det H(u) = r^{n-1}$. Then $\frac{1}{n} \int_{S^{n-1}} h \det H \, d\sigma = \frac{1}{n} \, r^n \, \sigma(S^{n-1}) = \kappa_n r^n$, the volume of $rB$. The theorem below says that this is a general rule.

## Mixed discriminants

Let $A_1 = \operatorname{diag}(a_1, a_2)$ and $A_2 = \operatorname{diag}(b_1, b_2)$. Then
$$ \det(\lambda_1 A_1 + \lambda_2 A_2) = a_1 a_2 \lambda_1^2 + (a_1 b_2 + a_2 b_1) \lambda_1 \lambda_2 + b_1 b_2 \lambda_2^2 . $$
The middle coefficient, split in equal halves between $\lambda_1 \lambda_2$ and $\lambda_2 \lambda_1$, gives $(a_1 b_2 + a_2 b_1)/2$. This is the permanent of the matrix of the entries divided by $2!$, as for boxes in @prop:mixv-boxes.

::: definition def:mixv-mixed-discriminant (Mixed discriminant) {lean="none: Mathlib has no mixed discriminant"}
Let $E$ be a real vector space of dimension $k$, and let $A_1, \dots, A_m$ be linear maps of $E$. The function $\det(\lambda_1 A_1 + \dots + \lambda_m A_m)$ is a homogeneous polynomial of degree $k$ in $\lambda$, so it has exactly one expansion
$$ \det\Big( \sum_{i=1}^m \lambda_i A_i \Big) = \sum_{i_1, \dots, i_k = 1}^m \lambda_{i_1} \cdots \lambda_{i_k} \, D(A_{i_1}, \dots, A_{i_k}) $$
with coefficients that do not change under a permutation of the indices. The number $D(A_1, \dots, A_k)$ is the **mixed discriminant** of $A_1, \dots, A_k$.
:::

The proof of @prop:mixv-alternating uses only a homogeneous polynomial with symmetric coefficients. With $\det$ in place of $\operatorname{vol}$ it gives $D(A, \dots, A) = \det A$, it shows that $D(A_1, \dots, A_k)$ does not depend on the other maps in the list, and it gives
$$ k! \, D(A_1, \dots, A_k) = \sum_{\varnothing \ne J \subseteq \{1, \dots, k\}} (-1)^{k - |J|} \det\Big( \sum_{j \in J} A_j \Big) . $$

## Volume from the second derivatives

::: theorem thm:mixv-smooth (Mixed volumes of smooth bodies) {lean="none: Mathlib has no mixed volumes"}
Let $n \ge 2$, and let $K$ be a convex body in $\mathbb{R}^n$ such that $h_K$ is of class $C^2$ on $\mathbb{R}^n \setminus \{0\}$.

1. $S_K$ has the density $\det H_K$ with respect to $\sigma$. That is, every convex body $L$ satisfies
   $$ n V(K, \dots, K, L) = \int_{S^{n-1}} h_L(u) \det H_K(u) \, d\sigma(u) . $$ {#eq:mixv-smooth}
2. $\operatorname{vol}(K) = \frac{1}{n} \int_{S^{n-1}} h_K \det H_K \, d\sigma$.
3. If $h_{K_1}, \dots, h_{K_{n-1}}$ are of class $C^2$ on $\mathbb{R}^n \setminus \{0\}$, then $S(K_1, \dots, K_{n-1}, \cdot)$ has the density $u \mapsto D(H_{K_1}(u), \dots, H_{K_{n-1}}(u))$ with respect to $\sigma$.
:::

In the plane, write $g(\theta) = h_K(\cos\theta, \sin\theta)$ and $u' = (-\sin\theta, \cos\theta)$. Then $g' = \langle \nabla h_K(u), u' \rangle$ and $g'' = \langle D^2 h_K(u) u', u' \rangle - \langle \nabla h_K(u), u \rangle$. By Euler's rule (@prop:euler-homogeneous) the last term is $g$, so $\det H_K(u) = g + g''$, and part 2 reads $\operatorname{area}(K) = \frac{1}{2} \int_0^{2\pi} g (g + g'') \, d\theta$.

::: proof
Step 1. Let $H_K(u)$ be positive definite for each $u$, let $h_L$ be of class $C^2$ on $\mathbb{R}^n \setminus \{0\}$, and let $0 \in \operatorname{int} L$. Put $K_s = K + sL$ for $s \ge 0$. Then $h_{K_s} = h_K + s h_L$, and $H_{K_s} = H_K + s H_L$ is positive definite. Let $\Phi(s, u) = \nabla h_{K_s}(u)$. By @cor:cbod-gradient, $\Phi(s, u)$ is the only point of $F(K_s, u)$.

Each boundary point $x$ of $K_s$ lies in a supporting hyperplane (@thm:cvxh-support), so $x = \Phi(s, u)$ for a unit vector $u$. We show that $u$ is unique. Let $x = \Phi(s, u) = \Phi(s, v)$ with $v \ne u$. If $v = -u$, then $K_s$ lies in a hyperplane, so $K_s = F(K_s, u) = \{x\}$, and $h_{K_s}$ is linear, which is false. Otherwise the unit vectors $w(\tau)$ on the arc from $u$ to $v$ lie in the convex cone $N(K_s, x)$, so $\nabla h_{K_s}(w(\tau)) = x$ for all $\tau$. The derivative in $\tau$ gives $D^2 h_{K_s}(w) w' = 0$ with $0 \ne w' \perp w$, which is false.

Let $\rho B \subseteq L$. For $s < s'$ we get $K_s + (s' - s) \rho B \subseteq K_{s'}$, so $K_s \subseteq \operatorname{int} K_{s'}$. Let $x \in \operatorname{int} K_t \setminus K$. Since $h_L \ge 0$, the function $h_{K_s} = h_K + s h_L$ grows with $s$, so the set of $s$ with $x \in K_s$ is an interval $[s_0, \infty)$. If $x + \varepsilon B \subseteq K_s$ and $L \subseteq RB$, then $\langle x, \cdot \rangle + \varepsilon \le h_{K_{s'}} + (s - s') R$, so $x \in K_{s'}$ for $s - s' \le \varepsilon / R$ by @prop:cbod-support-rules. So $0 < s_0 < t$ and $x \in \partial K_{s_0}$. Two different $s$ cannot both have $x \in \partial K_s$, by the inclusion above. Conversely, $\Phi(s, u) \in \partial K_s$ lies in $\operatorname{int} K_t$ and not in $K \subseteq \operatorname{int} K_s$. Together, $\Phi$ is a bijection from $(0, t) \times S^{n-1}$ onto the open set $V = \operatorname{int} K_t \setminus K$.

Let $U = \{y : 1 < |y| < 1 + t\}$ and $\Psi(y) = \Phi(|y| - 1, y/|y|)$, a bijection of class $C^1$ from $U$ onto $V$. At $y = ru$ with $r = 1 + s$, the derivative along $u$ is $\nabla h_L(u)$, and $\langle \nabla h_L(u), u \rangle = h_L(u)$ by Euler's rule. The derivative along $w \in u^\perp$ is $H_{K_s}(u) w / r \in u^\perp$. In an orthonormal basis $u, w_2, \dots, w_n$ the matrix of $D\Psi(ru)$ is block triangular, and
$$ \det D\Psi(ru) = h_L(u) \, r^{1-n} \det H_{K_s}(u) > 0 . $$
By @thm:inverse-function, $\Psi$ is a diffeomorphism of class $C^1$ from $U$ onto $V$. Then @thm:cvar-change-of-variables and @thm:cvar-polar give
$$ \operatorname{vol}(V) = \int_1^{1+t} \!\! \int_{S^{n-1}} \det D\Psi(ru) \, r^{n-1} \, d\sigma \, dr = \int_0^t g(s) \, ds , $$
where $g(s) = \int_{S^{n-1}} h_L \det(H_K + s H_L) \, d\sigma$. Since $K_{t'} \subseteq \operatorname{int} K_t$ for $t' < t$ and the volume is continuous (@prop:cbod-volume), $\operatorname{vol}(V) = \operatorname{vol}(K_t) - \operatorname{vol}(K)$. The function $g$ is a polynomial in $s$. Divide by $t$ and let $t \downarrow 0$. By @eq:mixv-binomial the left side tends to $nV(K[n-1], L)$, and the right side tends to $g(0)$. This is @eq:mixv-smooth.

Step 2. We remove the extra hypotheses. For general $K$, apply Step 1 to $K + \varepsilon B$, with $H_{K + \varepsilon B} = H_K + \varepsilon I$, and let $\varepsilon \downarrow 0$. Both sides converge, by part 5 of @thm:mixv-rules and by uniform convergence on the sphere. For $L = B + x$ with $|x| < 1$, part 3 of @thm:mixv-rules gives $\int \langle x, u \rangle \det H_K \, d\sigma = 0$, so this holds for all $x$. For $c \in L$, the body $L - c + B$ has $0$ in its interior, and parts 2 and 3 of @thm:mixv-rules give @eq:mixv-smooth for $L$. For a general $L$, use @thm:cbod-smooth-approximation, @prop:cbod-metric and part 5 of @thm:mixv-rules. Finally $\det H_K \, \sigma$ is a finite Borel measure, so it is $S_K$ by the uniqueness in @thm:mixv-area-measure. Part 2 is part 1 with $L = K$.

Step 3. Let $\lambda \in [0, \infty)^{n-1}$ and $K = \sum \lambda_i K_i$, so $H_K = \sum \lambda_i H_{K_i}$. For a Borel set $\omega$, part 4 of @thm:mixv-area-measure gives
$$ S_K(\omega) = \sum_{i_1, \dots, i_{n-1}} \lambda_{i_1} \cdots \lambda_{i_{n-1}} S(K_{i_1}, \dots, K_{i_{n-1}}, \omega) , $$
and part 1 gives
$$ S_K(\omega) = \int_\omega \det(H_K) \, d\sigma = \sum_{i_1, \dots, i_{n-1}} \lambda_{i_1} \cdots \lambda_{i_{n-1}} \int_\omega D(H_{K_{i_1}}, \dots, H_{K_{i_{n-1}}}) \, d\sigma . $$
The two polynomials agree on an open set and have symmetric coefficients, so the coefficients agree. The coefficient of $\lambda_1 \cdots \lambda_{n-1}$ gives part 3.
:::

Step 3 uses @eq:mixv-smooth for every body $L$, and not only the volume formula of part 2. Part 3 with $K_2 = \dots = K_{n-1} = B$ and $n = 3$ gives the density $D(H_K, I) = \frac{1}{2} \operatorname{tr} H_K$ for $S(K, B, \cdot)$.

::: example ex:mixv-ellipse (The area of an ellipse)
Let $a, b > 0$, let $A = \operatorname{diag}(a, b)$, and let $E = A(B)$, the ellipse with the half axes $a$ and $b$ on the coordinate axes. Since $A$ is symmetric, $h_E(x) = \max_{|y| \le 1} \langle Ay, x \rangle = \max_{|y| \le 1} \langle y, Ax \rangle = |Ax|$. So
$$ h_E(x) = (a^2 x_1^2 + b^2 x_2^2)^{1/2} , \qquad \nabla h_E(x) = \frac{A^2 x}{|Ax|} , \qquad D^2 h_E(x) = \frac{A^2}{|Ax|} - \frac{(A^2 x)(A^2 x)^{\mathsf T}}{|Ax|^3} . $$
The expression under the root is positive for $x \ne 0$, so $h_E$ is of class $C^\infty$ on $\mathbb{R}^2 \setminus \{0\}$, and @thm:mixv-smooth applies.

Let $u = (c, s) = (\cos\theta, \sin\theta)$ and $u' = (-s, c)$. Then $g(\theta) = |Au| = (a^2 c^2 + b^2 s^2)^{1/2}$, $|Au'|^2 = a^2 s^2 + b^2 c^2$ and $\langle A^2 u, u' \rangle = (b^2 - a^2) sc$. By the paragraph after @thm:mixv-smooth, $\det H_E(u) = g + g'' = \langle D^2 h_E(u) u', u' \rangle$, so
$$ g^3 \det H_E(u) = (a^2 s^2 + b^2 c^2)(a^2 c^2 + b^2 s^2) - (b^2 - a^2)^2 s^2 c^2 = a^2 b^2 (s^4 + 2 s^2 c^2 + c^4) = a^2 b^2 . $$
Part 2 of @thm:mixv-smooth then gives
$$ \operatorname{area}(E) = \frac{1}{2} \int_0^{2\pi} g \, \frac{a^2 b^2}{g^3} \, d\theta = \frac{a^2 b^2}{2} \int_0^{2\pi} \frac{d\theta}{a^2 \cos^2\theta + b^2 \sin^2\theta} . $$
To find the last integral, let $F = A^{-1}(B) = \{x : |Ax| \le 1\}$. A point $r u$ with $r > 0$ lies in $F$ exactly when $r \le 1/g(\theta)$. So @thm:cvar-polar, applied to the indicator function of $F$, gives $\operatorname{area}(F) = \int_0^{2\pi} \int_0^{1/g} r \, dr \, d\theta = \frac{1}{2} \int_0^{2\pi} g^{-2} \, d\theta$. By @thm:cvar-linear, $\operatorname{area}(F) = \pi / (ab)$. So the integral is $2\pi/(ab)$, and $\operatorname{area}(E) = \pi ab$.

This is also $|\det A| \operatorname{area}(B)$, the value that @thm:cvar-linear gives for $E$. So the example checks part 2 of @thm:mixv-smooth; it is not a new way to find the area. The density $\det H_E = a^2 b^2 / g^3$ is not constant, so $S_E$ is not a multiple of $\sigma$, unless $a = b$.
:::

::: check chk:mixv-smooth

1. Compute $D(A_1, A_2)$ for $A_1 = \operatorname{diag}(1, 2)$ and $A_2 = \operatorname{diag}(3, 5)$ with the formula of alternating sums.
2. Let $K$ be the disc of radius $r$ with the center $c$. Find $g(\theta)$ and check the plane form of part 2.
3. Show that $D(A, I) = \frac{1}{2} \operatorname{tr} A$ for $2 \times 2$ matrices $A$.
:::
