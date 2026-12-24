---
title: Cook's method
---

To show that $\Omega(t) \varphi$ converges, differentiate it. If $\varphi \in D(H_0)$ and $D(H_0) \subset D(H)$, the derivative is $i e^{itH} (H - H_0) e^{-itH_0} \varphi$, and it is integrable when $V e^{-itH_0} \varphi$ decays fast enough. This is **Cook's method**.

::: theorem thm:scat-cook (Cook's method)
Let $H_0$ be self-adjoint, $V$ symmetric with $D(H_0) \subset D(V)$, and $H = H_0 + V$ self-adjoint on $D(H_0)$. Suppose that a dense set $\mathcal{D} \subset D(H_0)$ has
$$ \int_1^\infty \lVert V e^{-itH_0} \varphi \rVert \, dt < \infty \qquad (\varphi \in \mathcal{D}) . $$ {#eq:scat-cook}
Then $\Omega_+$ exists. The same holds for $\Omega_-$ with $\int_{-\infty}^{-1}$.
:::

::: proof
Let $\varphi \in D(H_0)$ and $u(t) = e^{-itH_0} \varphi$, which lies in $D(H_0) = D(H)$ with $H_0 u(t) = e^{-itH_0} H_0 \varphi$. For $h \ne 0$,
$$ \frac{\Omega(t + h) \varphi - \Omega(t) \varphi}{h} = e^{i(t + h)H} \, \frac{u(t + h) - u(t)}{h} + \frac{e^{i(t + h)H} - e^{itH}}{h} \, u(t) . $$
As $h \to 0$ the first fraction tends to $-i H_0 u(t)$, and $e^{i(t + h)H}$ is bounded by $1$ and strongly continuous, so the first term tends to $-i e^{itH} H_0 u(t)$; the second tends to $i e^{itH} H u(t)$ by @thm:ston-stone. So
$$ \frac{d}{dt} \Omega(t) \varphi = i e^{itH} V e^{-itH_0} \varphi . $$
This is continuous in $t$. Being symmetric, $V$ is closable, so by the closed graph theorem (@thm:omap-closed-graph) it is bounded from $D(H_0)$ with the graph norm to $\mathcal{H}$, and $t \mapsto u(t)$ is continuous in the graph norm. So for $\varphi \in \mathcal{D}$ and $1 \le s < t$,
$$ \lVert \Omega(t) \varphi - \Omega(s) \varphi \rVert = \Big\lVert \int_s^t e^{iuH} V e^{-iuH_0} \varphi \, du \Big\rVert \le \int_s^t \lVert V e^{-iuH_0} \varphi \rVert \, du , $$
which tends to $0$ as $s \to \infty$ by @eq:scat-cook. So $\Omega(t) \varphi$ is Cauchy and converges. For general $\varphi$ and $\varepsilon > 0$ take $\varphi' \in \mathcal{D}$ with $\lVert \varphi - \varphi' \rVert < \varepsilon$. Since $\lVert \Omega(t) \rVert = 1$, $\lVert \Omega(t) \varphi - \Omega(s) \varphi \rVert < 2\varepsilon + \lVert \Omega(t) \varphi' - \Omega(s) \varphi' \rVert$, which is below $3\varepsilon$ for large $s$ and $t$.
:::

In $\mathbb{R}^3$ the free motion disperses: by @prop:fpde-dispersion,
$$ \lVert e^{-itH_0} \varphi \rVert_\infty \le (4\pi |t|)^{-3/2} \lVert \varphi \rVert_1 \qquad (\varphi \in L^1 \cap L^2) . $$ {#eq:scat-dispersive}
A potential in $L^2$ sees the sup norm of the packet, and $|t|^{-3/2}$ is integrable at infinity.

::: theorem thm:scat-short-range (Short-range potentials)
Let $V \in L^2(\mathbb{R}^3)$ be real and $H = -\Delta + V$ on $H^2(\mathbb{R}^3)$. Then $\Omega_\pm(H, -\Delta)$ exist.
:::

::: proof
By @thm:krel-kato, $V$ is $H_0$-bounded with bound $0$, so $H$ is self-adjoint on $D(H_0)$ and $D(H_0) \subset D(V)$. Let $\mathcal{D}$ be the Schwartz space, which is dense in $L^2$ and lies in $L^1 \cap H^2$. For $\varphi \in \mathcal{D}$ and $|t| \ge 1$, by @eq:scat-dispersive,
$$ \lVert V e^{-itH_0} \varphi \rVert_2 \le \lVert V \rVert_2 \, \lVert e^{-itH_0} \varphi \rVert_\infty \le \lVert V \rVert_2 \, (4\pi |t|)^{-3/2} \lVert \varphi \rVert_1 , $$
and $\int_1^\infty t^{-3/2} \, dt = 2$. @thm:scat-cook gives both limits.
:::

@fig:scat-cook shows the integrand of @eq:scat-cook for a Gaussian packet. For Gaussian packets it can be computed, and Cook's method works whenever $|V(x)| \le C (1 + |x|)^{-\beta}$ with $\beta > 1$ (@exr:scat-cook-power).

::: figure fig:scat-cook {fig=n12-scat-cook width=0.95}
$\lVert V e^{-itH_0} \varphi \rVert$ against $t$ on logarithmic scales, divided by its value at $t = 0$, for $\varphi(x) = e^{-|x|^2/2}$ in $\mathbb{R}^3$. Solid: $V = e^{-|x|^2}$, with the slope $-\frac32$ for large $t$. Dashed: $V = (1 + |x|)^{-1}$, with the slope $-1$, which is not integrable.
:::

For the Coulomb potential $V = \gamma / |x|$ Cook's method fails, and so do the wave operators. A packet with velocity $v$ is near $vt$ at time $t$, so the potential along its path is about $\gamma / (|v| t)$, and the phase $\int V \, dt$ that it collects grows like $\log t$ (@fig:scat-coulomb). Dollard showed that $\Omega_\pm$ do not exist and that the modified operators
$$ \Omega^D_\pm = \operatorname*{s-lim}_{t \to \pm \infty} e^{itH} \exp\Big( -itH_0 - i \operatorname{sgn}(t) \frac{\gamma}{2 \sqrt{H_0}} \log |t| \Big) $$
do, with the properties of @thm:scat-intertwining [@reedsimon1979]. Here $2\sqrt{H_0}$ is the speed $|v|$ of a free packet of energy $H_0$.

::: figure fig:scat-coulomb {fig=n12-scat-coulomb width=0.95}
The phase $\Phi(t) = \int_0^t V(x(s)) \, ds$ along the classical motion $\dot x = 2p$, $\dot p = -V'(x)$ on a line, from $x = 1$, $p = 1$, against $\log_{10} t$. Solid: the Coulomb potential $V = 1/x$, with the slope $\frac{\ln 10}{2 p_\infty} \approx 0.81$ against $\log_{10} t$, that is $\frac{1}{2 p_\infty}$ against $\ln t$, where $p_\infty = \sqrt 2$ is the final momentum. Dashed: the Yukawa potential $V = e^{-x}/x$, whose phase converges.
:::

::: check chk:scat-cook
1. In one dimension $\lVert e^{-itH_0} \varphi \rVert_\infty$ decays like $|t|^{-1/2}$. Does the proof of @thm:scat-short-range work there?
2. Is $1/|x|$ in $L^2(\mathbb{R}^3)$?
:::
