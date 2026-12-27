---
title: The conjecture of Suita
---

For $n = 1$ the extension theorem starts from a single point. This case answers a question about plane domains, and we test it on an annulus. Then we extend from a complex line and see how the Bergman kernel grows near a boundary.

## Capacity and Bergman kernel

Recall that $K_D(a, a)$ is the largest value of $\lvert F(a) \rvert^2$ for $F \in A^2(D)$ of norm at most 1 (@thm:berg-kernel).

::: corollary cor:otex-suita (Suita's inequality) {lean="none: not in Mathlib"}
Let $D \subset \mathbb{C}$ be a bounded domain and $a \in D$. Then
$$ c_D(a)^2 \le \pi \, K_D(a, a) . $$ {#eq:otex-suita}
:::

::: proof
We may take $a = 0$. We use @thm:otex-extension for $n = 1$, $\Omega = D$ and $\varphi = 0$, with the value 1 at the point 0. It gives $F \in \mathcal{O}(D)$ with $F(0) = 1$ and $\lVert F \rVert^2 \le \pi / c_D(0)^2$. So $K_D(0, 0) \ge \lvert F(0) \rvert^2 / \lVert F \rVert^2 \ge c_D(0)^2 / \pi$.
:::

Suita asked in 1972 whether this holds [@suita1972]. The statement was called the **Suita conjecture**. Błocki proved it for bounded plane domains in 2013 [@blocki2013].

::: example ex:otex-disc-equality (Equality in the disc)
For $D = \Delta$ we have $c_\Delta(a) = (1 - \lvert a \rvert^2)^{-1}$ by @eq:otex-disc-capacity, and $K_\Delta(a, a) = \frac{1}{\pi} (1 - \lvert a \rvert^2)^{-2}$. So @eq:otex-suita is an equality at each point.
:::

Guan and Zhou found all cases of equality [@guanzhou2015]. We state their theorem for bounded domains. If $c_D(a)^2 = \pi K_D(a, a)$ at one point $a$, then there is a biholomorphic map from $D$ onto $\Delta \setminus E$. Here $E$ is a closed subset of $\Delta$. Each point of $E$ has a connected neighborhood $U$ with a subharmonic function $v \not\equiv -\infty$ on $U$ such that $v = -\infty$ on $E \cap U$. The set $E$ can be empty, and the converse also holds.

## An annulus

Let $0 < r < 1$ and $A = \{ r < \lvert z \rvert < 1 \}$. We know the kernel from @eq:berg-annulus. For the capacity we need Green's function. Put $q = r^2$ and
$$ P(x) = (1 - x) \prod_{k=1}^\infty (1 - q^k x) \Bigl( 1 - \frac{q^k}{x} \Bigr) , \qquad x \in \mathbb{C} \setminus \{0\} . $$
The product converges locally uniformly, and $P$ is 0 exactly at the powers $q^j$ with $j \in \mathbb{Z}$. If we shift the factors by one place, we find
$$ P(1/x) = - \frac{P(x)}{x} , \qquad P(q x) = - \frac{P(x)}{x} . $$ {#eq:otex-shift}

::: proposition prop:otex-annulus (Green's function of an annulus) {lean="none: not in Mathlib"}
For $a \in A$
$$ G_A(z, a) = \log \Bigl\lvert \frac{P(z / a)}{P(\bar a z)} \Bigr\rvert + \log \lvert a \rvert - \frac{\log \lvert a \rvert}{\log r} \, \log \lvert z \rvert , $$ {#eq:otex-annulus-green}
$$ c_A(a) = \exp \Bigl( \frac{(\log \lvert a \rvert)^2}{\log (1/r)} \Bigr) \; \frac{\prod_{k=1}^\infty (1 - q^k)^2}{P(\lvert a \rvert^2)} . $$ {#eq:otex-annulus-capacity}
:::

::: proof
Let $\Gamma$ be the right side of @eq:otex-annulus-green. For $z \in \overline{A}$ we have $q < \lvert \bar a z \rvert < 1$, so $P(\bar a z) \ne 0$. Further $r < \lvert z / a \rvert < 1/r$ for $z \in A$, so $P(z/a) = 0$ only at $z = a$, and this zero is simple. Hence $\Gamma$ is continuous on $\overline{A} \setminus \{a\}$ and harmonic on $A \setminus \{a\}$, and $\Gamma - \log \lvert z - a \rvert$ is harmonic near $a$.

*Boundary values.* We use $\lvert P(\bar x) \rvert = \lvert P(x) \rvert$ and @eq:otex-shift. For $\lvert z \rvert = 1$ we have $z = 1/\bar z$, so
$$ \lvert P(z/a) \rvert = \lvert P(1/(\bar a z)) \rvert = \lvert P(\bar a z) \rvert / \lvert a \rvert , $$
and $\Gamma(z) = 0$. For $\lvert z \rvert = r$ we have $z = q / \bar z$, so $\lvert P(z/a) \rvert = \lvert P(q x) \rvert$ with $x = 1/(\bar a z)$. This is $\lvert P(x) \rvert / \lvert x \rvert = \lvert P(1/x) \rvert = \lvert P(\bar a z) \rvert$. Again $\Gamma(z) = 0$.

*Comparison.* By the maximum principle $\Gamma \le 0$, so $\Gamma \in \mathcal{G}_a$. For $v \in \mathcal{G}_a$ and $0 < \varepsilon < 1$ the function $v - (1 - \varepsilon) \Gamma$ tends to $-\infty$ at $a$ and has upper limits at most 0 on the boundary. So it is at most 0, and $\varepsilon \to 0$ gives $v \le \Gamma$.

*The capacity.* For $z \to a$ the quotient $\lvert P(z/a) \rvert / \lvert z - a \rvert$ tends to $\lvert a \rvert^{-1} \prod (1 - q^k)^2$. This gives @eq:otex-annulus-capacity.
:::

::: example ex:otex-annulus (Numbers)
Take $\lvert a \rvert = \sqrt{r}$ and $r = 0.1$. By hand, the exponential in @eq:otex-annulus-capacity is $10^{1/4} = 1.77828$, the numerator is $0.97990$ and $P(0.1) = 0.80836$. So $c_A(a) = 2.15564$, and its square is $4.6468$. Our program finds:

| $r$ | $c_A(a)^2$ | $\pi K_A(a, a)$ | quotient |
|---|---|---|---|
| 0.2 | 4.76261 | 4.76297 | 0.99992 |
| 0.1 | 4.64677 | 4.66085 | 0.99698 |
| 0.01 | 10.40608 | 12.89817 | 0.80679 |

In @fig:otex-suita we cannot tell the two curves for $r = 0.1$ apart. For $r = 0.01$ there is a gap in the middle.
:::

::: figure fig:otex-suita {fig=n15-otex-suita width=0.95 panels=2}
The numbers $c_A(a)^2$ and $\pi K_A(a, a)$ against $\lvert a \rvert$, on logarithmic scales. Left: $r = 0.1$. Right: $r = 0.01$.
:::

## The kernel near a boundary

A bounded open set $\Omega$ has a *$C^1$ boundary* if each $p \in \partial \Omega$ has a neighborhood $U$ and a real $\rho \in C^1(U)$ with $\nabla \rho \ne 0$ on $U$ and $\Omega \cap U = \{ \rho < 0 \}$. Let $d(z)$ be the distance from $z$ to $\partial \Omega$.

::: corollary cor:otex-blowup (Growth of the kernel) {lean="none: not in Mathlib"}
Let $\Omega \subset \mathbb{C}^n$ be bounded and pseudoconvex with a $C^1$ boundary. Then there is $c > 0$ with
$$ K_\Omega(z, z) \ge \frac{c}{d(z)^2} \qquad \text{for all } z \in \Omega . $$ {#eq:otex-blowup}
:::

::: proof
**Step 1: cones outside.** We claim: there are $r_0 > 0$ and a unit vector $\nu(p)$ for each $p \in \partial \Omega$ such that $x \notin \Omega$ whenever
$$ 0 < \lvert x - p \rvert < r_0 \quad \text{and} \quad \operatorname{Re} \langle x - p , \nu(p) \rangle \ge \tfrac12 \lvert x - p \rvert . $$ {#eq:otex-cone}
For each $b \in \partial \Omega$ take $\rho$ as above and a ball $B(b, 2 s) \subseteq U$ on which $\lvert \nabla \rho(x) - \nabla \rho(b) \rvert \le \frac14 \lvert \nabla \rho(b) \rvert$. Finitely many balls $B(b, s)$ cover $\partial \Omega$, and we let $r_0$ be the least of their radii. For $p \in B(b, s) \cap \partial \Omega$ let $\nu(p) = \nabla \rho(b) / \lvert \nabla \rho(b) \rvert$. Then $\rho(p) = 0$. For $x$ as in @eq:otex-cone we integrate $\nabla \rho$ along the segment from $p$ to $x$:
$$ \rho(x) \ge \lvert \nabla \rho(b) \rvert \bigl( \tfrac12 - \tfrac14 \bigr) \lvert x - p \rvert > 0 . $$

**Step 2: a disc outside.** Let $d = d(z) < r_0 / 7$. Take $p \in \partial \Omega$ with $\lvert z - p \rvert = d$, and let $\nu = \nu(p)$. We claim that the ball $B(z + 5 d \nu, d/2)$ does not meet $\Omega$. A point $x$ of it is $p + (z - p) + 5 d \nu + e$ with $\lvert e \rvert < d/2$. So $\operatorname{Re} \langle x - p, \nu \rangle \ge 5 d - \frac32 d = \frac72 d$, and $\lvert x - p \rvert \le \frac{13}{2} d < r_0$. This is the situation of @eq:otex-cone.

**Step 3: a function on the line.** Let $E$ be the open set of all $\tau \in \mathbb{C}$ with $z + \tau \nu \in \Omega$. By Step 2 the function $f(\tau) = (5 d)^2 / (\tau - 5 d)^2$ is holomorphic on $E$, and $f(0) = 1$. In polar coordinates around $5 d$
$$ \int_E \lvert f \rvert^2 \, d\lambda \le 625 \, d^4 \int_{d/2}^\infty \frac{2 \pi \varrho}{\varrho^4} \, d\varrho = 2500 \, \pi d^2 . $$

**Step 4: extension.** After a translation and a unitary change of coordinates $z = 0$ and $\nu$ is the first unit vector. By @thm:berg-transform this does not change $K_\Omega(z, z)$. Let $R$ be the diameter of $\Omega$. As in the proof of @cor:otex-point we extend $f$ in $n - 1$ steps, and each step costs the factor $\pi R^2$. The result $F \in \mathcal{O}(\Omega)$ has $F(z) = 1$. So
$$ K_\Omega(z, z) \ge \frac{1}{\lVert F \rVert^2} \ge \frac{1}{(\pi R^2)^{n-1} \; 2500 \, \pi \, d(z)^2} . $$
For $d(z) \ge r_0 / 7$ the constant function 1 gives $K_\Omega(z, z) \ge 1/\lambda(\Omega)$, and this is at least $(r_0/7)^2 / (\lambda(\Omega) \, d(z)^2)$.
:::

So $\log K_\Omega(z, z)$ is a plurisubharmonic function that tends to $\infty$ at the whole boundary. In the disc $\pi K_\Delta(z, z) = (1 - \lvert z \rvert^2)^{-2}$ is about $1/(4 d(z)^2)$ near the boundary, so the exponent 2 is right for $n = 1$.

::: check chk:otex-suita
1. Why does @cor:otex-suita need no assumption on the boundary of $D$?
2. Let $D = \Delta \setminus \{0\}$ and $a \in D$. Is @eq:otex-suita an equality at $a$?
3. Show that $c_A(a) = c_A(r/a)\, r / \lvert a \rvert^2$ for the annulus $A$. Which map gives this?
:::
