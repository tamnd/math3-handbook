---
title: Functions of a self-adjoint operator
---

Let $A$ be self-adjoint with projection-valued measure $E$ and spectral measures $\mu_x$. Chapter 4 defines $f(A) = \int f \, dE$ for every Borel $f$ (@def:spub-functional-calculus) and proves the algebraic rules: $f(A)$ is closed and normal with $f(A)^* = \overline f(A)$; $f(A) + g(A) \subset (f + g)(A)$ and $f(A) g(A) \subset (f g)(A)$, with equality in the second when $g$ is bounded; and $f(A) + c = (f + c)(A)$ for constants (@prop:spub-integral). The rules for bounded functions are those of @thm:spbd-borel-calculus. This section adds what the later chapters need: when $f(A)$ is bounded, how functions compose, and how $f(A)$ behaves under limits. A set $N$ with $E(N) = 0$ is called $E$-null, and $f$ is $E$-essentially bounded if $|f| \le C$ off an $E$-null set; the least such $C$ is $\lVert f \rVert_{E, \infty}$. Since $E(\mathbb{R} \setminus \sigma(A)) = 0$ by @prop:spub-spectrum-support, $\lVert f \rVert_{E, \infty} \le \sup_{\sigma(A)} |f|$.

::: proposition prop:ston-calculus-rules (Rules of the calculus)
Let $f$, $g$ and $f_n$ be Borel functions on $\mathbb{R}$.

1. $f(A)$ is bounded if and only if $f$ is $E$-essentially bounded. Then $D(f(A)) = \mathcal{H}$ and $\lVert f(A) \rVert = \lVert f \rVert_{E, \infty}$.
2. If $f$ is real, then $f(A)$ is self-adjoint, its projection-valued measure is $\Omega \mapsto E(f^{-1}(\Omega))$, and $g(f(A)) = (g \circ f)(A)$.
3. If $f_n \to f$ pointwise and $|f_n| \le F$ for a Borel function $F$, then $f_n(A) x \to f(A) x$ for every $x \in D(F(A))$. In particular, bounded pointwise limits give strong limits: if $\sup_n \sup_\lambda |f_n(\lambda)| < \infty$, then $f_n(A) \to f(A)$ strongly.
:::

::: proof
*Part 1.* If $|f| \le C$ off an $E$-null set $N$, then $\mu_x(N) = 0$ and $\int |f|^2 \, d\mu_x \le C^2 \lVert x \rVert^2$ for every $x$, so $D(f(A)) = \mathcal{H}$ and $\lVert f(A) x \rVert \le C \lVert x \rVert$ by @eq:spub-unbounded-norm. Conversely, let $\lVert f(A) x \rVert \le C \lVert x \rVert$ on $D(f(A))$, and suppose that $\Omega = \{ |f| > C \}$ is not $E$-null. The sets $\Omega_m = \{ C < |f| \le m \}$ increase to $\Omega$, so $E(\Omega_m) \ne 0$ for some $m$. Take $x \ne 0$ in the range of $E(\Omega_m)$. Then $\mu_x$ lives on $\Omega_m$, where $C^2 < |f|^2 \le m^2$, so $x \in D(f(A))$ and $\lVert f(A) x \rVert^2 = \int_{\Omega_m} |f|^2 \, d\mu_x > C^2 \mu_x(\Omega_m) = C^2 \lVert x \rVert^2$, a contradiction. So $|f| \le C$ off an $E$-null set, and the two bounds give the norm.

*Part 2.* $f(A)$ is self-adjoint by @prop:spub-integral. Let $\varphi = f$ in @lem:spub-image. Then $F = f_* E$, $F(\Omega) = E(f^{-1}(\Omega))$, is a projection-valued measure on $\mathbb{R}$ with $\int \lambda \, dF(\lambda) = \int f \, dE = f(A)$. By the uniqueness in @thm:spub-spectral, $F$ is the measure of $f(A)$. So $g(f(A)) = \int g \, dF = \int (g \circ f) \, dE = (g \circ f)(A)$, with the same domain, by @lem:spub-image again.

*Part 3.* Also $|f| \le F$, so $x \in D(F(A))$ lies in $D(f_n(A))$ and $D(f(A))$. By part 4 of @prop:spub-integral, $f_n(A) x - f(A) x = (f_n - f)(A) x$, and by @eq:spub-unbounded-norm
$$ \lVert f_n(A) x - f(A) x \rVert^2 = \int |f_n - f|^2 \, d\mu_x . $$
The integrand tends to $0$ and is at most $4 F^2$, which is $\mu_x$-integrable, so dominated convergence ends the proof. For bounded $f_n$ take $F$ constant.
:::

Part 3 is the tool for limits. For instance $\chi_{(-\infty, \lambda + 1/n]} \to \chi_{(-\infty, \lambda]}$ pointwise, so $E((-\infty, \lambda + \frac1n]) \to E((-\infty, \lambda])$ strongly.

The spectrum of $f(A)$ is read off from $f$ and $E$. Let the $E$-essential range of $f$ be the set of $z \in \mathbb{C}$ with $E(\{ \lambda : |f(\lambda) - z| < \varepsilon \}) \ne 0$ for every $\varepsilon > 0$. For $A = M_g$ on $L^2(X, \mu)$, where $E(\Omega) = M_{\chi_\Omega \circ g}$ (@ex:spub-multiplication-pvm), it is the essential range of $f \circ g$ (@def:ubd-essential-range).

::: proposition prop:ston-spectral-mapping (Spectral mapping)
For every Borel $f$, $\sigma(f(A))$ is the $E$-essential range of $f$. If $f$ is continuous, then $\sigma(f(A))$ is the closure of $f(\sigma(A))$.
:::

The proof is @exr:ston-spectral-mapping. The closure is needed: for $A = M_x$ on $L^2(\mathbb{R})$ and $f = \arctan$, $f(\sigma(A)) = (-\frac\pi2, \frac\pi2)$, while $\sigma(f(A)) = [-\frac\pi2, \frac\pi2]$. For $f(\lambda) = e^{i\lambda}$ it gives $\sigma(e^{iA}) = \overline{\{ e^{i\lambda} : \lambda \in \sigma(A) \}}$.

## Heat operators and the Euler scheme

Let $A \ge 0$, that is $\langle x, A x \rangle \ge 0$ on $D(A)$, equivalently $\sigma(A) \subset [0, \infty)$ (@exr:spub-positive). For $t \ge 0$ the function $e^{-t\lambda}$ is at most $1$ on $\sigma(A)$, so $e^{-tA}$ is a positive operator of norm at most $1$ by part 1. The implicit Euler scheme for $u' = -A u$ with step $t/n$ replaces $u$ by $(1 + \frac tn A)^{-1} u$ at each step, and the next result says that $n$ steps converge to $e^{-tA}$ in norm, with an error that depends on neither $t$ nor $A$.

::: proposition prop:ston-euler (The Euler formula)
Let $A \ge 0$. Then $(1 + \frac tn A)^{-1}$ is bounded for $t \ge 0$, and
$$ \sup_{t \ge 0} \Big\lVert \Big( 1 + \frac tn A \Big)^{-n} - e^{-tA} \Big\rVert \le \delta_n = \sup_{s \ge 0} \Big| \Big( 1 + \frac sn \Big)^{-n} - e^{-s} \Big| \to 0 . $$ {#eq:ston-euler}
:::

::: proof
Let $r(\lambda) = (1 + \frac tn \lambda)^{-1}$ for $\lambda \ge 0$ and $r = 0$ on $(-\infty, 0)$, which is $E$-null. Then $r(A)$ is bounded by part 1, and by part 3 of @prop:spub-integral $(1 + \frac tn A) r(A) = ((1 + \frac tn \lambda) r)(A) = I$ and $r(A) (1 + \frac tn A) \subset I$. So $r(A) = (1 + \frac tn A)^{-1}$, its $n$-th power is $r^n(A)$, and part 1 gives
$$ \Big\lVert r(A)^n - e^{-tA} \Big\rVert \le \sup_{\lambda \ge 0} \Big| \Big( 1 + \frac{t\lambda}{n} \Big)^{-n} - e^{-t\lambda} \Big| \le \delta_n . $$
It remains to show $\delta_n \to 0$. Since $\log(1 + y) \le y$, $(1 + \frac sn)^{-n} \ge e^{-s}$, and since $(1 + \frac sn)^n$ increases with $n$, $(1 + \frac sn)^{-n} \le (1 + s)^{-1}$. Let $\varepsilon > 0$ and $S = 1/\varepsilon$. For $s \ge S$ both terms lie in $[0, \varepsilon]$. For $s \le S$, $0 \le s - n \log(1 + \frac sn) \le \frac{s^2}{2n}$, from $\log(1 + y) \ge y - \frac{y^2}{2}$ for $y \ge 0$, and $|e^{-a} - e^{-b}| \le |a - b|$ for $a, b \ge 0$. So $\delta_n \le \max(\varepsilon, \frac{S^2}{2n})$, which is at most $\varepsilon$ for large $n$.
:::

@exr:ston-euler-rate sharpens this to $\delta_n \le 1/n$. The same functions give the heat operators of the Laplacian.

::: example ex:ston-heat-contraction (The heat semigroup as a contraction)
Let $H = -\Delta$ on $H^2(\mathbb{R}^n)$ and $T(t) = e^{-tH}$ for $t \ge 0$, the multiplier $e^{-4\pi^2 t |\xi|^2}$ of @eq:ston-free-groups. Then $\lVert T(t) \rVert \le 1$, so $T(t)$ is a contraction, $T(s) T(t) = T(s + t)$, and $T(t) u \to u$ as $t \to 0$ for every $u$ by part 3 of @prop:ston-calculus-rules. The resolvent $(1 + \frac tn H)^{-1}$ is the multiplier $(1 + \frac{4\pi^2 t}{n} |\xi|^2)^{-1}$, and by @prop:ston-euler
$$ \Big\lVert \Big( 1 - \frac tn \Delta \Big)^{-n} - T(t) \Big\rVert \le \delta_n \quad \text{for all } t \ge 0 . $$
So $n$ implicit Euler steps for $u_t = \Delta u$ converge to the heat flow in the operator norm, on all of $L^2(\mathbb{R}^n)$ at once. For $n = 1$ the multiplier $(1 + 4\pi^2 |\xi|^2)^{-1}$ is the transform of $\frac12 e^{-|x|}$, a positive kernel, so every step maps positive functions to positive functions, and so does the limit $T(t)$. Chapter 6 takes this property up for other operators.
:::

## Multipliers and fractional powers

For $-\Delta$ the calculus gives exactly the Fourier multipliers of N8 on $L^2$ (@def:fpde-multiplier), and boundedness can be decided by the Lebesgue measure.

::: proposition prop:ston-multiplier (Multipliers of the Laplacian)
Let $m$ be a Borel function on $[0, \infty)$. Then $m(-\Delta) = \mathcal{F}^{-1} M_{\tilde m} \mathcal{F}$ with $\tilde m(\xi) = m(4\pi^2 |\xi|^2)$, on the domain $\{ u \in L^2(\mathbb{R}^n) : \tilde m \hat u \in L^2 \}$. It is bounded if and only if $m$ is bounded off a Lebesgue null set of $[0, \infty)$, and then $m(-\Delta) = T_{\tilde m}$ with $\lVert m(-\Delta) \rVert = \operatorname{ess\,sup} |m|$.
:::

::: proof
The first statement is @eq:spub-laplacian-calculus with its domain from @ex:spub-multiplication-pvm. By @prop:spub-laplacian, $E(\Omega) = 0$ exactly when the set $\{ \xi : 4\pi^2 |\xi|^2 \in \Omega \}$ has Lebesgue measure $0$. In polar coordinates (@thm:cvar-polar), with $r = \sqrt \lambda / 2\pi$, its measure is
$$ |S^{n-1}| \int_{\{ 4\pi^2 r^2 \in \Omega \}} r^{n-1} \, dr = \frac{|S^{n-1}|}{2 (2\pi)^n} \int_{\Omega \cap (0, \infty)} \lambda^{n/2 - 1} \, d\lambda , $$
where $|S^0| = 2$ for $n = 1$. Since $\lambda^{n/2 - 1} > 0$ on $(0, \infty)$, this vanishes exactly when $\Omega \cap (0, \infty)$ is a Lebesgue null set. So the $E$-null sets are the Lebesgue null sets, $\lVert m \rVert_{E, \infty} = \operatorname{ess\,sup} |m|$, and part 1 of @prop:ston-calculus-rules ends the proof.
:::

So the boundedness of a multiplier of $-\Delta$ on $L^2$ is a question about one variable. On $L^p$ with $p \ne 2$ it is a hard question, and N13 treats it. Fractional powers come from the same calculus. For $A \ge 0$ and $0 < s < 1$ let $A^s = f(A)$ with $f(\lambda) = \lambda^s$ on $[0, \infty)$. It is self-adjoint and $A^s \ge 0$, and $D(A) \subset D(A^s)$ since $\lambda^{2s} \le 1 + \lambda^2$. The substitution $u = t\lambda$ and an integration by parts give, for $\lambda \ge 0$,
$$ \lambda^s = \frac{s}{\Gamma(1 - s)} \int_0^\infty (1 - e^{-t\lambda}) \, t^{-1-s} \, dt , $$ {#eq:ston-subordination}
since $\int_0^\infty (1 - e^{-u}) u^{-1-s} \, du = \frac1s \int_0^\infty e^{-u} u^{-s} \, du = \Gamma(1 - s)/s$. This is the formula of subordination: it writes $A^s$ through the heat operators.

::: proposition prop:ston-fractional (Fractional powers)
Let $A \ge 0$ and $0 < s < 1$. For $x \in D(A)$,
$$ A^s x = \frac{s}{\Gamma(1 - s)} \int_0^\infty (x - e^{-tA} x) \, t^{-1-s} \, dt , $$ {#eq:ston-fractional}
where the integral converges in norm. For $A = -\Delta$ on $L^2(\mathbb{R}^n)$, $(-\Delta)^s$ is the multiplier $(2\pi |\xi|)^{2s}$ with domain $H^{2s}(\mathbb{R}^n)$ (@def:tdis-sobolev).
:::

The proof is @exr:ston-fractional. For the Laplacian, the domain follows from @prop:ston-multiplier, since $(2\pi|\xi|)^{4s} |\hat u|^2$ and $|\hat u|^2$ are integrable exactly when $(1 + |\xi|^2)^{2s} |\hat u|^2$ is. @eq:ston-fractional needs only the heat operators, so Chapter 6 uses it for the Dirichlet Laplacian $-\Delta_U$ of a domain, where there is no Fourier transform.

::: check chk:ston-calculus
1. Find $\sigma(e^{-A})$ and $\sigma(A^{1/2})$ for $A \ge 0$ with $\sigma(A) = [0, \infty)$.
2. Use part 2 of @prop:ston-calculus-rules to show that $(A^{1/2})^2 = A$ for $A \ge 0$.
:::
