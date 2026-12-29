---
title: The ratio of uniforms
---

Rejection needs a proposal density $g$ close to $f$. Kinderman and Monahan found in 1977 a way to avoid the choice of $g$ [@kinderman1977]. Take a uniform point in a region of the plane and return the ratio of its coordinates. For the right region, the ratio has the density $f$. This is the **ratio of uniforms** method. The region needs only $f$ up to a constant factor.

::: theorem thm:rvgn-ratio-of-uniforms (Ratio of uniforms) {lean="none: planned for Math3/C13/Ch02Sampling.lean, which is not written yet"}
Let $h : \mathbb{R} \to [0, \infty)$ be measurable with $0 < \int h < \infty$, and let
$$ C_h = \big\{ (u, v) \in \mathbb{R}^2 : 0 < u \le \sqrt{h(v/u)} \big\} . $$

1. The area of $C_h$ is $\lambda(C_h) = \frac12 \int h(x) \, dx$.
2. If $(U, V)$ is uniform on $C_h$, then $V/U$ has the density $h / \int h$.
3. If $h$ and $x^2 h(x)$ are bounded, then $C_h$ lies in the rectangle $(0, a] \times [b_-, b_+]$ with
$$ a = \sup_x \sqrt{h(x)} , \qquad b_+ = \sup_{x \ge 0} x \sqrt{h(x)} , \qquad b_- = -\sup_{x \le 0} \lvert x \rvert \sqrt{h(x)} . $$
Uniform points of the rectangle, kept when they fall in $C_h$, give a uniform point of $C_h$ with the probability $\lambda(C_h) / (a (b_+ - b_-))$ per round.
:::

::: proof
Plan: the map $\phi(u, x) = (u, u x)$ carries the region $D$ under the graph of $\sqrt h$ onto $C_h$; its Jacobian is $u$; the change of variables gives the area of each part of $C_h$; part 3 bounds $u$ and $v$ on $C_h$.

1. The map $\phi$ is a $C^1$ bijection of the open half plane $H = (0, \infty) \times \mathbb{R}$ onto itself, with the $C^1$ inverse $(u, v) \mapsto (u, v/u)$. Its derivative has the determinant $\det \begin{pmatrix} 1 & 0 \\ x & u \end{pmatrix} = u > 0$. Let $D = \{ (u, x) \in H : u^2 \le h(x) \}$, a measurable set. A point $(u, v)$ lies in $C_h$ exactly when $(u, v/u) \in D$, so $C_h = \phi(D)$. By the change of variables of N6 (@thm:cvar-change-of-variables, part 1) and the theorem of Tonelli (@thm:fub-tonelli),
$$ \lambda(C_h) = \int_D u \, d\lambda(u, x) = \int_{\mathbb{R}} \int_0^{\sqrt{h(x)}} u \, du \, dx = \int_{\mathbb{R}} \frac{h(x)}{2} \, dx . $$
2. Let $A \subseteq \mathbb{R}$ be a Borel set. The event $\{ V/U \in A \}$ is the event $\{ (U, V) \in \phi(D \cap ((0, \infty) \times A)) \}$. The same computation with $D \cap ((0, \infty) \times A)$ in place of $D$ gives
$$ \mathbb{P}(V/U \in A) = \frac{\frac12 \int_A h(x) \, dx}{\frac12 \int h(x) \, dx} . $$
3. Let $(u, v) \in C_h$ and $x = v/u$. Then $u \le \sqrt{h(x)} \le a$, and $v = u x$ has the sign of $x$, with $\lvert v \rvert \le \lvert x \rvert \sqrt{h(x)}$. So $b_- \le v \le b_+$. Let $R$ be the rectangle, $p = \lambda(C_h) / \lambda(R)$, and let $B \subseteq C_h$ be measurable. The first kept point falls in $B$ with the probability $\sum_{n \ge 1} (1 - p)^{n-1} \lambda(B) / \lambda(R) = \lambda(B) / \lambda(C_h)$.
:::

::: example ex:rvgn-normal-ratio (The normal law)
Take $h(x) = e^{-x^2/2}$. Then $a = 1$, and $x e^{-x^2/4}$ has its largest value at $x = \sqrt 2$, so $b_\pm = \pm \sqrt{2/e} = \pm 0.8577638850$. The rectangle has the area $2 \sqrt{2/e} = 1.7155277699$, and by part 1 the region has the area $\frac12 \int h = 1 / (2 \varphi(0)) = 1.2533141373$. So a round accepts with the probability
$$ \frac{1 / (2 \varphi(0))}{2 \sqrt{2/e}} = 0.7305705913 . $$
The test $(u, v) \in C_h$ reads $u^2 \le e^{-v^2/(2u^2)}$, that is $v^2 \le -4 u^2 \log u$. Our program drew $10^6$ samples from the seed $51$ and needed $1.36923 \pm 0.00071$ rounds per sample, so the rate of acceptance was $0.73034 \pm 0.00038$.
:::

```go file=examples/C13/rng/ratio.go region=ratio
// NormalRatio samples the standard normal law by the ratio of uniforms.
// The point (u, v) is uniform in (0, 1] x [-b, b] with b = sqrt(2/e), and
// it lies in C_h for h(x) = exp(-x^2/2) when v^2 <= -4 u^2 log u. It
// returns v/u and the number of rounds.
func NormalRatio(s Source) (float64, int) {
    rounds := 0
    for {
        rounds++
        u := UniformPos(s)
        v := RatioB * (2*Uniform(s) - 1)
        if v*v <= -4*u*u*math.Log(u) {
            return v / u, rounds
        }
    }
}
```

::: figure fig:rvgn-ratio {fig=c13-rvgn-ratio-region width=0.6}
The region $C_h$ for $h(x) = e^{-x^2/2}$, bounded by the curves $v = \pm 2u \sqrt{-\log u}$, inside the rectangle $(0, 1] \times [-\sqrt{2/e}, \sqrt{2/e}]$. The region fills the share $0.7306$ of the rectangle. The rays from the origin are the lines $v/u = x$ for $x = \pm 1, \pm 2$: a point on such a ray returns the value $x$.
:::

The test needs a logarithm in each round. Squeezes in the manner of @sec:rvgn-rejection can skip it in most rounds. @sec:rvgn-opening found the plain method to be about twice as slow as the ziggurat on our test machine.

::: check chk:rvgn-ratio

1. Why may $h$ be any positive multiple of the density?
2. What are $a$, $b_+$ and $b_-$ for $h(x) = e^{-x}$ on $x \ge 0$, and $h = 0$ for $x < 0$?
3. Which point of $C_h$ gives the value $V/U = 0$?
:::
