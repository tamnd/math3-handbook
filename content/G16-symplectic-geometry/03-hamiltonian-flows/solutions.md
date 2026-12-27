---
title: Solutions
---

## Check yourself

::: answer chk:hflw-opening
1. The point $(0, 0)$, where both cosines are $1$. Near it $H$ is $2\varepsilon$ minus $2\pi^2\varepsilon(x^2 + y^2)$ up to terms of higher order. The function $|z|^2$ gives a clockwise flow, so near this maximum the points turn counterclockwise.
2. $H(x, y) = ay - bx$. Then $x' = a$ and $y' = b$.
3. For $\tau_t(x, y) = (x + \frac t3, y)$ the area $\frac13$ crosses the loop $x = 0$. No area crosses the loop $y = 0$, because the points move along it.
:::

::: answer chk:hflw-fields
1. We have $\omega(u\,\partial_x, \cdot) = u\,dy$, and $d(u\,dy) = \partial_xu\,dx \wedge dy$. So the field is symplectic exactly if $u$ depends only on $y$. It is Hamiltonian exactly if also $\int_0^1 u(y)\,dy = 0$, because only then $u\,dy$ has a periodic primitive.
2. With $r$ and $\theta$ the form is $r\,dr \wedge d\theta$ and the field is $\frac1r\,\partial_r$. So $i_X\omega_0 = d\theta$. This form is closed, and its integral over the unit circle is $2\pi$, so it is not exact.
3. The kernel consists of the locally constant functions. Its dimension is $3$.
:::

::: answer chk:hflw-time
1. $2H$. By the rule for products it is $H + H \circ (\varphi_H^t)^{-1}$, and $H$ is constant along its own flow. The rule for the change of time with $\rho(t) = 2t$ gives the same for small $t$.
2. $H(z) = \omega_0(a, z)$ and $K(z) = \omega_0(b, z)$. So $K \circ (\varphi_H^t)^{-1}(z) = K(z - ta) = K(z) - t\,\omega_0(b, a)$. This differs from $K$ only by a function of $t$. So the product is the flow of $H + K$, which is the translation by $t(a + b)$.
3. Yes. The Hamiltonian is $0$ for all $t$ outside some ball, and there the points do not move. So the translation by $(1, 0)$ is not in the group.
:::

::: answer chk:hflw-flux
1. The field is $a\,\partial_x + b\,\partial_y$, and the flux is $a\,[dy] - b\,[dx]$. On the loop $s \mapsto (0, s)$ its value is $a$, and on $s \mapsto (s, 0)$ it is $-b$.
2. The flux is $[\sin(2\pi y)\,dy] = 0$. The flow is that of $H = -\frac{1}{2\pi}\cos 2\pi y$, so the last map is Hamiltonian.
3. The sphere is simply connected, so each closed $1$-form is exact. Hence $i_{X_t}\omega$ is exact for each $t$, and the lemma gives primitives that are smooth in $t$. So each isotopy through symplectomorphisms is a Hamiltonian flow.
:::

::: answer chk:hflw-bracket
1. With $f = \frac12(q^2 + p^2)$ we get $\{f, q\} = -p$ and $\{f, p\} = q$. The flow of $q$ is $(q, p) \mapsto (q, p - t)$ and the flow of $p$ is $(q, p) \mapsto (q + t, p)$. The brackets are the derivatives of $f$ along them.
2. In Jacobi's identity the terms $\{g, \{k, f\}\}$ and $\{k, \{f, g\}\}$ are $0$.
3. The mean value of $h^2$ on the sphere is $\frac12\int_{-1}^1 h^2\,dh = \frac13$. So the function is $h^2 - \frac13$.
:::

::: answer chk:hflw-levels
1. The flow of $H$ is $z \mapsto e^{-2\pi it}z$. So the characteristics are the circles in which the complex lines through $0$ meet the sphere. The period is $1$ for $H$. The field of $H^2$ is $2HX_H$, so its period is $\frac{1}{2\pi r^2}$.
2. No. In @fig:hflw-levels the period on the circle is $2\pi$ for $H$, and for $K$ it is $\int_0^{2\pi}\frac{dt}{1 + \frac12\cos t} = \frac{4\pi}{\sqrt3}$. After a change of the scale the first period is $1$ and the second is not.
3. Put $v_2 = X_H$ in @eq:hflw-level-form. The left side is $\omega(Y, X_H) = -dH(Y) = -1$. So $|\int_S \sigma_S|$ is the time that the flow needs for the circle, which is the period.
:::

::: answer chk:hflw-poisson
1. Yes. The bracket is bilinear, skew and satisfies the rule of Leibniz. By @lem:hflw-jacobiator it is enough to test $J$ on $x$ and $y$. The function $J$ changes its sign if two arguments are exchanged, so it is $0$ if two of the three arguments are equal. The rank is $0$ on the line $x = 0$ and $2$ elsewhere.
2. $\eta_3' = (\nabla H \times \eta)_3 = \frac{\eta_1}{I_1}\eta_2 - \frac{\eta_2}{I_2}\eta_1 = 0$.
3. The constant functions. If $\pi_x$ is not degenerate and $\pi_x(dC_x, dg_x) = 0$ for all $g$, then $dC_x = 0$.
:::

::: answer chk:hflw-extension
1. The rotation by the angle $2\pi t$ is the flow of $-\pi|z|^2$. Take $H = -\pi\chi(|z|)\,|z|^2$ with a cutoff $\chi$ that is $1$ for $|z| \le 2$ and $0$ for $|z| \ge 3$. The map $\varphi_H$ is the identity near $K$ and for $|z| \ge 3$. In general it is not the identity between them, since the angle of rotation goes from $2\pi$ to $0$ there.
2. The set $\varphi_t(U)$ is a disjoint union of sets that are diffeomorphic to balls. The form $i_{X_t}\omega$ is closed, and by @thm:drc-poincare-lemma it is exact on each of them.
3. With $r = |z|^2$ we have $\omega_0 = \frac12\,dr \wedge d\theta$. Both $dr$ and $d\theta$ change the sign, so $\psi$ keeps the form. Let $\varphi_H = \psi$ on the ring. The disc $|z| < 1$ is the bounded part of the complement of the circle $|z| = 1$. So $\varphi_H$ sends it onto the bounded part of the complement of $\psi(|z| = 1)$, which is the disc $|z| < 2$. But $\varphi_H$ keeps the area.
:::

## Exercises

::: solution exr:hflw-three-fields
We contract $\omega = dx \wedge dy$ with the fields.

- For $(1 + \cos 2\pi y)\,\partial_x$ we get $(1 + \cos 2\pi y)\,dy$. It is closed, and its integral over the loop $s \mapsto (0, s)$ is $1$. So the field is symplectic and not Hamiltonian. The class is $[dy]$.
- For $\sin(2\pi x)\,\partial_y$ we get $-\sin(2\pi x)\,dx = d\bigl( \frac{1}{2\pi}\cos 2\pi x \bigr)$. So the field is Hamiltonian with the function $\frac{1}{2\pi}\cos 2\pi x$, and its class is $0$.
- For $\sin(2\pi y)\,\partial_y$ we get $-\sin(2\pi y)\,dx$. Its differential is $2\pi\cos(2\pi y)\,dx \wedge dy \ne 0$. So the field is not symplectic.
:::

::: solution exr:hflw-linear-bracket
Write $a = (a', a'')$ with the parts for $q$ and $p$. By rule 6 in @prop:hflw-bracket-rules $\{f_a, f_b\} = a' \cdot b'' - a'' \cdot b' = \omega_0(a, b)$. Constants have the bracket $0$ with all functions. So the bracket of $f_a + c$ and $f_b + c'$ is the constant $\omega_0(a, b)$, which is again in the space. Jacobi's identity holds in all functions. An element $f_a + c$ has the bracket $0$ with all others exactly if $\omega_0(a, b) = 0$ for all $b$, that is, if $a = 0$. So these elements are the constants. The Lie algebra has the dimension $2n + 1$, and the lifts in @ex:hflw-translations show the same constant $\omega_0(a, b)$ in their commutators.
:::

::: solution exr:hflw-rotation-center
Let $H(z) = -\frac{\alpha}{2}|z - c|^2$. Then $X_H = -J_0\nabla H = \alpha J_0(z - c)$, and $J_0$ is the multiplication by $i$. So the flow is $z \mapsto c + e^{i\alpha t}(z - c)$. At the time $1$ it is the counterclockwise rotation by $\alpha$ around $c$.
:::

::: solution exr:hflw-sphere-linear
By @ex:hflw-sphere-height the function $h(u) = \mathbf{e}_3 \cdot u$ has the field $\mathbf{e}_3 \times u$. A rotation $R$ keeps the area form. So by @eq:hflw-transport the function $u \mapsto (R\mathbf{e}_3) \cdot u$ has the field $R(\mathbf{e}_3 \times R^{-1}u) = (R\mathbf{e}_3) \times u$. For a multiple of a unit vector both sides are multiplied by the same number. Hence $X_F = n \times u$. The bracket is
$$ \{F, G\}(u) = dF(X_G) = n \cdot (m \times u) = (n \times m) \cdot u . $$
So the linear functions form a Lie algebra, and it is $\mathbb{R}^3$ with the cross product.
:::

::: solution exr:hflw-normalization
1. The flow determines the field at each time, because each point is $\varphi_t(x)$ for some $x$. So the flows are equal exactly if $X_{H_t} = X_{K_t}$ for all $t$. This says $d(H_t - K_t) = 0$.
2. For a closed connected $M$ the condition is $\int_M H_t\,\omega^n = 0$ for all $t$. If $H_t$ is any function for the flow, subtract its mean value, which is smooth in $t$. Two such functions differ by $c(t)$, and $c(t)\int_M \omega^n = 0$ gives $c = 0$. If $M$ is connected and not compact, the condition is that $H$ has compact support. Two such functions differ by $c(t)$, and $c(t)$ is $0$ outside a compact set, so $c = 0$.
:::

::: solution exr:hflw-simply-connected
Let $\varphi_t$ be the isotopy with the field $X_t$. The form $i_{X_t}\omega$ is closed. Its integral over a closed curve does not change under a homotopy, and each closed curve is homotopic to a point. So all integrals are $0$. By @lem:hflw-primitive there is a smooth $H$ with $dH_t = i_{X_t}\omega$, and $\varphi_t = \varphi_H^t$. Since $M$ is closed, $H$ has compact support. So $\varphi_1 \in \operatorname{Ham}(M)$, and $\operatorname{Symp}_0(M) \subseteq \operatorname{Ham}(M)$. The other inclusion holds on every closed $M$, because a Hamiltonian flow is an isotopy through symplectomorphisms.
:::

::: solution exr:hflw-casimir-symplectic
We have $0 = \{f, g\}(x) = df_x(X_g(x))$. For each covector at $x$ there is a function $g$ with this differential at $x$. The form $\omega_x$ is nondegenerate, so the vectors $X_g(x)$ fill $T_xM$. Hence $df_x = 0$ at each point, and $f$ is locally constant. Functions with compact support are enough: multiply $g$ with a cutoff that is $1$ near $x$. The differential at $x$ does not change.
:::

::: solution exr:hflw-double-speed
For $t \le \frac12$ the last rule in @prop:hflw-group-rules with $\rho(t) = 2t$ gives the function $2H_{2t}$. If $H$ does not depend on $t$, then $\varphi_H \circ \varphi_H = \varphi_H^2$ is the map at the time $1$ in the flow of $2H$. In general we take $K = H$ in @eq:hflw-join. The function is $2h'(2t)\,H_{h(2t)}$ for $t \le \frac12$ and $2h'(2t - 1)\,H_{h(2t - 1)}$ for $t \ge \frac12$. A second answer is the rule for products: $H_t + H_t \circ (\varphi_H^t)^{-1}$ has the flow $\varphi_H^t \circ \varphi_H^t$.
:::

::: solution exr:hflw-dehn-twist
1. The matrix has integral entries and the determinant $1$, so $D$ is a diffeomorphism of $T^2$ that keeps $dx \wedge dy$. We have $D^*dx = dx + dy$. The integral of $dx$ over the loop $s \mapsto (0, s)$ is $0$, and the integral of $D^*dx$ is $1$. So $D^*$ is not the identity on $H^1(T^2)$. A map that is isotopic to the identity acts as the identity there, by @thm:drc-homotopy-invariance. So there is no isotopy from the identity to $D$, and the flux is defined only for isotopies.
2. The function $H = \frac12p^2$ on the cylinder has the flow $(q, p) \mapsto (q + tp, p)$, and at the time $1$ this is $D$. On $T^2$ the point $(q, p + 1)$ is equal to $(q, p)$, but its image is moved by $t$ more. For $0 < t < 1$ the two images are different in $T^2$. Also $\frac12p^2$ is not periodic in $p$.
:::

::: solution exr:hflw-half-disc
Let $E$ be the closed disc and $E'$ the closure of its complement. Both have the boundary $C$ and the area $2\pi$. Suppose that $\varphi(C) \cap C = \emptyset$. The curve $\varphi(C)$ is connected, so it lies in the interior of $E$ or of $E'$. We may exchange the names, so let it lie in the interior of $E$. The connected set $E'$ does not meet $\varphi(C)$. So it lies in one of the two components of $S^2 \setminus \varphi(C)$, which are the images of the interiors of $E$ and $E'$. Call this component $W$. It is open and has the area $2\pi$. The set $W \setminus E'$ is open and has the area $2\pi - 2\pi = 0$. So it is empty and $W = E'$. Then this set is open and closed in the connected sphere, which is impossible because it is not empty and not the whole sphere.

The rotation by the angle $\pi$ around $\mathbf{e}_1$ sends the cap $h \ge h_0$ to $h \le -h_0$. These are disjoint for $h_0 > 0$.
:::

::: solution exr:hflw-affine-group
The linear functions satisfy $\{a, b\} = b$. So
$$ \{f, g\} = b\,\Bigl( \frac{\partial f}{\partial a}\frac{\partial g}{\partial b} - \frac{\partial f}{\partial b}\frac{\partial g}{\partial a} \Bigr) . $$
The rank is $2$ for $b \ne 0$ and $0$ on the line $b = 0$. The form $c\,da \wedge db$ gives $\{a, b\} = \frac1c$. So for $b > 0$ the symplectic form is $\frac1b\,da \wedge db$. Let $C$ be a Casimir function. On the half-planes $b > 0$ and $b < 0$ it is constant by @exr:hflw-casimir-symplectic. The line $b = 0$ is in the closure of both. So the two constants agree, and $C$ is constant on $\mathfrak{g}^*$.
:::

::: solution exr:hflw-so3-casimir
We have $\{C, f\}(\eta) = \eta \cdot (\nabla C \times \nabla f) = \nabla f \cdot (\eta \times \nabla C)$. This is $0$ for all $f$ exactly if $\eta \times \nabla C(\eta) = 0$ for all $\eta$. For $\eta \ne 0$ it says that $\nabla C(\eta)$ is a multiple of $\eta$. This holds exactly if the derivative of $C$ in all directions tangent to the sphere through $\eta$ is $0$. The spheres are connected, so the condition says that $C$ is constant on each sphere. Then $C(\eta)$ depends only on $|\eta|$. Conversely, a smooth function that is constant on each sphere satisfies the condition.
:::

::: solution exr:hflw-conjugate
Since $df_x \ne 0$, the field $X_f$ is not $0$ at $x$. By @thm:vff-flow-box there are coordinates $x_1, \dots, x_{2n}$ near $x$ with $X_f = \partial/\partial x_1$. Let $g = -x_1$. Then
$$ \{f, g\} = -\{g, f\} = -X_fg = 1 . $$
On the cylinder $X_p = \partial_q$. If $\{p, g\} = 1$ on all of it, then $\partial_qg = -1$. But the integral of $\partial_qg$ over the circle $p = 0$ is $0$. This is a contradiction.
:::

::: solution exr:hflw-annulus
Let $\psi_t$ be an isotopy of $M$ through symplectomorphisms with $\psi_1 = \varphi_1$, with the field $Y_t$, and with $\psi_t = \mathrm{id}$ for $|p| \ge R$. Let $R$ be so large that also $f(p) = 0$ for $|p| \ge R$. Let $S(t, s) = \psi_t(0, s)$ for $0 \le t \le 1$ and $|s| \le R$, and let
$$ A = \int S^*\omega , \qquad (S^*\omega)(\partial_t, \partial_s) = \omega(Y_t, \partial_sS) , $$
with the orientation $dt \wedge ds$.

*The number $A$ depends only on $\varphi_1$.* The rectangle is simply connected, so $S$ has a lift $\tilde S$ to $\mathbb{R}^2$ with $\tilde S(0, s) = (0, s)$. The ends do not move, so $\tilde S(t, \pm R) = (0, \pm R)$. We have $\omega = -d(p\,dq)$. By the theorem of Stokes $A$ is minus the integral of $p\,dq$ over the boundary of the rectangle. The two sides $s = \pm R$ go to points, and on the side $t = 0$ we have $dq = 0$. So
$$ A = -\int_{\tilde S(1, \cdot)} p\,dq . $$
The curve $\tilde S(1, \cdot)$ is the lift of $s \mapsto \varphi_1(0, s)$ that starts at $(0, -R)$, and there is only one such lift (@cor:covr-path-lifting).

*The two values.* For the isotopy $\varphi_t$ of the exercise the field is $f(p)\,\partial_q$. So $\omega(Y_t, \partial_sS) = f(s)$ and $A = \int f\,dp$. For a Hamiltonian flow $\varphi_H^t$ with compact support choose $R$ also so large that $H_t = 0$ for $|p| \ge R$. Then
$$ \omega(X_{H_t}, \partial_sS) = \frac{\partial}{\partial s}H_t(S(t, s)) , $$
and the integral over $s$ is $H_t(0, R) - H_t(0, -R) = 0$. So $A = 0$. If $\varphi_1 \in \operatorname{Ham}(M)$, both values belong to the same last map, and $\int f\,dp = 0$.
:::

::: solution exr:hflw-torus-pairs
1. The torus is connected, so by @thm:darb-transitive there is a $\varphi \in \mathcal{G}(T^2)$ with $\varphi(x_1) = y_1$ and $\varphi(x_2) = y_2$. By @thm:hflw-ham-group the group $\mathcal{G}(T^2)$ is in $\operatorname{Ham}(T^2)$.
2. Let $\tau(z) = z + v$, and let $U$ be a union of small disjoint discs around the points of $F$. The maps $\varphi_t(z) = z + tv$ are symplectic embeddings of $U$. The set $\varphi_t(U)$ is a disjoint union of discs, so $i_{X_t}\omega$ is exact on it. By @thm:hflw-extension there is a Hamiltonian $H$ with $\varphi_H = \tau$ near $F$. The theorem on translations says that $\varphi_H$ cannot be equal to $\tau$ on the whole torus if $v \notin \mathbb{Z}^2$. The function has to bring the area back between the discs.
:::

::: solution exr:hflw-small-period
1. *The inequality.* It is enough to prove it for each component. So let $y$ be a real function of class $C^1$ with the period $T$ and mean $0$, and let $k = \frac{2\pi}{T}$. The function $y(t + \frac T2) - y(t)$ changes its sign if $t$ grows by $\frac T2$. So it is $0$ at some $t_0$. We shift the time, so that $t_0 = 0$, and put $c = y(0) = y(\frac T2)$ and $w = y - c$. On the intervals $(0, \frac T2)$ and $(\frac T2, T)$
$$ \bigl( w' - kw\cot kt \bigr)^2 = w'^2 - k^2w^2 - \frac{d}{dt}\bigl( kw^2\cot kt \bigr) . $$
At the ends of the intervals $w = 0$. So $w^2\cot kt \to 0$ there, because $w^2$ has a zero of order $2$ and $\cot kt$ a pole of order $1$. We integrate and get $\int_0^T w'^2 \ge k^2\int_0^T w^2$. Finally $\int_0^T w^2 = \int_0^T y^2 + Tc^2 \ge \int_0^T y^2$, since the mean of $y$ is $0$.

*The period.* Let $x(t)$ be an orbit with the period $T$, let $s$ be fixed, and let $y(t) = x(t + s) - x(t)$. The mean of $y$ over a period is $0$, and $|y'(t)| = |X(x(t + s)) - X(x(t))| \le L|y(t)|$. So
$$ \int_0^T |y|^2\,dt \le \Bigl( \frac{T}{2\pi} \Bigr)^2\int_0^T |y'|^2\,dt \le \Bigl( \frac{TL}{2\pi} \Bigr)^2\int_0^T |y|^2\,dt . $$
If $TL < 2\pi$, then $y = 0$ for each $s$. So $x$ is constant, and the orbit is a point. Hence $T \ge 2\pi/L$. The bound is known and sharp, and the article [@busenbergfishermartelli1986] has a short proof for fields in a Hilbert space.

2. The field is $X_H(z) = \bigl( -\frac{2\pi i}{a_1}z_1, -\frac{2\pi i}{a_2}z_2 \bigr)$. It is linear, and $|X_H(z)| \le \frac{2\pi}{a_1}|z|$ because $a_1 \le a_2$. So $L = \frac{2\pi}{a_1}$, and part 1 gives $T \ge a_1$. There is no equilibrium on the level $H = 1$. The flow is $z_j \mapsto e^{-2\pi it/a_j}z_j$. The circle $z_2 = 0$, $\pi|z_1|^2 = a_1$ is an orbit on the level with the period $a_1$. So the bound is sharp.

3. If $z_1 \ne 0$ and $z_2 \ne 0$, then a period $T$ satisfies $T/a_1 \in \mathbb{Z}$ and $T/a_2 \in \mathbb{Z}$. Then $a_1/a_2$ is the quotient of two integers, which is excluded. So only the circles $z_2 = 0$ and $z_1 = 0$ are closed orbits. There are two of them, with the periods $a_1$ and $a_2$.
:::

::: solution exr:hflw-rigid-orbits
Let $m = \frac12(\eta_k + \eta_{k+1})$ and $D = \eta_{k+1} - \eta_k = \delta\,\nabla H(m) \times m$. Then $D$ is orthogonal to $m$, and $|\eta_{k+1}|^2 - |\eta_k|^2 = 2D \cdot m = 0$. The gradient $\nabla H$ is linear and symmetric, so $H(\eta_{k+1}) - H(\eta_k) = D \cdot \nabla H(m)$. This is also $0$, because $D$ is orthogonal to $\nabla H(m)$. So both integrals change only by rounding.

```go file=examples/G16/flows/flows.go region=midpoint
// Step makes one step of the implicit midpoint rule for eta' = grad H x eta.
// The equation for the new point is solved by repeated substitution, which
// converges if dt |eta| is small.
func (b Body) Step(eta Vec, dt float64) Vec {
    next := eta
    for k := 0; k < 100; k++ {
        var mid, grad Vec
        for j := range mid {
            mid[j] = (eta[j] + next[j]) / 2
            grad[j] = mid[j] / b[j]
        }
        x := Cross(grad, mid)
        old := next
        for j := range next {
            next[j] = eta[j] + dt*x[j]
        }
        if old == next {
            break
        }
    }
    return next
}
```

The test makes $20000$ steps with $\delta = 0.01$ from four points, and both integrals stay within $10^{-10}$. The periods for $\varepsilon = 0.1, 0.01, 0.001$ are about $41.37$, $73.41$ and $105.32$. They grow by about $31.9$ if $\varepsilon$ is divided by $10$. This is the time near the saddles $\pm\mathbf{e}_2$. The linear equations at $\mathbf{e}_2$ are $\eta_1' = \frac16\eta_3$ and $\eta_3' = \frac12\eta_1$, so the distance grows like $e^{\lambda t}$ with $\lambda = \frac{1}{\sqrt{12}}$. An orbit comes near and goes away at two saddles, so a factor $10$ costs four times the time $\sqrt{12}\,\log 10 = 7.98$.
:::

::: solution exr:hflw-lean-jacobi
The bracket of the linear functions $y$ and $z$ is the linear function $y \times z$. So the sum of the three double brackets is the inner product of $\eta$ with the sum of the double cross products. Mathlib has this sum as `jacobi_cross`.

```lean
example (η x y z : Fin 3 → ℝ) :
    η ⬝ᵥ (x ⨯₃ (y ⨯₃ z) + y ⨯₃ (z ⨯₃ x) + z ⨯₃ (x ⨯₃ y)) = 0 := by
  rw [jacobi_cross, dotProduct_zero]
```
:::
