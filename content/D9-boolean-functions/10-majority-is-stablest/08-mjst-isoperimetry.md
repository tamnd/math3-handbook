---
title: From noise to surface
---

Let $\rho$ tend to $1$ in Borell's theorem. Then $G$ and $G'$ are close, so one of them can lie in a set $A$ and the other outside it only near the boundary of $A$. So Borell's theorem should bound the boundary from below. This section proves such a bound and ends the book.

Let $A \subseteq \mathbb{R}^n$ be measurable, and let $d(x, A)$ be the infimum of $\lvert x - y \rvert$ over $y \in A$. For $t > 0$ let $A_t = \{ x : d(x, A) < t \}$. This open set contains $A$, and $A_c \subseteq A_t$ for $c \le t$. The *Gaussian boundary measure* of $A$ is
$$ \gamma_n^+(A) = \liminf_{t \to 0^+} \frac{\gamma_n(A_t) - \gamma_n(A)}{t} \in [0, \infty] . $$ {#eq:mjst-boundary}
It can be infinite: the rationals $A = \mathbb{Q}$ have $\gamma_1(A) = 0$ and $A_t = \mathbb{R}$. So it changes when $A$ changes on a null set; O'Donnell compares it with other definitions [@odonnell2014, Section 11.4].

For the halfspace $H = \{ \langle w, x \rangle \le s \}$ with a unit vector $w$, the distance to $H$ is $\max(0, \langle w, x \rangle - s)$, so $H_t = \{ \langle w, x \rangle < s + t \}$. By part 1 of @prop:mjst-lambda, $\gamma_n(H) = \Phi(s)$ and $\gamma_n(H_t) = \Phi(s + t)$. So
$$ \gamma_n^+(H) = \lim_{t \to 0^+} \frac{\Phi(s + t) - \Phi(s)}{t} = \varphi(s) = I(\gamma_n(H)) , $$ {#eq:mjst-halfspace-boundary}
with $I(a) = \varphi(\Phi^{-1}(a))$ for $0 < a < 1$ and $I(0) = I(1) = 0$. The step from noise to surface is a bound for a smooth function along a quarter circle.

::: lemma lem:mjst-path (Change along a rotation) {lean="none: planned for Math3/D9/Ch10Stablest.lean, which is not written yet"}
Let $u \colon \mathbb{R}^n \to \mathbb{R}$ have continuous partial derivatives. Let $X$ and $X'$ be independent with the law $\gamma_n$, and let $Z(\tau) = X \cos \tau + X' \sin \tau$. Then for $\theta \ge 0$,
$$ \mathbb{E}\lvert u(Z(\theta)) - u(X) \rvert \le \theta \sqrt{2/\pi} \; \mathbb{E}\lvert \nabla u(X) \rvert . $$ {#eq:mjst-path}
:::

::: proof
Fix $X$ and $X'$. By the chain rule (@thm:chain-rule-rn), $g(\tau) = u(Z(\tau))$ has the continuous derivative $\langle \nabla u(Z(\tau)), Z'(\tau) \rangle$ with $Z'(\tau) = -X \sin \tau + X' \cos \tau$. So $\lvert g(\theta) - g(0) \rvert \le \int_0^\theta \lvert g'(\tau) \rvert \, d\tau$. Take means and use Tonelli's theorem (@thm:fub-tonelli):
$$ \mathbb{E}\lvert u(Z(\theta)) - u(X) \rvert \le \int_0^\theta \mathbb{E}\big\lvert \langle \nabla u(Z(\tau)), Z'(\tau) \rangle \big\rvert \, d\tau . $$
For each $i$, the pair $(Z_i(\tau), Z'_i(\tau))$ is the image of $(X_i, X'_i)$ under a rotation. A rotation keeps Lebesgue measure (@prop:cvar-rotation) and the density $(2\pi)^{-1} e^{-(x^2 + y^2)/2}$. So $(Z(\tau), Z'(\tau))$ has the law of $(X, X')$, and the mean under the integral is $\mathbb{E}\lvert \langle \nabla u(X), X' \rangle \rvert$ for each $\tau$. For fixed $X = x$, the variable $\langle \nabla u(x), X' \rangle$ is normal with mean $0$ and variance $\lvert \nabla u(x) \rvert^2$. Its absolute value has the mean $\lvert \nabla u(x) \rvert \sqrt{2/\pi}$, since $2 \int_0^\infty x \varphi(x) \, dx = 2\varphi(0)$. Tonelli's theorem gives @eq:mjst-path.
:::

::: corollary cor:mjst-isoperimetry (Gaussian isoperimetry) {lean="none: planned for Math3/D9/Ch10Stablest.lean, which is not written yet"}
Let $A \subseteq \mathbb{R}^n$ be measurable with $\gamma_n(A) = a$. Then $\gamma_n^+(A) \ge I(a)$, where the left side may be $\infty$. Each halfspace of measure $a$ has $\gamma_n^+ = I(a)$.
:::

::: proof
The last claim is @eq:mjst-halfspace-boundary. If $a$ is $0$ or $1$, then $I(a) = 0 \le \gamma_n^+(A)$, since $A \subseteq A_t$. If $\gamma_n^+(A) = \infty$, there is nothing to prove. So let $0 < a < 1$, $s = \Phi^{-1}(a)$, $\sigma = \gamma_n^+(A) < \infty$ and $m(t) = \gamma_n(A_t) - a$. Let $X$, $X'$ and $Z(\tau)$ be as in @lem:mjst-path, and let $0 < t < 1$ and $0 < \theta \le \pi/2$.

*Step 1: a smooth function with a thin slope.* Let $0 < b < c < t$. Let $h(x) = \psi(d(x, A))$, where $\psi = 1$ on $[0, b]$, $\psi(r) = (c - r)/(c - b)$ on $[b, c]$ and $\psi = 0$ on $[c, \infty)$. The distance $d(\cdot, A)$ is $1$-Lipschitz by the triangle inequality. So $h$ is $1/(c - b)$-Lipschitz, $h = 1$ on $A$, and $h = 0$ off $A_c$. Let $k$ be a mollifier (@def:lsp-mollifier), let $0 < \delta < \min(b, t - c)$, and let $u(x) = \int h(y) \, k_\delta(x - y) \, dy$. The derivatives of $k_\delta$ are continuous and vanish off a ball. So we may differentiate under the integral (@thm:mct-parameter-derivative), and $u$ has continuous partial derivatives by @thm:mct-dominated.

Since $u(x) = \int h(x - y) k_\delta(y) \, dy$ is a mean of translates of $h$, it is $1/(c - b)$-Lipschitz, so $\lvert \nabla u \rvert \le 1/(c - b)$. Also $\lvert u - h \rvert \le \delta/(c - b)$. If $d(x, A) < b - \delta$, then $h = 1$ on the ball of radius $\delta$ round each point near $x$, so $u = 1$ near $x$ and $\nabla u(x) = 0$. In the same way $\nabla u(x) = 0$ if $d(x, A) > c + \delta$. Otherwise $0 < b - \delta \le d(x, A) \le c + \delta < t$, so $x \in A_t \setminus A$. Hence $\mathbb{E}\lvert \nabla u(X) \rvert \le m(t)/(c - b)$.

*Step 2: the path.* By @lem:mjst-path and $\lvert u - h \rvert \le \delta/(c - b)$,
$$ \mathbb{E}\lvert h(Z(\theta)) - h(X) \rvert \le \frac{\theta \sqrt{2/\pi} \, m(t) + 2\delta}{c - b} . $$
Here $h$ does not depend on $\delta$, so we may let $\delta \to 0$ and drop the term $2\delta$.

*Step 3: the layer.* If $X \in A$ and $Z(\theta) \notin A$, then either $d(Z(\theta), A) \ge c$, so that $h(X) - h(Z(\theta)) = 1$, or $Z(\theta) \in A_c \setminus A$. So
$$ \Pr[X \in A, \ Z(\theta) \notin A] \le \mathbb{E}\big[ (h(X) - h(Z(\theta)))^+ \big] + m(c) . $$
Both $X$ and $Z(\theta)$ have the law $\gamma_n$, so $\mathbb{E}[h(X) - h(Z(\theta))] = 0$. Since $y^+ = (\lvert y \rvert + y)/2$, the first term is half the mean in Step 2. Now use $m(c) \le m(t)$, and let $b \to 0$ and $c \to t$:
$$ \Pr[X \in A, \ Z(\theta) \notin A] \le m(t) \Big( \frac{\theta}{\sqrt{2\pi} \, t} + 1 \Big) . $$ {#eq:mjst-layer}

*Step 4: Borell's theorem.* Let $\rho = \cos \theta \in [0, 1)$. Then $Z(\theta) = \rho X + \sqrt{1 - \rho^2} \, X'$, so $(X, Z(\theta))$ is a $\rho$-correlated pair. Part 1 of @cor:mjst-borell-stability gives $\Pr[X \in A, Z(\theta) \in A] \le \Lambda_\rho(a, a)$, so the left side of @eq:mjst-layer is at least $a - \Lambda_\rho(a, a)$. To compute it, recall that $\Lambda_r(a, a) \to a$ as $r \to 1$ (@exr:mjst-lambda-ends). By part 4 of @prop:mjst-lambda and the density of @def:bivariate-normal at $(s, s)$,
$$ a - \Lambda_{\cos \theta}(a, a) = \int_{\cos \theta}^1 \frac{e^{-s^2/(1 + r)}}{2\pi \sqrt{1 - r^2}} \, dr = \frac{1}{2\pi} \int_0^\theta e^{-s^2/(1 + \cos v)} \, dv , $$
with $r = \cos v$. The integrand decreases in $v$ on $[0, \frac{\pi}{2}]$, so $a - \Lambda_{\cos \theta}(a, a) \ge \theta e^{-s^2/(1 + \cos \theta)}/(2\pi)$.

*Step 5: the limit.* Join Step 4 with @eq:mjst-layer and multiply by $\sqrt{2\pi}/\theta$. Then put $\theta = \sqrt{t}$, which is at most $\pi/2$:
$$ \frac{1}{\sqrt{2\pi}} \, e^{-s^2/(1 + \cos \sqrt{t})} \le \frac{m(t)}{t} \big( 1 + \sqrt{2\pi t} \big) \qquad (0 < t < 1) . $$ {#eq:mjst-isoperimetry-t}
Take $t_k \to 0$ with $m(t_k)/t_k \to \sigma$. The left side tends to $\varphi(s)$ and the last factor to $1$, so $\varphi(s) \le \sigma$.
:::

In the plane, the disc $D = \{ \lvert x \rvert \le R \}$ has $\gamma_2(D) = 1 - e^{-R^2/2}$, by polar coordinates (@thm:polar-integral). So $(\gamma_2(D_t) - \gamma_2(D))/t \to R e^{-R^2/2}$. @fig:mjst-boundary compares it with a halfspace of the same measure $0.3$. The layer of the disc lies where the density is large, and it has the larger measure.

::: figure fig:mjst-boundary {fig=d9-mjst-boundary width=0.9 panels=2}
(a) The halfspace $H = \{ x_1 \le -0.524 \}$ of Gaussian measure $0.3$, and the strip $H_t \setminus H$ for $t = 0.3$, of measure $0.111$. (b) The disc $D$ of radius $0.845$ and the same measure, and its ring $D_t \setminus D$, of measure $0.181$. The dotted circles have the radii $1$ and $2$. The boundary measures are $\varphi(-0.524) = 0.348$ and $0.845 \, e^{-0.357} = 0.591$.
:::

O'Donnell derives the inequality in the same way, for the surface area in his sense [@odonnell2014, Section 11.4]. The notes give its history.

::: check chk:mjst-isoperimetry

Let $D$ be the disc in the plane round $0$ with $\gamma_2(D) = \frac{1}{2}$. Find its radius and $\gamma_2^+(D)$, and compare $\gamma_2^+(D)$ with the bound of @cor:mjst-isoperimetry.
:::

## What is known

Section 10.7 assumed the unique games conjecture. A weaker statement is a theorem. An instance of *2-to-2 games* over $\mathbb{F}_2^\ell$ is a list of equations $x_i + x_j \in \{ c_{ij}, c'_{ij} \}$, with unknowns $x_i$ and constants $c_{ij} \ne c'_{ij}$ in $\mathbb{F}_2^\ell$. Its value is the largest fraction of the equations that one assignment satisfies. An $(\alpha, \beta)$-approximation outputs, on each instance of value at least $\beta$, an assignment that satisfies at least the fraction $\alpha$.

::: theorem thm:mjst-two-to-two (The theorem on 2-to-2 games) {lean="none: planned for Math3/D9/Ch10Stablest.lean, which is not written yet"}
For every $\varepsilon > 0$ there is an $\ell$ such that $(\varepsilon, 1 - \varepsilon)$-approximating 2-to-2 games over $\mathbb{F}_2^\ell$ is NP-hard.
:::

This theorem is stated, not proved here. Khot, Minzer and Safra completed its proof, after joint work with Dinur and Kindler [@khotminzersafra2023]. Its last step is a theorem on the expansion of sets in the Grassmann graph. We follow the survey of Khot [@khot2019]. Its good instances have the value $1 - \varepsilon$, not $1$. Split each equation into the two constraints $x_i + x_j = c_{ij}$ and $x_i + x_j = c'_{ij}$ of unique games with $2^\ell$ labels. An assignment satisfies one of the two, and never both, exactly when it satisfies the old equation. So $(\frac{\varepsilon}{2}, \frac{1}{2} - \frac{\varepsilon}{2})$-approximating unique games is NP-hard, and the conjecture asks for $1 - \delta$ in place of $\frac{1}{2} - \delta$.

The invariance principle of Mossel, O'Donnell and Oleszkiewicz holds on many product probability spaces, not only on the cube [@mosselodonnelloleszkiewicz2010]. Mossel and Neeman proved that a set almost as stable as a halfspace is close to one [@mosselneeman2015]. De, Mossel and Neeman proved Borell's theorem and majority is stablest by induction on the cube, and they do not use the invariance principle [@demosselneeman2013]. O'Donnell remarks that some aspects of the older proof remain in the second case [@odonnell2014, Section 11.4].

## Where to go

This chapter ends the book. Three volumes go on from here. P8 High-Dimensional Probability states, without proof, the isoperimetric inequality of Gaussian space in the form $\gamma_n(A_t) \ge \Phi(\Phi^{-1}(a) + t)$ for all $t > 0$, which is stronger than the limit of this section. It proves the concentration of Lipschitz functions of a Gaussian vector by the rotation of two independent copies, the idea of @lem:mjst-path. D24 Circuit and Proof Complexity and D25 Probabilistically Checkable Proofs have no chapters yet on the day of writing. The page on where to go next says what D24 and D25 take from this book.

The book began with functions on the cube and their Walsh expansions. It ends with a theorem on the cube that this book proves through Gaussian space, and whose consequences are about votes, cuts and surfaces. The question of @sec:mjst-opening has its answer. No balanced rule is more stable than the majority in the limit, up to an error that tends to $0$ with the largest influence.
