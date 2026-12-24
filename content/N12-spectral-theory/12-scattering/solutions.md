---
title: Solutions
---

## Check yourself

::: answer chk:scat-opening
1. With $u = \operatorname{sech}^\lambda x$, $u'' = (\lambda^2 - (\lambda^2 + \lambda) \operatorname{sech}^2 x) u$, so $-u'' - \operatorname{sech}^2 x \, u = -\lambda^2 u + (\lambda^2 + \lambda - 1) \operatorname{sech}^2 x \, u$, and the last term vanishes when $\lambda^2 + \lambda = 1$.
2. At $t = 120$ the slowest part of the packet, with wave numbers near $0$, has not yet reached or left the well, and the part along the bound state, of mass $3 \cdot 10^{-9}$, stays there. With a larger box and $t = 200$ the computed value is $0.73758$ (@ex:scat-packet).
:::

::: answer chk:scat-wave-operators
1. $\langle \psi, \Omega(t) \varphi \rangle = \langle e^{-itH} \psi, e^{-itH_0} \varphi \rangle = e^{itE} \langle \psi, e^{-itH_0} \varphi \rangle$. Since $H_0 = -\Delta$ has purely absolutely continuous spectrum, $e^{-itH_0} \varphi \to 0$ weakly, so the limit $\langle \psi, \Omega_\pm \varphi \rangle$ is $0$.
2. $\Omega_+^* \Omega_+ = I$, since $\Omega_+$ is an isometry. $\Omega_+ \Omega_+^*$ is the projection onto $\operatorname{ran} \Omega_+$, which is $I$ only when $\Omega_+$ is onto, so not when $H$ has an eigenvalue.
:::

::: answer chk:scat-cook
1. No. $\int_1^\infty t^{-1/2} \, dt$ diverges, so this bound does not give @eq:scat-cook; packets with compact Fourier support away from $0$ decay faster on bounded sets, which is how one dimension is treated.
2. No: $\int_{|x| > 1} |x|^{-2} \, dx = 4\pi \int_1^\infty dr = \infty$.
:::

::: answer chk:scat-completeness
1. Yes. Then $\mathcal{H}_{ac}(H) = \mathcal{H}$, so both ranges are $\mathcal{H}$, and an isometry onto $\mathcal{H}$ is unitary.
2. $H - H_0 = V$ is a multiplication operator, which is compact only if it is $0$, so it is never of trace class.
:::

::: answer chk:scat-scattering-operator
1. $\lVert S \rVert \le \lVert \Omega_+^* \rVert \lVert \Omega_- \rVert = 1$, and $S^* = \Omega_-^* \Omega_+^{**} = \Omega_-^* \Omega_+$.
2. $S = \Omega_+^* \Omega_+ = I$.
:::

::: answer chk:scat-one-dimension
1. $|t|^2 = \frac{4k^2}{4k^2 + \alpha^2} = \frac{4}{8} = \frac12$.
2. $e^{ikx} (-ik) e^{-ikx} - ik e^{ikx} e^{-ikx} = -2ik$.
:::

::: answer chk:scat-resonances
1. $k_2^2 = 33.10 - 1.53i$, so $E_r = 33.10$ and $\Gamma = 3.06$, a peak seven times wider than the first.
2. An eigenvalue of the self-adjoint $H$ is real. At a pole $k$ with $\operatorname{Im} k < 0$ the solution $f_+ = e^{ikx}$ grows like $e^{|\operatorname{Im} k| x}$ to the right, so it is not in $L^2$.
:::

::: answer chk:scat-computing
1. $\cos^2 \kappa h + \kappa \sin \kappa h \cdot \frac{\sin \kappa h}{\kappa} = \cos^2 \kappa h + \sin^2 \kappa h = 1$, an identity of entire functions of $\kappa$, so it holds for imaginary $\kappa$ too.
2. By @eq:scat-breit-wigner, $1/|t|^2$ is close to a quadratic polynomial in $E$, so the fit is linear least squares. $|t|^2$ itself is a rational function.
:::

## Exercises

::: solution exr:scat-free
$e^{itH_0} e^{-itH_0} = I$ for every $t$, so both limits are $I$, and $S = I^* I = I$.
:::

::: solution exr:scat-delta-unitarity
$|2ik - \alpha|^2 = 4k^2 + \alpha^2$, so $|t|^2 = \frac{4k^2}{4k^2 + \alpha^2}$ and $|r|^2 = \frac{\alpha^2}{4k^2 + \alpha^2}$, which add to $1$.
:::

::: solution exr:scat-square-barrier
The matching of @ex:scat-square-well uses only $q^2 = k^2 - V$ inside, and $V_0$ enters the result through $q^2 - k^2$, squared. So with $q = \sqrt{k^2 - V_0}$, $|t|^{-2} = 1 + \frac{V_0^2 \sin^2 (2qa)}{4k^2 q^2}$. The barrier is transparent when $2qa = n\pi$, at $E = V_0 + \frac{n^2\pi^2}{4a^2}$ with $n \ge 1$. Below the barrier, $q = i\kappa$ and $\sin^2$ becomes $\sinh^2$, so $|t|^2 < 1$ there.
:::

::: solution exr:scat-gaussian
Let $a = 1 + 2it$ and $u = a^{-1/2} e^{-x^2/(2a)}$. Then $u_t = i a^{-3/2} (x^2/a - 1) e^{-x^2/(2a)}$ and $u_{xx} = a^{-3/2} (x^2/a - 1) e^{-x^2/(2a)}$, so $iu_t + u_{xx} = 0$, and $u(0) = \varphi$. By uniqueness for the Schrödinger equation (@thm:ston-stone), $u(t) = e^{-itH_0} \varphi$. Since $\operatorname{Re}(1/a) = 1/(1 + 4t^2)$, $|u|^2 = (1 + 4t^2)^{-1/2} e^{-x^2/(1 + 4t^2)}$ and $\lVert u(t) \rVert_\infty = (1 + 4t^2)^{-1/4}$. The packet spreads with the width $\sqrt{1 + 4t^2}$, and the sup norm stays below $(2|t|)^{-1/2}$ and approaches it. This is the dispersive bound $(4\pi |t|)^{-1/2} \lVert \varphi \rVert_1$ in one dimension, so that bound is sharp.
:::

::: solution exr:scat-unitary-change
$e^{itUHU^*} = U e^{itH} U^*$ by the functional calculus, so $e^{itUHU^*} e^{-itUH_0U^*} = U \Omega(t) U^*$. Since $U$ and $U^*$ are isometries, $U \Omega(t) U^* \psi$ converges if and only if $\Omega(t) U^* \psi$ does, and $U^*$ is onto.
:::

::: solution exr:scat-commutes
Let $\hat g(\lambda) = \int g(s) e^{is\lambda} \, ds$. By the functional calculus and Fubini, $\hat g(H) x = \int g(s) e^{isH} x \, ds$ as a Bochner integral, and the same for $H_0$. With part 2 of @thm:scat-intertwining, $\hat g(H) \Omega = \int g(s) \Omega e^{isH_0} \, ds = \Omega \hat g(H_0)$. The functions $\hat g$ contain the Schwartz space, which is dense in $C_0(\mathbb{R})$ in the uniform norm. Let $\mathcal{M}$ be the set of bounded Borel $f$ with $f(H) \Omega = \Omega f(H_0)$. It is a vector space. It is closed under bounded pointwise limits: if $f_n \to f$ pointwise and $\sup_n \sup_\lambda |f_n(\lambda)| < \infty$, then $f_n(H) \to f(H)$ and $f_n(H_0) \to f(H_0)$ strongly by part 3 of @prop:ston-calculus-rules, and $\Omega$ is bounded. A uniform limit is a bounded pointwise limit, so $C_0(\mathbb{R}) \subseteq \mathcal{M}$, and $1 = \lim_n e^{-\lambda^2/n}$ lies in $\mathcal{M}$. For $a < b$ the functions $\min(1, n \operatorname{dist}(\lambda, \mathbb{R} \setminus (a, b)))$ lie in $C_c(\mathbb{R})$ and increase to $\chi_{(a, b)}$, so $\chi_{(a, b)} \in \mathcal{M}$. The sets $B$ with $\chi_B \in \mathcal{M}$ form a Dynkin system: $\chi_{\mathbb{R}} = 1$, $\chi_{B^c} = 1 - \chi_B$, and for disjoint $B_k$ the partial sums of $\sum_k \chi_{B_k}$ are bounded by $1$. The open intervals and $\emptyset$ form a π-system that generates the Borel sets, so $\chi_B \in \mathcal{M}$ for every Borel $B$ by @thm:salg-pi-lambda. By linearity $\mathcal{M}$ contains the simple functions, and every bounded Borel function is a uniform limit of simple functions, so $\mathcal{M}$ contains them all. With $f = \chi_B$, $E_H(B) \Omega_\pm = \Omega_\pm E_{H_0}(B)$, and taking adjoints, $\Omega_+^* E_H(B) = E_{H_0}(B) \Omega_+^*$. So $S E_{H_0}(B) = \Omega_+^* E_H(B) \Omega_- = E_{H_0}(B) S$. Then $\mu_{Sx}(B) = \lVert S E_{H_0}(B) x \rVert^2 \le \mu_x(B)$, so $\int \lambda^2 \, d\mu_{Sx} < \infty$ when $x \in D(H_0)$.
:::

::: solution exr:scat-pole-bound
For $x < 0$, $f_+ = a e^{ikx} + b e^{-ikx}$ with $a + b = 1$ and $ik(a - b) = ik - \alpha$, so $a = \frac{2ik - \alpha}{2ik}$ and $b = \frac{\alpha}{2ik}$, for every $k \ne 0$. At $k = i|\alpha|/2$ we have $2ik = -|\alpha| = \alpha$, so $a = 0$, $b = 1$, and $f_+ = e^{-ikx} = e^{|\alpha| x/2}$ for $x < 0$ and $e^{ikx} = e^{-|\alpha| x/2}$ for $x > 0$. This is $e^{-|\alpha| |x|/2}$, in $L^2$ and in the domain of $H_\alpha$, with $H_\alpha f_+ = k^2 f_+ = -\frac{\alpha^2}{4} f_+$. For $\alpha > 0$ the pole is at $k = -i\alpha/2$, where $f_+ = e^{\alpha x/2}$ grows for $x > 0$.
:::

::: solution exr:scat-constant
$e^{it(H_0 + c)} e^{-itH_0} = e^{itc} I$, since $H_0$ and $H_0 + c$ commute. For $\varphi \ne 0$, $e^{itc} \varphi$ has no limit as $t \to \pm\infty$. In @thm:scat-cook, $\lVert V e^{-itH_0} \varphi \rVert = |c| \lVert \varphi \rVert$ is not integrable. A potential must tend to $0$ at infinity for the free and the true motion to meet.
:::

::: solution exr:scat-transport
$V$ is bounded, so $H$ is self-adjoint on $H^1(\mathbb{R})$. Along the lines on which $x - t$ is constant, $u(t, x) = e^{-i \int_{x - t}^x V} \varphi(x - t)$ satisfies $u_t + u_x = -iVu$, that is $iu_t = H u$, for $\varphi \in H^1$; and the map is unitary, so it is $e^{-itH}$. Then $(e^{itH} e^{-itH_0} \varphi)(x) = e^{i \int_x^{x + t} V} \varphi(x)$. The phase tends to $e^{i \int_x^{\pm\infty} V}$ for each $x$, and dominated convergence gives the strong limits. They are unitary, so complete, and $S = \Omega_+^* \Omega_- = e^{-i \int_x^\infty V - i \int_{-\infty}^x V} = e^{-i \int_{\mathbb{R}} V}$. The motion only shifts the phase, by the same amount for every state.
:::

::: solution exr:scat-factorization
1. $A^* = -\frac{d}{dx} + \tanh x$. Then $A^* A u = -u'' - (\tanh x)' u + \tanh^2 x \, u = -u'' + (1 - 2 \operatorname{sech}^2 x) u$ and $A A^* u = -u'' + (\tanh x)' u + \tanh^2 x \, u = -u'' + u$.
2. $H A^* = A^* A A^* - A^* = A^* (H_0 + 1) - A^* = A^* H_0$ on smooth functions. So $A^* e^{\pm ikx} = (\tanh x \mp ik) e^{\pm ikx}$ solve the equation with $V$. Normalizing at $\pm\infty$ gives $f_+ = \frac{\tanh x - ik}{1 - ik} e^{ikx}$ and $f_- = \frac{\tanh x + ik}{ik - 1} e^{-ikx}$.
3. $\overline{f_-} = \frac{\tanh x - ik}{-ik - 1} e^{ikx}$, so $f_+ = \frac{-1 - ik}{1 - ik} \overline{f_-}$ exactly. Hence $b = 0$, $r = 0$, and $t = \frac{1 - ik}{-1 - ik} = \frac{k + i}{k - i}$. $Au = 0$ means $u' = -\tanh x \, u$, so $u = c \operatorname{sech} x$, and $Hu = A^* A u - u = -u$.
:::

::: solution exr:scat-chain-rule
$e^{itA} e^{-itC} = \Omega_{AB}(t) \Omega_{BC}(t)$ with the obvious notation, and
$$ \lVert \Omega_{AB}(t) \Omega_{BC}(t) \varphi - \Omega_{AB} \Omega_{BC} \varphi \rVert \le \lVert \Omega_{BC}(t) \varphi - \Omega_{BC} \varphi \rVert + \lVert (\Omega_{AB}(t) - \Omega_{AB}) \Omega_{BC} \varphi \rVert \to 0 , $$
since $\lVert \Omega_{AB}(t) \rVert = 1$. For the second part let $\Omega' = \operatorname*{s-lim} e^{itB} e^{-itA} P_{ac}(A)$. The same estimate gives $\Omega_+(A, B) \Omega' = \operatorname*{s-lim} e^{itA} e^{-itA} P_{ac}(A) = P_{ac}(A)$, so every $\psi \in \mathcal{H}_{ac}(A)$ equals $\Omega_+(A, B) \Omega' \psi$ and lies in the range. The other inclusion is part 4 of @thm:scat-intertwining.
:::

::: solution exr:scat-cook-power
1. In one dimension $e^{-itH_0}(e^{ibx} g)(x) = e^{ibx - ib^2 t} (e^{-itH_0} g)(x - 2bt)$, as both sides solve the equation with the same initial value. With @exr:scat-gaussian for each coordinate, the modulus is $s^{-3/2} e^{-|x - a - 2bt|^2/(2s^2)}$.
2. Let $\gamma = \min(\beta, \frac54)$, so that $1 < \gamma$ and $2\gamma < 3$. Then
$$ \lVert V e^{-itH_0} \varphi_{a, b} \rVert^2 \le C^2 s^{-3} \int (1 + |x|)^{-2\gamma} e^{-|x - c|^2/s^2} \, dx \le C^2 s^{-3} \int |x|^{-2\gamma} e^{-|x|^2/s^2} \, dx , $$
with $c = a + 2bt$. The second step uses $(1 + |x|)^{-2\gamma} \le |x|^{-2\gamma} = w(x)$ and moves the Gaussian to the centre. Write $e^{-|x - c|^2/s^2} = \int_0^1 \chi_{\{e^{-|x - c|^2/s^2} > \lambda\}}(x) \, d\lambda$. For $0 < \lambda < 1$ each of these sets is the ball $B(c, \rho)$ with $\rho = s \sqrt{\ln(1/\lambda)}$, and the same formula with $c = 0$ gives the balls $B(0, \rho)$ with the same radii. Now $\int_{B(c, \rho)} w \le \int_{B(0, \rho)} w$: the sets $B(c, \rho) \setminus B(0, \rho)$ and $B(0, \rho) \setminus B(c, \rho)$ have equal measure, $w \le \rho^{-2\gamma}$ on the first and $w \ge \rho^{-2\gamma}$ on the second. Tonelli's theorem (@thm:fub-tonelli) in $x$ and $\lambda$ gives the second step. The substitution $x = sy$ gives $s^{3 - 2\gamma} \int |y|^{-2\gamma} e^{-|y|^2} \, dy$, finite since $2\gamma < 3$. So the norm is at most $C' s^{-\gamma} \le C' |2t|^{-\gamma}$.
3. If $f \perp \varphi_{a, b}$ for all $b$, the Fourier transform of $f(x) e^{-|x - a|^2/2}$ vanishes, so $f = 0$: the span $\mathcal{D}$ of the $\varphi_{a, b}$ is dense, and it lies in $H^2$. $V$ is bounded, so $H$ is self-adjoint on $D(H_0)$. By 2 and the triangle inequality, @eq:scat-cook holds on $\mathcal{D}$, and @thm:scat-cook applies.
:::

::: solution exr:scat-step-barrier
1. Continuity of $u$ and $u'$ at $x_0$ gives, with $\rho = \kappa_2/\kappa_1$ and $E_j^\pm = e^{\pm i\kappa_j x_0}$,
$$ \begin{pmatrix} A_1 \\ B_1 \end{pmatrix} = \frac12 \begin{pmatrix} (1 + \rho) E_2^+ / E_1^+ & (1 - \rho) E_2^- / E_1^+ \\ (1 - \rho) E_2^+ / E_1^- & (1 + \rho) E_2^- / E_1^- \end{pmatrix} \begin{pmatrix} A_2 \\ B_2 \end{pmatrix} . $$
2. With $(A_1, B_1) = (1, r)$, $(A_2, B_2) = (t, 0)$, $x_0 = 0$ and $\rho = \kappa/k$: $1 = \frac12 (1 + \rho) t$ and $r = \frac12 (1 - \rho) t$, so $t = \frac{2k}{k + \kappa}$ and $r = \frac{k - \kappa}{k + \kappa}$. The current $\operatorname{Im}(\bar u u')$ of $A e^{i\kappa x}$ is $\kappa |A|^2$, so the transmitted fraction is $\frac{\kappa}{k} |t|^2 = \frac{4k\kappa}{(k + \kappa)^2} = 1 - |r|^2$.
3. The product of the steps at $-a$ and at $a$ has the entry $M_{11} = e^{2ika} (\cos 2qa - \frac{i}{2} (\frac{q}{k} + \frac{k}{q}) \sin 2qa)$, with $q = \sqrt{k^2 - V_0}$. So $|t|^{-2} = |M_{11}|^2 = 1 + \frac14 (\frac{q}{k} - \frac{k}{q})^2 \sin^2 2qa = 1 + \frac{V_0^2 \sin^2 2qa}{4k^2 q^2}$.
:::

::: solution exr:scat-resonance-strength
Take square roots: $1 - \frac{2ik}{\alpha} = \pm e^{ikd}$. Put $z = kd$, $w = \frac{2}{\alpha d}$ and look for $z$ near $n\pi$, with the sign $(-1)^n$. Then $z = n\pi + \frac1i \log(1 - izw)$ with the principal logarithm, and for small $w$ the right side is a contraction near $n\pi$, so it has a unique fixed point. Expanding, $\frac1i \log(1 - izw) = -zw - \frac{i}{2} z^2 w^2 + O(w^3)$, so $z (1 + w) = n\pi - \frac{i}{2} n^2 \pi^2 w^2 + O(w^3)$, which is the formula. For $\alpha = 20$ and $d = 1$ it gives $k_1 = 2.856 - 0.049i$, $k_2 = 5.712 - 0.197i$ and $k_3 = 8.568 - 0.444i$, against $2.862 - 0.036i$, $5.755 - 0.133i$ and $8.696 - 0.266i$. The next term is of order $(n\pi w)^3$, so the expansion needs $n\pi \ll \alpha d$.
:::

::: solution exr:scat-cook1957
1. $\int e^{-2|x|} |x|^{-2} \, dx = 4\pi \int_0^\infty e^{-2r} \, dr = 2\pi$. Let $1/|x| = g + h$ with $g \in L^2$, $h \in L^r$ and $2 \le r \le 3$. On $\{|x| > 1\}$, where $1/|x| < 1$, split by $|g| \ge \frac{1}{2|x|}$ or $|h| \ge \frac{1}{2|x|}$: then $\int_{|x| > 1} |x|^{-r} \le 4 \int |g|^2 + 2^r \int |h|^r < \infty$, using $|x|^{-r} \le |x|^{-2}$ there. But $\int_{|x| > 1} |x|^{-r} = \infty$ for $r \le 3$.
2. Since $p > 2$, $\int |u|^p \le \lVert u \rVert_\infty^{p - 2} \int |u|^2$, so $\lVert u \rVert_p \le \lVert u \rVert_\infty^{1 - 2/p} \lVert u \rVert_2^{2/p}$, and $1 - \frac2p = \frac2r$. For $u = e^{-itH_0} \varphi$, @eq:scat-dispersive and unitarity give $\lVert u \rVert_p \le (4\pi |t|)^{-3/r} \lVert \varphi \rVert_1^{2/r} \lVert \varphi \rVert_2^{1 - 2/r}$. By Hölder, $\lVert V u \rVert_2 \le \lVert V \rVert_r \lVert u \rVert_p$, since $\frac12 = \frac1r + \frac1p$. So for Schwartz $\varphi$, $\lVert V e^{-itH_0} \varphi \rVert$ is at most a constant times $|t|^{-3/r}$, integrable on $|t| \ge 1$ since $3/r > 1$. $V \in L^2 + L^\infty$, so @thm:krel-kato makes $H$ self-adjoint on $H^2$, and @thm:scat-cook applies.
:::

::: solution exr:scat-enss1978
1. Replace $\psi$ by $E_H([a, b]) \psi$ with $0 < a < b$; such vectors are dense in $\mathcal{H}_c(H)$, since $0$ is not an eigenvalue. $\chi_{[-R, R]} E_H([a, b])$ is compact, so @thm:ston-rage gives $\frac1T \int_0^T \lVert \chi_{[-R, R]} e^{-itH} \psi \rVert^2 \, dt \to 0$ for each $R$, and a diagonal choice gives $t_n$ with $\lVert \chi_{[-n, n]} e^{-it_n H} \psi \rVert < \frac1n$.
2. Let $\psi_n = e^{-it_n H} \psi$, let $\eta$ cut off the Fourier transform to $a' \le |\xi| \le b'$, with $0 < a'$, up to a small error. Split the far part of $\psi_n$ into the parts with $x$ and the momentum of the same sign (outgoing) and of opposite signs (incoming). A free packet with momenta of size at least $2\pi a'$ that starts at $x > R$ and moves right stays at distance at least about $R + c|s|$ from $[-1, 1]$ at the time $s > 0$. Its tails there are of order $(R + |s|)^{-2}$, by integration by parts in the phase. So $\int_0^\infty \lVert V e^{-isH_0} \varphi^{out} \rVert \, ds \to 0$ as $R \to \infty$, and as in the proof of @thm:scat-cook, $\lVert \Omega_+ \varphi^{out} - \varphi^{out} \rVert \to 0$. The same holds for $\varphi^{in}$ and $s < 0$.
3. $\lVert \varphi^{in}_n \rVert^2 = \langle \varphi^{in}_n, \psi_n \rangle + o(1) = \langle e^{it_n H} \varphi^{in}_n, \psi \rangle + o(1)$, and by 2, $e^{it_n H} \varphi^{in}_n$ is close to $e^{it_n H_0} \varphi^{in}_n$, a packet at distance at least $c t_n$ from the origin, which tends to $0$ weakly. So $\varphi^{in}_n \to 0$, and $\psi_n$ is within $o(1)$ of $\varphi^{out}_n$, which is within $o(1)$ of $\operatorname{ran} \Omega_+$. That range is closed and invariant under $e^{-itH}$ by @thm:scat-intertwining, so the distance of $\psi$ to it equals that of $\psi_n$, which tends to $0$. Hence $\mathcal{H}_c(H) \subset \operatorname{ran} \Omega_+$: the wave operators are complete, and $H$ has no singular continuous spectrum.
:::

::: solution exr:scat-compute
With $10^5$ values of $k$ in $[1.5, 3.5]$ the fit gives, for $\alpha = 10$, $20$ and $40$, $E_r = 7.074$, $8.199$ and $8.959$, $\Gamma = 1.165$, $0.414$ and $0.1264$, and $P = 0.995$, $0.9995$ and $0.99996$. The poles $k_1 = 2.6459 - 0.1067i$, $2.8619 - 0.0360i$ and $2.9930 - 0.0106i$ give $E_r = \operatorname{Re} k_1^2 = 6.989$, $8.189$ and $8.958$, and $\Gamma = -2 \operatorname{Im} k_1^2 = 1.129$, $0.412$ and $0.126$. The error in $E_r$ falls from $0.085$ to $0.001$ as the pole approaches the real axis, as @eq:scat-breit-wigner predicts.
:::

::: solution exr:scat-lean
```lean
import Mathlib

theorem delta_unitarity (α k : ℝ) (hk : 0 < k) :
    α ^ 2 / (4 * k ^ 2 + α ^ 2) + 4 * k ^ 2 / (4 * k ^ 2 + α ^ 2) = 1 := by
  have h : 4 * k ^ 2 + α ^ 2 ≠ 0 := by positivity
  field_simp
  ring
```

`positivity` proves that the denominator is positive, from `hk`, and `field_simp` uses `h` to clear it. What is left is a polynomial identity, which `ring` closes.

The code was checked with Lean 4.36.0 and Mathlib.
:::
