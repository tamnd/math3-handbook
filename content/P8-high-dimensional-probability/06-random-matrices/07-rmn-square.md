---
title: The smallest singular value of a square matrix
---

For $m = n$ the lower bound of @thm:rmn-two-sided is negative and says nothing. In this section $G$ is an $n \times n$ matrix with independent entries of the law $N(0, 1)$. Is $G$ invertible, and how large is $\lVert G^{-1} \rVert = 1/s_n(G)$?

::: theorem thm:rmn-smallest (The smallest singular value) {lean="none: not in Mathlib"}
For every $n \ge 1$ and every $\varepsilon > 0$
$$ \mathbb{P}\Big( s_n(G) \le \frac{\varepsilon}{\sqrt n} \Big) \le C \varepsilon . $$ {#eq:rmn-smallest}
The constant $C = 4 \sqrt{2/\pi} = 3.19\ldots$ is enough.
:::

A net of the sphere is too expensive here. It must be so fine that the union bound loses more than the small probability for one $x$ gains. The proof looks at the inverse, first in one fixed direction and then in a random one.

::: lemma lem:rmn-inverse (The inverse in one direction) {lean="none: not in Mathlib"}
$G$ is invertible almost surely. For a fixed unit vector $x \in \mathbb{R}^n$ the variable $1 / \lvert G^{-1} x \rvert$ has the law of $\lvert g_1 \rvert$, where $g_1$ has the law $N(0, 1)$. So for $r > 0$
$$ \mathbb{P}( \lvert G^{-1} x \rvert \ge r ) = \mathbb{P}\Big( \lvert g_1 \rvert \le \frac1r \Big) \le \sqrt{\frac2\pi} \; \frac1r . $$ {#eq:rmn-inverse}
:::

::: proof
*Invertible.* If $G$ is singular, then one of its rows, $G_i$, is in the span $H$ of the others. Project the first $e_j \notin H$ to the orthogonal complement of $H$, and divide by the length. This unit vector $\nu$ is orthogonal to $H$, also if the other rows are dependent. It is a measurable function of them: if $M$ is the matrix of these rows, the projection is the limit of $I - M^{\mathsf T} (M M^{\mathsf T} + \delta I)^{-1} M$ for $\delta \to 0$. The row $G_i$ is independent of $\nu$, so $\langle G_i, \nu \rangle$ has the law $N(0, 1)$, and it is $0$ with the probability $0$.

*One direction.* Let $U$ be an orthogonal matrix with $Ux = e_1$. The columns of $UG$ are independent standard Gaussian vectors (@prop:lind-gaussian-linear), so $UG$ has the law of $G$. Since $G^{-1} x = (UG)^{-1} e_1$, we may take $x = e_1$. Let $z = G^{-1} e_1$. Then $Gz = e_1$ says
$$ \langle G_1, z \rangle = 1 , \qquad \langle G_i, z \rangle = 0 \quad \text{for } i \ge 2 . $$
Let $H$ be the span of the rows $G_2, \ldots, G_n$, which has the dimension $n - 1$ almost surely. Let $\nu$ be the unit vector above, a function of these rows only. Then $z = \pm \lvert z \rvert \nu$, so $1 = \lvert z \rvert \, \lvert \langle G_1, \nu \rangle \rvert$ and
$$ \frac{1}{\lvert G^{-1} e_1 \rvert} = \lvert \langle G_1, \nu \rangle \rvert = \operatorname{dist}(G_1, H) . $$ {#eq:rmn-row-distance}
The vector $\nu$ is independent of $G_1$. So $\langle G_1, \nu \rangle$ has the law $N(0, 1)$ for each value of $\nu$, and also without the condition. Its density is at most $1/\sqrt{2\pi}$, and the interval $[-\frac1r, \frac1r]$ has the length $\frac2r$.
:::

::: proof (Proof of @thm:rmn-smallest)
Let $\theta$ be uniform on $S^{n-1}$ and independent of $G$. First fix an invertible $G$. There is a unit vector $y$ with $\lvert (G^{-1})^{\mathsf T} y \rvert = \lVert G^{-1} \rVert$, and we write $(G^{-1})^{\mathsf T} y = \lVert G^{-1} \rVert z$ with a unit vector $z$. Then
$$ \lvert G^{-1} \theta \rvert \ge \lvert \langle G^{-1} \theta, y \rangle \rvert = \lvert \langle \theta, (G^{-1})^{\mathsf T} y \rangle \rvert = \lVert G^{-1} \rVert \, \lvert \langle \theta, z \rangle \rvert . $$
With a probability of at least $\frac12$ over $\theta$, $\lvert \langle \theta, z \rangle \rvert \ge \frac{1}{2 \sqrt n}$. For $n \ge 3$ the density of $\sqrt n \langle \theta, z \rangle$ is below $0.4$ (@eq:rvd-density-bound), so the other case has a probability of at most $0.4$. For $n = 2$ it has the probability $\frac2\pi \arcsin \frac{1}{2 \sqrt2} < 0.24$, and for $n = 1$ the probability $0$.

Now $G$ is random again. By the last estimate
$$ \mathbb{P}\Big( \lvert G^{-1} \theta \rvert \ge \frac{1}{2 \varepsilon} \Big) \ge \frac12 \, \mathbb{P}\Big( \lVert G^{-1} \rVert \ge \frac{\sqrt n}{\varepsilon} \Big) = \frac12 \, \mathbb{P}\Big( s_n(G) \le \frac{\varepsilon}{\sqrt n} \Big) . $$
For each fixed value of $\theta$, @lem:rmn-inverse bounds the left side by $\sqrt{2/\pi} \cdot 2 \varepsilon$. So it has this bound for the random $\theta$ too.
:::

The factor $\sqrt n$ comes from the random direction, which sees only a part of the order $1/\sqrt n$ of $\lVert G^{-1} \rVert$. With @thm:rmn-upper the ratio $s_1(G)/s_n(G)$, the condition number of $G$, is at most of the order $n/\varepsilon$ with a probability of at least $1 - C\varepsilon - 2e^{-n}$. Edelman found the limit law [@edelman1988], which we state without a proof:
$$ \lim_{n \to \infty} \mathbb{P}\big( \sqrt n \, s_n(G) \le \varepsilon \big) = 1 - e^{-\varepsilon - \varepsilon^2/2} . $$ {#eq:rmn-edelman}
For small $\varepsilon$ this is about $\varepsilon$, so the order in @eq:rmn-smallest is right. @fig:rmn-smallest compares the limit with samples.

::: figure fig:rmn-smallest {fig=p8-rmn-smallest width=0.85}
The distribution function of $\sqrt n \, s_n(G)$ from $2{,}000$ samples each for $n = 2$ (dotted), $n = 10$ (dashed) and $n = 100$ (solid). The thick grey line is the limit @eq:rmn-edelman. The straight line on the left is the bound $4 \sqrt{2/\pi} \, \varepsilon$.
:::

For random signs the distance in @eq:rmn-row-distance can be $0$ with a large probability, as after @cor:rmn-distance. Two rows of a sign matrix are equal or opposite with the probability $2^{1-n}$, so a bound that tends to $0$ with $\varepsilon$ for a fixed $n$ is false. Mark Rudelson and Roman Vershynin proved the right form.

::: theorem thm:rmn-signs (Rudelson and Vershynin) {lean="none: far from Mathlib; the statement is quoted"}
Let $A$ be an $n \times n$ matrix whose entries are independent copies of a variable with mean $0$, variance $1$ and $\psi_2$ norm at most $K$. There are $C > 0$ and $c \in (0, 1)$ that depend only on $K$, with
$$ \mathbb{P}\Big( s_n(A) \le \frac{\varepsilon}{\sqrt n} \Big) \le C \varepsilon + c^n \qquad \text{for all } \varepsilon \ge 0 . $$ {#eq:rmn-signs-bound}
:::

The proof [@rudelsonvershynin2008b] is beyond this book. It measures how large a multiple of the normal vector $\nu$ must be to come near a vector with integer coordinates. For signs and $\varepsilon = 0$ the theorem says that the matrix is singular with a probability of at most $c^n$. Konstantin Tikhomirov proved that this probability is $\big( \frac12 + o(1) \big)^n$ [@tikhomirov2020]. This is the rate of equal or opposite rows and columns.

::: check chk:rmn-square
1. What are $G$ and $s_n(G)$ for $n = 1$? Compare the exact probability with @eq:rmn-smallest.
2. Why must $\nu$ not depend on $G_1$?
3. The theorem gives no bound for $\mathbb{E} \lVert G^{-1} \rVert$. Show with @lem:rmn-inverse that this mean is infinite.
:::
