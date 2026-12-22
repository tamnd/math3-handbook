---
title: Norms read from pieces
---

A function whose frequencies are at most $R$ cannot change much over a distance of $\frac1R$. So its derivatives are controlled by the function, and its sup is controlled by its mean size. The next proposition makes this exact. The transform of $f \in L^p(\mathbb{R}^n)$ is a tempered distribution (@def:tdis-fourier). It has its support in the ball $|\xi| \le R$ if $\hat f(\varphi) = 0$ for each Schwartz function $\varphi$ that is $0$ on a larger ball $|\xi| < R + \delta$.

::: proposition prop:hlp-bernstein (Bernstein's inequality) {lean="none: planned for p = 2; Mathlib has no Bernstein inequality for band-limited functions"}
Let $1 \le p \le q \le \infty$, $R > 0$ and $f \in L^p(\mathbb{R}^n)$, and let $\hat f$ have its support in $|\xi| \le R$. Then $f$ is equal almost everywhere to a smooth function, and for each multi-index $\beta$
$$ \lVert f \rVert_q \le C R^{n (\frac1p - \frac1q)} \lVert f \rVert_p , \qquad \lVert \partial^\beta f \rVert_p \le C_\beta R^{|\beta|} \lVert f \rVert_p , $$ {#eq:hlp-bernstein}
where $C$ depends only on $n$, and $C_\beta$ only on $n$ and $\beta$.
:::

This is **Bernstein's inequality for band-limited functions**. A band-limited function does not change if we convolve it with a kernel whose symbol is $1$ on the band, and then the kernel takes the derivative.

::: proof
Let $t = \frac{1}{2R}$. The symbol $\hat\Phi(t \xi)$ is $1$ for $|\xi| \le 2R$. By part 3 of @prop:tdis-rules the transform of $f - f * \Phi_t$ is $(1 - \hat\Phi(t\xi)) \hat f$. For a Schwartz function $\varphi$ the product $(1 - \hat\Phi(t \xi)) \varphi$ is $0$ for $|\xi| < 2R$, so this transform is $0$, and $f = f * \Phi_t$ almost everywhere. The right side is smooth.

Let $\frac1r = 1 - \frac1p + \frac1q$. By @cor:hip-young $\lVert f * \Phi_t \rVert_q \le \lVert \Phi_t \rVert_r \lVert f \rVert_p$, and $\lVert \Phi_t \rVert_r = t^{-n(1 - 1/r)} \lVert \Phi \rVert_r = (2R)^{n(1/p - 1/q)} \lVert \Phi \rVert_r$. The norms $\lVert \Phi \rVert_r$ are at most $\lVert \Phi \rVert_1 + \lVert \Phi \rVert_\infty$. For the derivatives, $\partial^\beta (f * \Phi_t) = f * \partial^\beta \Phi_t$ and $\lVert \partial^\beta \Phi_t \rVert_1 = (2R)^{|\beta|} \lVert \partial^\beta \Phi \rVert_1$.
:::

The proposition applies to $\Delta_j f$ and $\Delta_{<j} f$ with $R = 2^{j+1}$ and $R = 2^j$. So for the piece $\Delta_j f$ a derivative of order $1$ costs at most a factor $C 2^j$. Hence the size of the pieces for $j \to \infty$ says how smooth $f$ is. For $0 < \gamma < 1$ let
$$ [f]_\gamma = \sup_{x \ne y} \frac{|f(x) - f(y)|}{|x - y|^\gamma} , $$ {#eq:hlp-holder-seminorm}
and let $C^{0,\gamma}$ be the space of the bounded functions with $[f]_\gamma < \infty$, with the norm $\lVert f \rVert_\infty + [f]_\gamma$.

::: theorem thm:hlp-holder (Sobolev and Hölder norms from pieces) {lean="none: new; Mathlib has Hölder functions but no Littlewood-Paley decomposition"}
1. Let $s \ge 0$. There is $C$ that depends only on $s$ such that for $f \in L^2(\mathbb{R}^n)$
$$ \frac1C \lVert f \rVert_{H^s}^2 \le \lVert \Delta_{<0} f \rVert_2^2 + \sum_{j \ge 0} 2^{2js} \lVert \Delta_j f \rVert_2^2 \le C \lVert f \rVert_{H^s}^2 , $$ {#eq:hlp-sobolev-pieces}
where the values can be $\infty$.
2. Let $0 < \gamma < 1$. There is $C$ that depends only on $n$ and $\gamma$ with the following properties. If $f \in C^{0,\gamma}$, then $\lVert \Delta_j f \rVert_\infty \le C \, 2^{-j\gamma} [f]_\gamma$ for all $j \in \mathbb{Z}$. If $f \in L^\infty(\mathbb{R}^n)$ and $B = \sup_{j \ge 0} 2^{j\gamma} \lVert \Delta_j f \rVert_\infty < \infty$, then $f$ is equal almost everywhere to a continuous function in $C^{0,\gamma}$ with $[f]_\gamma \le C (\lVert f \rVert_\infty + B)$.
:::

The first part is Plancherel's theorem. For the second we use the integral $0$ of $\psi$ in one direction. In the other direction we split the sum of the pieces at $2^j \approx \frac{1}{|x - y|}$. Slow pieces change little between $x$ and $y$, and fast pieces are small.

::: proof
*Part 1.* At each $\xi$ at most two of the symbols $\hat\Phi(2\xi)$ and $\hat\psi(2^{-j}\xi)$, $j \ge 0$, are not $0$, and their sum is $1$. So the sum of their squares is between $\frac12$ and $1$. Where $\hat\psi(2^{-j}\xi) \ne 0$ with $j \ge 0$, we have $2^{j-1} < |\xi| < 2^{j+1}$ and $\frac14 2^{2j} \le 1 + |\xi|^2 \le 5 \cdot 2^{2j}$. Where $\hat\Phi(2\xi) \ne 0$, we have $1 \le 1 + |\xi|^2 \le 2$. So $(1 + |\xi|^2)^s$ and the factors $2^{2js}$ and $1$ differ at most by the factor $5^s$. Multiply by $|\hat f(\xi)|^2$ and integrate.

*Part 2, the pieces of $f \in C^{0,\gamma}$.* As $\int \psi \, dx = 0$, for each $x$
$$ |\Delta_j f(x)| = \Big| \int \psi_{2^{-j}}(y) \big( f(x - y) - f(x) \big) \, dy \Big| \le [f]_\gamma \int |y|^\gamma |\psi_{2^{-j}}(y)| \, dy = 2^{-j\gamma} [f]_\gamma \int |y|^\gamma |\psi(y)| \, dy . $$ {#eq:hlp-holder-pieces}

*Part 2, the converse.* Since $\gamma > 0$, the sum $\Delta_{<0} f + \sum_{j \ge 0} \Delta_j f$ of continuous functions converges uniformly. Its limit is continuous, and by @prop:hlp-decomposition it is $f$ almost everywhere. We call the limit $f$ again. Let $0 < |x - y| < 1$. By @prop:hlp-bernstein and the mean value theorem
$$ |\Delta_j f(x) - \Delta_j f(y)| \le C \min \big( 2^j |x - y|, \, 1 \big) \, 2^{-j\gamma} B \qquad (j \ge 0) , $$
and $|\Delta_{<0} f(x) - \Delta_{<0} f(y)| \le C |x - y| \lVert f \rVert_\infty$. We sum the first bound over $2^j \le \frac{1}{|x - y|}$ and the second over the other $j$. Both are geometric series, the first because $\gamma < 1$ and the second because $\gamma > 0$, and
$$ |f(x) - f(y)| \le C |x - y| \lVert f \rVert_\infty + CB |x - y| \! \sum_{2^j \le 1/|x - y|} \! 2^{j(1 - \gamma)} + CB \! \sum_{2^j > 1/|x - y|} \! 2^{-j\gamma} \le C' |x - y|^\gamma (\lVert f \rVert_\infty + B) . $$ {#eq:hlp-holder-sum}
For $|x - y| \ge 1$ we have $|f(x) - f(y)| \le 2 \lVert f \rVert_\infty \le 2 |x - y|^\gamma \lVert f \rVert_\infty$.
:::

For $\gamma = 1$ the first sum in @eq:hlp-holder-sum has the size $\log \frac{1}{|x - y|}$, and the converse fails. The function $f = \sum_{j \ge 1} 2^{-j} \cos(2\pi 2^j x)$ has $\Delta_j f = 2^{-j} \cos(2\pi 2^j x)$. If it were Lipschitz, $f'$ would be a bounded function of period $1$, but its Fourier coefficients at $\pm 2^j$ all have the modulus $\pi$. This contradicts Parseval's formula.

::: pitfall
Part 2 does not say that the numbers $\lVert \Delta_j f \rVert_\infty$ determine a bounded function. They are the same for $f$ and $f + 1$. So the norm $\lVert f \rVert_\infty$, or at least $\lVert \Delta_{<0} f \rVert_\infty$, must stand on the right side. For $\gamma > 0$ these two are equally good, since $\lVert f \rVert_\infty \le \lVert \Delta_{<0} f \rVert_\infty + \frac{B}{1 - 2^{-\gamma}}$.
:::

::: example ex:hlp-root (The pieces of a cusp)
Let $n = 1$ and $a(x) = |x|^{1/2}$. Then $a(2^{-j} x) = 2^{-j/2} a(x)$, so
$$ a * \psi_{2^{-j}}(x) = 2^{-j/2} F(2^j x) , \qquad F(x) = \int |x - y|^{1/2} \psi(y) \, dy . $$ {#eq:hlp-root}
As $\hat\psi = 0$ near $0$, $\int y^m \psi(y) \, dy = 0$ for all $m \ge 0$. For large $|x|$ we replace $|x - y|^{1/2}$ on $|y| \le \frac12 |x|$ by its Taylor polynomial of degree $m$ in $y$, with an error of at most $C |x|^{-m - 1/2} |y|^{m+1}$. So $F$ decays faster than each power of $|x|$.

Let $f = a \chi$ with a smooth $\chi$ of compact support and $\chi = 1$ on $[-1, 1]$. For $|x| \le \frac12$ the functions $\Delta_j f$ and $a * \psi_{2^{-j}}$ differ only by an integral over $|y| \ge \frac12$, which is at most $C_m 2^{-jm}$ for each $m$. For $|x| > \frac12$ the function $f$ is smooth near $x$, and Taylor's formula gives $|\Delta_j f(x)| \le C_m 2^{-jm} (1 + |x|)^{-m}$ for $j \ge 0$. So
$$ \lVert \Delta_j f \rVert_\infty = 2^{-j/2} \lVert F \rVert_\infty + O(2^{-jm}) , \qquad \lVert \Delta_j f \rVert_2 = 2^{-j} \lVert F \rVert_2 + O(2^{-jm}) . $$ {#eq:hlp-root-sizes}
For our $\psi$ the program finds $\lVert F \rVert_\infty = 0.1081$. By @thm:hlp-holder $f$ is in $C^{0,\gamma}$ exactly for $\gamma \le \frac12$, and in $H^s$ exactly for $s < 1$. The piece $\Delta_j f$ is large only on an interval of length about $2^{-j}$. So in $L^2$ it is smaller by the factor $2^{-j/2}$ than in the sup.
:::

The functions of period $1$ in @fig:hlp-slopes show the same slope for a cusp, and two other slopes for a corner and a jump.

::: figure fig:hlp-slopes {fig=n13-hlp-slopes width=0.8}
The numbers $\log_2 \lVert \Delta_j f \rVert_\infty$ for the functions $|\sin \pi x|^{1/2}$, $|\sin \pi x|$ and $\operatorname{sgn} \sin 2\pi x$ of period $1$. The points lie near lines with the slopes $-\frac12$, $-1$ and $0$.
:::

Two embeddings follow from the same comparison of the sup and the $L^2$ norm.

::: corollary cor:hlp-embeddings (Two embeddings) {lean="none: new; Mathlib has no Sobolev spaces of real order with these embeddings"}
1. Let $\frac n2 < s < \frac n2 + 1$ and $f \in H^s(\mathbb{R}^n)$. Then $f \in C^{0,\gamma}$ for $\gamma = s - \frac n2$, after a change on a null set, and $\lVert f \rVert_\infty + [f]_\gamma \le C \lVert f \rVert_{H^s}$.
2. Let $f \in C^{0,\gamma}$ with $0 < \gamma < 1$ be $0$ outside a ball. Then $f \in H^s(\mathbb{R}^n)$ for $0 \le s < \gamma$.
:::

::: proof
*Part 1.* By @prop:hlp-bernstein with $p = 2$ and $q = \infty$, and by @eq:hlp-sobolev-pieces, $\lVert \Delta_j f \rVert_\infty \le C 2^{jn/2} \lVert \Delta_j f \rVert_2 \le C' 2^{-j\gamma} \lVert f \rVert_{H^s}$ for $j \ge 0$. In the same way $\lVert \Delta_{<0} f \rVert_\infty \le C \lVert f \rVert_2$. The sum of these bounds is finite, so $f \in L^\infty$. Now use part 2 of @thm:hlp-holder.

*Part 2.* Let $f = 0$ for $|x| \ge \rho$ with $\rho \ge 1$, and let $j \ge 0$. For $|x| \le 2\rho$ we have $|\Delta_j f(x)| \le C 2^{-j\gamma}$. For $|x| > 2\rho$ and $|y| < \rho$ we have $|x - y| \ge \frac12 |x|$ and $|\psi_{2^{-j}}(x - y)| \le C 2^{jn} (2^j |x|)^{-n-1}$, so $|\Delta_j f(x)| \le C_f 2^{-j} |x|^{-n-1}$. Hence $\lVert \Delta_j f \rVert_2 \le C_f 2^{-j\gamma}$, and the sum in @eq:hlp-sobolev-pieces converges for $s < \gamma$.
:::

Part 1 is sharper than @thm:tdis-sobolev-embedding for these $s$, because it gives the exponent $\gamma$.

::: check chk:hlp-norms
1. What does @eq:hlp-bernstein say for $f(x) = e^{2\pi i R x}$ with $q = p = \infty$ and $\beta = 1$?
2. For which $s$ is a function with compact support, one jump and no other singular point in $H^s(\mathbb{R})$?
3. Why can we not take $s = \gamma$ in part 2 of the corollary with this proof?
:::
