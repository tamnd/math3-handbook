---
title: Gromov's proof
---

This section derives the non-squeezing theorem from @thm:jhol-spheres-exist, which this volume only states. The proof is short and shows where the disc in the cylinder comes in. The rest of the chapter does not use it: @sec:nsqz-periodic-orbits starts again and proves the theorem with every step.

## The idea

Think of the cylinder as a disc times $\mathbb{R}^{2n - 2}$. We close the disc to a sphere of nearly the same area. The spheres over the points of $\mathbb{R}^{2n - 2}$ then fill the space, and each has an area near $\pi R^2$. Now put the ball inside, and bend the spheres so that they are holomorphic for the structure of the ball. The area of such a sphere depends only on its class, so it is still near $\pi R^2$. One of the bent spheres passes through the center of the ball. Its part in the ball is a holomorphic curve through the center, and such a curve has at least the area $\pi r^2$. @fig:nsqz-sphere-in-ball shows this curve.

::: figure fig:nsqz-sphere-in-ball {fig=g16-nsqz-sphere-in-ball width=0.95}
(a) The sphere $S^2$ is drawn as a vertical segment whose end points are one point, and the torus as a horizontal one. The image of the ball is blue. The holomorphic sphere, orange, passes through the image of the center. (b) The part of the sphere in the ball, seen in the ball itself. By monotonicity its area is at least $\pi(r - \varepsilon)^2$.
:::

## The proof

::: proof (Proof of @thm:nsqz-gromov from @thm:jhol-spheres-exist)
For $n = 1$ the theorem follows by area, as @sec:nsqz-theorem shows. Let $n \ge 2$, and let $\varphi \colon B^{2n}(r) \to Z(R)$ be a symplectic embedding. Take $\varepsilon$ with $0 < \varepsilon < r$ and a number $b$ with $r - \varepsilon < b < r$. We show that
$$ \pi(r - \varepsilon)^2 \le \pi R^2 + \varepsilon . $$ {#eq:nsqz-gromov-epsilon}
Then $\varepsilon \to 0$ gives $r \le R$.

*Step 1: a compact space.* Let $a = \pi R^2 + \varepsilon$, and let $S^2$ be the round sphere in $\mathbb{R}^3$ with the area $a$. Its radius $\varrho$ satisfies $4\pi\varrho^2 = a$, and its area form is $\sigma$. The map
$$ z \mapsto \Bigl( z\sqrt{1 - \tfrac{|z|^2}{4\varrho^2}},\ \varrho - \tfrac{|z|^2}{2\varrho} \Bigr) \in \mathbb{C} \times \mathbb{R} , \qquad |z| < 2\varrho , $$ {#eq:nsqz-cap}
sends the plane disc of the area $a$ to the sphere without one point. The disc $|z| \le s$ goes to the cap of the height $s^2/(2\varrho)$. By Archimedes its area is $2\pi\varrho \cdot s^2/(2\varrho) = \pi s^2$. The map commutes with rotations, so it keeps the area form, if we orient $S^2$ suitably. We use it on the disc $|z| < R$.

The set $\varphi(\{ |z| \le b \})$ is compact. So for some $L$ the coordinates $z_2, \dots, z_n$ of its points have all real and imaginary parts in $(-\frac L2, \frac L2)$. The cube with these sides goes injectively into the torus $T = \mathbb{R}^{2n - 2}/L\mathbb{Z}^{2n - 2}$. The two maps together give a symplectic embedding $\Psi \colon B^{2n}(b) \to M$ in $M = S^2 \times T$ with the form $\Omega = \sigma \oplus \omega_T$.

*Step 2: a structure.* On the open set $\Psi(B^{2n}(b))$ let $J'$ be the image of $J_0$ under $\Psi$. It is compatible with $\Omega$, since $\Psi^*\Omega = \omega_0$. The set $K = \Psi(\{ |z| \le r - \varepsilon \})$ is compact, and $J'$ is defined on an open neighborhood of $K$. By part 3 of @thm:jhol-compatible there is a compatible $J$ on $M$ with $J = J'$ on $K$.

*Step 3: a sphere.* By @thm:jhol-spheres-exist there is a $J$-holomorphic sphere $u \colon S^2 \to M$ through $\Psi(0)$ in the class $[S^2 \times \{c\}]$, with $\int_{S^2}u^*\Omega = a$.

*Step 4: its part in the ball.* The set $W = u^{-1}(\Psi(B^{2n}(r - \varepsilon)))$ is open in $S^2$. Let $\Sigma'$ be the component of $W$ that contains a point $\zeta_0$ with $u(\zeta_0) = \Psi(0)$. Put $v = \Psi^{-1} \circ u \colon \Sigma' \to B^{2n}(r - \varepsilon)$. This is a $J_0$-holomorphic map of a connected Riemann surface, and $v(\zeta_0) = 0$. We check the other hypotheses of @thm:jhol-monotonicity.

The map $v$ is proper. Let $C \subset B^{2n}(r - \varepsilon)$ be compact. Then $u^{-1}(\Psi(C))$ is closed in $S^2$, so it is compact. It lies in $W$. The component $\Sigma'$ is closed in $W$, since the other components are open. So $v^{-1}(C) = u^{-1}(\Psi(C)) \cap \Sigma'$ is compact.

The map $v$ is not constant. If it were, then $u = \Psi(0)$ on $\Sigma'$, and also on the closure of $\Sigma'$. So the closure lies in $W$. It is connected, so it is $\Sigma'$ itself. Then $\Sigma'$ is open and closed in $S^2$, and $u$ is constant on $S^2$. This contradicts $\int u^*\Omega = a > 0$.

*Step 5: two areas.* The monotonicity theorem gives $\int_{\Sigma'}v^*\omega_0 \ge \pi(r - \varepsilon)^2$. The form $u^*\Omega$ is nowhere negative, since $\Omega(\xi, J\xi) \ge 0$ for each tangent vector $\xi$. So
$$ \pi(r - \varepsilon)^2 \le \int_{\Sigma'}u^*\Omega \le \int_{S^2}u^*\Omega = \pi R^2 + \varepsilon . $$
This is @eq:nsqz-gromov-epsilon.
:::

The proof does not ask what $W$ looks like, or if $u$ is injective. Could $W$ be all of $S^2$? No, since then $v$ would be a closed holomorphic curve in $\mathbb{R}^{2n}$, whose area is $0$. We did not need this remark.

::: example ex:nsqz-standard-sphere (The case of an inclusion)
Let $\varphi$ be the inclusion of $B^4(R)$ in $Z(R)$. Take for $J$ the product structure $j \oplus J_0$ on $S^2 \times T$. The sphere through the center is $S^2 \times \{0\}$, and it meets the image of the ball in the flat disc $|z_1| < R$. The area of this disc is $\pi R^2$, and the bound for the area is an equality. The map @eq:nsqz-cap is not holomorphic, so this $J$ is not the $J$ of the proof. The example shows only that there is no room between the two numbers.
:::

## What the proof rests on

The proof takes one fact from outside: a sphere of the area $a$ goes through *each* point for *each* compatible $J$. We proved this for product structures only (@prop:jhol-product-spheres). The step to all structures needs elliptic analysis and compactness [@gromov1985; @mcduffsalamon2004]. If we could not choose $J$ freely, then we could not make it equal to $J_0$ in the ball, and the monotonicity theorem would say nothing.

The second proof replaces the sphere by a periodic orbit. It needs loops in $\mathbb{R}^{2n}$, their Fourier coefficients, an ordinary differential equation and the degree of a map between spheres. All of this is proved in earlier volumes.

::: check chk:nsqz-curves
1. Where does the proof use that $\varphi$ is symplectic, and where that $\varphi$ is injective?
2. Why do we take the ball of the radius $b$, between $r - \varepsilon$ and $r$?
3. The area of $S^2$ is $\pi R^2 + \varepsilon$. Would the proof still work with a sphere of the area $2\pi R^2$, and what would it give?
:::
