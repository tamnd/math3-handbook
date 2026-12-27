---
title: Ramanujan's master theorem
---

## Coefficients that become a function

Suppose that $\Phi(x) = \sum_{k \ge 0} \varphi(k) (-x)^k$ near 0. By @thm:melh-direct the transform of $\Phi$ has a pole at $s = -k$ with the residue $(-1)^k \varphi(k)$, if it exists. The function $\frac{\pi}{\sin \pi s}$ has the residue $(-1)^k$ there. So the product $\frac{\pi}{\sin \pi s} \varphi(-s)$ has the right poles and the right residues, if the coefficients $\varphi(k)$ are the values of a function $\varphi$ of a complex variable. Is it the transform of $\Phi$? Ramanujan used this rule with great success. It is true under a condition on the growth of $\varphi$, and it can be false without it.

::: theorem thm:melh-ramanujan (Ramanujan's master theorem) {lean="none: Mathlib has no theorem of this kind for mellin"}
Let $0 < \delta < 1$, and let $\varphi$ be holomorphic for $\operatorname{Re} s > -\delta$. Let there be real numbers $C$, $P$ and $0 \le A < \pi$ with
$$ |\varphi(u + iv)| \le C \, e^{Pu + A|v|} \qquad (u > -\delta, \; v \in \mathbb{R}) . $$ {#eq:melh-ramanujan-bound}
Then the series $\sum_{k \ge 0} \varphi(k) (-x)^k$ converges for $0 < x < e^{-P}$. Its sum has a unique continuation $\Phi$ that is holomorphic in the sector $|\operatorname{Arg} x| < \pi - A$. For $0 < \operatorname{Re} s < \delta$ the Mellin transform of $\Phi$ converges absolutely, and
$$ \int_0^\infty x^{s-1} \, \Phi(x) \, dx = \frac{\pi}{\sin \pi s} \, \varphi(-s) . $$ {#eq:melh-ramanujan}
:::

The name is **Ramanujan's master theorem**. The proof has three steps. First we define $\Phi$ by the inverse Mellin integral of the right side of @eq:melh-ramanujan over a line $\operatorname{Re} s = c$ with $0 < c < \delta$, and we see that it is holomorphic in the sector. Then we move the line to the left over the poles $0, -1, -2, \dots$ of $\frac{\pi}{\sin \pi s}$ and get the series, see @fig:melh-ramanujan. Last we go back to the transform with the Fourier inversion theorem.

::: figure fig:melh-ramanujan {fig=n23-melh-ramanujan width=0.85}
The paths in the proof of @thm:melh-ramanujan. In the shaded half-plane $\operatorname{Re} s < \delta$ the function $\varphi(-s)$ is holomorphic, here for $\delta = 0.6$. The line $\operatorname{Re} s = c$ moves to $\operatorname{Re} s = -N - \frac12$, here for $N = 3$, and it passes the poles $0, -1, -2, -3$ of $\frac{\pi}{\sin \pi s}$. The residue at $-k$ is $\varphi(k) (-x)^k$.
:::

::: proof
The series converges for $0 < x < e^{-P}$, because $|\varphi(k)| \le C e^{Pk}$. Let $F(s) = \frac{\pi}{\sin \pi s} \varphi(-s)$. It is meromorphic for $\operatorname{Re} s < \delta$, with simple poles at most at $0, -1, -2, \dots$ For $s = \sigma + it$ we use
$$ |\varphi(-s)| \le C \, e^{-P\sigma + A|t|} , \qquad |\sin \pi s|^2 = \sin^2 \pi\sigma + \sinh^2 \pi t . $$ {#eq:melh-sine}

*Step 1.* Let $0 < c < \delta$ and
$$ \Phi_c(x) = \frac{1}{2\pi i} \int_{c - i\infty}^{c + i\infty} F(s) \, x^{-s} \, ds = \frac{1}{2\pi} \int_{-\infty}^\infty F(c + it) \, x^{-c - it} \, dt . $$ {#eq:melh-ramanujan-line}
On the line, $|F(c + it)|$ is at most a constant times $e^{-(\pi - A)|t|}$. For $x = \varrho e^{i\theta}$ with $|\theta| < \pi$ we have $|x^{-c-it}| = \varrho^{-c} e^{\theta t}$. So for $|\theta| \le \pi - A - \varepsilon$ the integrand is at most a constant times $\varrho^{-c} e^{-\varepsilon|t|}$. On compact subsets of the sector this is a bound that does not depend on $x$. By @lem:gmfn-parameter, applied to $t > 0$ and to $t < 0$, $\Phi_c$ is holomorphic in the sector. For real $x > 0$
$$ |\Phi_c(x)| \le C_c \, x^{-c} . $$ {#eq:melh-ramanujan-size}
The function does not depend on $c$. For $0 < c < c' < \delta$ there is no pole of $F$ between the two lines, and by @eq:melh-sine the integrals over the horizontal sides at height $\pm T$ tend to 0. We write $\Phi$ for it.

*Step 2.* Let $0 < x < e^{-P}$ and let $N \ge 0$ be an integer. We move the line to $\operatorname{Re} s = -N - \frac12$. The integrals over the horizontal sides tend to 0 as before. The poles between the lines are $0, -1, \dots, -N$, and the residue of $F(s) x^{-s}$ at $-k$ is $(-1)^k \varphi(k) x^k$. On the new line $|\sin \pi s| = \cosh \pi t$ by @eq:melh-sine, so
$$ \Big| \Phi(x) - \sum_{k=0}^{N} \varphi(k) (-x)^k \Big| \le \big( x e^P \big)^{N + 1/2} \, \frac{C}{2} \int_{-\infty}^\infty \frac{e^{A|t|}}{\cosh \pi t} \, dt . $$
The integral is finite, since $A < \pi$, and it does not depend on $N$. As $x e^P < 1$, the right side tends to 0. So $\Phi$ is the sum of the series on $(0, e^{-P})$. It is the only continuation to the sector, by the [[identity-theorem]] (@thm:cif-identity).

*Step 3.* Let $0 < \operatorname{Re} s < \delta$, and let $0 < c' < \operatorname{Re} s < c'' < \delta$. By @eq:melh-ramanujan-size, $\Phi(x) = O(x^{-c'})$ as $x \to 0+$ and $\Phi(x) = O(x^{-c''})$ as $x \to \infty$. So $\Phi^*(s)$ converges absolutely by @prop:melh-strip. Let $c = \operatorname{Re} s$, $k(\xi) = F(c + 2\pi i \xi)$ and $h(u) = \Phi(e^{-u}) e^{-cu}$. With $t = 2\pi\xi$, @eq:melh-ramanujan-line says
$$ h(u) = \int_{-\infty}^\infty k(\xi) \, e^{2\pi i u \xi} \, d\xi = \hat k(-u) . $$
The function $k$ is continuous and integrable, and $\hat k$ is integrable because $h$ is. So by @thm:ftr-inversion, part 2, for every $\xi$
$$ k(\xi) = \int_{-\infty}^\infty \hat k(u) \, e^{2\pi i u\xi} \, du = \int_{-\infty}^\infty h(u) \, e^{-2\pi i u\xi} \, du = \hat h(\xi) . $$
By @eq:melh-fourier, $\hat h(\xi) = \Phi^*(c + 2\pi i\xi)$. This is @eq:melh-ramanujan.
:::

The formula @eq:melh-ramanujan may hold in a wider strip. If the transform of $\Phi$ converges for $0 < \operatorname{Re} s < b$ and $\varphi(-s)$ continues to this strip, then both sides are equal there, by the identity theorem.

::: example ex:melh-master (Two functions $\varphi$)
Let $\varphi(s) = 1$. Then $C = 1$, $P = 0$, $A = 0$, and $\delta$ is any number below 1. The series is $\sum (-x)^k$, so $\Phi(x) = \frac{1}{1 + x}$, and its transform is $\frac{\pi}{\sin \pi s}$ for $0 < \operatorname{Re} s < 1$. For $s = 0.3$ this says
$$ \int_0^\infty \frac{x^{-0.7}}{1 + x} \, dx = \frac{\pi}{\sin(0.3 \, \pi)} = 3.8832220775 . $$

Let $\varphi(s) = \frac{1}{\Gamma(1 + s)}$ and $\delta = \frac12$. We need the bound @eq:melh-ramanujan-bound. Let $z = 1 + s = 1 + u + iv$, so $\operatorname{Re} z > \frac12$. By @thm:eums-stirling with $m = 1$ and its bound for $R_1$, which is at most $\frac13$ here,
$$ \ln \frac{1}{|\Gamma(z)|} \le -\big( u + \tfrac12 \big) \ln |z| + v \operatorname{Arg} z + 1 + u + \tfrac13 . $$
Here $u + \frac12 > 0$. For $|z| \ge 1$ the first term is at most 0, and for $\frac12 < |z| < 1$ it is at most $\frac12 \ln 2$. Since $|{\operatorname{Arg} z}| < \frac\pi2$, @eq:melh-ramanujan-bound holds with $P = 1$ and $A = \frac\pi2$. Now $\Phi(x) = \sum \frac{(-x)^k}{k!} = e^{-x}$, and the theorem gives
$$ \int_0^\infty x^{s-1} e^{-x} \, dx = \frac{\pi}{\sin (\pi s) \, \Gamma(1 - s)} = \Gamma(s) \qquad (0 < \operatorname{Re} s < \tfrac12) , $$
by the reflection formula. This is Euler's integral again.
:::

::: pitfall pit:melh-ramanujan (The formal use can be false)
Let $\varphi(s) = \sin \pi s$. All coefficients $\varphi(k)$ are 0, so $\Phi = 0$, and the left side of @eq:melh-ramanujan is 0. The right side is $\frac{\pi}{\sin \pi s} \sin(-\pi s) = -\pi$. The function satisfies the bound with $P = 0$ and $A = \pi$, and only $A < \pi$ is allowed. The theorem is sharp in this respect.
:::

The numbers $\varphi(k)$ do not determine a function $\varphi$, because one can add a multiple of $\sin \pi s$. The theorem shows that they determine it among the functions with @eq:melh-ramanujan-bound. If $\varphi(k) = 0$ for all $k \ge 0$, then $\Phi = 0$, so $\varphi(-s) = 0$ for $0 < \operatorname{Re} s < \delta$, and $\varphi = 0$ by the identity theorem. This is a form of a theorem of Carlson.

::: check chk:melh-ramanujan
1. Use $\varphi(s) = \frac{1}{2s + 1}$ to find the Mellin transform of $\frac{\arctan \sqrt x}{\sqrt x}$.
2. The function $\varphi(s) = 2^s$ satisfies the conditions with which $P$ and $A$? Check the theorem for it directly.
3. Can you use the theorem with $\varphi(s) = \Gamma(1 + s)$? What is wrong with the series?
:::
