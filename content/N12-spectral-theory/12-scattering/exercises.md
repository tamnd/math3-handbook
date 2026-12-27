---
title: Exercises
---

::: exercise exr:scat-free {level=1}
Show that $\Omega_\pm(H_0, H_0) = I$, and that $S = I$.
:::

::: exercise exr:scat-delta-unitarity {level=1}
Check $|r|^2 + |t|^2 = 1$ for the point interaction directly from the formulas of @prop:scat-delta.
:::

::: exercise exr:scat-square-barrier {level=1}
Let $V = V_0 > 0$ on $(-a, a)$ and $0$ elsewhere, and let $k^2 > V_0$. Find $|t(k)|^2$ from @ex:scat-square-well, and the energies above the barrier at which it is transparent.
:::

::: exercise exr:scat-gaussian {level=1}
On $L^2(\mathbb{R})$ let $\varphi(x) = e^{-x^2/2}$. Show that $u(t, x) = (1 + 2it)^{-1/2} e^{-x^2/(2(1 + 2it))}$ solves $iu_t + u_{xx} = 0$ with $u(0) = \varphi$, so $u(t) = e^{-itH_0} \varphi$. Find $|u(t, x)|^2$ and $\lVert u(t) \rVert_\infty$.
:::

::: exercise exr:scat-unitary-change {level=2}
Let $U$ be unitary. Show that $\Omega_\pm(U H U^*, U H_0 U^*)$ exist if and only if $\Omega_\pm(H, H_0)$ exist, and then equal $U \Omega_\pm(H, H_0) U^*$.
:::

::: exercise exr:scat-commutes {level=2}
Let $\Omega = \Omega_\pm$ exist. Show that $f(H) \Omega = \Omega f(H_0)$ for every bounded Borel function $f$, first for $f = \hat g$ with $g \in L^1(\mathbb{R})$ from part 2 of @thm:scat-intertwining. Deduce that $S$ commutes with every spectral projection of $H_0$ and maps $D(H_0)$ into itself.
:::

::: exercise exr:scat-pole-bound {level=2}
Let $\alpha < 0$. Show that at the pole $k = i|\alpha|/2$ of $t$ the Jost solution $f_+(x, k)$, continued by the same matching as in @prop:scat-delta, is a multiple of $e^{-|\alpha| |x|/2}$, an eigenfunction with the eigenvalue $-\alpha^2/4$. Why does the pole for $\alpha > 0$ give no eigenvalue?
:::

::: exercise exr:scat-constant {level=2}
Let $c \ne 0$. Show that $\Omega_\pm(H_0 + c, H_0)$ do not exist, for every self-adjoint $H_0$. Which hypothesis of @thm:scat-cook fails?
:::

::: exercise exr:scat-transport {level=2}
On $L^2(\mathbb{R})$ let $H_0 = -i \frac{d}{dx}$ on $H^1(\mathbb{R})$ and $H = H_0 + V$ with $V$ real, bounded and integrable. Show that $(e^{-itH} \varphi)(x) = e^{-i \int_{x - t}^x V} \varphi(x - t)$, that $\Omega_\pm$ are the multiplications by $e^{i \int_x^{\pm\infty} V}$, and that $S = e^{-i \int_{\mathbb{R}} V} I$.
:::

::: exercise exr:scat-factorization {level=3}
Let $A = \frac{d}{dx} + \tanh x$ on $H^1(\mathbb{R})$ and $H = -\frac{d^2}{dx^2} - 2 \operatorname{sech}^2 x$.

1. Show that $A^* A = H + 1$ and $A A^* = H_0 + 1$.
2. Show that $A^*$ maps solutions of $-u'' = k^2 u$ to solutions of $-u'' - 2 \operatorname{sech}^2 x \, u = k^2 u$, and find $f_\pm$.
3. Deduce @prop:scat-reflectionless, and show that $\ker A = \mathbb{C} \operatorname{sech} x$ is the bound state.
:::

::: exercise exr:scat-chain-rule {level=3}
Let $\Omega_\pm(A, B)$ and $\Omega_\pm(B, C)$ exist. Show that $\Omega_\pm(A, C)$ exists and equals $\Omega_\pm(A, B) \Omega_\pm(B, C)$. Show that if $\Omega_+(A, B)$ exists and $\operatorname*{s-lim}_{t \to \infty} e^{itB} e^{-itA} P_{ac}(A)$ exists, then $\operatorname{ran} \Omega_+(A, B) = \mathcal{H}_{ac}(A)$ when $B$ has purely absolutely continuous spectrum.
:::

::: exercise exr:scat-cook-power {level=3}
Let $|V(x)| \le C (1 + |x|)^{-\beta}$ on $\mathbb{R}^3$ with $\beta > 1$, $V$ real.

1. For $\varphi_{a, b}(x) = e^{-|x - a|^2/2 + i b \cdot x}$ show that $|e^{-itH_0} \varphi_{a, b}(x)| = s^{-3/2} e^{-|x - a - 2bt|^2/(2s^2)}$ with $s^2 = 1 + 4t^2$.
2. Show that $\lVert V e^{-itH_0} \varphi_{a, b} \rVert \le C' |t|^{-\gamma}$ for $|t| \ge 1$, with $\gamma = \min(\beta, \frac54) > 1$.
3. Conclude that $\Omega_\pm(H_0 + V, H_0)$ exist.
:::

::: exercise exr:scat-step-barrier {level=3}
Write a solution of $-u'' + Vu = k^2 u$ as $A_j e^{i\kappa_j x} + B_j e^{-i\kappa_j x}$ on the $j$-th piece, where $V = V_j$ and $\kappa_j = \sqrt{k^2 - V_j}$.

1. For a step at $x_0$ from $V_1$ to $V_2$, both below $k^2$, find the matrix that maps $(A_2, B_2)$ to $(A_1, B_1)$.
2. For the step from $0$ to $V_0 < k^2$ at $x_0 = 0$, find the reflected amplitude $\frac{k - \kappa}{k + \kappa}$ and show that the transmitted current is the fraction $\frac{4k\kappa}{(k + \kappa)^2}$ of the incoming current.
3. Multiply two steps to get the barrier of @exr:scat-square-barrier.
:::

::: exercise exr:scat-resonance-strength {level=3}
For the barriers of @ex:scat-two-barriers show that for each $n \ge 1$ and large $\alpha$ there is a pole $k_n = \frac{n\pi}{d + 2/\alpha} - i \frac{2n^2\pi^2}{\alpha^2 d^3} + O(\alpha^{-3})$. Compare with the values for $\alpha = 20$, and explain why the error grows with $n$.
:::

::: exercise exr:scat-cook1957 {level=4 source=cook1957}
Cook [@cook1957] proved the existence of the wave operators for $V \in L^2(\mathbb{R}^3)$ by the argument of @thm:scat-cook.

1. Show that the Yukawa potential $e^{-|x|}/|x|$ lies in $L^2(\mathbb{R}^3)$ and the Coulomb potential $1/|x|$ does not lie in $L^2 + L^r$ for any $r \in [2, 3]$.
2. Let $V \in L^r(\mathbb{R}^3)$ with $2 < r < 3$ and $p = \frac{2r}{r - 2}$. With @eq:scat-dispersive, unitarity and the bound $\lVert u \rVert_p \le \lVert u \rVert_\infty^{2/r} \lVert u \rVert_2^{1 - 2/r}$, which follows from $|u|^p \le \lVert u \rVert_\infty^{p - 2} |u|^2$, show that $\lVert e^{-itH_0} \varphi \rVert_p \le (4\pi |t|)^{-3/r} \lVert \varphi \rVert_1^{2/r} \lVert \varphi \rVert_2^{1 - 2/r}$, and deduce that $\Omega_\pm$ exist.
:::

::: exercise exr:scat-enss1978 {level=4 source=enss1978}
Enss [@enss1978] proved asymptotic completeness by following a packet in time. Carry out his argument for $H = H_0 + V$ on $L^2(\mathbb{R})$ with $V$ bounded, real and zero outside $[-1, 1]$.

1. Let $\psi \in \mathcal{H}_c(H)$. With @thm:ston-rage, find times $t_n \to \infty$ with $\lVert \chi_{[-R, R]} e^{-it_n H} \psi \rVert \to 0$ for each $R$.
2. Split the far part of $e^{-it_n H} \psi$ by the sign of the momentum $P = -i \frac{d}{dx}$ times the sign of $x$, into an outgoing and an incoming part. Show that under the free motion an outgoing packet that starts outside $[-R, R]$ meets $[-1, 1]$ with a mass that tends to $0$ as $R \to \infty$. Show the same for an incoming packet in the past.
3. Deduce that $e^{-it_n H} \psi$ is close to $\operatorname{ran} \Omega_+$ for large $n$, and that $\psi \in \operatorname{ran} \Omega_+$.
:::

::: exercise exr:scat-compute {level=2 compute=true}
With `Coefficients` and `BreitWigner` of `examples/N12/scattering`, compute $|t|^2$ for the barriers of @ex:scat-two-barriers with $\alpha = 10$, $20$ and $40$, fit the first peak, and compare $E_r$ and $\Gamma$ with the pole $k_1$.
:::

::: exercise exr:scat-lean {level=1 lean=true}
Prove in Lean that $\frac{\alpha^2}{4k^2 + \alpha^2} + \frac{4k^2}{4k^2 + \alpha^2} = 1$ for real $\alpha$ and $k > 0$, the identity of @exr:scat-delta-unitarity, with `field_simp`.
:::

## Talk about it

- The wave operators compare two motions at $t = \pm\infty$, which no experiment reaches. Why is this still the right notion?
- A resonance is a pole off the real axis, not an eigenvalue. In which sense does it exist?
