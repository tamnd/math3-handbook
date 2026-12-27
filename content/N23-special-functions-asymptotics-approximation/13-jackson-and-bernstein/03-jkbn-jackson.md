---
title: Direct theorems
---

## Trigonometric approximation

Let $\mathcal{T}_n$ be the space of the real [[trigonometric-polynomial|trigonometric polynomials]] of degree at most $n$. A function in it has the form $a_0 + \sum_{k=1}^n (a_k \cos kt + b_k \sin kt)$. If it is not 0, it has at most $2n$ zeros in $[0, 2\pi)$ with multiplicity, because $e^{int}$ times it is a polynomial of degree at most $2n$ in $e^{it}$. For a continuous function $f$ of period $2\pi$ let
$$ E_n^*(f) = \min_{T \in \mathcal{T}_n} \lVert f - T \rVert . $$
The minimum exists by @prop:chba-existence. In this section $\lVert f' \rVert$ is the essential supremum of $|f'|$ if $f'$ exists only almost everywhere.

How well can we approximate $f$ if $|f'| \le 1$? A wave with slope $\pm 1$ has to go up and down. If it does this $n + 1$ times in one period, a polynomial of degree $n$ cannot follow, as @fig:jkbn-favard shows. The theorem says that this is the worst case.

::: figure fig:jkbn-favard {fig=n23-jkbn-favard width=0.85}
The triangle wave with slope $\pm 1$ and period $\frac{2\pi}{3}$ on $[0, 2\pi]$. It takes the values $\pm \frac\pi6$ with alternate signs at the 6 marked points of $[0, 2\pi)$. So 0 is a best approximation in $\mathcal{T}_2$, and $E_2^* = \frac\pi6$.
:::

::: theorem thm:jkbn-favard (Favard's inequality) {lean="none: Mathlib has no such inequality; the proof comes with the Lean file of the volume"}
Let $f$ be absolutely continuous of period $2\pi$ with a bounded derivative, and let $n \ge 0$.

1. $E_n^*(f) \le \dfrac{\pi}{2(n+1)} \, \lVert f' \rVert$.
2. $E_n^*(f) \le \dfrac{\pi}{2(n+1)} \, \lVert f' - T \rVert$ for each $T \in \mathcal{T}_n$. If $f'$ is continuous, then
   $$ E_n^*(f) \le \frac{\pi}{2 (n + 1)} \, E_n^*(f') . $$ {#eq:jkbn-favard-step}
3. In part 1 equality holds for the triangle wave of period $\frac{2\pi}{n+1}$ with slope $\pm 1$.
:::

This is **Favard's inequality**. It has nothing to do with Favard's theorem on orthogonal polynomials in Chapter 8.

*Plan of the proof.*

1. We write $f$ as its mean plus a convolution of $f'$ with a fixed kernel $B$.
2. We replace $B$ by a polynomial $\tau \in \mathcal{T}_n$. The result is a polynomial in $\mathcal{T}_n$, and the error is at most $\frac1\pi \lVert f' \rVert \int |B - \tau|$.
3. We choose $\tau$ by interpolation, so that $B - \tau$ changes its sign exactly where $\sin (n+1) t$ does.
4. Then the integral of $|B - \tau|$ can be computed without $\tau$.

## The kernel

Let $B$ have the period $2\pi$, with $B(t) = \frac{\pi - t}{2}$ for $0 < t < 2\pi$ and $B(0) = 0$. This is the sum of the series $\sum_{k \ge 1} \frac{\sin kt}{k}$, but the proof does not use the series.

::: lemma lem:jkbn-kernel (The kernel in the mean) {lean="none: Mathlib has no such lemma; it comes with the Lean file of the volume"}
Let $n \ge 0$ and $N = n + 1$. There is a $\tau \in \mathcal{T}_n$ with
$$ \int_0^{2\pi} |B(t) - \tau(t)| \, dt = \frac{\pi^2}{2N} . $$
:::

::: proof
*A function that $\mathcal{T}_n$ does not see.* Let $s(t) = \operatorname{sgn} \sin Nt$. Then $s(t + \frac\pi N) = -s(t)$. So for $|k| \le n$ the number $I = \int_0^{2\pi} s(t) e^{ikt} \, dt$ satisfies $I = -e^{ik\pi/N} I$. Since $|k| < N$, the factor is not 1, and $I = 0$. So $\int s \, T = 0$ for all $T \in \mathcal{T}_n$.

*The integral with $B$.* The sign $s$ is $1$ on $(\frac{2j\pi}{N}, \frac{(2j+1)\pi}{N})$ and $-1$ on the next interval of the same length. There $B$ is smaller by $\frac{\pi}{2N}$. We add over $0 \le j < N$:
$$ \int_0^{2\pi} B(t) \, s(t) \, dt = N \cdot \frac{\pi}{2N} \cdot \frac{\pi}{N} = \frac{\pi^2}{2N} . $$

*The choice of $\tau$.* We look for $\tau(t) = \sum_{k=1}^n b_k \sin kt$ with $\tau = B$ at $\frac{j\pi}{N}$ for $1 \le j \le n$. The quotient $\tau(t) / \sin t$ can be any polynomial of degree at most $n - 1$ in $\cos t$. So this is an interpolation at $n$ different points $\cos \frac{j\pi}{N}$, and $\tau$ exists. For $n = 0$ we take $\tau = 0$.

*The signs.* Let $g = B - \tau$ on $(0, 2\pi)$. Since $g(2\pi - t) = -g(t)$, the function $g$ is 0 at the $2n + 1$ points $\frac{j\pi}{N}$ with $1 \le j \le 2n + 1$. Suppose that $g$ has another zero, or that one of these zeros is not simple. Then $g'$ has at least $2n + 1$ zeros in $(0, 2\pi)$ by Rolle's theorem. But $g' = -\frac12 - \tau'$ is in $\mathcal{T}_n$, and its mean is $-\frac12$. So it is not 0 and has at most $2n$ zeros, a contradiction.

So $g$ changes its sign exactly where $s$ does, and $|g| = \pm g s$ with one sign on $(0, 2\pi)$. Therefore $\int |g| = \big| \int g s \big| = \big| \int B s \big| = \frac{\pi^2}{2N}$.
:::

@fig:jkbn-kernel shows $B$ and $\tau$. In the words of @thm:chba-duality, $\tau$ is a best approximation of $B$ in the mean. The proof does not need this.

::: figure fig:jkbn-kernel {fig=n23-jkbn-kernel width=1}
(a) The kernel $B(t) = \frac{\pi - t}{2}$ (thin) and the polynomial $\tau(t) = 0.9069 \sin t + 0.3023 \sin 2t$ of the lemma for $n = 2$ (thick). (b) The difference $B - \tau$ changes its sign at the marked points $\frac{j\pi}{3}$ and at the jump. The shaded area is $\frac{\pi^2}{6} = 1.6449$.
:::

::: proof (of @thm:jkbn-favard)
*Representation.* The function $t \mapsto f(x - t)$ is absolutely continuous with the derivative $-f'(x - t)$. We integrate by parts on $(0, 2\pi)$, where $B' = -\frac12$. The boundary terms give $\frac\pi2 f(x) + \frac\pi2 f(x)$. So
$$ \frac1\pi \int_0^{2\pi} f'(x - t) \, B(t) \, dt = f(x) - \frac{1}{2\pi} \int_0^{2\pi} f(t) \, dt . $$

*Parts 1 and 2.* Let $T \in \mathcal{T}_n$, and take $\tau$ from @lem:jkbn-kernel. We split $f'(x - t) B(t)$ into three terms:
$$ (f' - T)(x - t) \, (B - \tau)(t) \; + \; (f' - T)(x - t) \, \tau(t) \; + \; T(x - t) \, B(t) . $$
The convolution of an integrable function with a function of $\mathcal{T}_n$ is in $\mathcal{T}_n$, because $\sin k(x - t)$ and $\cos k(x - t)$ are combinations of $\sin kx$ and $\cos kx$. So the last two terms and the mean of $f$ give a function of $\mathcal{T}_n$. The first term is the error. It is at most
$$ \frac1\pi \, \lVert f' - T \rVert \int_0^{2\pi} |B - \tau| = \frac{\pi}{2(n+1)} \, \lVert f' - T \rVert . $$
Part 1 is the case $T = 0$. In part 2 we take the best $T$ for $f'$.

*Part 3.* The wave has the height $\frac{\pi}{2(n+1)}$, because it rises for $\frac{\pi}{n+1}$ with slope 1 from $-\frac{\pi}{2(n+1)}$. It takes its extreme values with alternate signs at $2n + 2$ points of $[0, 2\pi)$. By @prop:chba-lower-bound its distance from $\mathcal{T}_n$ is at least $\frac{\pi}{2(n+1)}$.
:::

::: pitfall pit:jkbn-integrate (Do not integrate the best polynomial)
It is tempting to prove @eq:jkbn-favard-step like this: take the best $T$ for $f'$ and integrate it. But $T$ can have a constant term $c \ne 0$, and the integral of $c$ is $ct$, which has no period. The proof above never integrates $T$.
:::

::: example ex:jkbn-abs-periodic (The function $|t|$)
Let $f(t) = |t|$ on $[-\pi, \pi]$, with period $2\pi$. Here $\lVert f' \rVert = 1$. We computed the best errors with the exchange method of @alg:chba-exchange, used in the same way on the circle.

| $n$ | $1$ | $3$ | $5$ | $10$ |
| --- | --- | --- | --- | --- |
| $E_n^*(f)$ | $0.190746$ | $0.086089$ | $0.054209$ | $0.030794$ |
| $\frac{\pi}{2(n+1)}$ | $0.785398$ | $0.392699$ | $0.261799$ | $0.142800$ |

Both rows fall like $\frac1n$. The bound is larger by a factor between 4 and 5, since it must hold for the triangle wave too, and that wave changes with $n$.
:::

## Jackson's theorem

For a function without a derivative we first take a Steklov mean.

::: theorem thm:jkbn-jackson (Jackson's theorem) {lean="none: Mathlib has no rate of approximation; the proof comes with the Lean file of the volume"}
Let $f$ be continuous of period $2\pi$, and let $n \ge 0$. Then
$$ E_n^*(f) \le 2 \, \omega \Big( f, \frac{\pi}{2(n+1)} \Big) . $$
:::

::: proof
Let $h = \frac{\pi}{2(n+1)}$. By @lem:jkbn-steklov and @thm:jkbn-favard,
$$ E_n^*(f) \le \lVert f - f_h \rVert + E_n^*(f_h) \le \omega \Big( f, \frac h2 \Big) + h \cdot \frac{\omega(f, h)}{h} \le 2 \, \omega(f, h) . $$
:::

This is **Jackson's theorem**. Jackson used another method of approximation [@jackson1912]. The Bernstein polynomials give $\omega(f, n^{-1/2})$, and the best polynomials give $\omega(f, \frac1n)$ up to a constant factor.

On an interval we use $x = \cos \theta$, as for the [[chebyshev-polynomial|Chebyshev polynomials]]. Let $E_n(f)$ be the distance from $f$ to $\mathcal{P}_n$ on $[-1, 1]$ as in Chapter 12.

::: corollary cor:jkbn-jackson-interval (Jackson's theorem on an interval) {lean="none: Mathlib has no rate of approximation; the proof comes with the Lean file of the volume"}
Let $f \in C[-1, 1]$ and $g(\theta) = f(\cos \theta)$, and let $n \ge 0$.

1. $E_n(f) = E_n^*(g)$.
2. $E_n(f) \le 2 \, \omega \big( f, \frac{\pi}{2(n+1)} \big)$.
3. If $f$ is absolutely continuous with a bounded derivative, then $E_n(f) \le \frac{\pi}{2(n+1)} \, \lVert f' \rVert$.
:::

::: proof
1. If $p \in \mathcal{P}_n$, then $p(\cos \theta)$ is in $\mathcal{T}_n$, so $E_n^*(g) \le E_n(f)$. Conversely let $T \in \mathcal{T}_n$ be a best approximation of $g$. Since $g$ is even, $T(-\theta)$ is one too, and so is $\frac12 (T(\theta) + T(-\theta))$. This function has only cosines, so it is $p(\cos \theta)$ with a $p \in \mathcal{P}_n$. Hence $E_n(f) \le E_n^*(g)$.
2. Since $|\cos \theta - \cos \theta'| \le |\theta - \theta'|$, we have $\omega(g, \delta) \le \omega(f, \delta)$. Now @thm:jkbn-jackson for $g$ gives the bound.
3. Here $f$ is a Lipschitz function with the constant $\lVert f' \rVert$. So $g$ is one too, and $g$ is absolutely continuous with $\lVert g' \rVert \le \lVert f' \rVert$. We use part 1 of @thm:jkbn-favard for $g$.
:::

::: check chk:jkbn-jackson
1. In the proof of Favard's inequality, which part of $f$ does the kernel $B$ not see?
2. Let $|f(x) - f(y)| \le |x - y|^{1/2}$ on the circle. Which rate does Jackson's theorem give?
3. Why is there no better constant than $\frac{\pi}{2(n+1)}$ in part 1 of @thm:jkbn-favard?
:::
