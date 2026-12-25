---
title: Wave operators
---

Let $H$ and $H_0$ be self-adjoint on $\mathcal{H}$. Our main case is $H_0 = -\Delta$ on $H^2(\mathbb{R}^n)$ and $H = H_0 + V$ with a real potential $V$ for which $H$ is self-adjoint on $D(H_0)$, for instance by @thm:krel-kato-rellich. Put
$$ \Omega(t) = e^{itH} e^{-itH_0} , $$
a unitary operator. By @eq:scat-asymptotic, $\lVert e^{-itH} \psi - e^{-itH_0} \varphi \rVert = \lVert \psi - \Omega(t) \varphi \rVert$, so $\psi$ follows the free motion of $\varphi$ as $t \to \infty$ exactly when $\Omega(t) \varphi \to \psi$.

::: definition def:scat-wave-operator (Wave operator)
The **wave operators** of the pair $(H, H_0)$ are
$$ \Omega_\pm = \Omega_\pm(H, H_0) = \operatorname*{s-lim}_{t \to \pm \infty} e^{itH} e^{-itH_0} , $$
where they exist, that is, when $\lim \Omega(t) \varphi$ exists for every $\varphi \in \mathcal{H}$.
:::

So $\Omega_- \varphi$ is the state whose motion is the free motion of $\varphi$ in the far past, and $\Omega_+ \varphi$ the state that moves like $\varphi$ in the far future. @fig:scat-wave-operator shows $\Omega_- \varphi$ for the well of @sec:scat-opening. If $V = 0$, then $\Omega_\pm = I$ (@exr:scat-free).

::: figure fig:scat-wave-operator {fig=n12-scat-wave-operator width=0.95}
The well of @fig:scat-opening and the free packet $\varphi$ with mean wave number $0.4$ centred at $0$; $\psi = \Omega_- \varphi$ is computed as $\Omega(-300) \varphi$. (a) $|e^{-itH_0} \varphi|^2$ (dashed) and $|e^{-itH} \psi|^2$ (solid) at $t = -60$ and at $t = 0$. (b) The base-10 logarithm of $\lVert e^{-itH} \psi - e^{-itH_0} \varphi \rVert$ against $t$: the true motion approaches the free one as $t \to -\infty$, down to about $10^{-4}$, the size of the slow part of the packet that stays near the well. At $t = -300$ the distance is $0$ by construction, and the panel stops at $t = -240$.
:::

::: theorem thm:scat-intertwining (Intertwining)
Let $\Omega = \Omega_+$ or $\Omega_-$ exist. Then:

1. $\Omega$ is an isometry, and its range is closed;
2. $e^{isH} \Omega = \Omega e^{isH_0}$ for all $s \in \mathbb{R}$;
3. $\Omega D(H_0) \subset D(H)$ and $H \Omega = \Omega H_0$ on $D(H_0)$;
4. if $H_0$ has purely absolutely continuous spectrum, for instance $H_0 = -\Delta$, then $\operatorname{ran} \Omega \subset \mathcal{H}_{ac}(H)$.
:::

::: proof
1. $\lVert \Omega \varphi \rVert = \lim \lVert \Omega(t) \varphi \rVert = \lVert \varphi \rVert$, and the range of an isometry is complete, so closed.

2. $e^{isH} \Omega(t) = \Omega(t + s) e^{isH_0}$. Apply this to $\varphi$ and let $t \to \pm \infty$; the left side tends to $e^{isH} \Omega \varphi$ since $e^{isH}$ is bounded.

3. Let $\varphi \in D(H_0)$. By part 2,
$$ \frac{e^{isH} \Omega \varphi - \Omega \varphi}{s} = \Omega \, \frac{e^{isH_0} \varphi - \varphi}{s} \to \Omega (i H_0 \varphi) \qquad (s \to 0) . $$
By @def:ston-generator and @thm:ston-stone, $\Omega \varphi \in D(H)$ and $i H \Omega \varphi = i \Omega H_0 \varphi$.

4. For nonreal $z$, part 3 gives $(z - H) \Omega \varphi = \Omega (z - H_0) \varphi$ on $D(H_0)$, so $R_H(z) \Omega = \Omega R_{H_0}(z)$ for the resolvents $R_H(z) = (z - H)^{-1}$ and $R_{H_0}(z)$. Let $\psi = \Omega \varphi$. Then $\langle \psi, R_H(z) \psi \rangle = \langle \Omega \varphi, \Omega R_{H_0}(z) \varphi \rangle = \langle \varphi, R_{H_0}(z) \varphi \rangle$, as $\Omega^* \Omega = I$. With $z = \lambda + i\varepsilon$ and the Poisson kernel $P_\varepsilon(u) = \frac{\varepsilon}{\pi (u^2 + \varepsilon^2)}$, the imaginary parts, divided by $-\pi$, give
$$ \int P_\varepsilon(\lambda - s) \, d\mu_\psi(s) = \int P_\varepsilon(\lambda - s) \, d\mu^0_\varphi(s) , $$
where $\mu_\psi$ is the spectral measure of $\psi$ for $H$ and $\mu^0_\varphi$ that of $\varphi$ for $H_0$. Multiply by $g \in C_c(\mathbb{R})$ and integrate in $\lambda$. By @thm:fub-fubini the sides become $\int (P_\varepsilon * g) \, d\mu$, and $P_\varepsilon * g \to g$ boundedly and pointwise as $\varepsilon \to 0$, so by @thm:mct-dominated $\int g \, d\mu_\psi = \int g \, d\mu^0_\varphi$. A finite Borel measure on $\mathbb{R}$ is determined by these integrals (the uniqueness in @thm:rmk-riesz), so $\mu_\psi = \mu^0_\varphi$, which is absolutely continuous. So $\psi \in \mathcal{H}_{ac}(H)$ (@def:spbd-spectral-types).
:::

By part 3 the wave operators carry $H_0$ on $\mathcal{H}$ to $H$ on $\operatorname{ran} \Omega_\pm$: the restriction of $H$ to the range is unitarily equivalent to $H_0$. By part 4 the ranges lie in $\mathcal{H}_{ac}(H)$, so eigenvectors of $H$ are orthogonal to both, and $\Omega_\pm$ are not unitary when $H$ has a bound state. The wave operators also behave well under changes of the pair: $\Omega_\pm(U H U^*, U H_0 U^*) = U \Omega_\pm U^*$ for unitary $U$ (@exr:scat-unitary-change), and $\Omega_\pm(A, C) = \Omega_\pm(A, B) \Omega_\pm(B, C)$ when the right side exists (@exr:scat-chain-rule).

::: check chk:scat-wave-operators
1. Let $H_0 = -\Delta$ and $H\psi = E\psi$. Show directly from the definition that $\langle \psi, \Omega_\pm \varphi \rangle = 0$.
2. Is $\Omega_+^* \Omega_+ = I$? Is $\Omega_+ \Omega_+^* = I$?
:::
