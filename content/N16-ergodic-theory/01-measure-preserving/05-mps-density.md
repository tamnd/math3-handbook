---
title: Densities
---

Most maps of an interval do not keep Lebesgue measure. The logistic map $4x(1 - x)$ sends more points near $0$ and $1$ than to the middle. Can we find a density $\rho$ such that the map keeps the measure $\rho \, dm$? Follow the mass: the mass near $y$ after one step comes from the preimages of $y$.

Let $I \subseteq \mathbb{R}$ be an open interval, bounded or not. In this section $T : I \to I$ is a measurable map that is monotone and smooth in pieces. This means that there are countably many disjoint open intervals $I_1, I_2, \dots$ that fill $I$ up to a null set, and on each $I_j$ the map $T$ is $C^1$ and $T' \ne 0$. The values of $T$ on the null set play no part. If a formula gives a value outside $I$ there, we change it to any point of $I$.

::: definition def:mps-transfer (Transfer operator)
The **transfer operator** $\mathcal{L}$ of $T$ sends a measurable function $g : I \to [0, \infty]$, or an integrable function $g$, to
$$ \mathcal{L} g(y) = \sum_{Tx = y} \frac{g(x)}{\lvert T'(x) \rvert} , $$ {#eq:mps-transfer}
where $x$ runs through the preimages of $y$ in $\bigcup_j I_j$.
:::

N6 writes $\mathcal{L}$ for the σ-algebra of the Lebesgue measurable sets. In N16 it is always the transfer operator.

The map stretches a short interval at $x$ by the factor $\lvert T'(x) \rvert$, so its density is divided by this number.

::: proposition prop:mps-transfer (Transfer operator and invariant densities)
Let $f, g, \rho$ be measurable functions on $I$ with values in $[0, \infty)$.

1. We have $\int (f \circ T) \, g \, dm = \int f \, \mathcal{L} g \, dm$. So $\mathcal{L} g$ is the density of the image under $T$ of the measure $g \, dm$. For an integrable $g$ of any sign, $\lVert \mathcal{L} g \rVert_1 \le \lVert g \rVert_1$.
2. The map $T$ keeps the measure $\rho \, dm$ exactly if $\mathcal{L} \rho = \rho$ almost everywhere.
:::

::: proof
1. The map $T : I_j \to T(I_j)$ is a $C^1$ diffeomorphism of open intervals. By @thm:cvar-change-of-variables with $y = Tx$,
$$ \int_{I_j} f(Tx) \, g(x) \, dx = \int_{T(I_j)} f(y) \, \frac{g(x_j(y))}{\lvert T'(x_j(y)) \rvert} \, dy , $$
where $x_j(y)$ is the preimage of $y$ in $I_j$. Add these equations. All terms are $\ge 0$, so by @thm:mct-monotone the sum and the integral on the right change places. This is the formula. With $f = 1_E$ it says that $\int_{T^{-1}E} g \, dm = \int_E \mathcal{L} g \, dm$. If $g$ is integrable, then $\int \mathcal{L} \lvert g \rvert \, dm = \int \lvert g \rvert \, dm$ is finite. So the sum in @eq:mps-transfer converges absolutely for almost every $y$, and $\lvert \mathcal{L} g \rvert \le \mathcal{L} \lvert g \rvert$.
2. By part 1, $T$ keeps $\rho \, dm$ exactly if $\int_E \mathcal{L} \rho \, dm = \int_E \rho \, dm$ for each Borel set $E \subseteq I$. This holds if $\mathcal{L} \rho = \rho$ almost everywhere. Conversely, let it hold for each $E$, and take $E = \{ y : \mathcal{L}\rho(y) > \rho(y), \ \rho(y) \le n, \ \lvert y \rvert \le n \}$. The right side is finite, so $\int_E (\mathcal{L} \rho - \rho) \, dm = 0$, and $E$ is a null set. The same holds with $<$ in the place of $>$. Let $n$ grow.
:::

The measure $\rho \, dm$ may be infinite in part 2. If $\int \rho \, dm = 1$, we get a system.

::: example ex:mps-logistic (The logistic map, in two ways)
Let $Tx = 4x(1 - x)$ on $(0, 1)$ and $0 < y < 1$. The preimages of $y$ are $x = \frac12 (1 \pm \sqrt{1 - y})$, and at both $\lvert T'(x) \rvert = 4 \lvert 1 - 2x \rvert = 4 \sqrt{1 - y}$ and $x(1 - x) = \frac{y}{4}$. Let $\rho(x) = \frac{1}{\pi \sqrt{x(1 - x)}}$. Then $\rho(x) = \frac{2}{\pi \sqrt{y}}$ at both preimages. So $\mathcal{L}\rho(y) = 2 \cdot \frac{2}{\pi \sqrt y} \cdot \frac{1}{4 \sqrt{1 - y}} = \rho(y)$.

The second way explains the formula. The [[tent-map|tent map]] $x \mapsto 1 - \lvert 1 - 2x \rvert$ keeps $m$, since the preimage of each interval consists of two intervals of half its length. By @prop:orb-tent-logistic the function $\psi(x) = \sin^2(\pi x / 2)$ satisfies $\psi \circ \text{tent} = T \circ \psi$. So $T$ keeps $\psi_* m$. The density of $\psi_* m$ is the derivative of $\psi^{-1}(t) = \frac{2}{\pi} \arcsin \sqrt t$, and this is $\rho(t)$. See also @prop:erg-logistic-density.
:::

::: example ex:mps-gauss (The Gauss map)
Let $Gx = \frac1x - \lfloor \frac1x \rfloor$ on $(0, 1)$, with $Gx = 0$ replaced by any other value. The branch on $(\frac{1}{n+1}, \frac1n)$ gives the preimage $x = \frac{1}{n + y}$ of $y$ for $n = 1, 2, \dots$, and $\lvert G'(x) \rvert = x^{-2} = (n + y)^2$. Take $\rho(x) = \frac{1}{\log 2} \cdot \frac{1}{1 + x}$. Then
$$ \mathcal{L} \rho(y) = \frac{1}{\log 2} \sum_{n \ge 1} \frac{1}{(n + y)^2} \cdot \frac{n + y}{n + y + 1} = \frac{1}{\log 2} \sum_{n \ge 1} \left( \frac{1}{n + y} - \frac{1}{n + y + 1} \right) = \frac{1}{\log 2} \cdot \frac{1}{1 + y} . $$
So $\rho$ is invariant, and $\int_0^1 \rho \, dm = 1$. Chapter 6 uses this density to count the digits of continued fractions.
:::

::: example ex:mps-golden (The golden map)
Let $\varphi = \frac{1 + \sqrt 5}{2}$, so $\varphi^2 = \varphi + 1$ and $\frac{1}{\varphi} = \varphi - 1$. The map $Tx = \varphi x \bmod 1$ sends $(0, \frac1\varphi)$ onto $(0, 1)$, and $(\frac1\varphi, 1)$ onto $(0, \frac1\varphi)$. We look for a density with the value $a$ on the first interval and $b$ on the second. A point $y < \frac1\varphi$ has a preimage in each interval, and a point $y > \frac1\varphi$ has one, in the first. So $\mathcal{L}\rho = \rho$ says $\frac{a + b}{\varphi} = a$ and $\frac{a}{\varphi} = b$. Both equations say $a = \varphi b$. The total mass $\frac{a}{\varphi} + b \left( 1 - \frac1\varphi \right) = b \left( 1 + \frac{1}{\varphi^2} \right)$ is $1$. This gives
$$ a = \frac{5 + 3 \sqrt 5}{10} = 1.1708\ldots , \qquad b = \frac{5 + \sqrt 5}{10} = 0.7236\ldots . $$ {#eq:mps-golden}
The first interval has the measure $\frac{a}{\varphi} = b = 0.7236\ldots$. Its length is only $\frac1\varphi = 0.6180\ldots$.
:::

@fig:mps-densities shows that the histogram of an orbit follows the invariant density. For an ergodic system Chapter 3 proves this for almost every orbit. It applies this to the logistic map, and Chapter 6 shows that the Gauss map is ergodic. The golden map is ergodic by a theorem of Rényi [@renyi1957], which we do not prove here. Boole's map $Tx = x - \frac1x$ on the line keeps Lebesgue measure $m$, since $\mathcal{L} 1 = 1$ (@exr:mps-boole).

::: figure fig:mps-densities {fig=n16-mps-densities width=1.0}
Three invariant densities (curves) and the histograms of one orbit of $2 \cdot 10^5$ points for each map. Left: the logistic map. Middle: the Gauss map. Right: the golden map.
:::

::: check chk:mps-density
1. Find $\mathcal{L}1$ for the doubling map and for $x \mapsto x^2$ on $(0, 1)$.
2. Show that $\mathcal{L}\big( (f \circ T) \, g \big) = f \, \mathcal{L}g$.
3. The equation $\mathcal{L}\rho = \rho$ has the solution $\rho = 0$ for each map. What does this say?
:::
