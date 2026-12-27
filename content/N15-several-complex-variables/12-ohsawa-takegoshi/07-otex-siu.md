---
title: Approximation of weights, and the theorem of Siu
---

A plurisubharmonic function can be complicated near the points with the value $-\infty$. The extension theorem compares it with the logarithm of a Bergman kernel, which comes from holomorphic functions.

## Approximation by kernels

For a weight $\varphi$ and $m \ge 1$ let $K_{m \varphi}$ be the reproducing kernel of the space $A^2(\Omega, m \varphi)$ from @prop:berg-weight.

::: theorem thm:otex-demailly (Demailly's approximation) {lean="none: not in Mathlib"}
Let $\Omega \subset \mathbb{C}^n$ be bounded and pseudoconvex, with $\lvert z - w \rvert \le R$ for all $z, w \in \Omega$. Let $\varphi \in \operatorname{PSH}(\Omega)$ with $\varphi \not\equiv -\infty$ on each component. For $m = 1, 2, \ldots$ let
$$ \varphi_m(z) = \frac1m \log K_{m \varphi}(z, z) . $$ {#eq:otex-phi-m}
Then $\varphi_m \in \operatorname{PSH}(\Omega)$, and for all $z \in \Omega$ and $r > 0$ with $B(z, r) \subseteq \Omega$
$$ \varphi(z) - \frac{n}{m} \log(\pi R^2) \le \varphi_m(z) \le \sup_{B(z, r)} \varphi + \frac1m \log \frac{n!}{\pi^n r^{2n}} . $$ {#eq:otex-demailly}
So $\varphi_m \to \varphi$ at each point.
:::

::: proof
*The lower bound.* If $\varphi(z) = -\infty$, there is nothing to prove. Otherwise @cor:otex-point for the weight $m \varphi$ gives $F$ with $F(z) = 1$ and $\lVert F \rVert_{m\varphi}^2 \le (\pi R^2)^n e^{-m \varphi(z)}$. So $K_{m\varphi}(z, z) \ge (\pi R^2)^{-n} e^{m \varphi(z)}$. In particular $\varphi_m \not\equiv -\infty$ on each component. So $\varphi_m$ is plurisubharmonic by part 4 of @prop:berg-weight.

*The upper bound.* Let $f \in A^2(\Omega, m \varphi)$ have norm at most 1, and let $M = \sup_{B(z, r)} \varphi$. The ball $B(z, r)$ has the measure $\pi^n r^{2n} / n!$. By @prop:hsev-mean and the Cauchy-Schwarz inequality
$$ \lvert f(z) \rvert^2 \le \frac{n!}{\pi^n r^{2n}} \int_{B(z, r)} \lvert f \rvert^2 \, d\lambda \le \frac{n!}{\pi^n r^{2n}} \, e^{m M} \int_\Omega \lvert f \rvert^2 e^{-m \varphi} \, d\lambda . $$
The supremum over $f$ is $K_{m\varphi}(z, z)$.

*The limit.* By @eq:otex-demailly the limits of $\varphi_m(z)$ for $m \to \infty$ lie between $\varphi(z)$ and $\sup_{B(z, r)} \varphi$. Since $\varphi$ is upper semicontinuous, this supremum tends to $\varphi(z)$ for $r \to 0$.
:::

This is **Demailly's approximation**. By part 3 of @thm:berg-kernel, $\varphi_m = \frac1m \log \sum_j \lvert e_j \rvert^2$ with holomorphic functions $e_j$. @fig:otex-approximation shows an example.

::: figure fig:otex-approximation {fig=n15-otex-approximation width=0.8}
The function $\varphi(z) = \log \lvert z \rvert$ on $\Delta$ and the functions $\varphi_m$ for $m = 1$ and $m = 4$, against $\lvert z \rvert$.
:::

::: example ex:otex-phi-m (One logarithm)
Let $\varphi = c \log \lvert z \rvert$ on $\Delta$ with $c > 0$. The powers $z^k$ are orthogonal in $A^2(\Delta, m \varphi)$, and
$$ \lVert z^k \rVert^2 = 2 \pi \int_0^1 \varrho^{2k - mc + 1} \, d\varrho = \frac{\pi}{k + 1 - mc/2} \qquad \text{if } k > \frac{mc}{2} - 1 . $$
Otherwise the integral is infinite. The least such $k \ge 0$ is $\lfloor mc/2 \rfloor$. So
$$ K_{m\varphi}(z, z) = \frac1\pi \sum_{k \ge \lfloor mc/2 \rfloor} \Bigl( k + 1 - \frac{mc}{2} \Bigr) \lvert z \rvert^{2k} . $$ {#eq:otex-log-kernel}
Near 0 the function $\varphi_m$ is $\frac2m \lfloor mc/2 \rfloor \log \lvert z \rvert$ up to a bounded term. The factor differs from $c$ by less than $2/m$.
:::

## Lelong numbers

Let $\varphi$ be plurisubharmonic near $\overline{B}(x, r_0) \subset \mathbb{C}^n$ and not $-\infty$ near $x$. For $0 < r \le r_0$ put $S(r) = \max_{\lvert z - x \rvert \le r} \varphi(z)$.

::: lemma lem:otex-lelong (Growth at a point) {lean="none: not in Mathlib"}
1. $S$ is a convex function of $\log r$ that does not decrease. The limit $\nu = \lim_{r \to 0} S(r) / \log r$ exists, and $0 \le \nu < \infty$.
2. For $0 < \lvert z - x \rvert \le r_0$ we have $\varphi(z) \le S(r_0) + \nu \log \frac{\lvert z - x \rvert}{r_0}$.
:::

::: proof
*Part 1.* Let $0 < r_1 < r_2 \le r_0$, and let $A + B \log r$ be the function with the values $S(r_j)$ at $r_j$. Here $B \ge 0$. Let $\lvert w \rvert = 1$. The function $\varphi(x + \tau w) - A - B \log \lvert \tau \rvert$ is subharmonic for $r_1 < \lvert \tau \rvert < r_2$ or constant $-\infty$, and its upper limits on both circles are at most 0. By the maximum principle it is at most 0. So $S(r) \le A + B \log r$ for $r_1 \le r \le r_2$, and this is convexity. The quotient
$$ \frac{S(r_0) - S(r)}{\log r_0 - \log r} $$
is $\ge 0$ and does not increase if $r$ decreases. So it has a limit $\nu$ for $r \to 0$, and $S(r) / \log r$ has the same limit.

*Part 2.* The quotient is at least $\nu$ for each $r$. Take $r = \lvert z - x \rvert$ and use $\varphi(z) \le S(r)$.
:::

::: definition def:otex-lelong (Lelong number) {lean="none: not in Mathlib"}
The **Lelong number** of $\varphi$ at $x$ is
$$ \nu(\varphi, x) = \lim_{r \to 0} \frac{1}{\log r} \max_{\lvert z - x \rvert \le r} \varphi(z) . $$ {#eq:otex-lelong}
:::

It is the largest number $\nu$ for which $\varphi(z) \le \nu \log \lvert z - x \rvert + C$ holds near $x$ with some $C$. It is 0 if $\varphi(x) > -\infty$. It is also 0 for $- \sqrt{- \log \lvert z \rvert}$ at 0, where the value is $-\infty$.

::: example ex:otex-lelong (Holomorphic functions)
Let $f \not\equiv 0$ be holomorphic near $x$, and let $k = \operatorname{ord}_x f$ be the least degree in its Taylor series at $x$. Then $\max_{\lvert z - x \rvert \le r} \lvert f \rvert$ lies between $c r^k$ and $C r^k$ for small $r$, with $c > 0$. So $\nu(\log \lvert f \rvert, x) = k$. For $f = z^2 - w^3$ at 0 this is 2. In @fig:otex-lelong the slope of $S$ for $r \to 0$ is the Lelong number.
:::

::: figure fig:otex-lelong {fig=n15-otex-lelong width=0.8}
The maximum $S(r)$ against $\log r$ for three functions on $\mathbb{C}^2$ at the point 0: $\log(\lvert z \rvert^2 + \lvert w \rvert^4)$, $\log \lvert z^2 - w^3 \rvert$ and $\log \lvert z + 0.1 \rvert$. The first two agree for $r \le 1$. The slopes at the left end are 2, 2 and 0.
:::

::: proposition prop:otex-lelong (Lelong numbers of the approximations) {lean="none: not in Mathlib"}
In the situation of @thm:otex-demailly, for all $x \in \Omega$ and $m \ge 1$,
$$ \nu(\varphi, x) - \frac{2n}{m} \le \nu(\varphi_m, x) \le \nu(\varphi, x) , \qquad \nu(\varphi_m, x) = \frac2m \, \min \{ \operatorname{ord}_x f : f \in A^2(\Omega, m \varphi) \} . $$ {#eq:otex-lelong-m}
Here $\operatorname{ord}_x f = \infty$ if $f = 0$ near $x$.
:::

::: proof
*The two inequalities.* Let $C$ be the constant $\frac{n}{m} \log(\pi R^2)$. From $\varphi_m \ge \varphi - C$ we get $S_{\varphi_m}(r) \ge S_\varphi(r) - C$. We divide by $\log r < 0$, and for $r \to 0$ this gives $\nu(\varphi_m, x) \le \nu(\varphi, x)$. For $\lvert z - x \rvert \le r$ we have $B(z, r) \subseteq B(x, 2r)$. So for small $r$ the right side of @eq:otex-demailly gives
$$ S_{\varphi_m}(r) \le S_\varphi(2r) + \frac1m \log \frac{n!}{\pi^n} - \frac{2n}{m} \log r . $$
Again we divide by $\log r < 0$ and let $r \to 0$.

*The formula.* Let $k$ be the minimum on the right. It is finite, because $\varphi_m \not\equiv -\infty$ on the component of $x$. Let $\overline{B}(x, s) \subset \Omega$. By part 1 of @prop:berg-weight all $f$ in the unit ball of $A^2(\Omega, m\varphi)$ satisfy $\lvert f \rvert \le C'$ on $\overline{B}(x, s)$ with one $C'$. For $\lvert w \rvert = 1$ the function $\tau^{-k} f(x + \tau w)$ is holomorphic for $\lvert \tau \rvert < s$, so by the maximum principle
$$ \lvert f(z) \rvert \le C' \Bigl( \frac{\lvert z - x \rvert}{s} \Bigr)^k \qquad \text{on } B(x, s) . $$
Hence $\varphi_m(z) \le \frac{2k}{m} \log \lvert z - x \rvert + C''$, and $\nu(\varphi_m, x) \ge 2k/m$. If $f$ has order $k$ and norm 1, then $\varphi_m \ge \frac1m \log \lvert f \rvert^2$. So $\nu(\varphi_m, x) \le 2k/m$ by @ex:otex-lelong.
:::

## The theorem of Siu

::: theorem thm:otex-siu (Siu's semicontinuity theorem) {lean="none: not in Mathlib"}
Let $\Omega \subseteq \mathbb{C}^n$ be open, and let $\varphi \in \operatorname{PSH}(\Omega)$ with $\varphi \not\equiv -\infty$ on each component. For each $c > 0$ the set
$$ E_c(\varphi) = \{ x \in \Omega : \nu(\varphi, x) \ge c \} $$
is an analytic set in $\Omega$.
:::

::: proof
By @def:aset-analytic it is enough to look at a ball $B$ with $\overline{B} \subset \Omega$. The Lelong number at $x$ depends only on $\varphi$ near $x$. So we may apply @prop:otex-lelong on $B$. It gives
$$ E_c(\varphi) \cap B = \bigcap_{m = 1}^\infty \Bigl\{ x \in B : \nu(\varphi_m, x) \ge c - \frac{2n}{m} \Bigr\} . $$ {#eq:otex-siu-sets}
Indeed "$\subseteq$" is the left inequality in @eq:otex-lelong-m. If $x$ is in all sets on the right, then $\nu(\varphi, x) \ge \nu(\varphi_m, x) \ge c - \frac{2n}{m}$ for all $m$, so $\nu(\varphi, x) \ge c$.

By the formula in @eq:otex-lelong-m the condition for $m$ says that $\operatorname{ord}_x f \ge \frac{mc}{2} - n$ for all $f \in A^2(B, m\varphi)$. So $x$ is a common zero of all derivatives $\partial^\alpha f$ with $\lvert \alpha \rvert < \frac{mc}{2} - n$ and $f \in A^2(B, m \varphi)$. Hence $E_c(\varphi) \cap B$ is the set of common zeros of a family of holomorphic functions on $B$. By @cor:wprp-families finitely many members of the family have the same common zeros near each point.
:::

This is **Siu's semicontinuity theorem**. Siu proved it in 1974 by other methods [@siu1974]. The set $\{ \varphi = -\infty \}$ itself need not be analytic, as we now see.

::: example ex:otex-dense (A dense set of poles)
Let $(a_j)$ be a dense sequence of different points in $\Delta$, and let $\varphi(z) = \sum_{j=1}^\infty 2^{-j} \log \frac{\lvert z - a_j \rvert}{2}$. All terms are negative, and the integral of the sum over $\Delta$ is finite. So $\varphi$ is subharmonic, and it is $-\infty$ at each $a_j$, but not everywhere. An analytic set in $\Delta$ that contains all $a_j$ is $\Delta$ itself. By @thm:otex-siu the set $E_c(\varphi)$ has no limit point in $\Delta$, for each $c > 0$.
:::

::: check chk:otex-siu
1. Compute $\nu(\varphi_m, 0)$ for $\varphi = \log \lvert z \rvert$ on $\Delta$ and $m = 1, 2, 3, 4$.
2. What is $E_0(\varphi)$? Is the set of all $x$ with $\nu(\varphi, x) > 0$ always analytic?
3. Where does the proof of @thm:otex-siu use that the constants in @eq:otex-demailly are divided by $m$?
:::
