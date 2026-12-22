---
title: Van der Corput's lemma
---

## A bound from one derivative

The constant in @thm:hos-nonstationary depends on many derivatives of $\varphi$. In applications the phase often has parameters, and then a bound with one fixed constant is worth more than fast decay. On the line a lower bound for one derivative is enough.

::: theorem thm:hos-van-der-corput (Van der Corput's lemma) {lean="none: new; Mathlib has no van der Corput lemma"}
Let $k \ge 1$, and let $\varphi \colon [a, b] \to \mathbb{R}$ have $k$ continuous derivatives with $|\varphi^{(k)}| \ge 1$ on $[a, b]$. If $k = 1$, let $\varphi'$ also be monotone. Then
$$ \Big| \int_a^b e^{i\lambda\varphi(x)} \, dx \Big| \le c_k \, \lambda^{-1/k} , \qquad c_k = 5 \cdot 2^{k-1} - 2 \qquad (\lambda > 0) . $$ {#eq:hos-van-der-corput}
:::

So $c_1 = 3$, $c_2 = 8$ and $c_3 = 18$. The constant depends neither on the interval nor on any other fact about $\varphi$. This is the **van der Corput lemma**. The proof for $k = 1$ is one integration by parts. For $k \ge 2$ we cut out a short interval where the derivative of order $k - 1$ is small (@fig:hos-van-der-corput).

::: figure fig:hos-van-der-corput {fig=n13-hos-van-der-corput width=0.8}
The step from $k = 1$ to $k = 2$ for a phase with $\varphi'' \ge 1$. On the interval of length $2\delta$ around the lowest point $c$ (shaded) we bound the integral by $2\delta$. Outside, $|\varphi'| \ge \delta$, and the case $k = 1$ applies.
:::

::: proof
*The case $k = 1$.* The function $\varphi'$ is continuous and never $0$, so it has one sign. Hence $g = \frac{1}{\varphi'}$ is monotone with $|g| \le 1$, and its variation is $|g(b) - g(a)| \le 1$. Let $H = \frac{1}{i\lambda} \, e^{i\lambda\varphi}$. Then $H' = \varphi' \, e^{i\lambda\varphi}$ and $|H| = \frac1\lambda$. By @thm:bv-parts for the real and the imaginary part of $H$
$$ \int_a^b e^{i\lambda\varphi} \, dx = \int_a^b g \, H' \, dx = g(b) H(b) - g(a) H(a) - \int_a^b H \, dg . $$
Each of the three terms on the right has a modulus of at most $\frac1\lambda$. This gives $c_1 = 3$.

*From $k$ to $k + 1$.* Let $|\varphi^{(k+1)}| \ge 1$. We may assume $\varphi^{(k+1)} \ge 1$, because $-\varphi$ gives the complex conjugate integral. Then $\varphi^{(k)}$ increases, and $\varphi^{(k)}(x) - \varphi^{(k)}(y) \ge x - y$ for $x \ge y$. Let $c$ be the point of $[a, b]$ where $|\varphi^{(k)}|$ is smallest. Either $\varphi^{(k)}(c) = 0$, or $c$ is an end point and $\varphi^{(k)}$ has one sign on $[a, b]$. In both cases
$$ |\varphi^{(k)}(x)| \ge |x - c| \qquad \text{for } x \in [a, b] . $$ {#eq:hos-lowest}

Let $\delta > 0$. The points of $[a, b]$ with $|x - c| \ge \delta$ form at most two intervals, and there $|\varphi^{(k)}| \ge \delta$ by @eq:hos-lowest. We apply the case $k$ on each of them to the phase $\frac\varphi\delta$ with the parameter $\lambda\delta$. For $k = 1$ the function $\varphi'$ is monotone, as the case requires. The rest of $[a, b]$ has a length of at most $2\delta$, and there we use $|e^{i\lambda\varphi}| = 1$. Together
$$ \Big| \int_a^b e^{i\lambda\varphi} \, dx \Big| \le 2 c_k \, (\lambda\delta)^{-1/k} + 2\delta . $$
The two terms have the same order for $\delta = \lambda^{-1/(k+1)}$. Then $\lambda\delta = \lambda^{k/(k+1)}$, and both powers are $\lambda^{-1/(k+1)}$. So the case $k + 1$ holds with $c_{k+1} = 2 c_k + 2$.

*The constant.* For $k = 1$ the formula gives $5 - 2 = 3$. If $c_k = 5 \cdot 2^{k-1} - 2$, then $2 c_k + 2 = 5 \cdot 2^k - 2$. This is the formula for $k + 1$.
:::

If $|\varphi^{(k)}| \ge \mu > 0$, we apply the lemma to $\frac\varphi\mu$ and $\lambda\mu$, and the bound is
$$ \Big| \int_a^b e^{i\lambda\varphi(x)} \, dx \Big| \le c_k \, (\lambda\mu)^{-1/k} . $$ {#eq:hos-mu}
The order $\lambda^{-1/k}$ is right for $\varphi(x) = x^k$ on $[-1, 1]$ with $k \ge 2$, as we saw in @ex:hos-size. For $k = 1$ the lemma is false for some $\varphi'$ that are not monotone (@exr:hos-monotone).

::: example ex:hos-constant (The constant for $x^2$)
For $\varphi(x) = x^2$ on $[-1, 1]$ we have $\varphi'' = 2$. By @eq:hos-mu, $\lambda^{1/2} |I(\lambda)| \le \frac{8}{\sqrt2} = 5.657$. By @eq:hos-fresnel, $\lambda^{1/2} |I(\lambda)| = 2 |F(\sqrt\lambda)|$. A computation shows that its largest value is $2.379$, at $\lambda = 2.30$. The limit for $\lambda \to \infty$ is $\sqrt\pi = 1.772$ (@fig:hos-constant).
:::

::: figure fig:hos-constant {fig=n13-hos-constant width=0.8}
The number $\lambda^{1/2} \, |I(\lambda)|$ for the phase $x^2$ on $[-1, 1]$. It is largest at $\lambda = 2.30$, with the value $2.379$, and it tends to $\sqrt\pi$ (dashed) with waves that become smaller.
:::

## An amplitude

::: proposition prop:hos-amplitude (Van der Corput's lemma with an amplitude) {lean="none: new; Mathlib has no van der Corput lemma"}
Let $\varphi$ be as in @thm:hos-van-der-corput, and let $g \colon [a, b] \to \mathbb{C}$ have the bounded variation $V(g)$. Then
$$ \Big| \int_a^b e^{i\lambda\varphi(x)} \, g(x) \, dx \Big| \le c_k \, \lambda^{-1/k} \, \big( |g(b)| + V(g) \big) . $$ {#eq:hos-amplitude}
If $g$ has a continuous derivative, then $V(g) = \int_a^b |g'| \, dx$.
:::

@exr:hos-amplitude asks for the proof. The idea is to integrate by parts with the function $x \mapsto \int_a^x e^{i\lambda\varphi} \, dt$, which is bounded by $c_k \lambda^{-1/k}$ because the lemma holds on each interval $[a, x]$. The amplitude needs one derivative or bounded variation. A bounded $g$ is not enough: for $g = e^{-i\lambda\varphi}$ nothing cancels.

## Intervals without end

Let $k \ge 2$ and let $\varphi$ be smooth on $\mathbb{R}$ with $\varphi^{(k)} \ge 1$. The integral of $e^{i\lambda\varphi}$ over $\mathbb{R}$ does not converge absolutely, but it converges as an improper integral. For $x \ge 0$ we have $\varphi^{(k-1)}(x) \ge \varphi^{(k-1)}(0) + x$. So for large $u$ and $v > u$ the derivative of order $k - 1$ is at least $\frac u2$ on $[u, v]$, and it is monotone. By @eq:hos-mu for $k - 1$ the integral over $[u, v]$ is at most $c_{k-1} (\frac{\lambda u}{2})^{-1/(k-1)}$, which tends to $0$ for $u \to \infty$. The other end is the same. The constant of the lemma does not depend on the interval, so the limit has the bound $c_k \lambda^{-1/k}$ too.

::: example ex:hos-airy-bound (A bound for the Airy function)
The Airy function is defined by an improper integral for each real $x$:
$$ \operatorname{Ai}(x) = \frac1\pi \int_0^\infty \cos\big( \tfrac{t^3}{3} + xt \big) \, dt = \frac{1}{2\pi} \int_{-\infty}^\infty e^{i(t^3/3 + xt)} \, dt . $$ {#eq:hos-airy}
The phase has the third derivative $2$, for each $x$. So the integral converges, and $|{\operatorname{Ai}(x)}| \le \frac{18}{2\pi} \, 2^{-1/3} < 2.28$ for all $x$. For $x < 0$ the phase has two critical points, for $x = 0$ they meet, and for $x > 0$ there is none. The lemma does not see this difference, and this is its strength.
:::

::: check chk:hos-van-der-corput
1. In the case $k = 1$ show that $|g(a)| + |g(b)| + |g(b) - g(a)| = 2 \max(|g(a)|, |g(b)|)$. Which constants $c_k$ does this give?
2. Which bound does @eq:hos-mu give for $\int_0^1 e^{i\lambda x^3} \, dx$?
3. Does the lemma hold in the case $k = 2$ for $\varphi(x) = |x|$ on $[-1, 1]$?
:::
