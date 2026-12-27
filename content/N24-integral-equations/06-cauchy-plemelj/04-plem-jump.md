---
title: The jump formulas
---

## The Cauchy integral of a density

::: definition def:plem-cauchy-integral (Cauchy integral) {lean="none: Mathlib has cauchyPowerSeries for circles, but no Cauchy integral over a general curve"}
Let $\varphi$ be integrable on $\Gamma$. The **Cauchy integral of the density** $\varphi$ is the function
$$ (C\varphi)(z) = \frac{1}{2\pi i} \int_\Gamma \frac{\varphi(\tau)}{\tau - z} \, d\tau , \qquad z \in \mathbb{C} \setminus \Gamma . $$ {#eq:plem-cauchy}
:::

We also write $\Phi$ for $C\varphi$. Two facts hold for each integrable $\varphi$.

- $\Phi$ is holomorphic off $\Gamma$. For $z$ and $z + h$ off $\Gamma$ the difference quotient of $\frac{1}{\tau - z}$ is $\frac{1}{(\tau - z)(\tau - z - h)}$, and it converges to $\frac{1}{(\tau - z)^2}$ uniformly for $\tau \in \Gamma$ as $h \to 0$. So $\Phi'(z) = \frac{1}{2\pi i} \int_\Gamma \frac{\varphi(\tau)}{(\tau - z)^2} \, d\tau$.
- As $z \to \infty$,
$$ z \, \Phi(z) \to -\frac{1}{2\pi i} \int_\Gamma \varphi(\tau) \, d\tau , $$ {#eq:plem-infinity}
because $\frac{z}{\tau - z} \to -1$ uniformly on $\Gamma$. In particular $\Phi(\infty) = 0$, that is, $\Phi(z) \to 0$ as $z \to \infty$.

If $\varphi$ is the restriction of a function that is holomorphic on an open set that contains $D$ and $\Gamma$, then $C\varphi = \varphi$ in $D$ and $C\varphi = 0$ in the outside. This is @thm:cif-general-formula with the index of @prop:plem-principal-value. For a general density $C\varphi$ is still holomorphic on both sides, but it has two different limits on $\Gamma$, and in general neither of them is $\varphi$.

## Both limits

We write $\Phi^+(t)$ for the limit of $\Phi(z)$ as $z \to t$ from $D$, the left side, and $\Phi^-(t)$ for the limit from the outside, the right side.

::: theorem thm:plem-sokhotski-plemelj (Sokhotski and Plemelj) {lean="none: new; Mathlib has no boundary values of Cauchy integrals"}
Let $\varphi \in C^\alpha(\Gamma)$ with $0 < \alpha \le 1$, and let $\Phi = C\varphi$. The restriction of $\Phi$ to $D$ has a continuous extension to $D \cup \Gamma$, and the restriction to the outside has a continuous extension to the outside together with $\Gamma$. The values $\Phi^+$ and $\Phi^-$ of these extensions on $\Gamma$ are
$$ \Phi^+ = \tfrac12 \varphi + \tfrac12 S\varphi , \qquad \Phi^- = -\tfrac12 \varphi + \tfrac12 S\varphi . $$ {#eq:plem-jump}
Equivalently,
$$ \Phi^+ - \Phi^- = \varphi , \qquad \Phi^+ + \Phi^- = S\varphi . $$ {#eq:plem-jump-sum}
If $\alpha < 1$, there is a number $B$ that depends only on $\Gamma$ and $\alpha$ with
$$ |\Phi(z) - \Phi^\pm(t)| \le B \, \lVert \varphi \rVert_\alpha \, |z - t|^\alpha $$ {#eq:plem-rate}
for each $z$ near $\Gamma$ and its nearest point $t$ on $\Gamma$, with the sign $+$ for $z \in D$ and $-$ for $z$ in the outside.
:::

These are the **Sokhotski-Plemelj formulas**. The idea of the proof is in @eq:plem-subtracted: we take the value $\varphi(t)$ at the nearest point out of the density. The integral of $\frac{1}{\tau - z}$, divided by $2 \pi i$, is known, and it jumps from 1 to 0. The rest has a density that is 0 at $t$, and it does not jump.

::: proof
Suppose first that $\alpha < 1$. Let $z = z_\rho(s)$ with $0 < |\rho| \le \rho_0$, and $t = \gamma(s)$. By @prop:plem-principal-value
$$ \Phi(z) = \varphi(t) \, n(\Gamma, z) + \Psi(z) , \qquad \Psi(z) = \frac{1}{2\pi i} \int_\Gamma \frac{\varphi(\tau) - \varphi(t)}{\tau - z} \, d\tau , $$ {#eq:plem-nearest}
where $n(\Gamma, z)$ is 1 for $\rho > 0$ and 0 for $\rho < 0$. Let $\Psi(t)$ be the same integral with $t$ in place of $z$ in the denominator. By @eq:plem-subtracted $\Psi(t) = \frac12 (S\varphi)(t) - \frac12 \varphi(t)$. The difference is
$$ \Psi(z) - \Psi(t) = \frac{1}{2\pi i} \int_\Gamma \big( \varphi(\tau) - \varphi(t) \big) \, \frac{z - t}{(\tau - z)(\tau - t)} \, d\tau . $$
Let $\tau = \gamma(s + u)$ with $|u| \le \pi$. By @lem:plem-chord-arc $|\varphi(\tau) - \varphi(t)| \le \lVert \varphi \rVert_\alpha A^\alpha |u|^\alpha$, $|\tau - z| \ge c(|u| + |\rho|)$ and $|\tau - t| \ge c|u|$. Part 1 of the lemma also gives $|\gamma'| \le A$, so $|z - t| \le A|\rho|$. The substitution $u = |\rho| v$ gives
$$ |\Psi(z) - \Psi(t)| \le B \, \lVert \varphi \rVert_\alpha \int_0^\infty \frac{u^{\alpha - 1} |\rho|}{u + |\rho|} \, du = B \, \lVert \varphi \rVert_\alpha \, |\rho|^\alpha \int_0^\infty \frac{v^{\alpha - 1}}{1 + v} \, dv . $$ {#eq:plem-rate-integral}
The last integral is finite for $0 < \alpha < 1$. Since $|z - t| \ge c|\rho|$, this is @eq:plem-rate with $\Phi^+(t) = \varphi(t) + \Psi(t)$ and $\Phi^-(t) = \Psi(t)$. These are the functions in @eq:plem-jump.

For each $\rho$ the function $s \mapsto \Phi(z_\rho(s))$ is continuous, and by @eq:plem-rate it converges uniformly as $\rho \to 0+$ and as $\rho \to 0-$. So $\Phi^+$ and $\Phi^-$ are continuous on $\Gamma$. Now let $z_j \in D$ be any points with $z_j \to t_0 \in \Gamma$, and let $t_j$ be a point of $\Gamma$ nearest to $z_j$. Then $|t_j - t_0| \le |t_j - z_j| + |z_j - t_0| \le 2 |z_j - t_0|$, so $\Phi^+(t_j) \to \Phi^+(t_0)$. By @eq:plem-rate $\Phi(z_j) - \Phi^+(t_j) \to 0$. Hence $\Phi(z_j) \to \Phi^+(t_0)$. So $\Phi$ with the values $\Phi^+$ on $\Gamma$ is continuous on $D \cup \Gamma$. For the outside we argue in the same way.

For $\alpha = 1$ use that $\varphi \in C^{\alpha'}(\Gamma)$ for each $\alpha' < 1$.
:::

The limit exists for every way in which $z$ comes near $t$ on one side, also along a curve that touches $\Gamma$ (@fig:plem-approach at the start of the chapter shows a normal).

::: example ex:plem-pole-jump (The density with a pole)
Let $\varphi(\tau) = \frac{1}{\tau - a}$ with $a \notin \Gamma$. As in @ex:plem-pole, for $z \notin \Gamma$, $z \ne a$
$$ (C\varphi)(z) = \frac{1}{z - a} \big( n(\Gamma, z) - n(\Gamma, a) \big) . $$
If $a$ is in the outside, this is $\frac{1}{z - a}$ in $D$ and 0 in the outside. If $a \in D$, it is 0 in $D$ and $-\frac{1}{z - a}$ in the outside. In both cases the jump $\Phi^+ - \Phi^-$ is $\frac{1}{t - a}$, and the sum of the limits is the function $S\varphi$ of @eq:plem-pole.
:::

::: example ex:plem-real-part (The real part on the circle)
Let $\Gamma$ be the unit circle and $\varphi(\tau) = \operatorname{Re} \tau$. On the circle $\bar\tau = \frac1\tau$, so $\varphi(\tau) = \frac12 \big( \tau + \frac1\tau \big)$. By Cauchy's formula for $\tau$ and @ex:plem-pole-jump with $a = 0$ for $\frac1\tau$,
$$ \Phi(z) = \frac z2 \quad (|z| < 1) , \qquad \Phi(z) = -\frac{1}{2z} \quad (|z| > 1) . $$ {#eq:plem-real-part}
So $\Phi^+(t) = \frac t2$ and $\Phi^-(t) = -\frac{1}{2t}$, and $S\varphi(t) = \frac12 \big( t - \frac1t \big) = i \operatorname{Im} t$. The density is real, but inside the circle $\Phi$ is not the real part of $z$. The Cauchy integral does not solve the problem to find a holomorphic function in $D$ with given values on $\Gamma$, unless $S\varphi = \varphi$.
:::

## The limits are Hölder functions

::: theorem thm:plem-privalov (Privalov) {lean="none: new; Mathlib has no theorem of Privalov"}
Let $0 < \alpha < 1$ and $\varphi \in C^\alpha(\Gamma)$.

1. $S\varphi \in C^\alpha(\Gamma)$, and $\lVert S\varphi \rVert_\alpha \le B \, \lVert \varphi \rVert_\alpha$ with a number $B$ that depends only on $\Gamma$ and $\alpha$. So $\Phi^+$ and $\Phi^-$ are in $C^\alpha(\Gamma)$.
2. $\Phi = C\varphi$, extended by $\Phi^+$, satisfies $|\Phi(z) - \Phi(z')| \le B \, \lVert \varphi \rVert_\alpha \, |z - z'|^\alpha$ for all $z, z' \in D \cup \Gamma$. The same holds for the outside with $\Phi^-$.
:::

This is **Privalov's theorem**. In part 1 the problem is that $\frac{1}{|\tau - t|}$ is not integrable, so the method of @prop:plem-weak-kernel fails: it would give a logarithm. The cancellation of both sides of $t$ removes it.

::: proof
In this proof $B$ is a number that depends only on $\Gamma$ and $\alpha$, and may be another one at each place. We may suppose that $\lVert \varphi \rVert_\alpha = 1$.

*Part 1.* Let $f(\sigma) = \varphi(\gamma(\sigma))$ and $g(s, \sigma) = \frac{\gamma'(\sigma)}{\gamma(\sigma) - \gamma(s)}$. By @eq:plem-subtracted $S\varphi(\gamma(s)) = f(s) + \frac{1}{\pi i} I(s)$ with
$$ I(s) = \int_{s - \pi}^{s + \pi} (f(\sigma) - f(s)) \, g(s, \sigma) \, d\sigma . $$
Since $|f(\sigma) - f(s)| \le B |\sigma - s|^\alpha$ and $|g(s, \sigma)| \le \frac{B}{|\sigma - s|}$, the function $I$ is bounded by $B$. Let $s' = s + \delta$ with $0 < \delta \le 1$. In $I(s')$ we may integrate over the same interval, because the integrand has the period $2\pi$. Let $J$ be the set of $\sigma$ with $|\sigma - s| < 2\delta$, and $J'$ the rest of the interval. Then
$$ \begin{aligned} I(s) - I(s') = {} & \int_J (f(\sigma) - f(s)) \, g(s, \sigma) \, d\sigma - \int_J (f(\sigma) - f(s')) \, g(s', \sigma) \, d\sigma \\ & + \int_{J'} (f(\sigma) - f(s)) \, \big( g(s, \sigma) - g(s', \sigma) \big) \, d\sigma + (f(s') - f(s)) \int_{J'} g(s', \sigma) \, d\sigma . \end{aligned} $$ {#eq:plem-privalov-split}
We bound the four terms by $B\delta^\alpha$.

The *first* one is at most $B \int_{|u| < 2\delta} |u|^{\alpha - 1} \, du \le B \delta^\alpha$. The *second* one is bounded in the same way, since $|\sigma - s'| < 3\delta$ on $J$.

In the *third* term
$$ g(s, \sigma) - g(s', \sigma) = \gamma'(\sigma) \, \frac{\gamma(s) - \gamma(s')}{(\gamma(\sigma) - \gamma(s))(\gamma(\sigma) - \gamma(s'))} . $$
On $J'$ we have $\frac12 |\sigma - s| \le |\sigma - s'| \le \frac{3\pi}{2}$. So part 1 of @lem:plem-chord-arc bounds the modulus by $\frac{B\delta}{|\sigma - s|^2}$, and the third term is at most $B\delta \int_{2\delta}^\infty u^{\alpha - 2} \, du \le \frac{B \delta^\alpha}{1 - \alpha}$. Here we need $\alpha < 1$.

In the *fourth* term $|f(s') - f(s)| \le B\delta^\alpha$, so its integral must be bounded. By @lem:plem-comparison we can replace $g(s', \sigma)$ by $\frac{1}{\sigma - s'}$ with an error of at most $2\pi M$. And
$$ \int_{J'} \frac{d\sigma}{\sigma - s'} = \log \frac{3\delta}{\pi + \delta} + \log \frac{\pi - \delta}{\delta} = \log \frac{3(\pi - \delta)}{\pi + \delta} , $$ {#eq:plem-cancel}
which lies between $\log \frac32$ and $\log 3$ for $0 < \delta \le 1$. So the two large parts cancel, and the fourth term is at most $B\delta^\alpha$.

This proves $|I(s) - I(s')| \le B |s - s'|^\alpha$ for $|s - s'| \le 1$. With @lem:plem-chord-arc we get part 1.

*Part 2.* Let $d(z)$ be the distance of $z$ from $\Gamma$. First we bound $\Phi'$. Let $d(z) \le c\rho_0$, let $t$ be a nearest point, and $z = z_\rho(s)$. Since $\int_\Gamma \frac{d\tau}{(\tau - z)^2} = 0$, we have
$$ |\Phi'(z)| = \left| \frac{1}{2\pi i} \int_\Gamma \frac{\varphi(\tau) - \varphi(t)}{(\tau - z)^2} \, d\tau \right| \le B \int_0^\infty \frac{u^\alpha}{(u + |\rho|)^2} \, du = B |\rho|^{\alpha - 1} \le B \, d(z)^{\alpha - 1} . $$ {#eq:plem-derivative}
For $d(z) > c\rho_0$ we have $|\Phi'(z)| \le B$. Now let $z, z'$ be in $D$, or both in the outside. We may suppose that $|z - z'| \le 1$, because $\Phi$ is bounded.

*Case 1:* $|z - z'| < \frac12 d(z)$. Then all points on the segment from $z$ to $z'$ have a distance of more than $\frac12 d(z)$ from $\Gamma$. So $|\Phi(z) - \Phi(z')| \le B \, |z - z'| \, (d(z)^{\alpha - 1} + 1)$. Since $|z - z'|^{1 - \alpha} \le d(z)^{1 - \alpha}$ and $|z - z'| \le 1$, this is at most $2B \, |z - z'|^\alpha$.

*Case 2:* $|z - z'| \ge \frac12 d(z)$. Then $d(z) \le 2 |z - z'|$ and $d(z') \le 3|z - z'|$. The nearest points $t$ and $t'$ have $|t - t'| \le 6|z - z'|$. If both distances are at most $c\rho_0$, then @eq:plem-rate, part 1 and @eq:plem-rate again bound the three differences $\Phi(z) - \Phi^\pm(t)$, $\Phi^\pm(t) - \Phi^\pm(t')$ and $\Phi^\pm(t') - \Phi(z')$. If one of them is larger, then $|z - z'| \ge \frac13 c\rho_0$, and the bound holds because $\Phi$ is bounded.

If $z$ or $z'$ is on $\Gamma$, take limits.
:::

For $\alpha = 1$ part 1 is false (@exr:plem-not-lipschitz), and for functions that are only continuous the limits need not exist (@exr:plem-not-continuous).

## Values close to the curve

How do we compute $C\varphi(z)$? For $z$ far from $\Gamma$ the trapezoid rule in the parameter is good. Close to $\Gamma$ the integrand has a high peak, and the rule needs a step that is small against the distance. The decomposition @eq:plem-nearest helps also here.

::: algorithm alg:plem-near (A Cauchy integral near the curve)
Input: the curve `c`, the density `phi`, a point $z$ and the parameter `s0` of its nearest point $t$ on $\Gamma$, the index of $\Gamma$ about $z$, and the number $n$ of nodes. Output: an approximation of $(C\varphi)(z)$. The function `Integral` is the trapezoid rule for @eq:plem-cauchy. This is the function `Near` of the package `examples/N24/cauchy`.

```go file=examples/N24/cauchy/cauchy.go region=near
at := phi(c.G(s0))
rest := func(t complex128) complex128 { return phi(t) - at }
return complex(index, 0)*at + Integral(c, rest, z, n)
```
:::

::: example ex:plem-distances (Three distances)
Let $\Gamma$ be the ellipse $\gamma(s) = 2 \cos s + i \sin s$ and $\varphi(\tau) = \operatorname{Re} \tau$. We can compute $\Phi$ by hand. On $\Gamma$ we have $\operatorname{Re} \tau = \frac23 \tau + \frac23 \big( \tau - \sqrt{\tau^2 - 3} \big)$, where the root is the one that is like $\tau$ at infinity. With $\tau = 2 \cos s + i \sin s$ this root is $\cos s + 2i \sin s$. The first term is holomorphic in the plane, and the second one is holomorphic in the outside with the value 0 at infinity. In @sec:plem-involution we shall see that this gives
$$ \Phi(z) = \tfrac23 z \quad (z \in D) , \qquad \Phi(z) = -\tfrac23 \big( z - \sqrt{z^2 - 3} \big) \quad (z \text{ outside}) . $$ {#eq:plem-ellipse}
Take $t = \gamma(1) = 1.08060 + 0.84147 i$ and the points at the distance $d$ from $t$ on the normal.

| $d$ | inside | outside | difference |
| --- | --- | --- | --- |
| 0.1 | $0.70002 + 0.49751 i$ | $-0.34040 + 0.53089 i$ | $1.04042 - 0.03339 i$ |
| 0.01 | $0.71837 + 0.55463 i$ | $-0.35817 + 0.55782 i$ | $1.07653 - 0.00319 i$ |
| 0.001 | $0.72020 + 0.56035 i$ | $-0.36000 + 0.56066 i$ | $1.08020 - 0.00032 i$ |
| limit | $0.72040 + 0.56098 i$ | $-0.36020 + 0.56098 i$ | $1.08060$ |

The next table shows the error of the computed value inside, for the rule without the subtraction and with it.

| $d$ | method | $n = 64$ | $n = 256$ | $n = 1024$ |
| --- | --- | --- | --- | --- |
| 0.1 | plain | $2.7 \cdot 10^{-2}$ | $4.3 \cdot 10^{-7}$ | $< 10^{-15}$ |
| 0.1 | @alg:plem-near | $2.5 \cdot 10^{-3}$ | $3.8 \cdot 10^{-8}$ | $< 10^{-15}$ |
| 0.01 | plain | $0.78$ | $0.24$ | $3.3 \cdot 10^{-3}$ |
| 0.01 | @alg:plem-near | $6.8 \cdot 10^{-3}$ | $2.2 \cdot 10^{-3}$ | $2.9 \cdot 10^{-5}$ |
| 0.001 | plain | $0.96$ | $0.69$ | $1.3$ |
| 0.001 | @alg:plem-near | $8.5 \cdot 10^{-4}$ | $6.1 \cdot 10^{-4}$ | $1.2 \cdot 10^{-3}$ |

Without the subtraction the result is useless when $d$ is smaller than the distance of the nodes. With it the error is small, because the density is 0 where the kernel is large. But the error does not decrease with $n$ as long as the nodes are too far apart. Chapter 12 comes back to this question.
:::

::: check chk:plem-jump
1. Let $\Gamma$ be the unit circle and $\varphi(\tau) = 3 + \tau^{-2}$. Find $\Phi$ on both sides and check @eq:plem-jump-sum.
2. The function $\Phi$ is 0 in the outside for some density $\varphi$. What is $S\varphi$?
3. Why does the proof of @thm:plem-sokhotski-plemelj use a point $t$ that is nearest to $z$, and not a fixed $t$?
:::
