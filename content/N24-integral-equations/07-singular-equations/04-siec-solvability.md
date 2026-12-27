---
title: Solvability
---

For which $f$ does $A\varphi = f$ have a solution? For a matrix the answer uses the transposed matrix: $f$ must satisfy $f^{\mathsf T}\psi = 0$ for all $\psi$ with $A^{\mathsf T}\psi = 0$. Here the pairing is $\int_\Gamma \varphi\psi \, dt$, with the complex $dt$ and without a complex conjugate. For this pairing $S$ becomes $-S$ by @eq:plem-pairing.

## The transposed equation

Let $A = aI + bS + K$ be the operator @eq:siec-operator, with continuous $a$ and $b$ and a kernel $k$ with a weak singularity. The **transposed singular equation** is $A^{\mathsf T}\psi = g$ with
$$ (A^{\mathsf T}\psi)(t) = a(t) \, \psi(t) - \frac{1}{\pi i} \operatorname{PV} \int_\Gamma \frac{b(\tau) \, \psi(\tau)}{\tau - t} \, d\tau + \int_\Gamma k(\tau, t) \, \psi(\tau) \, d\tau , $$ {#eq:siec-transposed}
in short $A^{\mathsf T}\psi = a\psi - S(b\psi) + K^{\mathsf T}\psi$. The coefficient $b$ now stands inside the integral. For $\varphi, \psi \in L^2(\Gamma)$
$$ \int_\Gamma (A\varphi) \, \psi \, dt = \int_\Gamma \varphi \, (A^{\mathsf T}\psi) \, dt . $$ {#eq:siec-transpose-pairing}
For the term with $S$ this is @eq:plem-pairing with $b\psi$ in place of $\psi$, and @thm:plem-l2 gives it on $L^2(\Gamma)$. For the term with $K$ it is Fubini's theorem. The double integral converges absolutely, because $|k|$ gives a bounded operator on $L^2(\Gamma)$ by the Schur test (@prop:bop-schur).

::: theorem thm:siec-solvability (Solvability of a singular equation) {lean="none: rests on the operator S, which is not in Mathlib"}
Let $a$ and $b$ be continuous on $\Gamma$ with $a(t)^2 \ne b(t)^2$ for all $t \in \Gamma$, and let $k$ be a kernel with a weak singularity.

1. The null spaces of $A$ and of $A^{\mathsf T}$ in $L^2(\Gamma)$ have finite dimension.
2. For $f \in L^2(\Gamma)$ the equation $A\varphi = f$ has a solution in $L^2(\Gamma)$ if and only if
$$ \int_\Gamma f(t) \, \psi(t) \, dt = 0 \qquad \text{for each } \psi \in L^2(\Gamma) \text{ with } A^{\mathsf T}\psi = 0 . $$ {#eq:siec-condition}
3. $\operatorname{ind} A = \dim \ker A - \dim \ker A^{\mathsf T}$, and this number does not depend on $K$.
:::

::: proof
The range of $A$ is closed, so it is determined by its orthogonal complement. We only have to translate between the inner product and the pairing.

Let $\langle \varphi, \chi \rangle = \int_\Gamma \varphi \bar\chi \, |dt|$, and let $\theta$ be the unit tangent vector, so $dt = \theta \, |dt|$ and $|\theta| = 1$. Put $J\psi = \overline{\theta\psi}$. The map $J$ is conjugate linear, it keeps the norm, and $J^2 = I$. Moreover $\int_\Gamma \varphi\psi \, dt = \langle \varphi, J\psi \rangle$. So @eq:siec-transpose-pairing says $\langle A\varphi, J\psi \rangle = \langle \varphi, JA^{\mathsf T}\psi \rangle$ for all $\varphi$ and $\psi$. Hence
$$ A^* J = J A^{\mathsf T} , \qquad \ker A^* = J(\ker A^{\mathsf T}) . $$ {#eq:siec-adjoint}

By @thm:siec-fredholm the range $R$ of $A$ is closed and has finite codimension. A function $\chi$ is orthogonal to $R$ exactly when $\langle \varphi, A^*\chi \rangle = 0$ for all $\varphi$, that is, when $A^*\chi = 0$. So $R^\perp = \ker A^*$, and by @prop:hilb-perp-perp $R = (R^\perp)^\perp = (\ker A^*)^\perp$. With @eq:siec-adjoint, $f \in R$ if and only if $\langle f, J\psi \rangle = \int_\Gamma f\psi \, dt$ is 0 for all $\psi \in \ker A^{\mathsf T}$. This is part 2.

The null space of $A$ has finite dimension by @thm:siec-fredholm. The codimension of the closed subspace $R$ is $\dim R^\perp = \dim \ker A^* = \dim \ker A^{\mathsf T}$, since $J$ is one to one and maps linearly independent functions to linearly independent functions. This gives part 1 and the formula in part 3. The index does not depend on $K$ by @thm:siec-fredholm.
:::

For $b = 0$ and $a = 1$ this is a part of @thm:fdet-alternative. There the two dimensions are equal, because the index of $I + K$ is 0. Here they can be different. Fritz Noether published this in 1920 [@noether1920f].

::: example ex:siec-solvability (Linear coefficients again)
Let $\Gamma$ be the unit circle and $f = \sum f_n t^n \in L^2(\Gamma)$. We solve
$$ (1 + t)\varphi + (1 - t)S\varphi = f . $$ {#eq:siec-linear}
Write $\varphi = \varphi_+ + \varphi_-$ with $\varphi_+ = \sum_{n \ge 0} \varphi_n t^n$ and $\varphi_- = \sum_{n < 0} \varphi_n t^n$. By @eq:siec-split, which also holds for functions $a$ and $b$, the equation is
$$ 2\varphi_+ + 2t \, \varphi_- = f . $$
Compare the coefficients of $t^n$. The power $t^0$ appears in both terms:
$$ \varphi_n = \tfrac12 f_n \ (n \ge 1) , \qquad \varphi_0 + \varphi_{-1} = \tfrac12 f_0 , \qquad \varphi_{n-1} = \tfrac12 f_n \ (n \le -1) . $$ {#eq:siec-linear-solution}
There is a solution for each $f$, and it has one free constant. The null space is spanned by $1 - \frac1t$. The transposed equation has the null space $\{0\}$ by part 2 of the theorem. So $\operatorname{ind} A = 1$.

Now change the sign of $b$, that is, solve $(1 + t)\varphi - (1 - t)S\varphi = f$. This is $2t\varphi_+ + 2\varphi_- = f$. The left side has no term with $t^0$. So $f_0 = 0$ is necessary. If it holds, there is exactly one solution, $\varphi_n = \frac12 f_{n+1}$ for $n \ge 0$ and $\varphi_n = \frac12 f_n$ for $n < 0$. The transposed operator is $A^{\mathsf T}\psi = (1 + t)\psi + S \big( (1 - t)\psi \big)$. For $\psi = \frac1t$ we get $A^{\mathsf T}\psi = \frac1t + 1 + S \big( \frac1t - 1 \big) = 0$, and the condition @eq:siec-condition is $\int_\Gamma \frac{f(t)}{t} \, dt = 2\pi i f_0 = 0$. So $\operatorname{ind} A = -1$.
:::

The two equations have the coefficients $a + b = 2$, $a - b = 2t$ in the first case, and $2t$, $2$ in the second case. With $a + b = 2$ and $a - b = 2t^m$ the equation is $2\varphi_+ + 2t^m\varphi_- = f$. For $m \ge 0$ the powers $t^0, \ldots, t^{m-1}$ appear in both terms. So the null space has the dimension $m$, and each $f$ is allowed. For $m < 0$ the powers $t^m, \ldots, t^{-1}$ are missing, so there are $|m|$ conditions and no null space. In both cases the index is $m$. It is the number of times that $\frac{a - b}{a + b}$ goes around 0 when $t$ goes around $\Gamma$. @thm:rhpr-dominant proves this for all curves and Hölder continuous coefficients. Section 11.7 finds the same number in another way, for continuous coefficients in $L^2(\Gamma)$.

::: pitfall pit:siec-adjoint (Which complex conjugate?)
The condition @eq:siec-condition has $dt$ and no complex conjugate. With the arc length and the inner product the condition is $\int_\Gamma f \bar\chi \, |dt| = 0$ for all $\chi$ with $A^*\chi = 0$. Here $A^* = JA^{\mathsf T}J$, and on a general curve $S^*$ is not $S$ and not $-S$. If one writes $-S$ for the adjoint and also uses the inner product, the result is wrong.
:::

## How smooth are the solutions?

The solutions of the theorem are only in $L^2(\Gamma)$. For smooth data they are better. For the kernel $k$ we need more than continuity off the diagonal. We say that $k$ is a *kernel of Hölder type* with the exponents $\beta$ and $\lambda$, where $0 \le \beta < 1$ and $0 < \lambda \le 1$, if $k(t, \tau)$ is continuous for $t \ne \tau$ and satisfies both bounds @eq:plem-weak-kernel. Examples are $\log|t - \tau|$ with each $\beta > 0$ and $\lambda = 1$, and $\frac{b(t) - b(\tau)}{\tau - t}$ for $b \in C^\alpha(\Gamma)$ with $\beta = 1 - \alpha$ and $\lambda = \alpha$ (@ex:plem-commutator).

::: proposition prop:siec-regularity (Solutions are Hölder continuous) {lean="none: rests on the operator S, which is not in Mathlib"}
Let $0 < \alpha < 1$, let $a, b, f \in C^\alpha(\Gamma)$ with $a(t)^2 \ne b(t)^2$ for all $t$, and let $k$ be a kernel of Hölder type with the exponents $\beta$ and $\lambda$. Let $\varphi \in L^2(\Gamma)$ satisfy $a\varphi + bS\varphi + K\varphi = f$.

1. Then $\varphi \in C^\mu(\Gamma)$ for each $\mu \le \alpha$ with $0 < \mu < \min(\lambda, 1 - \beta)$, after a change on a set of measure 0.
2. If $K = 0$, then $\varphi \in C^\alpha(\Gamma)$.
:::

::: proof
The regularizer turns the equation into $\varphi = Bf - E\varphi$, where $E$ is an integral operator. The plan has four steps. The kernel of $E$ has a weak singularity. So $\varphi$ is bounded, and then it is Hölder continuous with a small exponent. At the end the exponent increases to the one in the proposition. In this proof $M$ is a number that does not depend on $t$, $\tau$ and $\varphi$. It may be another one at each place.

*Step 1. The equation.* By @eq:siec-ba, $\varphi = Bf - eb \big( [a, S] + [b, S]S \big)\varphi - BK\varphi$. Since $S^2 = I$, we have $[b, S]S = b - SbS = -S[b, S]$. With $B = e(aI - bS)$ this gives
$$ \varphi = Bf - E\varphi , \qquad E = eb \, [a, S] + ea K - eb \, SL , \qquad L = [b, S] + K . $$ {#eq:siec-improve}
The function $e = \frac{1}{a^2 - b^2}$ is in $C^\alpha(\Gamma)$. By the proof of @lem:siec-commutator, with $C^\alpha$ in place of Lipschitz functions, $[a, S]$ and $[b, S]$ have the kernels $\frac{a(t) - a(\tau)}{\pi i(\tau - t)}$ and $\frac{b(t) - b(\tau)}{\pi i(\tau - t)}$. These are of Hölder type with the exponents $1 - \alpha$ and $\alpha$. Put $\beta_* = \max(\beta, 1 - \alpha)$ and $\lambda_* = \min(\lambda, \alpha)$. Then $0 < \beta_* < 1$. The distances on $\Gamma$ are bounded, so $L$ has a kernel $l$ of Hölder type with the exponents $\beta_*$ and $\lambda_*$.

*Step 2. The kernel of $SL$.* We show that $SL$ is an integral operator on $L^2(\Gamma)$ with a kernel $q$ and
$$ |q(t, \tau)| \le M \, |t - \tau|^{-\beta_*} . $$ {#eq:siec-composed}
For $\varepsilon > 0$ and $t \ne \tau$ let
$$ q_\varepsilon(t, \tau) = \frac{1}{\pi i} \int_{|\tau_1 - t| > \varepsilon} \frac{l(\tau_1, \tau)}{\tau_1 - t} \, d\tau_1 . $$
Let $r = |t - \tau|$. We cut the domain at $|\tau_1 - t| = \frac r2$.

- For $|\tau_1 - t| < \frac r2$ we write $l(\tau_1, \tau) = l(t, \tau) + \big( l(\tau_1, \tau) - l(t, \tau) \big)$. The first term gives $l(t, \tau)$ times a difference of two cut integrals of $\frac{1}{\tau_1 - t}$. By part 4 of @prop:plem-principal-value this is at most $Mr^{-\beta_*}$. The second term is at most $M |\tau_1 - t|^{\lambda_*} r^{-\beta_* - \lambda_*}$. After division by $|\tau_1 - t|$ its integral over $|\tau_1 - t| < \frac r2$ is at most $M r^{\lambda_*} r^{-\beta_* - \lambda_*} = M r^{-\beta_*}$.
- For $|\tau_1 - t| \ge \frac r2$ and $|\tau_1 - \tau| < \frac r2$ the integrand is at most $\frac{2M}{r} |\tau_1 - \tau|^{-\beta_*}$, and its integral is at most $\frac Mr r^{1 - \beta_*}$.
- In the rest $|\tau_1 - t| \le |\tau_1 - \tau| + r \le 3 |\tau_1 - \tau|$, so the integrand is at most $M |\tau_1 - t|^{-1 - \beta_*}$. Its integral over $|\tau_1 - t| \ge \frac r2$ is at most $M r^{-\beta_*}$, since $\beta_* > 0$.

So $|q_\varepsilon(t, \tau)| \le M r^{-\beta_*}$ for all $\varepsilon$, and the same estimates show that $q(t, \tau) = \lim_{\varepsilon \to 0} q_\varepsilon(t, \tau)$ exists. This is @eq:siec-composed. Now let $\varphi$ be bounded. By @prop:plem-weak-kernel $L\varphi$ is Hölder continuous, so
$$ (SL\varphi)(t) = \lim_{\varepsilon \to 0} \frac{1}{\pi i} \int_{|\tau_1 - t| > \varepsilon} \frac{(L\varphi)(\tau_1)}{\tau_1 - t} \, d\tau_1 = \lim_{\varepsilon \to 0} \int_\Gamma q_\varepsilon(t, \tau) \varphi(\tau) \, d\tau = \int_\Gamma q(t, \tau) \varphi(\tau) \, d\tau . $$
The second equation is Fubini's theorem for a fixed $\varepsilon$, and the last one is dominated convergence. Both sides are bounded operators on $L^2(\Gamma)$, the right side by the Schur test. Bounded functions are dense, so the formula holds on $L^2(\Gamma)$.

*Step 3. $\varphi$ is bounded.* The functions $e$, $a$, $b$ are bounded, and $|Bf| \le M$ since $Bf \in C^\alpha(\Gamma)$ by @thm:plem-privalov. So by @eq:siec-improve and @eq:siec-composed, for almost every $t$
$$ |\varphi(t)| \le M + (R|\varphi|)(t) , \qquad (Ru)(t) = \int_\Gamma \frac{M}{|t - \tau|^{\beta_*}} \, u(\tau) \, |d\tau| . $$
The kernel of $R$ is positive. So we may put the inequality into itself. After $m$ steps $|\varphi| \le M + RM + \dots + R^{m-1}M + R^m|\varphi|$. The kernel of $R$ has a weak singularity. By @lem:fdet-regularity there is an $m$ for which $R^m$ maps $L^2(\Gamma)$ into $C(\Gamma)$. Hence $\varphi$ is bounded.

*Step 4. Hölder continuity.* By @prop:plem-weak-kernel for the bounded function $\varphi$, the functions $[a, S]\varphi$ and $[b, S]\varphi$ are in $C^\mu(\Gamma)$ for each $\mu < \alpha$, and $K\varphi \in C^\mu(\Gamma)$ for each $\mu < \min(\lambda, 1 - \beta)$. By @thm:plem-privalov the same holds for $S$ of these functions. So @eq:siec-improve gives $\varphi \in C^\mu(\Gamma)$ for each $\mu < \min(\alpha, \lambda, 1 - \beta)$. If $\alpha \geq \min(\lambda, 1 - \beta)$, this is part 1. In the other case, and for part 2, it remains to reach $\mu = \alpha$. The terms with $K$ are then in $C^\alpha(\Gamma)$. So it is enough to show:

*If $\varphi \in C^\mu(\Gamma)$ for some $0 < \mu < 1$, then $[a, S]\varphi \in C^\alpha(\Gamma)$, and the same for $b$.* Let $t, t' \in \Gamma$ and $h = |t - t'| > 0$, and consider $\int_\Gamma \frac{a(t) - a(\tau)}{\tau - t} \varphi(\tau) \, d\tau$ at $t$ and at $t'$. The parts over $|\tau - t| < 2h$ are at most $M \int_{|\tau - t| < 2h} \big( |\tau - t|^{\alpha - 1} + |\tau - t'|^{\alpha - 1} \big) |d\tau| \le M h^\alpha$. In the rest the difference of the quotients is
$$ \frac{a(t) - a(\tau)}{\tau - t} - \frac{a(t') - a(\tau)}{\tau - t'} = \frac{a(t) - a(t')}{\tau - t'} + \big( a(t) - a(\tau) \big) \frac{t - t'}{(\tau - t)(\tau - t')} . $$
There $|\tau - t'| \ge \frac12 |\tau - t|$. So the last term is at most $M h |\tau - t|^{\alpha - 2}$, and its integral over $|\tau - t| \ge 2h$ is at most $M h \cdot h^{\alpha - 1}$, since $\alpha < 1$. The first term gives
$$ \big( a(t) - a(t') \big) \int_{|\tau - t| \ge 2h} \frac{\varphi(\tau)}{\tau - t'} \, d\tau . $$
The factor is at most $M h^\alpha$. So we need a bound for the integral that does not depend on $h$. Write $\varphi(\tau) = \varphi(t') + \big( \varphi(\tau) - \varphi(t') \big)$. The difference gives at most $M \int_\Gamma |\tau - t'|^{\mu - 1} |d\tau| \le M$. The number $\varphi(t')$ is multiplied by $\int_{|\tau - t| \ge 2h} \frac{d\tau}{\tau - t'}$. If we replace $t'$ by $t$ in the denominator, the error is at most $\int_{|\tau - t| \ge 2h} \frac{2h}{|\tau - t|^2} |d\tau| \le M$, and the cut integrals of $\frac{1}{\tau - t}$ are bounded by part 4 of @prop:plem-principal-value. So the whole difference is at most $M h^\alpha$.
:::

The exponent of the solution can be smaller than the one of the data, because $K$ can be a worse operator than $S$. The proposition also holds for the transposed equation $A^{\mathsf T}\psi = g$ if $k(\tau, t)$ is of Hölder type. Indeed, $S(b\psi) = bS\psi - [b, S]\psi$, so
$$ A^{\mathsf T}\psi = a\psi - bS\psi + [b, S]\psi + K^{\mathsf T}\psi . $$ {#eq:siec-transposed-form}
This is an equation of the same form with the additional operator $[b, S]$, and the last part of the proof treats it. So for smooth data it does not matter if we look for solutions in $L^2(\Gamma)$ or in a space of Hölder functions.

::: check chk:siec-solvability
1. Let $b = 0$, $a = 1$. Write @eq:siec-condition for $\varphi + K\varphi = f$.
2. Which condition must $f$ satisfy for $2\varphi_+ + 2t^{-2}\varphi_- = f$ on the unit circle?
3. $A$ has index 2 and $\dim \ker A^{\mathsf T} = 1$. How many free constants does the general solution have, and how many conditions does $f$ satisfy?
:::
