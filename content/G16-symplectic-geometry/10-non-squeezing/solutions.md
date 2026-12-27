---
title: Solutions
---

## Check yourself

::: answer chk:nsqz-opening
1. Take $(q_1, p_1, q_2, p_2) \mapsto (\frac13q_1, \frac13p_1, 3q_2, 3p_2)$. The determinant is $\frac19 \cdot 9 = 1$, and $|z_1| < 3$ becomes $|\frac13z_1| < 1$. On the image $q_2$ takes all values in $(-9, 9)$, so the interval has the length $18$.
2. It stretches $q_2$ and $p_2$. Before the map $\omega_0(v, w) = 1$. The images of $v$ and $w$ are $\frac1{10}v$ and $\frac1{10}w$, and $\omega_0(\frac1{10}v, \frac1{10}w) = \frac1{100}$. So the map does not keep $\omega_0$.
3. Take $H = -cq_1p_1$ with $c > 0$. At the time $t$ we have $|q_1| < e^{-ct}$ on the image of the unit ball. For $ct \ge \log 10$ this is at most $\frac1{10}$.
:::

::: answer chk:nsqz-theorem
1. Yes. A point of $E(3, 7)$ has $\pi|z_1|^2 < 3 < \pi$, so $E(3, 7) \subset Z(1)$, and the inclusion is a symplectic embedding.
2. The determinant is $ab \cdot \frac1{ab} = 1$ for all $a, b \ne 0$, so the map always keeps the volume. The form $\omega_0$ becomes $ab \, dq_1 \wedge dp_1 + \frac1{ab}dq_2 \wedge dp_2$. So the map keeps $\omega_0$ exactly if $ab = 1$.
3. The first one. The square with the side $1.4$ lies in a disc of the radius $.7\sqrt2 = .98995$, and the area of this disc is less than $\pi$. The second square needs a disc of the radius $.95\sqrt2 = 1.34$, so the corollary says nothing about it.
4. The map $(q_1, p_1, q_2, p_2) \mapsto (\frac15q_1, 5p_1, 5q_2, \frac15p_2)$ is symplectic. On the ball $q_1^2 + p_2^2 < 25$, so on the image this sum is less than $1$.
:::

::: answer chk:nsqz-curves
1. Symplectic: $J'$ is compatible with $\Omega$ only because $\Psi^*\Omega = \omega_0$, and $\int v^*\omega_0 = \int u^*\Omega$ on $\Sigma'$ for the same reason. Injective: otherwise the image of $J_0$ under $\Psi$ is not well defined, and $\Psi^{-1}$ in the definition of $v$ does not exist.
2. The image of the closed ball $|z| \le b$ is bounded, so it fits into a torus. The image of the whole ball $B^{2n}(r)$ can be unbounded. And $b > r - \varepsilon$ gives an open neighborhood of $K$ on which $J'$ is defined.
3. Yes, all steps work. The result is only $\pi r^2 \le 2\pi R^2$. So we choose the sphere as small as possible.
:::

::: answer chk:nsqz-periodic-orbits
1. Here $g(u) = u^2$, and $u = \pi$. The frequency is $g'(\pi) = 2\pi$, so the least period is $\frac1{2\pi}$.
2. In the last step. The map $\varphi^{-1}$ carries orbits of $H$ to orbits of $G$ with the same time only if $\varphi$ is symplectic. The scaling must also keep $\omega_0$.
3. The function $g$ is $m$ near $0$ and $0$ at $u = \pi$. By the mean value theorem $g'(u) = -m/\pi < -1$ for some $u$ in $(0, \pi)$. Since $g' = 0$ near $0$, there is a $u_1 > 0$ with $g'(u_1) = -1$. The circle $\pi|z|^2 = u_1$ is an orbit of the period $1$.
:::

::: answer chk:nsqz-loops
1. The coefficients are $x_0 = 3$, $x_1 = 2$ and $x_{-1} = 1$. So $\int_x\lambda = \pi(4 - 1) = 3\pi$ and $\lVert x \rVert^2 = 9 + 2\pi(4 + 1) = 9 + 10\pi$.
2. The square of $x$ is $e^{-4\pi it} + 2e^{-6\pi it} + e^{-8\pi it}$, so the left side is $1 + 4 + 1 = 6$. The right side is $(1 + 2)^2 = 9$.
3. The equation $ix' = P_N(2\pi x)$ says $2\pi kx_k = 2\pi x_k$ for each $k$. So $x_k = 0$ for $k \ne 1$, and $x = x_1e^{-2\pi it}$. The action is $\pi|x_1|^2 - \pi|x_1|^2 = 0$.
4. Yes. The loop $x(-t)$ lies in $E_N^+$ if $x \in E_N^-$. It has the same integral of the fourth power, and its coefficient with the number $k$ is $x_{-k}$.
:::

::: answer chk:nsqz-extension
1. Part 1 uses $H \le m$. Part 2 uses $H \ge 0$, in $K \le m$ on $\{ q \le 1 \}$.
2. None. There $K = (\pi + \varepsilon)|z|^2$, and the orbits have the frequency $1 + \frac\varepsilon\pi$, which lies between $1$ and $2$ and is no integer.
3. The point $se$ with $s = \sqrt{S_0}$ lies in $\Sigma_N$ and in $\Gamma_N$, and $\Phi \ge \beta > 0$ on $\Gamma_N$. Near $0$ the term $\pi s^2$ is larger than $\int K(se)$.
4. Here $C = 4 + 2\pi = 10.283$ and $\beta = \pi^2/(4C) = .240$. But $\delta = 1$ cannot occur. Then $H = m$ on $\{ |z| < 1 \}$, and by continuity $H(1, 0, \dots, 0) = m$. This point is not in $Z(1)$, so $H = 0$ there.
:::

::: answer chk:nsqz-linking
1. Along the flow of $-\nabla\Phi_N$ the function falls, so the points of $\partial\Sigma_N$ stay where $\Phi \le 0$ and never reach $\Gamma_N$. Along $+\nabla\Phi_N$ the function rises, and they could reach it.
2. For $j = 1$ and $k = 2$ the number would be $2\pi \cdot 2 - 2 \cdot 2\pi = 0$. Then $\kappa = 0$. All loops $ae^{-4\pi it}$ in the first coordinate solve the linear equation, so critical points could be arbitrarily large.
3. Yes. On the strip $e^{-s} \ge \frac12 + y^2 \ge \frac12$, so the derivative by $s$ has at least the size $\frac12$. The flow of $-\nabla\Phi$ carries each point out of the strip in a time of at most $2$.
4. We have $\dim V = 2nN + 2n + 1 = 12 + 4 + 1 = 17$. So $S$ has the dimension $16$.
:::

::: answer chk:nsqz-limit
1. The last one, $|x_N(t) - x_N(s)| \le B_1|t - s|^{1/2}$. The same $B_1$ serves for all $N$.
2. The integral $\int_x\lambda$ contains the derivative $x'$, and uniform convergence says nothing about derivatives. The small loops $\frac1{\sqrt k}e^{-2\pi ikt}$ go to $0$ uniformly, and their integrals are all $\pi$. The equation replaces $ix_N'$ by $P_Ng_N$, which converges.
3. At the last step. Since $\Phi(x_N) \ge \beta$ for all $N$, we get $\Phi(x) \ge \beta > 0$, and @cor:nsqz-enough excludes constant loops and loops outside. Without this bound the limit could be a constant loop.
:::

::: answer chk:nsqz-packing
1. No, since $.64 + .49 = 1.13 > 1$. The volume bound does not exclude it, since $.8^4 + .7^4 = .4096 + .2401 = .6497 < 1$.
2. $6 \cdot (\frac25)^2 = \frac{24}{25}$.
3. They satisfy $r^2 \le \frac12$, so they fill at most the fraction $2^{1 - n}$ of the volume. This goes to $0$.
:::

## Exercises

::: solution exr:nsqz-diagonal
The determinant is $a^2b^2$, so $b = \frac1a$. The numbers $|z_1|$ on the image run over $[0, a)$, so the condition is $a \le \varepsilon$. The image is an ellipsoid with the half axes $a, a, \frac1a, \frac1a$. The longest axis has the length $\frac2a \ge \frac2\varepsilon$. The map pulls $\omega_0$ back to $a^2 \, dq_1 \wedge dp_1 + b^2 \, dq_2 \wedge dp_2$. So it is symplectic only for $a = b = 1$, and this map does not squeeze.
:::

::: solution exr:nsqz-sharp
The projection of $B(c, r)$ to the plane of $z_1$ is the disc with the center $c_1$ and the radius $r$. The largest value of $|z_1|$ on the closed disc is $|c_1| + r$. So the open disc lies in $\{ |z_1| < R \}$ exactly if $|c_1| + r \le R$.
:::

::: solution exr:nsqz-action
By @eq:nsqz-quadratic-part $\int_x\lambda = \pi ka^2$. The norm is $\lVert x \rVert = a\sqrt{2\pi|k|}$ for $k \ne 0$ and $a$ for $k = 0$. Since $|x(t)| = a$, we get $\Phi(x) = \pi(k - 1)a^2$. The equation $x' = -i\nabla K(x) = -2\pi ix$ holds exactly for $k = 1$. For $k \ne 0$ the least period is $1/|k|$. For $k = 0$ the loop is constant.
:::

::: solution exr:nsqz-strip
Take $(q, p) \mapsto (cq, p/c)$ with $c = \varepsilon/r$. The image is the inside of an ellipse with the half axes $\varepsilon$ and $r^2/\varepsilon$ and the area $\pi r^2$. The theorem speaks of a cylinder over a disc, and for $n = 1$ this is the disc $\{ |z| < R \}$. The strip is not such a set, and its area is infinite.
:::

::: solution exr:nsqz-ellipsoid
Let $c = \min(a, b)$, and let $r$ satisfy $\pi r^2 = c$. If $|z| < r$, then $\frac{\pi|z_1|^2}a + \frac{\pi|z_2|^2}b \le \frac{\pi|z|^2}c < 1$, so $B^4(r) \subseteq E(a, b)$. An embedding of $E(a, b)$ in $Z(1)$ gives one of $B^4(r)$, and so $r \le 1$ and $c \le \pi$.

Now let $c \le \pi$. The exchange of $z_1$ and $z_2$ is symplectic, so we may assume that $a = c$. On $E(a, b)$ we have $\pi|z_1|^2 < a \le \pi$, so the inclusion is an embedding in $Z(1)$.
:::

::: solution exr:nsqz-product
1. The set contains $B^{2n}(r)$, so an embedding gives $r \le R$. If $r \le R$, we exchange $z_1$ and $z_2$. The image lies in $\{ |z_1| < r \} \subseteq Z(R)$.
2. Suppose that there is an embedding in $Z(R)$. Take $\rho > R$. By part 2 of @prop:nsqz-flexible with $\varepsilon = r$ a linear symplectic map sends $B^{2n}(\rho)$ into the set. The composition is a symplectic embedding of $B^{2n}(\rho)$ in $Z(R)$, against @thm:nsqz-gromov.
:::

::: solution exr:nsqz-polydisc
1. The volume of $P$ is $1$, and that of the ball is $\frac12\pi^2r^4$. So $\pi r^2 \ge \sqrt2$. For the second bound let $\pi s^2 = 1$. Then $B^4(s) \subset P$, and $B^4(r) \subset Z(r)$. So @thm:nsqz-gromov gives $s \le r$, that is, $\pi r^2 \ge 1$. On $P$ the number $\pi|z|^2$ takes the values in $[0, 2)$, so $P \subseteq B^4(r)$ exactly if $\pi r^2 \ge 2$. Here the theorem gives less than the volume, and both are weaker than the true bound $2$.
2. The volume gives $\frac12\pi^2r^4 \le 1$, so $\pi r^2 \le \sqrt2$. Since $P \subset Z(s)$ with $\pi s^2 = 1$, @thm:nsqz-gromov gives $\pi r^2 \le 1$. This is sharp, because $B^4(s) \subset P$.
:::

::: solution exr:nsqz-weights
Let $h_s = 1 + \frac12 + \dots + \frac1{s - 1}$. The proof of the lemma shows $W_s = \frac{2h_s}s$. So $W_2 = 1$ and $W_3 = \frac23 \cdot \frac32 = 1$. Further
$$ \frac{W_{s + 1}}2 - \frac{W_s}2 = \frac{h_s + \frac1s}{s + 1} - \frac{h_s}s = \frac{1 - h_s}{s(s + 1)} , $$
and this is negative for $s \ge 3$, since $h_s > 1$. Finally $h_s \le 1 + \log s$, so $W_s \le \frac{2(1 + \log s)}s \to 0$.
:::

::: solution exr:nsqz-slow
Use @eq:nsqz-plateau and @eq:nsqz-profile with $a = \pi$. Since $m < \pi$, we can choose $w > 0$ with $\pi - 3w > m$ and $\pi > 4w$. Then $\theta = \frac m{\pi - 3w} < 1$. Let $H(z) = g(\pi|z|^2)$ for $|z| < 1$ and $H = 0$ elsewhere. The support lies in $\{ \pi|z|^2 \le \pi - w \}$, which is a compact subset of $Z(1)$. Also $0 \le H \le m$, and $H = m$ near $0$. By @eq:nsqz-radial-orbits an orbit through $z \ne 0$ has the period $1$ only if $g'(\pi|z|^2)$ is an integer. The slope lies in $(-1, 0]$, so it is $0$, and the orbit is constant.
:::

::: solution exr:nsqz-gradient
Here $b_k = 2(\pi + \varepsilon)x_k$, and @eq:nsqz-gradient gives
$$ \nabla\Phi_N(x)_k = \Bigl( \operatorname{sgn}(k) - \frac{1 + \varepsilon/\pi}{|k|} \Bigr)x_k \quad (k \ne 0) , \qquad \nabla\Phi_N(x)_0 = -2(\pi + \varepsilon)x_0 . $$
Since $\Phi_N$ is a quadratic form, $\Phi_N(x) = \frac12(\nabla\Phi_N(x), x)$, and the spaces with different $k$ are orthogonal. The factor is $-\frac\varepsilon\pi$ for $k = 1$. For $k \ge 2$ it is positive, since $1 + \frac\varepsilon\pi < 2$. For $k \le 0$ it is negative. So $\Phi_N$ is positive for $2 \le k \le N$, with the dimension $2n(N - 1)$. It is negative for $-N \le k \le 1$, with the dimension $2n(N + 2)$. No factor is $0$, and the only critical point is $0$. Compared with $K = 0$, the constant loops and the space with $k = 1$ have become negative.
:::

::: solution exr:nsqz-outside-orbits
As in the proof of @lem:nsqz-outside, $x_j(t) = e^{-2if'(q_0)\mu_jt}x_j(0)$. This is $x_j(0)$ at $t = 1$ exactly if $x_j(0) = 0$ or $2f'(q_0)\mu_j \in 2\pi\mathbb{Z}$. The action is $\frac12\int\langle ix', x\rangle - f(q_0) = \sum_jf'(q_0)\mu_j|x_j|^2 - f(q_0) = f'(q_0)q_0 - f(q_0)$.

In the example $\mu = (1, \frac14)$ and $f'(q_0) = 2q_0$, and the action is $q_0^2$. If $z_2(0) = 0$, the condition is $2q_0 \in \pi\mathbb{Z}$. So $q_0 = \frac{\pi k}2$ with $k \ge 1$, and the action is $\frac{\pi^2k^2}4$. If $z_2(0) \ne 0$, we need $\frac12q_0 \in \pi\mathbb{Z}$. So $q_0 = 2\pi l$ with $l \ge 1$, and the action is $4\pi^2l^2$. Then the condition for $z_1$ holds too.
:::

::: solution exr:nsqz-reverse
The coefficients are $y_k = x_{-k}$ and $w_k = \overline{x_k}$. So $x \mapsto y$ exchanges $E_N^+$ and $E_N^-$, and $x \mapsto w$ maps each of them to itself. Both keep the norm @eq:nsqz-norm. By @eq:nsqz-quadratic-part $\int_y\lambda = -\int_x\lambda$ and $\int_w\lambda = \int_x\lambda$. This fits the picture: $y$ runs backwards on the same curve, and $w$ runs backwards on the reflected curve.

Let $K^*(z) = K(\bar z)$. Then $\nabla K^*(z) = \overline{\nabla K(\bar z)}$. So
$$ w'(t) = -\overline{x'(-t)} = -\overline{(-i)\nabla K(x(-t))} = -i\,\overline{\nabla K(\overline{w(t)})} = -i\,\nabla K^*(w(t)) , $$
and $w$ is an orbit of $K^*$.
:::

::: solution exr:nsqz-translate
The set $\varphi(\{ |z| \le r \})$ is compact, so $|z_1|$ has a maximum $R' < R$ on it. Take $R''$ with $R' < R'' < R$. The restriction of $\varphi$ is a symplectic embedding of $B^{2n}(r)$ in $Z(R'')$. So $r \le R'' < R$.
:::

::: solution exr:nsqz-planes
1. Take $A(q, p) = (cq, p/c)$ with $c > 0$ and $\pi c^2 < \varepsilon$. The image is the disc of the radius $c$.
2. Let $u' = A^{\mathsf T}u$ and $v' = A^{\mathsf T}v$. Then $T(Ax) = (\langle u', x\rangle, \langle v', x\rangle)$. By @eq:slin-matrix-tests $A^{\mathsf T}$ is symplectic, so $\omega_0(u', v') = \omega_0(u, v)$. If this number is $0$, there is nothing to show. Otherwise $u'$ and $v'$ are independent. As in the proof of @prop:slin-shadow the image is the inside of an ellipse with the area $\pi\sqrt{|u'|^2|v'|^2 - \langle u', v'\rangle^2}$. By @eq:slin-hermitian $\langle u', v'\rangle - i\omega_0(u', v')$ is the Hermitian product of $u'$ and $v'$. The Cauchy-Schwarz inequality gives $\langle u', v'\rangle^2 + \omega_0(u', v')^2 \le |u'|^2|v'|^2$. So the area is at least $\pi|\omega_0(u', v')| = \pi|\omega_0(u, v)|$.
:::

::: solution exr:nsqz-winding
For $x \in \mathbb{R}^3$ let $g(x) = (y, \sqrt{s^2 + u^2} - 1) \in \mathbb{R}^2$. This is continuous, and $g(x) = 0$ exactly on $\Gamma$. On $\Sigma$ we have $g(y, s, 0) = (y, s - 1)$. So $g$ maps $\Sigma$ to the rectangle $[-2, 2] \times [-1, 1]$, and $\partial\Sigma$ to its boundary.

Let $c \colon [0, 1] \to \partial\Sigma$ run once around $\partial\Sigma$. By the hypothesis $g(\psi_\sigma(c(t))) \ne 0$ for all $\sigma$ and $t$. So the loops $\frac{g(\psi_\sigma(c(t)))}{|g(\psi_\sigma(c(t)))|}$ in $S^1$ are a homotopy through loops. By @lem:fgrp-degree-homotopy they all have the same degree. For $\sigma = 0$ the loop $g(c(t))$ runs once around the boundary of a rectangle with $0$ in its interior. Its angle changes by a full turn, so the degree is $\pm1$.

Suppose that $\psi_1(\Sigma)$ does not meet $\Gamma$. Then $g \circ \psi_1$ has no zero on $\Sigma$. Let $p = (0, 1, 0)$. The set $\Sigma$ is convex, so
$$ (t, \lambda) \mapsto \frac{g(\psi_1(p + \lambda(c(t) - p)))}{|g(\psi_1(p + \lambda(c(t) - p)))|} , \qquad 0 \le \lambda \le 1 , $$
is a homotopy through loops from a constant loop to the loop for $\sigma = 1$. So this degree is $0$, a contradiction.

For the example let $\psi_\sigma(y, s, u) = (y + 4\sigma, s, u)$. On $\psi_1(\Sigma)$ we have $y \ge 2$, so it does not meet $\Gamma$. For $\sigma = \frac12$ the edge $y = -2$ of $\Sigma$ passes through the point $(0, 1, 0)$ of $\Gamma$.
:::

::: solution exr:nsqz-sphere-cylinder
*Sufficient.* Let $\pi r^2 \le a = 4\pi\varrho^2$. Then $r \le 2\varrho$, and @eq:nsqz-cap embeds the disc $|z_1| < r$ in $S^2$ and keeps the area form. Together with the identity in the other coordinates it embeds $\{ |z_1| < r \} \supset B^{2n}(r)$.

*Necessary.* Let $\varphi \colon B^{2n}(r) \to S^2 \times \mathbb{R}^{2n - 2}$ be a symplectic embedding, and let $0 < r - \varepsilon < b < r$. The set $\varphi(\{ |z| \le b \})$ is compact. So its projection to $\mathbb{R}^{2n - 2}$ lies in an open cube, and the cube goes injectively into a torus $T$. This gives a symplectic embedding $\Psi$ of $B^{2n}(b)$ in $S^2 \times T$. From here we repeat the steps 2 to 5 of the proof in @sec:nsqz-curves. They use only $\Psi$ and the area of the sphere, which is now $a$. The stated theorem gives a $J$-holomorphic sphere through $\Psi(0)$ with the area $a$, for a structure $J$ that is standard on the image of the ball of the radius $r - \varepsilon$. Monotonicity gives $\pi(r - \varepsilon)^2 \le a$. Now let $\varepsilon \to 0$.

*The difference.* If the image misses a set $\{ c \} \times \mathbb{R}^{2n - 2}$, then the inverse of the map @eq:nsqz-cap, after a rotation of $S^2$, puts it into the cylinder $Z(R)$ with $\pi R^2 = a$. Then @thm:nsqz-gromov is enough. But the image can meet all these sets. The paper of Gromov uses such products with a sphere [@gromov1985].
:::

::: solution exr:nsqz-compute
The unknowns are the $17$ complex numbers $x_k$ with $|k| \le 8$, and the equations are $2\pi kx_k = c_k(\nabla K(x))$. Here $\nabla K = 4h'\bigl(\frac{w - .1}{.6}\bigr)\frac1{.6}\nabla w$ with $\nabla w = 2z(1 + cq) + c|z|^2$. With a solution $x(t)$ each $x(t + s)$ is a solution. So the matrix of Newton's method has a kernel at a solution, in the direction of the vector $v$ with the entries $-2\pi ikx_k$. We add the matrix $vv^{\mathsf T}/|v|^2$, and the sum can be inverted here.

For $c = 0$ the values of $\Phi(se)$ on a grid with the step $.001$ are largest at $s = .460$. Eight steps of Newton's method for each $c$ are enough.

| $c$ | $\Phi(x)$ | $\lvert x_1\rvert$ | $x_0$ | $\lvert x_2\rvert$ |
|---|---|---|---|---|
| $0$ | $.602557$ | $.460402$ | $0$ | $0$ |
| $\frac1{10}$ | $.603622$ | $.460632$ | $-.021309$ | $.010654$ |
| $\frac15$ | $.606893$ | $.461327$ | $-.043315$ | $.021657$ |

The equations hold up to $10^{-13}$, and the largest $|x(t)|$ is $.485$, so the loop stays in the region where $H$ is not $0$. The method of Runge and Kutta with $4000$ steps, started at $x(0)$, comes back to $x(0)$ after the time $1$ up to $10^{-9}$. So the loop in $E_8$ is close to a true orbit. The orbit moves to the left, where $w$ is smaller for the same $|z|$. This computation does not prove that a critical point exists. That is the task of @prop:nsqz-critical-points. The test in `examples/G16/squeezing` does the computation.
:::

::: solution exr:nsqz-lean
Mathlib has the Cauchy-Schwarz inequality in the form that we need: if $r_i^2 \le f_ig_i$ with $f_i, g_i \ge 0$, then $(\sum r_i)^2 \le \sum f_i\sum g_i$. Here $f = \frac1{kl}$ and $g = kl\,a_k^2a_l^2$.

```lean
open Finset in
example (s : ℕ) (a : ℕ → ℝ) :
    (∑ p ∈ antidiagonal s, a p.1 * a p.2) ^ 2 ≤
      (∑ p ∈ antidiagonal s, 1 / (((p.1 : ℝ) + 1) * (p.2 + 1))) *
        ∑ p ∈ antidiagonal s,
          ((p.1 : ℝ) + 1) * (p.2 + 1) * (a p.1 ^ 2 * a p.2 ^ 2) := by
  apply sum_sq_le_sum_mul_sum_of_sq_le_mul
  · intro p _
    positivity
  · intro p _
    positivity
  · intro p _
    apply le_of_eq
    field_simp
```
:::
