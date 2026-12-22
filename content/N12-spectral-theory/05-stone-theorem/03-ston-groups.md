---
title: Unitary groups
---

The proofs of this chapter integrate vector-valued functions. If $g : [a, b] \to \mathcal{H}$ is continuous, its Riemann sums converge in norm, as for scalar functions, since $g$ is uniformly continuous. The limit $\int_a^b g(t) \, dt$ satisfies $\langle y, \int_a^b g \, dt \rangle = \int_a^b \langle y, g(t) \rangle \, dt$ for every $y$, $\lVert \int_a^b g \, dt \rVert \le \int_a^b \lVert g(t) \rVert \, dt$, and $\frac1h \int_t^{t + h} g \, ds \to g(t)$ as $h \to 0$. A bounded operator passes through the integral, since it passes through the Riemann sums. On $[0, \infty)$ the integral is the norm limit of $\int_0^T$ as $T \to \infty$, which exists when $\int_0^\infty \lVert g(t) \rVert \, dt < \infty$.

::: definition def:ston-unitary-group (Strongly continuous unitary group)
A **strongly continuous unitary group**, or **one-parameter unitary group**, on $\mathcal{H}$ is a map $t \mapsto U(t)$ from $\mathbb{R}$ to the unitary operators on $\mathcal{H}$ with $U(0) = I$, $U(s + t) = U(s) U(t)$ for all real $s$ and $t$, and $t \mapsto U(t) x$ continuous for every $x \in \mathcal{H}$.
:::

Then $U(-t) = U(t)^{-1} = U(t)^*$, and continuity at $t = 0$ is enough, since $\lVert U(t + h) x - U(t) x \rVert = \lVert U(t) (U(h) x - x) \rVert = \lVert U(h) x - x \rVert$. The groups $e^{-itH}$ of @eq:ston-free-groups are of this kind. Continuity in the operator norm is much rarer: for $e^{-itH}$ it fails, since $\lVert e^{-itH} - I \rVert = \sup_\xi |e^{-4\pi^2 i t |\xi|^2} - 1| = 2$ for every $t \ne 0$.

::: definition def:ston-generator (The generator)
The **generator of a unitary group** $U$ is the operator $A$ with
$$ D(A) = \Big\{ x \in \mathcal{H} : \lim_{t \to 0} \frac{U(t) x - x}{t} \text{ exists} \Big\} , \qquad i A x = \lim_{t \to 0} \frac{U(t) x - x}{t} . $$ {#eq:ston-generator}
:::

The factor $i$ is chosen so that $U(t) = e^{itA}$ with $A$ self-adjoint, as the next result shows. By @ex:ston-free-gaussian and the computation after it, the generator of $t \mapsto e^{-itH}$ extends $-H$.

::: proposition prop:ston-exp (The exponential of a self-adjoint operator)
Let $A$ be self-adjoint and $U(t) = e^{itA}$, the function $e^{it\lambda}$ of $A$.

1. $U$ is a strongly continuous unitary group.
2. $x \in D(A)$ if and only if $(U(t) x - x)/t$ has a limit as $t \to 0$, and the limit is $i A x$. So the generator of $U$ is $A$.
3. $U(t) D(A) = D(A)$ and $A U(t) x = U(t) A x$ for $x \in D(A)$. For such $x$, $t \mapsto U(t) x$ is differentiable, with derivative $i A U(t) x$.
:::

::: proof
Let $f_t(\lambda) = e^{it\lambda}$. *Part 1.* Since $|f_t| = 1$, $U(t)$ is bounded with norm $1$ by part 1 of @prop:ston-calculus-rules. By @prop:spub-integral, $U(t)^* = \overline{f_t}(A) = f_{-t}(A) = U(-t)$, and $U(s) U(t) = (f_s f_t)(A) = U(s + t)$, with equality since $f_t$ is bounded. So $U(t)^* U(t) = U(t) U(t)^* = U(0) = I$, and $U(t)$ is unitary. As $t \to 0$, $f_t \to 1$ pointwise with $|f_t| \le 1$, so $U(t) x \to x$ by part 3 of @prop:ston-calculus-rules.

*Part 2.* Let $B$ be the generator. Let $x \in D(A)$ and $g_t(\lambda) = (e^{it\lambda} - 1)/t$ for $t \ne 0$. Then $g_t(A) = (U(t) - I)/t$, by the rule $f(A) + c = (f + c)(A)$ of @prop:spub-integral. Since $|e^{i\theta} - 1| \le |\theta|$, $|g_t(\lambda)| \le |\lambda|$, and $g_t(\lambda) \to i\lambda$. The function $F(\lambda) = |\lambda|$ has $D(F(A)) = D(A)$, since both are the $x$ with $\int \lambda^2 \, d\mu_x < \infty$. So part 3 of @prop:ston-calculus-rules gives $g_t(A) x \to i A x$. Hence $x \in D(B)$ and $B x = A x$, that is, $A \subset B$.

Now $B$ is symmetric. For $x, z \in D(B)$,
$$ \langle i B x, z \rangle = \lim_{t \to 0} \Big\langle \frac{U(t) x - x}{t}, z \Big\rangle = \lim_{t \to 0} \Big\langle x, \frac{U(-t) z - z}{t} \Big\rangle = \langle x, -i B z \rangle , $$
since $U(t)^* = U(-t)$, and $(U(-t) z - z)/t \to -iBz$. The inner product is linear in the second slot, so the two ends are $-i \langle B x, z \rangle$ and $-i \langle x, B z \rangle$. A symmetric operator lies in its adjoint, and taking adjoints reverses inclusions, so $A \subset B \subset B^* \subset A^* = A$. Hence $B = A$.

*Part 3.* By part 3 of @prop:spub-integral, with the bounded function $f_t$, $A U(t) = (\lambda f_t)(A)$, and $D((\lambda f_t)(A)) = D(A)$ since $|\lambda f_t(\lambda)| = |\lambda|$. So $U(t) x \in D(A)$ exactly when $x \in D(A)$, and $A U(t) x = (\lambda f_t)(A) x = U(t) A x$ for $x \in D(A)$, by the inclusion $U(t) A \subset (f_t \lambda)(A)$. Finally $(U(t + h) x - U(t) x)/h = U(t) (U(h) x - x)/h \to U(t) i A x = i A U(t) x$.
:::

So for $x \in D(A)$ the orbit $u(t) = e^{itA} x$ solves $u' = i A u$ with $u(0) = x$. With $A = -H$ this is $u' = -iHu = i \Delta u$, the free Schrödinger equation of @thm:fpde-schrodinger. @exr:ston-exp-multiplication gives a second proof of the proposition through the multiplication form.

::: example ex:ston-translations (Translations on the line)
Let $(T(s) u)(x) = u(x + s)$ on $L^2(\mathbb{R})$. The transform of $T(s) u$ is $e^{2\pi i s \xi} \hat u(\xi)$. Let $P = -i \, d/dx$ on $H^1(\mathbb{R})$. By @ex:spub-momentum, $P$ is self-adjoint and $f(P) = \mathcal{F}^{-1} M_{f(2\pi\xi)} \mathcal{F}$, so $e^{isP}$ is the multiplier $e^{2\pi i s \xi}$, which is $T(s)$. By @prop:ston-exp, the translations form a strongly continuous unitary group with generator $P$: the quotients $(T(t) u - u)/t$ converge in $L^2$ exactly when $u \in H^1(\mathbb{R})$, and the limit is $i P u = u'$.

For $u = \chi_{[0, 1]}$ the quotients diverge. For $0 < |t| \le 1$, $T(t) u - u$ is $\pm 1$ on a set of measure $2|t|$ and $0$ elsewhere, so
$$ \Big\lVert \frac{T(t) u - u}{t} \Big\rVert = \Big( \frac{2}{|t|} \Big)^{1/2} \to \infty . $$
@fig:ston-generator shows both cases: for the Gaussian $e^{-\pi x^2}$ the quotients approach $u'$, and their norms approach $\lVert u' \rVert = (\pi / \sqrt 2)^{1/2}$.
:::

::: figure fig:ston-generator {fig=n12-ston-generator width=0.95}
(a) The quotients $(T(t) u - u)/t$ for $u = e^{-\pi x^2}$ at $t = 0.5$, $0.2$ and $0.05$, and the derivative $u'$ (dashed). (b) The norms $\lVert (T(t) u - u)/t \rVert$ against $t$: for the Gaussian they tend to $\lVert u' \rVert \approx 1.49$, for $\chi_{[0, 1]}$ they grow like $(2/t)^{1/2}$.
:::

::: example ex:ston-rotations (Rotations of the circle)
Let $\mathbb{T} = \mathbb{R} / 2\pi\mathbb{Z}$, with $L^2(\mathbb{T})$ for the measure $d\theta / 2\pi$, and $(R(s) f)(\theta) = f(\theta + s)$. The map $(V g)(\theta) = g(\theta / 2\pi)$ is unitary from $L^2(0, 1)$ onto $L^2(\mathbb{T})$, and it carries $e^{2\pi i k x}$ to $e_k(\theta) = e^{ik\theta}$ and $-i \, d/dx$ to $2\pi \cdot (-i \, d/d\theta)$. So by @ex:spub-periodic, the operator $A = -i \, d/d\theta$ on the periodic functions in $H^1$ is self-adjoint, the $e_k$ for $k \in \mathbb{Z}$ form an orthonormal basis of eigenvectors with $A e_k = k e_k$, and $\sigma(A) = \mathbb{Z}$. The projection-valued measure of $A$ is $E(\Omega) = \sum_{k \in \Omega} \langle e_k, \cdot \rangle e_k$, so
$$ e^{isA} f = \sum_{k \in \mathbb{Z}} e^{iks} \langle e_k, f \rangle e_k . $$
This agrees with $R(s)$ on each $e_k$, and both operators are bounded, so $R(s) = e^{isA}$. The rotation group has generator $-i \, d/d\theta$ with spectrum $\mathbb{Z}$, and $R(2\pi) = I$ because $e^{2\pi i k} = 1$ for every $k$. @fig:ston-group draws the orbit of $f = e_1 + \frac i2 e_2$ through the real parts of its two coefficients, $(\cos s, -\frac12 \sin 2s)$, a closed curve of period $2\pi$.
:::

::: figure fig:ston-group {fig=n12-ston-group width=0.95}
(a) The orbit of $f = e_1 + \frac i2 e_2$ under the rotations, drawn as $(\operatorname{Re} \langle e_1, R(s) f \rangle, \operatorname{Re} \langle e_2, R(s) f \rangle) = (\cos s, -\frac12 \sin 2s)$ for $0 \le s \le 2\pi$, with the points $s = 0, \frac\pi2, \pi, \frac{3\pi}2$. (b) The functions $\operatorname{Re} R(s) f$ on $[0, 2\pi]$ for $s = 0$, $\frac\pi3$ and $\frac{2\pi}3$, which are shifted copies of one curve.
:::

The same argument shows that a group $e^{itA}$ has period $2\pi$ exactly when $\sigma(A) \subset \mathbb{Z}$, and @exr:ston-oscillator-period applies this to the oscillator.

::: check chk:ston-groups
1. Let $A$ be self-adjoint and $A x = \lambda x$. Show that $e^{itA} x = e^{it\lambda} x$.
2. Find the generator of $U(t) = e^{iat} I$ for a real number $a$, and its domain.
:::
