---
title: The paraboloid
---

## An equation as an extension

Let $u$ be the solution of $\partial_t u = i \Delta u$ on $\mathbb{R}^n \times \mathbb{R}$ with $u(\cdot, 0) = f \in \mathcal{S}(\mathbb{R}^n)$ (@thm:fpde-schrodinger). Its transform in $x$ is $e^{-4\pi^2 i t |\xi|^2} \hat f(\xi)$, so
$$ u(x, t) = \int_{\mathbb{R}^n} e^{2\pi i (x \cdot \xi - 2\pi t |\xi|^2)} \, \hat f(\xi) \, d\xi . $$ {#eq:hrs-schrodinger}
This is an extension operator. The surface is the paraboloid $\tau = -2\pi|\xi|^2$ in $\mathbb{R}^{n+1}$ with the measure $d\xi$, and the function on it is $\hat f$. The paraboloid has nonzero Gauss curvature. It is not compact, but it has a symmetry that replaces compactness: if $u$ is a solution, then $u(\lambda x, \lambda^2 t)$ is a solution too.

In dimension $n + 1$ the dual exponent of the Stein-Tomas theorem is $\frac{2(n+2)}{n}$. We expect a bound for $u$ in $L^q(\mathbb{R}^{n+1})$ with this $q$ and the norm $\lVert \hat f \rVert_2 = \lVert f \rVert_2$ on the right.

::: theorem thm:hrs-strichartz (Strichartz inequality) {lean="none: Mathlib has no Schrödinger equation and no space-time bounds for it"}
Let $n \ge 1$ and $q = \frac{2(n+2)}{n}$. There is a constant $C$ such that for $f \in L^2(\mathbb{R}^n)$ the solution $u$ of $\partial_t u = i\Delta u$ with $u(\cdot, 0) = f$ satisfies
$$ \Big( \int_{\mathbb{R}} \int_{\mathbb{R}^n} |u(x, t)|^q \, dx \, dt \Big)^{1/q} \le C \, \lVert f \rVert_2 . $$ {#eq:hrs-strichartz}
:::

For each fixed $t$ we have $\lVert u(\cdot, t) \rVert_2 = \lVert f \rVert_2$, so $u$ does not get smaller in $L^2$. The theorem says that in $L^q$ it is small for most times. The solution spreads (@fig:hrs-schrodinger).

::: figure fig:hrs-schrodinger {fig=n13-hrs-schrodinger width=0.95}
The modulus $|u(x, t)|$ for $n = 1$, darker where it is larger. Left: $f(x) = e^{-x^2/2}$. Right: two packets $e^{-(x \pm 6)^2/2} \, e^{\pm 3ix/2}$ that move towards each other with the speed $3$. They meet at $t = 2$ and interfere in stripes. In the middle $|u(0, 2)| = 2 \cdot 17^{-1/4} = 0.985$.
:::

The proof is the $TT^*$ method. The time is the variable along which we cut, and @prop:fpde-dispersion replaces the decay of $\check\mu$.

::: proof thm:hrs-strichartz
Write $U(t)f = u(\cdot, t)$. By @eq:hrs-schrodinger $U(t)$ is a unitary operator on $L^2(\mathbb{R}^n)$ with $U(t)U(s) = U(t+s)$ and $U(t)^* = U(-t)$.

*One time.* Let $g \in \mathcal{S}(\mathbb{R}^n)$ and $t \ne 0$. We have $\lVert U(t)g \rVert_2 = \lVert g \rVert_2$ and $\lVert U(t)g \rVert_\infty \le (4\pi|t|)^{-n/2} \lVert g \rVert_1$. Let $a = \frac{2}{n+2}$. Then $\frac1q = \frac{1-a}{2}$ and $\frac{na}{2} = 1 - a$. By the Riesz-Thorin theorem
$$ \lVert U(t)g \rVert_q \le (4\pi|t|)^{-(1-a)} \, \lVert g \rVert_{q'} . $$ {#eq:hrs-one-time}

*The dual form.* Let $F \in C_c^\infty(\mathbb{R}^n \times \mathbb{R})$, $F_t = F(\cdot, t)$, and $W(x) = \int_{\mathbb{R}} (U(-t)F_t)(x) \, dt$. The function $U(-t)F_t(x)$ is $0$ for $t$ outside a bounded interval, and it falls faster than each power of $|x|$, uniformly in $t$. So we can change the order in all the integrals below. For $f \in \mathcal{S}(\mathbb{R}^n)$
$$ \int_{\mathbb{R}} \int_{\mathbb{R}^n} u \, \overline{F} \, dx \, dt = \int_{\mathbb{R}} \langle U(t)f, F_t \rangle \, dt = \langle f, W \rangle , $$ {#eq:hrs-dual-form}
$$ \lVert W \rVert_2^2 = \int_{\mathbb{R}} \int_{\mathbb{R}} \langle U(-t)F_t, U(-s)F_s \rangle \, ds \, dt = \int_{\mathbb{R}} \int_{\mathbb{R}} \langle F_t, U(t - s)F_s \rangle \, ds \, dt . $$ {#eq:hrs-square}

*Sum over the times.* Let $\varphi(t) = \lVert F_t \rVert_{q'}$. By Hölder's inequality and @eq:hrs-one-time the last integral is at most
$$ C \int_{\mathbb{R}} \int_{\mathbb{R}} \varphi(t) \, |t - s|^{-(1-a)} \, \varphi(s) \, ds \, dt \le C \, \lVert \varphi \rVert_{q'} \, \lVert T_a \varphi \rVert_q \le C \, \lVert \varphi \rVert_{q'}^2 = C \, \lVert F \rVert_{q'}^2 . $$
Here $T_a$ is the fractional integral in dimension $1$. The exponents fit @thm:hip-hls: $\frac{1}{q'} - \frac1q = 1 - \frac2q = a$, and $q' < \frac1a$ because $\frac{2(n+2)}{n+4} < \frac{n+2}{2}$ for $n \ge 1$.

*Conclusion.* By @eq:hrs-dual-form $\big| \int \int u \, \overline F \, dx \, dt \big| \le C \, \lVert f \rVert_2 \lVert F \rVert_{q'}$ for all $F \in C_c^\infty$. Let $H$ be a simple function on $\mathbb{R}^{n+1}$ that is $0$ outside a set of finite measure. There are $F_k \in C_c^\infty$ with $F_k \to H$ in $L^1$ and in $L^{q'}$. The function $u$ is bounded by $\lVert \hat f \rVert_1$, so the inequality holds for $H$ too. Then @lem:hip-converse gives @eq:hrs-strichartz for $f \in \mathcal{S}(\mathbb{R}^n)$. For $f \in L^2$ let $f_k \in \mathcal{S}(\mathbb{R}^n)$ with $f_k \to f$ in $L^2$. The solutions $u_k$ tend to $u$ in $L^2(\mathbb{R}^n \times [-T, T])$ for each $T$. So a subsequence tends to $u$ almost everywhere, and Fatou's lemma gives the bound for $u$.
:::

The exponent is the only one, because the bound must respect the scaling (@exr:hrs-scaling). In books on differential equations there are also bounds with different exponents in $x$ and in $t$. We need only this one.

## Gaussians

::: example ex:hrs-gaussian (The ratio for a Gaussian)
Let $f(x) = e^{-|x|^2/2}$, so $\lVert f \rVert_2^2 = \pi^{n/2}$. The solution of $\partial_t u = i\Delta u$ and its modulus are
$$ u(x, t) = (1 + 2it)^{-n/2} \, e^{-\frac{|x|^2}{2(1 + 2it)}} , \qquad |u(x, t)| = (1 + 4t^2)^{-n/4} \, e^{-\frac{|x|^2}{2(1 + 4t^2)}} . $$ {#eq:hrs-gaussian}
For $n = 2$ the exponent is $4$, and
$$ \int_{\mathbb{R}} \int_{\mathbb{R}^2} |u|^4 \, dx \, dt = \int_{\mathbb{R}} \frac{1}{(1 + 4t^2)^2} \cdot \frac{\pi (1 + 4t^2)}{2} \, dt = \frac{\pi}{2} \int_{\mathbb{R}} \frac{dt}{1 + 4t^2} = \frac{\pi^2}{4} . $$
So the fourth power of the ratio of the two sides in @eq:hrs-strichartz is $\frac14$, and the ratio is $2^{-1/2} = 0.7071$. For $n = 1$ the exponent is $6$, and @exr:hrs-gaussian gives the ratio $12^{-1/12} = 0.8130$.
:::

So $C \ge 2^{-1/2}$ for $n = 2$ and $C \ge 12^{-1/12}$ for $n = 1$. These numbers are for the equation $\partial_t u = i\Delta u$ of @thm:fpde-schrodinger. With a factor $\frac12$ in front of $\Delta$ they change. In both dimensions they are the best constants, and we prove this in @exr:hrs-foschi. The maximizers are exactly the functions $e^{-a|x|^2 + b \cdot x + c}$ with $\operatorname{Re} a > 0$, $b \in \mathbb{C}^n$ and $c \in \mathbb{C}$ [@foschi2007].

::: check chk:hrs-paraboloid
1. What are $a$, $q$ and $q'$ for $n = 2$?
2. Why does the proof not work for the heat equation $\partial_t u = \Delta u$ on all of $\mathbb{R}$, and is a bound @eq:hrs-strichartz with $t > 0$ still true?
3. For which $f \in L^2(\mathbb{R}^n)$ is $\lVert u(\cdot, t) \rVert_q$ the same for all $t$?
:::
