---
title: How fast?
---

The ergodic theorems say that $A_N f$ has a limit. They do not say how large $N$ must be. In this section the system is ergodic and $\int f \, d\mu = 0$, so $A_N f \to 0$.

By @prop:bkh-coboundary there is a $C$ with $\lVert A_N f \rVert_2 \le \frac CN$ for all $N$ exactly if $f$ is a coboundary in $L^2$. No function does better.

::: proposition prop:bkh-best-rate (Nothing is faster than $\frac1N$)
If $f \in L^2(\mu)$ and $N \lVert A_N f \rVert_2 \to 0$, then $f = 0$ almost everywhere.
:::

::: proof
By @eq:bkh-cocycle $S_{N+1} f = f + (S_N f) \circ T$. So $\lVert f \rVert_2 \le \lVert S_{N+1} f \rVert_2 + \lVert S_N f \rVert_2$, and the right side tends to $0$.
:::

The table gives the norm for a basic function in each of the four systems of Chapter 1. Here $k \ne 0$, and $e_k$ is the wave $e^{2 \pi i k \cdot x}$.

| System | $f$ | $\lVert A_N f \rVert_2$ |
| --- | --- | --- |
| rotation by an irrational $\alpha$ | $e_k$ | $\frac{\lvert \sin \pi N k \alpha \rvert}{N \lvert \sin \pi k \alpha \rvert}$ |
| doubling map | $e_k$ | $\frac{1}{\sqrt N}$ |
| cat map | $e_k$ | $\frac{1}{\sqrt N}$ |
| Bernoulli shift of $(\frac12, \frac12)$ | $x_0 - \frac12$ | $\frac{1}{2 \sqrt N}$ |

The first row is a geometric sum, as in @eq:erg-rotation-sum. In the other rows the functions $f, f \circ T, f \circ T^2, \dots$ are orthogonal and have equal norms. So $\lVert S_N f \rVert_2^2 = N \lVert f \rVert_2^2$. For coin tosses we also know the size at almost every point, by the law of the iterated logarithm (@prop:slaw-lil), which P3 states without proof. Let $b_N = \sqrt{\frac{\log \log N}{2N}}$. Then $\lvert A_N f \rvert > (1 - \varepsilon) b_N$ for infinitely many $N$, and $\lvert A_N f \rvert < (1 + \varepsilon) b_N$ from some $N$ on.

@fig:bkh-speed compares three cases.

::: figure fig:bkh-speed {fig=n16-bkh-speed width=0.95}
The error $\lvert A_N f \rvert$ on logarithmic scales, as the largest value for $N \le n < 2N$. Rotation by $\frac{\sqrt5 - 1}{2}$ with an interval of length $\alpha$ (a coboundary) and of length $\frac12$, and fair coin tosses. The dashed lines have the slopes $-1$ and $-\frac12$.
:::

## No rate for all functions

Is there a sequence $a_N \to 0$, as slow as we like, such that $\lvert A_N f \rvert \le C_f \, a_N$ for all $f$? No. Krengel proved that this fails for continuous functions already. We state his theorem without proof.

::: theorem thm:bkh-krengel (Krengel's theorem, stated)
Let $T$ be an invertible ergodic map of $[0, 1]$ that keeps Lebesgue measure, and let $a_N > 0$ with $a_N \to 0$. Then there is a continuous $f : [0, 1] \to \mathbb{R}$ with
$$ \limsup_{N \to \infty} \frac{1}{a_N} \Big\lvert A_N f(x) - \int_0^1 f \, dm \Big\rvert = \infty \qquad \text{for almost every } x . $$
:::

The source is [@krengel1978]. For an irrational rotation a direct construction works, and the upper limit is infinite at each point (@exr:bkh-no-rate). The reason is visible in the table. If $k\alpha$ is close to an integer, then $e_k$ hardly changes along an orbit, and $A_N e_k$ stays near $e_k$ for a long time. A sum of such waves with small coefficients is a continuous function that is late at infinitely many times.

So a statement on the speed needs a hypothesis on $f$ and on the system.

## One null set for all frequencies

Take $\theta \in \mathbb{R}$ and look at the averages with a rotating factor, $\frac1N \sum_{n<N} e^{2 \pi i n \theta} f(T^n x)$. They measure whether the values along the orbit contain the frequency $\theta$. For one fixed $\theta$ they converge almost everywhere. To see this, apply @thm:bkh-birkhoff to $F(x, y) = f(x) \, e^{2 \pi i y}$ on $X \times \mathbb{T}$ with the map $(x, y) \mapsto (Tx, y + \theta)$, which keeps $\mu \times m$. The factor $e^{2 \pi i y}$ comes out of the sums, and the limit exists for almost every $x$. But the null set depends on $\theta$, and there are uncountably many $\theta$. The next theorem removes this obstacle. We state it without proof.

::: theorem thm:bkh-wiener-wintner (Theorem of Wiener and Wintner, stated)
Let $f \in L^1(\mu)$. There is a set $X' \in \mathcal{B}$ with $\mu(X') = 1$ such that for each $x \in X'$ and each $\theta \in \mathbb{R}$ the averages $\frac1N \sum_{n=0}^{N-1} e^{2 \pi i n \theta} f(T^n x)$ converge.
:::

The source is [@wienerwintner1941]. @exr:bkh-wiener-wintner proves the theorem for the doubling map.

::: check chk:bkh-speed
1. Let $f = e_1 + e_2$ on the circle and $T = R_\alpha$ with irrational $\alpha$. How fast does $\lVert A_N f \rVert_2$ tend to $0$?
2. For the doubling map let $f = e_2 - e_1$. Find $\lVert A_N f \rVert_2$.
3. A program shows $\lvert A_N f(x) \rvert < 10^{-3}$ for all $N$ between $10^5$ and $10^6$. What do we know about $N = 10^7$ if $\lvert f \rvert \le 1$?
:::
