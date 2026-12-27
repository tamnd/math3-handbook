---
title: Exercises
---

::: exercise exr:larn-two-oscillators {level=1}
Let $H = \frac12(p_1^2 + p_2^2) + \frac12(q^1)^2 + 2(q^2)^2$. Give two integrals in involution, and find all points where they are dependent. Describe the level set $M_f$ for $f_1 > 0$ and $f_2 = 0$.
:::

::: exercise exr:larn-oscillator-action {level=1}
Find the action $I(E)$ and the period of the oscillator $H = p^2/(2m) + \frac12m\nu^2q^2$. Then find the actions and $E(I)$ for $n$ uncoupled oscillators.
:::

::: exercise exr:larn-closed-orbits {level=1}
A motion on $T^2$ has $\nu = (1, \frac12)$. Show directly that it is periodic, and find its period. How often does each angle go around? Find angles $\varphi' = A\varphi$ in which $\nu' = (\frac12, 0)$.
:::

::: exercise exr:larn-central-involution {level=1}
Let $H = \frac1{2m}(p_1^2 + p_2^2) + U(r)$ in the plane, in the coordinates $(q^1, q^2, p_1, p_2)$, and let $M_z = q^1p_2 - q^2p_1$. Compute $\{M_z, H\}$ from the partial derivatives, and show that it is $0$.
:::

::: exercise exr:larn-commuting {level=2}
Prove @prop:larn-commuting.
:::

::: exercise exr:larn-open-orbit {level=2}
Prove @lem:larn-open-orbit. Say exactly where you use that $Y$ is connected, and where you use $\dim Y = n$.
:::

::: exercise exr:larn-lagrangian {level=2}
Prove @prop:larn-lagrangian.
:::

::: exercise exr:larn-period {level=2}
Prove @cor:larn-period in two ways: from @lem:larn-actions-independent, and from @thm:larn-action-angle.
:::

::: exercise exr:larn-separatrix {level=2}
Compute the area inside the separatrix of the pendulum $H = \frac12p^2 - \nu^2\cos q$, and the action there. Compare it with $E/\nu$, the action of the linear oscillator with the same frequency at the bottom, for the energy $2\nu^2$ above the bottom.
:::

::: exercise exr:larn-central-actions {level=2}
Let $U = -k/r + c/r^2$ in the plane with $k > 0$, and let $M > 0$, $M^2 + 2mc > 0$. Use @prop:larn-kepler-degenerate to show that
$$ I_r = k\sqrt{\frac m{-2E}} - \sqrt{M^2 + 2mc} . $$
Find $E(I_r, I_\theta)$ and $\nu_\theta/\nu_r$. Show that the system is nondegenerate if $c \ne 0$.
:::

::: exercise exr:larn-discrete-second {level=3}
Give a second proof of @prop:larn-discrete-subgroups without a projection. Let $u_1, \dots, u_d \in \Gamma$ be independent, with $d$ as large as possible. For each $j$ consider the elements $\sum_{i \le j}c_iu_i$ of $\Gamma$ with $c_1, \dots, c_{j - 1} \in [0, 1]$ and $c_j \in (0, 1]$. Choose one with the smallest $c_j$, and call it $v_j$.
:::

::: exercise exr:larn-tori-second {level=3}
Give a second proof of @thm:larn-tori with differential forms. Let $\alpha^1, \dots, \alpha^n$ be the $1$-forms on $Y$ with $\alpha^i(X_j) = \delta_{ij}$. Show that they are closed. Show that $x \mapsto \int_{x_0}^x(\alpha^1, \dots, \alpha^n)$ is a well-defined map $Y \to \mathbb{R}^n/\Gamma$, and that it is inverse to the orbit map.
:::

::: exercise exr:larn-two-degrees {level=3}
Let $n = 2$. Give a second proof of claims 1 and 2 of @thm:larn-liouville-arnold from Sections 10.2 to 10.4, without @prop:larn-discrete-subgroups and @thm:larn-tori. Take a shortest vector $v \ne 0$ of $\Gamma$, the closed curve $C = \{g^{sv}(x_0)\}$, and a vector $w$ independent of $v$. Follow the points of $C$ along the flow $g^{rw}$ until they return to $C$ for the first time.
:::

::: exercise exr:larn-action-angle-one {level=3}
Prove @thm:larn-action-angle for $n = 1$ without the lemmas of Section 10.6. Start with a curve $\sigma(E)$ across the levels, and use the time $t$ from this curve and $E$ as coordinates. Show $\omega = dt \wedge dE$. Then find $\varphi$ and $I$.
:::

::: exercise exr:larn-top {level=3}
Show that the Lagrange top is a Liouville integrable system. Use Euler angles where $0 < \theta < \pi$, and continuity elsewhere. Then show that $dM_3 = dM_z$ at the states of the sleeping top.
:::

::: exercise exr:larn-delaunay {level=3}
By @prop:hjac-delaunay, on an open set of states of the Kepler problem there are coordinates $(\ell, g, h, \Lambda, M, M_3)$ with angles $\ell, g, h$ modulo $2\pi$, with $\omega = d\ell \wedge d\Lambda + dg \wedge dM + dh \wedge dM_3$ and $H = -mk^2/(2\Lambda^2)$. The values of $(\Lambda, M, M_3)$ fill the set $\lvert M_3\rvert < M < \Lambda$. Show that they are action-angle variables. Find the frequency map, all resonances $z$, and the smallest closed sets on the tori that contain an orbit. Show that $\Lambda$, $M$ and $M_3$ are the integrals $\frac1{2\pi}\oint\lambda$, up to constants.
:::

::: exercise exr:larn-liouville-note {level=4 source=liouville1855}
This is the theorem of Liouville's note, for $H$ that does not depend on $t$. Let $F_1, \dots, F_n$ be integrals in involution of $H = E(F_1, \dots, F_n)$ with $\det(\partial F_i/\partial p_j) \ne 0$ near a point of $T^*Q$. (a) Show that near this point $F = a$ can be solved for $p_i = w_i(q, a)$, and that $\sum_iw_i\,dq^i$ is exact for fixed $a$. (b) Let $S(t, q, a)$ satisfy $dS = \sum_iw_i\,dq^i - E(a)\,dt$ for fixed $a$, with $S$ smooth in $a$. Show that $\partial S/\partial a_j$ is constant along each motion. (c) Show that the equations $\partial S/\partial a_j = b_j$ determine $q(t)$ near the point.
:::

::: exercise exr:larn-ellipsoid {level=4 source=jacobi1866}
Let $0 < a_1 < a_2 < a_3$, $B = \operatorname{diag}(1/a_1, 1/a_2, 1/a_3)$, and let $\mathcal{E}$ be the ellipsoid $\langle Bx, x\rangle = 1$ in $\mathbb{R}^3$. A free unit mass on $\mathcal{E}$ moves along geodesics. (a) Show that $x'' = -\mu Bx$ and find $\mu$. (b) Show that $J = \langle Bx, Bx\rangle\langle Bx', x'\rangle$ is constant along the motion. (c) Show that the system is Liouville integrable. What do the regular components of the level sets look like?
:::

::: exercise exr:larn-compute-period {level=2 compute=true}
Compute $K(1/\sqrt2)$ by @alg:larn-agm and the period of the pendulum with the amplitude $\pi/2$. Then compute the same period by @alg:larn-action and @alg:larn-frequency with $h = 10^{-2}, 10^{-3}, 10^{-4}$. How does the error depend on $h$?
:::

::: exercise exr:larn-lean {level=2 lean=true}
A discrete subgroup of $\mathbb{R}$ is cyclic (@prop:larn-discrete-subgroups with $n = 1$). Prove in Lean that a subgroup of $\mathbb{R}$ that is not cyclic is dense. Look for `AddSubgroup.dense_or_isCyclic` in Mathlib.

```lean
example (G : AddSubgroup ℝ) (h : ¬ IsAddCyclic G) : Dense (G : Set ℝ) := by
  sorry
```
:::

::: lean exr:larn-lean
:::
