---
title: One dimension
---

Let $V$ be real and bounded with $\int (1 + |x|) |V(x)| \, dx < \infty$, and $H = -\frac{d^2}{dx^2} + V$ on $H^2(\mathbb{R})$, self-adjoint by @thm:krel-kato-rellich. Fix $k > 0$. Far out $V$ is small, so the solutions of
$$ -u'' + V u = k^2 u $$ {#eq:scat-ode}
look like combinations of $e^{ikx}$ and $e^{-ikx}$. The Wronskian $W(f, g) = f g' - f' g$ of two solutions is constant, since $W' = f g'' - f'' g = 0$ by @eq:scat-ode, and $W(e^{ikx}, e^{-ikx}) = -2ik$.

::: definition def:scat-coefficients (Jost solutions and coefficients)
The **Jost solutions** are the solutions $f_\pm(x, k)$ of @eq:scat-ode with $f_\pm - e^{\pm ikx} \to 0$ and $f_\pm' \mp ik e^{\pm ikx} \to 0$ as $x \to \pm\infty$. Write $f_+ = a \overline{f_-} + b f_-$. The **transmission coefficient** is $t(k) = 1/a$, and the **reflection coefficient** is $r(k) = b/a$.
:::

The Jost solutions exist and are unique. $f_+$ solves the Volterra equation $f_+(x) = e^{ikx} - \int_x^\infty \frac{\sin k(x - y)}{k} V(y) f_+(y) \, dy$, which is solved by iteration since $V \in L^1$ [@teschl2014]. As $V$ is real, $\overline{f_-}$ is a solution with $\overline{f_-} \approx e^{ikx}$ at $-\infty$, and $W(\overline{f_-}, f_-) = -2ik \ne 0$, so $f_-$ and $\overline{f_-}$ are a basis and $a$, $b$ exist. The solution $\psi = t f_+ = \overline{f_-} + r f_-$ satisfies
$$ \psi(x) \approx e^{ikx} + r(k) e^{-ikx} \quad (x \to -\infty) , \qquad \psi(x) \approx t(k) e^{ikx} \quad (x \to \infty) . $$
A wave $e^{ikx}$ comes in from the left; $t$ of it goes through and $r$ comes back.

::: proposition prop:scat-unitarity (Conservation of probability)
$|a| \ge 1$, so $t$ and $r$ are defined, and $|r(k)|^2 + |t(k)|^2 = 1$.
:::

::: proof
At $+\infty$, $W(\overline{f_+}, f_+) = W(e^{-ikx}, e^{ikx}) = 2ik$; the Wronskian is constant, so this holds everywhere. Also $\overline{f_+} = \bar a f_- + \bar b \overline{f_-}$. Since $W(f, f) = 0$ and $W(f_-, \overline{f_-}) = 2ik$,
$$ 2ik = W(\bar a f_- + \bar b \overline{f_-}, \, a \overline{f_-} + b f_-) = 2ik \, (|a|^2 - |b|^2) . $$
So $|a|^2 = 1 + |b|^2 \ge 1$, and dividing by $|a|^2$ gives $1 = |t|^2 + |r|^2$.
:::

The point interaction $H_\alpha$ of @prop:krel-delta is the case $V = \alpha \delta$. Its solutions are combinations of $e^{\pm ikx}$ on each side of $0$, continuous at $0$, with $u'(0+) - u'(0-) = \alpha u(0)$. So $f_+ = e^{ikx}$ for $x > 0$, $f_- = e^{-ikx}$ for $x < 0$, and the definition applies.

::: proposition prop:scat-delta (The point interaction)
For $H_\alpha$, $t(k) = \dfrac{2ik}{2ik - \alpha}$ and $r(k) = \dfrac{\alpha}{2ik - \alpha}$.
:::

::: proof
Let $\psi = e^{ikx} + r e^{-ikx}$ for $x < 0$ and $\psi = t e^{ikx}$ for $x > 0$. Continuity gives $1 + r = t$. The jump condition gives $ikt - ik(1 - r) = \alpha t$. With $r = t - 1$ this is $t (2ik - \alpha) = 2ik$, and then $r = t - 1 = \alpha / (2ik - \alpha)$. Since $\alpha$ and $k$ are real, $2ik - \alpha \ne 0$.
:::

::: example ex:scat-delta (The delta barrier)
By @prop:scat-delta, $|t|^2 = \frac{4k^2}{4k^2 + \alpha^2} = \frac{E}{E + \alpha^2/4}$ at the energy $E = k^2$, for either sign of $\alpha$, and $|r|^2 = \frac{\alpha^2}{4k^2 + \alpha^2}$ (@fig:scat-delta). Slow waves are reflected, fast waves pass, and half passes at $E = \alpha^2/4$. The formula for $t$ continues to $k \in \mathbb{C}$ with a pole at $k = -i\alpha/2$. For $\alpha < 0$ the pole is at $i|\alpha|/2$, where $e^{ikx} = e^{-|\alpha| x/2}$ decays: it is the bound state of @ex:krel-delta-bound-state (@exr:scat-pole-bound).
:::

::: figure fig:scat-delta {fig=n12-scat-delta width=0.95}
$|t(k)|^2$ (solid) and $|r(k)|^2$ (dashed) of the point interaction with $\alpha = 1$ against $k$. They cross at $k = \frac12$, where the energy is $\alpha^2/4$, and their sum is $1$.
:::

::: example ex:scat-square-well (The square well)
Let $V = -V_0$ on $(-a, a)$ and $0$ elsewhere, with $V_0 > 0$, and $q = \sqrt{k^2 + V_0}$. Matching $u$ and $u'$ at $\pm a$, as in @alg:scat-transfer, gives
$$ |t(k)|^{-2} = 1 + \frac{V_0^2 \sin^2 (2qa)}{4 k^2 q^2} . $$
So the well is transparent, $|t| = 1$, exactly when $2qa = n\pi$, that is at the energies $E_n = \frac{n^2 \pi^2}{4a^2} - V_0 > 0$, where the well holds a whole number of half waves (@fig:scat-square-well). Between them $|t|^2$ dips, and as $k \to 0$ it tends to $0$ unless $\sin 2qa = 0$ there.
:::

::: figure fig:scat-square-well {fig=n12-scat-square-well width=0.95}
$|t|^2$ of the square well with $V_0 = 5$ and $a = 1$ against the energy $E = k^2$. The dots mark the transparent energies $E_2 = 4.87$, $E_3 = 17.21$ and $E_4 = 34.48$.
:::

::: proposition prop:scat-reflectionless (A reflectionless well)
For $V = -2 \operatorname{sech}^2 x$ and every $k > 0$,
$$ f_+(x, k) = e^{ikx} \, \frac{k + i \tanh x}{k + i} , \qquad r(k) = 0 , \qquad t(k) = \frac{k + i}{k - i} . $$
:::

::: proof
Let $u = e^{ikx} (k + i \tanh x)$. Then $u' = ik u + i e^{ikx} \operatorname{sech}^2 x$ and, with $(\operatorname{sech}^2 x)' = -2 \operatorname{sech}^2 x \tanh x$,
$$ u'' = -k^2 u - 2k e^{ikx} \operatorname{sech}^2 x - 2i e^{ikx} \operatorname{sech}^2 x \tanh x = -k^2 u - 2 \operatorname{sech}^2 x \, u . $$
So $u$ solves @eq:scat-ode. As $x \to \infty$, $\tanh x \to 1$ and $\operatorname{sech}^2 x \to 0$, so $u / (k + i)$ has the asymptotics of $f_+$. As $x \to -\infty$, $\tanh x \to -1$, and $g = f_+ - \frac{k - i}{k + i} \overline{f_-}$ is a solution with $g, g' \to 0$ at $-\infty$. Writing $g = c_1 \overline{f_-} + c_2 f_-$, the function $c_1 e^{ikx} + c_2 e^{-ikx}$ and its derivative tend to $0$, which forces $c_1 = c_2 = 0$. So $a = \frac{k - i}{k + i}$ and $b = 0$.
:::

::: example ex:scat-sech (The sech² well)
$-2 \operatorname{sech}^2 x$ reflects nothing at any energy, and $|t| = 1$. It still acts: $t$ has the phase $2 \arctan(1/k)$, so a transmitted packet arrives earlier than a free one. At $k = i$ the formula gives $f_+(x, i) = \frac12 \operatorname{sech} x$, an eigenfunction with the eigenvalue $k^2 = -1$, at the pole of $t$. The wells $-a \operatorname{sech}^2 x$ with $a \ne n(n + 1)$ do reflect (@fig:scat-reflectionless). The factorization behind the formula is @exr:scat-factorization, and @prop:scat-sech-bound-state shows that $-1$ is the only eigenvalue.
:::

::: figure fig:scat-reflectionless {fig=n12-scat-reflectionless width=0.95}
$|t(k)|^2$ of the wells $-a \operatorname{sech}^2 x$ against $k$, computed by transfer matrices on $[-20, 20]$, for $a = 1$ (dashed), $a = 2$ (solid) and $a = 2.5$ (dotted). For $a = 2$ it is $1$ at every $k$.
:::

::: proposition prop:scat-sech-bound-state (The bound state of the sech² well)
Let $H = -\frac{d^2}{dx^2} - 2 \operatorname{sech}^2 x$ on $H^2(\mathbb{R})$. Then $-1$ is the only eigenvalue of $H$, it is simple, and its eigenspace is spanned by $\operatorname{sech} x$.
:::

::: proof
Let $A = \frac{d}{dx} + \tanh x$, so that $A^* = -\frac{d}{dx} + \tanh x$. Since $(\tanh x)' = \operatorname{sech}^2 x = 1 - \tanh^2 x$, a direct computation gives $A^* A = H + 1$ and $A A^* = H_0 + 1$ (with weak derivatives, for $u \in H^2$ and on $H^2 = \{ v \in H^1 : A^* v \in H^1 \}$, since $\tanh x$ is smooth with bounded derivatives). As $(\operatorname{sech} x)' = -\operatorname{sech} x \tanh x$, $A \operatorname{sech} x = 0$, so $H \operatorname{sech} x = -\operatorname{sech} x$, and $\operatorname{sech} x \in H^2$. Now let $Hu = Eu$ with $u \in H^2$. Then $Au \in H^1$ and $A^* (Au) = (H + 1) u = (E + 1) u \in H^1$, so $(Au)' = \tanh x \, Au - (E + 1) u \in H^1$ and $Au \in H^2$. Now $A A^* (Au) = (E + 1) Au$ gives $H_0 (Au) = E \, Au$. The spectrum of $H_0$ is purely absolutely continuous (@prop:spub-laplacian), so $H_0$ has no eigenvalues and $Au = 0$. Then $(u \cosh x)' = \cosh x \, Au = 0$, so $u \in \mathbb{C} \operatorname{sech} x$, and $E = -1$ since $u \ne 0$.
:::

The phase of $t$ also counts the bound states. Levinson found this count for radial problems [@levinson1949b]; on the line it reads as follows.

::: theorem thm:scat-levinson (Levinson's theorem)
Let $N$ be the number of negative eigenvalues of $H$, and let $\arg t$ be continuous on $(0, \infty)$ with $\arg t(k) \to 0$ as $k \to \infty$. If $t(k) \to 0$ as $k \to 0$, then $\arg t(0+) = \pi (N - \frac12)$; otherwise $\arg t(0+) = \pi N$.
:::

For the point interaction, $\arg t(0+)$ is $\frac\pi2$ for $\alpha < 0$ and $-\frac\pi2$ for $\alpha > 0$, and for $-2 \operatorname{sech}^2 x$, where $t(0) = -1$, it is $\pi$.

::: check chk:scat-one-dimension
1. Find $|t(1)|^2$ for the point interaction with $\alpha = 2$.
2. Check that $W(e^{ikx}, e^{-ikx}) = -2ik$.
:::
