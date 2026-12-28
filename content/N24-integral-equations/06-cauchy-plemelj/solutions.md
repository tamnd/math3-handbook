---
title: Solutions
---

## Check yourself

::: answer chk:plem-opening
1. For $x = 0$ the logarithm in @eq:plem-log-limits is 0. So $\Phi^+(0) = \frac12$ and $\Phi^-(0) = -\frac12$.
2. Both limits are $\Phi(x) = \frac{1}{2\pi i} \log \frac{x - 1}{x + 1}$ with the real logarithm. The point $x$ is not on the segment, and $\Phi$ is continuous there.
3. Everything is multiplied by 3, so the jump is 3. This is the density.
:::

::: answer chk:plem-hoelder
1. $|e^{i\sigma} - e^{is}| = 2 |\sin \frac{\sigma - s}{2}|$. For $|\sigma - s| \le \pi$ this lies between $\frac2\pi |\sigma - s|$ and $|\sigma - s|$, and both constants $c = \frac2\pi$ and $A = 1$ are the best ones: the first one is reached for $|\sigma - s| = \pi$, the second one in the limit $\sigma \to s$.
2. Yes, since $\big| |t - 1|^{1/2} - |\tau - 1|^{1/2} \big| \le \big| |t - 1| - |\tau - 1| \big|^{1/2} \le |t - \tau|^{1/2}$. It is in no $C^\alpha(\Gamma)$ with $\alpha > \frac12$, because for $\tau = 1$ the quotient $\frac{|\varphi(t) - \varphi(1)|}{|t - 1|^\alpha} = |t - 1|^{1/2 - \alpha}$ is not bounded.
3. At the point where the curve crosses itself, two different parameters $s \ne \sigma$ have $\gamma(s) = \gamma(\sigma)$. Then the distance is 0, but $c \, |\sigma - s| > 0$.
:::

::: answer chk:plem-principal-value
1. $\frac{\tau - t}{\tau - t} = 1$, and the integral of $d\tau$ over a closed curve is 0. So $S\varphi(t) = t$.
2. The integral changes its sign: $-\pi i$.
3. No. $\frac ab = 1 + \frac{a - b}{b} \to 1$, so $\kappa = 1$ and $\log \kappa = 0$.
:::

::: answer chk:plem-jump
1. The constant 3 is holomorphic in $D$, and $\tau^{-2}$ is holomorphic in the outside with the limit 0 at $\infty$. So $\Phi = 3$ in $D$ and $\Phi(z) = -z^{-2}$ in the outside. The difference of the limits is $3 + t^{-2} = \varphi(t)$. The sum is $3 - t^{-2}$, and this is $S\varphi$ by the same splitting.
2. $\Phi^- = 0$, so @eq:plem-jump gives $S\varphi = \varphi$.
3. The factor $\frac{|z - t|}{|\tau - z|}$ must be bounded. For the nearest point $|\tau - z| \ge |z - t|$ holds for all $\tau \in \Gamma$. For another point $t$ the distance $|z - t|$ can be much larger than the distance of $z$ from $\Gamma$, for example if $z$ comes near $t$ along a curve that touches $\Gamma$.
:::

::: answer chk:plem-involution
1. $S\varphi = \varphi$ holds for $\tau^3$ and 1, and $S\varphi = -\varphi$ holds for $\tau^{-1}$. $\operatorname{Re} \tau = \frac12 (\tau + \tau^{-1})$ satisfies neither.
2. On the unit circle yes. There $P_+$ keeps the terms with $n \ge 0$ of the Fourier series and removes the others, and the functions $e^{ins}$ are orthogonal in $L^2$. For another curve and the scalar product $\int_\Gamma \varphi \bar\psi \, ds$ it is orthogonal only if $S$ is self-adjoint, and by @exr:plem-self-adjoint this is so only on circles.
3. All three are 0. On the left the inner integral is $\int_\Gamma d\tau_1 = 0$. The value $\varphi(t, t)$ is 0. On the right the inner integral is $\operatorname{PV} \int_\Gamma \frac{d\tau}{\tau - t} = \pi i$, and $\int_\Gamma \pi i \, d\tau_1 = 0$.
:::

::: answer chk:plem-circle
1. $\sin 2s = \frac{1}{2i} (e^{2is} - e^{-2is})$, so $S\varphi = \frac{1}{2i} (e^{2is} + e^{-2is}) = -i \cos 2s$.
2. With $\gamma(s) = a + re^{is}$ the numbers $a$ and $r$ cancel in $\frac{\gamma'(\sigma)}{\gamma(\sigma) - \gamma(s)}$. So by @eq:plem-cot $w = \frac i2$.
3. Yes. In the orthogonal system $e^{ins}$ it is a multiplier with the real values 1 and $-1$.
:::

::: answer chk:plem-line
1. Put $x = 1 + x'$. By @eq:plem-i-zero with the lower sign and $\psi(x') = e^{-(1 + x')^2}$ the limit is $\operatorname{PV} \int_{-\infty}^\infty \frac{e^{-x^2}}{x - 1} \, dx - \frac{\pi i}{e}$.
2. No. $S\varphi = iH\varphi$, and $H\varphi$ is real if $\varphi$ is real. So $\varphi = iH\varphi$ is at the same time real and purely imaginary, and $\varphi = 0$.
3. The integrals must converge at infinity. For the density $\varphi = 1$, for example, $\int_0^R \frac{d\tau}{\tau - z}$ grows like $\log R$.
:::

::: answer chk:plem-arcs
1. $\varphi(0) = 0$, so $\Phi$ has a limit at 0. At 1 we have $\varphi(1) = 1$, so $\Phi(z)$ is $\frac{1}{2\pi i} \log(z - 1)$ plus a function with a limit. Its modulus grows like $\frac{1}{2\pi} \log \frac{1}{|z - 1|}$.
2. For all. The factors are $\lambda$ and $\lambda e^{-2\pi i\gamma}$, and both have the modulus $\frac{1}{2 \sin \pi\gamma}$.
3. By part 1 of @prop:plem-ends $\Phi^- = \frac12 (S\varphi - \varphi) = 0$ at the inner points. Take an inner point $t$ and a small disc around it that $\Gamma$ cuts in a left and a right part. Put $G = 0$ in the left part and on $\Gamma$, and $G = \Phi$ in the right part. Then $G$ is continuous in the disc, so by @lem:plem-glue it is holomorphic, and it is 0 on an open set. So $\Phi = 0$ in the right part. The complement of $\Gamma$ is connected, as the proof of @prop:plem-ends shows, so $\Phi = 0$ everywhere off $\Gamma$. Then $\varphi = \Phi^+ - \Phi^- = 0$ at the inner points, and by continuity at the ends.
:::

## Exercises

::: solution exr:plem-square
1. $\tau^2$ is holomorphic, so $\Phi(z) = z^2$ for $|z| < 1$ and $\Phi(z) = 0$ for $|z| > 1$. So $\Phi^+(t) = t^2$, $\Phi^-(t) = 0$ and $S\varphi(t) = t^2$.
2. On the circle $\operatorname{Re} \tau = \frac12 (\tau + \tau^{-1})$, so $\varphi(\tau) = \frac14 \tau^2 + \frac12 + \frac14 \tau^{-2}$. The first two terms are holomorphic in the disc, and the last one is holomorphic in the outside with the limit 0. So $\Phi(z) = \frac14 z^2 + \frac12$ for $|z| < 1$ and $\Phi(z) = -\frac{1}{4z^2}$ for $|z| > 1$. The limits are $\Phi^+(t) = \frac14 t^2 + \frac12$ and $\Phi^-(t) = -\frac14 t^{-2}$, and their sum is $S\varphi(t) = \frac14 t^2 + \frac12 - \frac14 t^{-2}$.
:::

::: solution exr:plem-inverse
1. Since $\frac1\tau - \frac1t = -\frac{\tau - t}{\tau t}$, the integral in @eq:plem-subtracted is
$$ \frac{1}{\pi i} \int_\Gamma \frac{-1}{\tau t} \, d\tau = -\frac{1}{\pi i t} \cdot 2\pi i \, n(\Gamma, 0) = -\frac2t . $$
So $S\varphi(t) = \frac1t - \frac2t = -\frac1t$.
2. Then $n(\Gamma, 0) = 0$ and $S\varphi = \varphi$. Both results agree with @eq:plem-pole.
:::

::: solution exr:plem-segment-value
1. The integrand is the derivative of $\frac12 \log \big( (t - x)^2 + \varepsilon^2 \big)$. So the integral is
$$ \frac12 \log \frac{(1 - x)^2 + \varepsilon^2}{(1 + x)^2 + \varepsilon^2} \to \log \frac{1 - x}{1 + x} \qquad (\varepsilon \to 0) . $$
This is the principal value. The integrand is the real part of $\frac{1}{t - x - i\varepsilon}$, that is, the mean of $\frac{1}{t - z}$ for $z = x + i\varepsilon$ and $z = x - i\varepsilon$. So the principal value is the limit of the mean of both sides.
2. $\frac{t}{t - x} = 1 + \frac{x}{t - x}$, so the value is $2 + x \log \frac{1 - x}{1 + x}$.
3. As in @eq:plem-log-principal the integral is $\log \frac{\varepsilon}{1 + x} + \log \frac{1 - x}{\varepsilon^2} = \log \frac{1 - x}{1 + x} + \log \frac1\varepsilon$. It tends to $\infty$.
:::

::: solution exr:plem-ray
1. The left side of the ray is above it. There the imaginary part tends to 0, and below it tends to $2\pi$. The real parts agree. So the jump is $-2\pi i$.
2. The left side is again above. There the imaginary part tends to $\pi$, and below to $-\pi$. So the jump is $2\pi i$.
3. Near $a$ the arc is a cut for $\log(z - a)$. If we go around $a$ from the left side to the right side, the imaginary part increases by $2\pi$, as in part 1, so $\log(z - a)$ has the jump $-2\pi i$. The function $-\frac{\varphi(a)}{2\pi i} \log(z - a)$ then has the jump $\varphi(a)$. This is the jump that $\Phi$ must have near $a$.
:::

::: solution exr:plem-small-circle
1. For small $\varepsilon$ the gap is an interval of parameters from $s - a$ to $s + b$, as in the proof of @prop:plem-principal-value. Let $p = \gamma(s - a)$, $q = \gamma(s + b)$, let $\delta_\varepsilon$ be the part of $\Gamma$ from $p$ to $q$ in the disc, and let $\Gamma'$ be the closed curve that consists of $\Gamma_\varepsilon$ and $c_\varepsilon$.

   Take $z = z_\rho(s)$ with $\rho > 0$ so small that $z$ is in the disc $|\tau - t| < \varepsilon$. No point of $\Gamma'$ is in this open disc, so $\Gamma'$ has the same index about $t$ and about $z$. The indexes of $\Gamma$ and of $\Gamma'$ about $z$ differ by the index of the closed curve that consists of $\delta_\varepsilon$ and of $c_\varepsilon$ in the reverse direction. This curve lies in the closed disc. Go from $z$ along the normal, $z_{\rho'}(s)$ with increasing $\rho'$, until we have left the disc. On this way we do not meet $\Gamma$, by @lem:plem-chord-arc. We leave the disc in the direction $i\gamma'(s)$, on the left side, while $c_\varepsilon$ is on the right side. So we do not meet $c_\varepsilon$. Outside the disc the index is 0, and so it is 0 about $z$. Hence $n(\Gamma', t) = n(\Gamma', z) = n(\Gamma, z) = 1$.
2. On $c_\varepsilon$ we have $\tau = t + \varepsilon e^{i\vartheta}$ and $\frac{d\tau}{\tau - t} = i \, d\vartheta$. Measure the angles from the direction $\gamma'(s)$. For $\varepsilon \to 0$ the direction of $p - t$ tends to the angle $\pi$ and the one of $q - t$ to $2\pi$. The arc on the right side leads from $\pi$ through $\frac{3\pi}{2}$ to $2\pi$. So the integral over $c_\varepsilon$ tends to $\pi i$. By part 1
$$ \int_{\Gamma_\varepsilon} \frac{d\tau}{\tau - t} = 2\pi i - \int_{c_\varepsilon} \frac{d\tau}{\tau - t} \to \pi i , $$
and this is $S1 = 1$.
3. At a corner of the square the arc $c_\varepsilon$ outside the square has the angle $2\pi - \frac\pi2 = \frac{3\pi}{2}$. The argument is the same, with a point $z$ inside the square on the diagonal through $t$. So the principal value is $2\pi i - \frac{3\pi i}{2} = \frac{\pi i}{2}$, as @pit:plem-corner says.
:::

::: solution exr:plem-unequal
1. Here $a = \varepsilon$ and $b = 3\varepsilon$, so $\kappa = \frac13$. By @ex:plem-real-part $S\varphi(t) = i \sin s$. So part 3 of @prop:plem-principal-value gives the limit $\pi i \cdot i \sin s + \cos s \, \log \frac13 = -\pi \sin s - \cos s \, \log 3$. For $s = 1$ this is $-3.23714$. A program that computes the integral gives $-3.23377 - 0.00108 i$ for $\varepsilon = 0.001$.
2. By @eq:plem-gap the integral of $\frac{d\tau}{\tau - t}$ is $\log \frac{\varepsilon}{\varepsilon^2} + \pi i + O(\varepsilon)$. So by @eq:plem-split-value the integral is $\varphi(t) \log \frac1\varepsilon$ plus a term with a limit. The limit exists exactly when $\varphi(t) = \cos s = 0$, that is, at $t = \pm i$.
3. The length of $\Gamma$ between the parameters $s - a$ and $s$ is $\int_{s-a}^s |\gamma'(\sigma)| \, d\sigma = |\gamma'(s)| \, a \, (1 + O(a))$, and on the other side it is $|\gamma'(s)| \, b \, (1 + O(b))$. If both are equal, then $\frac ab \to 1$. So $\kappa = 1$, and part 3 of @prop:plem-principal-value gives the principal value.
:::

::: solution exr:plem-from-jump
1. Partial fractions give $\varphi(t) = -\frac13 \Big( \frac{1}{t - \frac12} - \frac{1}{t - 2} \Big)$. The second fraction is holomorphic in the disc, and the first one in the outside. So
$$ \Phi(z) = \frac{1}{3(z - 2)} \quad (|z| < 1) , \qquad \Phi(z) = \frac{1}{3 \big( z - \frac12 \big)} \quad (|z| > 1) $$
has the jump $\varphi$ and the limit 0 at $\infty$. If $\Phi_1$ is another such function, then $\Phi - \Phi_1$ has no jump, so by @lem:plem-glue it extends to an entire function. It tends to 0 at $\infty$, so it is 0 by Liouville's theorem.
2. The difference $E$ of two such functions is entire with $|E(z)| \le B'(1 + |z|)$. Then $\frac{E(z) - E(0)}{z}$, with the value $E'(0)$ at 0, is entire and bounded, so it is constant. So all these functions are $\Phi(z) + c_0 + c_1 z$ with $c_0, c_1 \in \mathbb{C}$, where $\Phi$ is the function of part 1.
3. No. The function of part 1 is the only one, and $\Phi(0) = -\frac16$.
:::

::: solution exr:plem-double-pole
1. $\frac{1}{(x - i\varepsilon)^2}$ is the derivative of $-\frac{1}{x - i\varepsilon}$, and $\psi$ has compact support. So integration by parts gives $\int \frac{\psi(x)}{(x - i\varepsilon)^2} \, dx = \int \frac{\psi'(x)}{x - i\varepsilon} \, dx$. The function $\psi'$ is continuously differentiable with compact support. So @eq:plem-i-zero for $\psi'$ gives the limit.
2. Integrate by parts on both sides of the gap:
$$ \int_{|x| > \varepsilon} \frac{\psi(x)}{x^2} \, dx = \frac{\psi(\varepsilon) + \psi(-\varepsilon)}{\varepsilon} + \int_{|x| > \varepsilon} \frac{\psi'(x)}{x} \, dx . $$
By Taylor's formula $\psi(\varepsilon) + \psi(-\varepsilon) - 2\psi(0) = O(\varepsilon^2)$. So after we subtract $\frac{2\psi(0)}{\varepsilon}$, the limit is the principal value.
3. This $\psi$ has no compact support, but it and its derivatives decrease so fast that the proof is the same. Here $\psi'(x) = -2x e^{-x^2}$, so $\psi'(0) = 0$ and the limit is $-2 \int_{-\infty}^\infty e^{-x^2} \, dx = -2\sqrt\pi = -3.54491$. A program gives $-3.48278$ for $\varepsilon = 0.01$ and $-3.53863$ for $\varepsilon = 0.001$. The integrals of $\frac{\psi(x)}{x^2}$ in part 2 are positive, but they tend to $\infty$, and we subtract $\frac2\varepsilon$ from them. Also in part 1 the real part of $\frac{1}{(x - i\varepsilon)^2}$ is negative for $|x| < \varepsilon$. It is like $-\frac{1}{\varepsilon^2}$ there.
:::

::: solution exr:plem-transpose
1. For $\varepsilon > 0$ the function $\frac{\varphi(\tau) \psi(t)}{\tau - t}$ is bounded on the set of all $(t, \tau)$ with $|\tau - t| > \varepsilon$. By @thm:fub-fubini
$$ \int_\Gamma \psi(t) \int_{|\tau - t| > \varepsilon} \frac{\varphi(\tau)}{\tau - t} \, d\tau \, dt = -\int_\Gamma \varphi(\tau) \int_{|t - \tau| > \varepsilon} \frac{\psi(t)}{t - \tau} \, dt \, d\tau . $$
For $\varepsilon \to 0$ the inner integral on the left converges to $\pi i (S\varphi)(t)$ for each $t$. It is also bounded by a number that does not depend on $\varepsilon$ and $t$: in @eq:plem-split-value the first integral is bounded by part 4 of @prop:plem-principal-value, and the second one is at most $\lVert \varphi \rVert_\alpha \int_\Gamma |\tau - t|^{\alpha - 1} \, |d\tau|$. So by @thm:mct-dominated the left side converges to $\pi i \int_\Gamma \psi \, S\varphi \, dt$. In the same way the right side converges to $-\pi i \int_\Gamma \varphi \, S\psi \, d\tau$. This proof also holds for $\alpha = 1$.
2. Take $\psi = 1$. Since $S1 = 1$, @eq:plem-pairing is the first equation. For $\psi = \varphi$ it says that $\int_\Gamma \varphi \, S\varphi \, dt$ is equal to its negative.
:::

::: solution exr:plem-conjugate
1. In @eq:plem-circle-kernel the second term is $m$. In the first term put $\sigma = s - u$. The cotangent is odd, so
$$ \frac{1}{2\pi i} \operatorname{PV} \int_{-\pi}^\pi \varphi(e^{i\sigma}) \cot \frac{\sigma - s}{2} \, d\sigma = -\frac{1}{2\pi i} \operatorname{PV} \int_{-\pi}^\pi \varphi(e^{i(s - u)}) \cot \frac u2 \, du = i \tilde\varphi(e^{is}) . $$
All numbers in the last integral are real.
2. $C\varphi$ is holomorphic in the disc with the boundary values $\frac12 (\varphi + S\varphi)$. So $F$ has the boundary values $\varphi + S\varphi - m = \varphi + i\tilde\varphi$. And $F(0) = 2 \cdot \frac{1}{2\pi i} \int_\Gamma \frac{\varphi(\tau)}{\tau} \, d\tau - m = 2m - m = m$ is real.
3. The function $F(z) = z^n$ has the boundary values $\cos ns + i \sin ns$ and $F(0) = 0$. Part 2 gives another function $F_1$ with the real part $\cos ns$ on the circle and a real value at 0. The real part of the difference $F_1 - F$ is harmonic with the boundary values 0, so it is 0. Then $F_1 - F$ is constant and purely imaginary, and it is real at 0. So $F_1 = F$ and $\tilde\varphi = \sin ns$.

   For the second function
$$ \frac{1 + re^{is}}{1 - re^{is}} = \frac{(1 + re^{is})(1 - re^{-is})}{1 - 2r \cos s + r^2} = \frac{1 - r^2 + 2ir \sin s}{1 - 2r \cos s + r^2} . $$
   For $r = 2 - \sqrt3$ we have $1 + r^2 = 4r$ and $1 - r^2 = 2\sqrt3 \, r$. So the real part is $\frac{\sqrt3}{2 - \cos s}$, and the imaginary part is $\frac{\sin s}{2 - \cos s}$. We divide by $\sqrt3$. The function $\frac{1}{\sqrt3} \cdot \frac{1 + rz}{1 - rz}$ is holomorphic for $|z| \le 1$ and real at 0. So $\tilde\varphi(e^{is}) = \frac{\sin s}{\sqrt3 \, (2 - \cos s)}$. For $s = 1$ this is 0.33282, and a program that computes @eq:plem-conjugate-kernel gives the same.
:::

::: solution exr:plem-lorentz
1. $\frac{1}{1 + x^2} = \frac i2 \Big( \frac{1}{x + i} - \frac{1}{x - i} \Big)$. Let $F(z) = \frac{i}{2(z + i)}$. It satisfies the conditions of @cor:plem-half-plane, so $SF = F$ and $HF = -iF$ on the line. $H$ maps real functions to real functions, so $H\bar F = \overline{HF} = i\bar F$. On the line $\varphi = F + \bar F$, because $\bar F(x) = \frac{-i}{2(x - i)}$. Hence
$$ H\varphi = -iF + i\bar F = 2 \operatorname{Im} F = \operatorname{Im} \frac{i(x - i)}{x^2 + 1} = \frac{x}{1 + x^2} . $$
Here $\Phi^+ = F$ and $\Phi^- = -\bar F$.
2. With $x = \tan \vartheta$ the integrals of $\frac{1}{(1 + x^2)^2}$ and $\frac{x^2}{(1 + x^2)^2}$ are $\int_{-\pi/2}^{\pi/2} \cos^2 \vartheta \, d\vartheta$ and $\int_{-\pi/2}^{\pi/2} \sin^2 \vartheta \, d\vartheta$. Both are $\frac\pi2$. Since $H^2 = -I$, the Hilbert transform of $\frac{x}{1 + x^2}$ is $-\frac{1}{1 + x^2}$.
3. No. $\frac{x}{1 + x^2}$ is like $\frac1x$ for large $x$, and its integral over $[0, R]$ is $\frac12 \log(1 + R^2)$.
:::

::: solution exr:plem-residue-line
1. Let $\operatorname{Im} z > 0$ and $R > 2|z|$. The boundary of the half-disc $|\tau| \le R$, $\operatorname{Im} \tau \ge 0$ has the index 1 about $z$. So by @thm:cif-general-formula the integral of $\frac{F(\tau)}{\tau - z}$ along it is $2\pi i F(z)$. On the half-circle the integrand is at most $\frac BR \cdot \frac2R$ and the length is $\pi R$, so this part tends to 0 as $R \to \infty$. On the line the integrand is $O(|\tau|^{-2})$, so the integral over $[-R, R]$ converges to the one over the line. For $\operatorname{Im} z < 0$ the integrand is holomorphic on an open set that contains the half-disc, and the integral is 0 for each $R$.
2. The function $F$ on the line is continuous with $|F(x)| \le \frac{B}{1 + |x|}$, so it is in $L^2(\mathbb{R})$. The assumptions give no Hölder condition for $F$ on the line that holds uniformly for large $|x|$. So let $F_\eta(z) = F(z + i\eta)$ with $0 < \eta \le 1$. Cauchy's estimate on discs with the radius $\frac\eta2$ shows that $F_\eta'$ is bounded on the line. So $F_\eta$ satisfies @eq:plem-line-class, and by part 1 its Cauchy integral is 0 in the lower half-plane. Then $\Phi^- = 0$ in @eq:plem-line-jump gives $SF_\eta = F_\eta$, and $HF_\eta = -iF_\eta$. As $\eta \to 0$, $F_\eta \to F$ at each point of the line, with $|F_\eta(x)| \le \frac{B}{1 + |x|}$. So $F_\eta \to F$ in $L^2(\mathbb{R})$ by @thm:mct-dominated. $H$ is continuous on $L^2(\mathbb{R})$, so $HF = -iF$. This is $H(u + iv) = v - iu$, and the real and the imaginary parts give $Hu = v$ and $Hv = -u$.
3. The function $\frac{1}{(z + i)^2}$ is holomorphic for $\operatorname{Im} z > -1$, and it satisfies the bound since $|z + i| \ge \max(1, |z|)$ for $\operatorname{Im} z \ge 0$. On the line
$$ \frac{1}{(x + i)^2} = \frac{(x - i)^2}{(1 + x^2)^2} = \frac{x^2 - 1}{(1 + x^2)^2} - i \, \frac{2x}{(1 + x^2)^2} . $$
So $H$ of $\frac{x^2 - 1}{(1 + x^2)^2}$ is $-\frac{2x}{(1 + x^2)^2}$, and $H$ of $\frac{2x}{(1 + x^2)^2}$ is $\frac{x^2 - 1}{(1 + x^2)^2}$. At $x = 0.7$ these are $-0.63060$ and $-0.22972$, and a program that computes the principal values gives the same.
:::

::: solution exr:plem-not-continuous
1. For $|z| < 1$ the number $1 - z$ has a positive real part and a modulus less than 2. So $L(z) = \log \frac{4}{1 - z}$ has $\operatorname{Re} L > \log 2 > 0$ and $|\operatorname{Im} L| < \frac\pi2$. Hence the principal logarithm of $L$ is defined, and $f = \log L$ is holomorphic. At a boundary point other than 1 the same formulas define a holomorphic continuation. As $z \to 1$, $\operatorname{Re} L = \log \frac{4}{|1 - z|} \to \infty$ while $\operatorname{Im} L$ stays bounded. So $v = \arg L = \arctan \frac{\operatorname{Im} L}{\operatorname{Re} L} \to 0$, and $v$ is continuous on the closed disc with $v(1) = 0$. But $u = \log |L| \to \infty$. The growth is slow: at $z = 1 - 10^{-6}$ we have $u = 2.72$.
2. For $z = \varrho e^{is}$ with $0 \le \varrho \le 1$ and $|s| \le \frac\pi2$ the distance from 1 is at least $|\sin s| \ge \frac2\pi |s|$, and for $\frac\pi2 \le |s| \le \pi$ it is at least 1. So $|L| \le \log \frac{2\pi}{|s|} + \frac\pi2$ for $|s| \le \frac\pi2$, and
$$ |f(\varrho e^{is})| \le |v| + |\log |L|| \le \frac\pi2 + |\log \log 2| + \log \Big( 1 + \frac\pi2 + \log \frac{2\pi}{|s|} \Big) . $$
A bound of this form holds for all $s$, and its square is integrable. As $\varrho \to 1$, $f(\varrho e^{is}) \to f(e^{is})$ for $s \ne 0$, so by @thm:mct-dominated the convergence holds in $L^2(\Gamma)$. For $\varrho < 1$ the power series $f(z) = \sum_{n \ge 0} c_n z^n$ shows that $f(\varrho e^{is})$ has the Fourier coefficients $c_n \varrho^n$ for $n \ge 0$ and 0 for $n < 0$. In the limit $f$ has the coefficients $c_n$ and 0.
3. By @thm:plem-l2 and @eq:plem-circle $Sf = f$ in $L^2(\Gamma)$. The function $\bar f$ has the coefficient $\bar c_0$ for $n = 0$, and all others are for $n < 0$. So $S(\bar f - \bar c_0) = -(\bar f - \bar c_0)$ and $S\bar f = -\bar f + 2\bar c_0$. Here $c_0 = f(0) = \log \log 4$ is real. With $v = \frac{1}{2i} (f - \bar f)$
$$ Sv = \frac{1}{2i} \big( f + \bar f - 2c_0 \big) = \frac1i \big( u - f(0) \big) . $$
The function $u$ is not bounded near 1, and it is continuous elsewhere. So $Sv$ is not equal almost everywhere to a bounded function, although $v$ is continuous.
4. The function $P_+ v = \frac12 (v + Sv)$ is $\frac{1}{2i} (f - c_0)$. For $|z| < 1$ expand $\frac{1}{\tau - z}$ in a geometric series. This gives $(Cv)(z) = \sum_{n \ge 0} \hat v(n) z^n$, and $\hat v(n)$ is the coefficient of $P_+ v$ for $n \ge 0$. So $(Cv)(z) = \frac{1}{2i} (f(z) - f(0))$ in the disc. Its modulus tends to $\infty$ as $z \to 1$.
:::

::: solution exr:plem-not-lipschitz
1. $1 - e^{is} = -2i \sin \frac s2 \, e^{is/2} = r \, e^{i(s - \pi)/2}$ because $-i = e^{-i\pi/2}$. The angle $\beta = \frac{s - \pi}{2}$ lies between $-\frac\pi2$ and $\frac\pi2$, so $\log(1 - z) = \log r + i\beta$. With $\cos \beta = \sin \frac s2 = \frac r2$ and $\sin \beta = -\cos \frac s2$
$$ \begin{aligned} u &= r \, (\log r \, \cos \beta - \beta \sin \beta) = \frac{r^2}{2} \log r + \beta r \cos \frac s2 , \\ v &= r \, (\beta \cos \beta + \log r \, \sin \beta) = \frac{\beta r^2}{2} - r \log r \, \cos \frac s2 . \end{aligned} $$
2. The functions $r$, $\beta$ and $\cos \frac s2$ of $s \in [0, 2\pi]$ have bounded derivatives. The derivative of $r^2 \log r$ with respect to $r$ is $2r \log r + r$, and this is bounded for $0 < r \le 2$. So $u$ has a bounded derivative on $(0, 2\pi)$. It is continuous on $[0, 2\pi]$ with the value 0 at both ends. So $u$ is Lipschitz continuous as a function with the period $2\pi$. But $\frac{v(e^{is})}{s} = \frac{\beta r^2}{2s} - \frac rs \log r \, \cos \frac s2$ is like $\log \frac1s$ for $s \to 0+$, since $\frac rs \to 1$. It is not bounded, while $v(1) = 0$. So $v$ is not Lipschitz continuous. For $s = 0.001$, for example, $\frac us = -1.574$ and $\frac vs = 6.907$.
3. The function $f$ is continuous on the closed disc, because $w \log w \to 0$ as $w \to 0$, and it is holomorphic in the open disc. Put $F = \frac12 f$ for $|z| \le 1$ and $G(z) = -\frac12 \overline{f(1/\bar z)}$ for $|z| \ge 1$. The function $G$ is holomorphic for $|z| > 1$, since $\overline{f(\bar w)}$ has a power series in $w$. It tends to $-\frac12 \overline{f(0)} = 0$ at $\infty$. On the circle $F - G = \frac12 (f + \bar f) = u$. By the uniqueness in the proof of @thm:plem-boundary-values, $F$ and $G$ are the values of $Cu$ on both sides. So $Su = F + G = \frac12 (f - \bar f) = iv$.
4. In @eq:plem-privalov-split only the third term used $\alpha < 1$. For $\alpha = 1$ it is at most $B\delta \int_{2\delta}^{2\pi} \frac{du}{u} = B\delta \log \frac\pi\delta$. The other terms are at most $B\delta$. So $|S\varphi(t) - S\varphi(t')| \le B \, \lVert \varphi \rVert_1 \, |t - t'| \, \big( 1 + \log \frac{1}{|t - t'|} \big)$ if $|t - t'|$ is small. By part 2 the logarithm cannot be left out.
:::

::: solution exr:plem-bertrand-product
1. On the left the inner integral is $\pi i \, \varphi(\tau) (S\psi)(\tau)$, so the left side is $(\pi i)^2 S(\varphi \, S\psi)(t) = -\pi^2 S(\varphi \, S\psi)(t)$. On the right @eq:plem-fractions gives
$$ \operatorname{PV} \int_\Gamma \frac{\varphi(\tau) \psi(\tau_1)}{(\tau - t)(\tau_1 - \tau)} \, d\tau = \pi i \, \psi(\tau_1) \, \frac{(S\varphi)(t) - (S\varphi)(\tau_1)}{\tau_1 - t} . $$
The integral over $\tau_1$ is $(\pi i)^2 \big( S\varphi \, S\psi - S(\psi \, S\varphi) \big)(t)$. So @eq:plem-poincare-bertrand divided by $-\pi^2$ is $S(\varphi \, S\psi) = \varphi\psi + S\varphi \, S\psi - S(\psi \, S\varphi)$, and this is @eq:plem-tricomi.
2. Let $\Phi = C\varphi$ and $\Psi = C\psi$. By @eq:plem-products $\varphi \, S\psi + \psi \, S\varphi = 2\Phi^+ \Psi^+ - 2\Phi^- \Psi^-$. The first product is a boundary value from the inside, and the second one from the outside with the limit 0 at $\infty$. By @thm:plem-boundary-values $S$ of the sum is $2\Phi^+ \Psi^+ + 2\Phi^- \Psi^-$. On the other side
$$ \varphi\psi + S\varphi \, S\psi = (\Phi^+ - \Phi^-)(\Psi^+ - \Psi^-) + (\Phi^+ + \Phi^-)(\Psi^+ + \Psi^-) = 2\Phi^+ \Psi^+ + 2\Phi^- \Psi^- . $$
3. With $S = iH$ the left side is $i^2 H(\varphi \, H\psi + \psi \, H\varphi)$ and $S\varphi \, S\psi = -H\varphi \, H\psi$. So
$$ H(\varphi \, H\psi + \psi \, H\varphi) = H\varphi \, H\psi - \varphi\psi . $$
For $\varphi = \psi = \frac{1}{1 + x^2}$ we have $H\varphi = \frac{x}{1 + x^2}$. The left side is $H$ of $\frac{2x}{(1 + x^2)^2}$, which is $\frac{x^2 - 1}{(1 + x^2)^2}$. The right side is $\frac{x^2}{(1 + x^2)^2} - \frac{1}{(1 + x^2)^2}$. Both agree.
:::

::: solution exr:plem-double-layer
1. The curve has $D$ on its left side, so the unit tangent vector at $y$ is $i\nu(y)$ and $dy = i\nu(y) \, ds$. Hence
$$ \frac{1}{2\pi i} \cdot \frac{dy}{y - x} = \frac{\nu(y)}{2\pi (y - x)} \, ds = \frac{\overline{(y - x)} \, \nu(y)}{2\pi \, |y - x|^2} \, ds . $$
For complex numbers $p$ and $q$ the real part of $\bar p q$ is the scalar product $p \cdot q$. So the real part of the last fraction is $\frac{(y - x) \cdot \nu(y)}{2\pi |y - x|^2}$. Multiply by the real number $\varphi(y)$ and integrate: $\operatorname{Re} C\varphi(x) = -W(x)$.
2. In the parameter the kernel with $ds$ is $-\operatorname{Re} \frac{1}{2\pi i} \frac{\gamma'(\sigma)}{\gamma(\sigma) - \gamma(s)} = -\frac{1}{2\pi} \operatorname{Im} \frac{\gamma'(\sigma)}{\gamma(\sigma) - \gamma(s)} = -\frac{1}{2\pi} \operatorname{Im} w(s, \sigma)$, because the cotangent in @eq:plem-difference-kernel is real. By @prop:plem-hilbert-kernel $w$ is continuous, so the kernel is bounded. This is also a part of @lem:layr-kernel. In the integral over $|\tau - t| > \varepsilon$ the computation of part 1 holds with $x = t$. For $\varepsilon \to 0$ it gives $K\varphi = -\operatorname{Re} \frac{1}{2\pi i} \cdot \pi i S\varphi = -\frac12 \operatorname{Re} S\varphi$.
3. By @eq:plem-jump the limits of $W = -\operatorname{Re} \Phi$ are $-\frac12 \varphi - \frac12 \operatorname{Re} S\varphi = K\varphi - \frac12 \varphi$ from the inside and $K\varphi + \frac12 \varphi$ from the outside. For $\varphi = 1$ we have $K1 = -\frac12$ by part 2 (see also @lem:layr-gauss), so they are $-1$ and 0. These are the jump formulas of Chapter 5 (@eq:layr-double-jump), which hold for every continuous density. This does not contradict @exr:plem-not-continuous: for a real continuous density $\operatorname{Re} \Phi$ has limits on $\Gamma$, and only $\operatorname{Im} \Phi$ can fail to have them.
4. By @eq:plem-ellipse $\Phi^+ = \frac23 \tau$, so $W$ has the limit $-\frac23 \varphi$ from the inside. By part 3 $K\varphi = -\frac23 \varphi + \frac12 \varphi = -\frac16 \varphi$. So $\varphi$ is an eigenfunction of $K$ with the eigenvalue $-\frac16$. In @prop:layr-ellipse this is the case $n = 1$ with $q = \frac13$. A program gives $K\varphi(\gamma(1)) = -0.18010$, and $\varphi(\gamma(1)) = 1.08060$.
:::

::: solution exr:plem-self-adjoint
1. Let $\varphi, \psi \in C^\alpha(\Gamma)$ with $\alpha < 1$. Since $ds = \bar T \, dt$ and $T$ has a continuous derivative in the parameter, $\bar\psi \bar T \in C^\alpha(\Gamma)$. By @eq:plem-pairing
$$ \int_\Gamma S\varphi \; \bar\psi \, ds = \int_\Gamma S\varphi \; \bar\psi \bar T \, dt = -\int_\Gamma \varphi \, S(\bar\psi \bar T) \, dt = -\int_\Gamma \varphi \, T \, S(\bar\psi \bar T) \, ds . $$
So $S^* \psi$ is the complex conjugate of $-T \, S(\bar\psi \bar T)$. In $S(\bar\psi \bar T)$ we have $\bar\psi \bar T \, d\tau = \bar\psi \, ds$. The conjugate of $-\frac{1}{\pi i}$ is $\frac{1}{\pi i}$. This gives the formula.
2. For $\psi \in C^\alpha(\Gamma)$ the difference of both operators is
$$ (S\psi - S^* \psi)(t) = \frac{1}{\pi i} \int_\Gamma k(t, \tau) \, \psi(\tau) \, ds(\tau) , \qquad k(t, \tau) = \frac{T(\tau)}{\tau - t} - \frac{\overline{T(t)}}{\bar\tau - \bar t} . $$
Let $\sigma$ be the length from $t$ to $\tau$ along $\Gamma$, with a sign. Then $\tau - t = T(t) \sigma + O(\sigma^2)$ and $T(\tau) = T(t) + O(\sigma)$, so both fractions are $\frac1\sigma + O(1)$. Hence $k$ is bounded, and the integral converges absolutely. If $S^* = S$, then for each $\psi \in C^1(\Gamma)$ this integral is 0 for almost all $t$. For $t \ne \tau$ the function $k$ is continuous, and it is bounded, so by @thm:mct-dominated the integral is continuous in $t$ and is 0 for all $t$. For a fixed $t$ take functions $\psi$ that are 0 outside a small arc. This shows $k(t, \tau) = 0$ for all $\tau \ne t$, and since $|T(t)| = 1$, this is the claim.
3. Move and turn the plane so that $t = 0$ and $T(0) = 1$. The equation of part 2 does not change: if we turn by the angle $\vartheta$, both sides get the factor $e^{2i\vartheta}$. Now $T(\tau) = \frac{\tau}{\bar\tau} = e^{2i\beta}$ for $\tau = re^{i\beta} \ne 0$. Let $\sigma$ be the length on $\Gamma$ from 0 to $\tau$, and $0 < \sigma < \ell$, where $\ell$ is the length of $\Gamma$. Then $r > 0$, and $r$ and $\beta$ are differentiable functions of $\sigma$ for a continuous choice of $\beta$. From $T = \frac{d\tau}{d\sigma} = (r' + ir\beta') e^{i\beta}$ we get $r' + ir\beta' = e^{i\beta}$, that is, $r' = \cos \beta$ and $r\beta' = \sin \beta$. So
$$ \Big( \frac{\sin \beta}{r} \Big)' = \frac{\cos \beta \; r\beta' - \sin \beta \; r'}{r^2} = \frac{\cos \beta \sin \beta - \sin \beta \cos \beta}{r^2} = 0 . $$
4. So $\sin \beta = \kappa r$ with a constant $\kappa$. Multiply by $r$: with $\tau = x + iy$ all points of $\Gamma$ satisfy $y = \kappa (x^2 + y^2)$. If $\kappa = 0$, then $\Gamma$ lies on a line. This is impossible, because at the point with the largest $x$ the derivative $\gamma'$ would be 0. So $\Gamma$ lies on the circle with the radius $\frac{1}{2|\kappa|}$ and the center $\frac{i}{2\kappa}$. If a point of this circle were not on $\Gamma$, we could use the angle on the circle as a continuous real function on $\Gamma$. At its largest value $\gamma'$ would be 0 again. So $\Gamma$ is the whole circle.

   Conversely, let $\Gamma$ be a circle with the radius $R$. With $\gamma(s) = a + Re^{is}$ the operator $S$ in the parameter does not depend on $a$ and $R$, and $ds$ is $R$ times the length on the unit circle. So it is enough to look at the unit circle. There $S$ is unitary by @thm:plem-l2, so $S^* = S^{-1}$, and $S^2 = I$ gives $S^{-1} = S$.
:::

::: solution exr:plem-compute-near
1. By @ex:plem-one-over with $a = 0$ and $b = 3$ we have $\varphi(\tau) = -\frac{1}{3\tau} + \frac{1}{3(\tau - 3)}$. The second term is holomorphic inside $\Gamma$, and the first one outside. So $C\varphi(z) = \frac{1}{3(z - 3)}$ inside.
2. The errors are in the columns "plain" and "$\varphi(t)$" of this table.

| $d$ | $n$ | plain | $\varphi(t)$ | linear term |
| --- | --- | --- | --- | --- |
| 0.1 | 64 | $9.4 \cdot 10^{-3}$ | $5.9 \cdot 10^{-4}$ | $2.6 \cdot 10^{-5}$ |
| 0.1 | 256 | $1.5 \cdot 10^{-7}$ | $9.3 \cdot 10^{-9}$ | $4.0 \cdot 10^{-10}$ |
| 0.1 | 1024 | $< 10^{-15}$ | $< 10^{-15}$ | $< 10^{-15}$ |
| 0.01 | 64 | $0.25$ | $1.6 \cdot 10^{-3}$ | $6.8 \cdot 10^{-6}$ |
| 0.01 | 256 | $7.9 \cdot 10^{-2}$ | $5.2 \cdot 10^{-4}$ | $2.1 \cdot 10^{-6}$ |
| 0.01 | 1024 | $1.1 \cdot 10^{-3}$ | $6.9 \cdot 10^{-6}$ | $2.9 \cdot 10^{-8}$ |
| 0.001 | 64 | $0.31$ | $2.0 \cdot 10^{-4}$ | $8.3 \cdot 10^{-8}$ |
| 0.001 | 256 | $0.22$ | $1.5 \cdot 10^{-4}$ | $6.0 \cdot 10^{-8}$ |
| 0.001 | 1024 | $0.43$ | $2.8 \cdot 10^{-4}$ | $1.2 \cdot 10^{-7}$ |

3. The first two terms are a polynomial in $\tau$, so inside $\Gamma$ their Cauchy integral is $\varphi(t) + \varphi'(t)(z - t)$, with $\varphi'(t) = -\frac{2t - 3}{t^2 (t - 3)^2}$. The errors are in the last column. For $d = 0.01$ and $d = 0.001$ each subtraction makes the error smaller by a factor of about $d$. The error comes from the nodes near $t$ and is roughly the size of the density at the distance $d$ from $t$. This size is 1 for $\varphi$, about $d$ for $\varphi - \varphi(t)$ and about $d^2$ for $\varphi_2$. But this needs a density with a derivative that we can compute.
:::

::: solution exr:plem-lean
The set $|x| > \varepsilon$ does not change under $x \mapsto -x$, and $\frac{f(x)}{x}$ is odd. So for each $\varepsilon$ the integral is equal to its negative, by `integral_neg_eq_self`, and it is 0. This also holds if $\frac{f(x)}{x}$ is not integrable, because then Mathlib gives the integral the value 0.

```lean
import Mathlib.MeasureTheory.Group.Integral
import Mathlib.MeasureTheory.Integral.Bochner.Set
import Mathlib.MeasureTheory.Measure.Haar.Unique
import Mathlib.MeasureTheory.Measure.Lebesgue.Basic

open MeasureTheory Filter Topology

theorem pv_even (f : ℝ → ℝ) (hf : ∀ x, f (-x) = f x) :
    Tendsto (fun ε : ℝ => ∫ x in {x : ℝ | ε < |x|}, f x / x) (𝓝[>] 0) (𝓝 0) := by
  have h (ε : ℝ) : ∫ x in {x : ℝ | ε < |x|}, f x / x = 0 := by
    have hm : MeasurableSet {x : ℝ | ε < |x|} :=
      (isOpen_lt continuous_const continuous_abs).measurableSet
    rw [← integral_indicator hm]
    set g : ℝ → ℝ := Set.indicator {x : ℝ | ε < |x|} fun x => f x / x with hg
    have odd (x : ℝ) : g (-x) = -g x := by
      by_cases hx : ε < |x|
      · simp [hg, hx, hf, div_neg]
      · simp [hg, hx]
    have key := integral_neg_eq_self g volume
    simp only [odd, integral_neg] at key
    linarith
  simp only [h]
  exact tendsto_const_nhds
```
:::
