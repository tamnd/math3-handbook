---
title: Which measures are uniform?
---

Marstrand's theorem leaves the whole dimensions $s = m$. There the measures $\mathcal{H}^m \llcorner W$ on affine planes $W$ of dimension $m$ are $m$-uniform. We call them and their multiples *flat*. Are there others?

For $m = 1$ and $m = 2$ there are none, in every $\mathbb{R}^n$ [@preiss1987]. We prove the case $m = 1$ in the plane in @exr:mdns-plane-lines. For $m = 3$ the answer changes. Kowalski and Preiss found a uniform measure on a cone [@kowalskipreiss1987].

## The light cone

Write the points of $\mathbb{R}^4$ as $(x', x_4)$ with $x' \in \mathbb{R}^3$, and let
$$ K = \{ (x', x_4) : x_4^2 = x_1^2 + x_2^2 + x_3^2 \} , \qquad \nu = \mathcal{H}^3 \llcorner K . $$ {#eq:mdns-cone}
The set $K$ is the light cone. It consists of the two sheets $x_4 = |x'|$ and $x_4 = -|x'|$, which meet only at $0$.

::: example ex:mdns-vertex (A ball around the vertex)
Each sheet is the graph of a function $u$ on $\mathbb{R}^3$ with $|Du| = 1$ outside $0$. By the formula for graphs in @prop:arco-surfaces the measure $\nu$ of a part of a sheet is $\sqrt2$ times the volume of its projection to $\mathbb{R}^3$. A point of $K$ has the distance $\sqrt2 \, |x'|$ from $0$. So the part of a sheet in $\overline{B}(0, r)$ lies over the ball $|x'| \le r/\sqrt2$, and
$$ \nu(\overline{B}(0, r)) = 2 \cdot \sqrt2 \cdot \frac{4\pi}{3} \Big( \frac{r}{\sqrt2} \Big)^3 = \frac{4\pi}{3} \, r^3 = \omega_3 r^3 . $$
The density of $\nu$ at the vertex is exactly $1$, as at a point of a flat space.
:::

The same mass appears at every other point and for every radius, although a ball can meet one sheet or both.

::: proposition prop:mdns-light-cone (The light cone is uniform)
For every $a \in K$ and every $r > 0$ we have $\nu(\overline{B}(a, r)) = \frac{4\pi}{3} r^3$. So $\nu$ is $3$-uniform, and it is not flat.
:::

::: proof
For $a = 0$ this is @ex:mdns-vertex. Let $a = (a', a_4) \ne 0$. The cone and the formula scale in the same way, and the reflection $x_4 \mapsto -x_4$ maps $K$ to itself. So let $|a'| = 1$ and $a_4 = 1$. For $x' \ne 0$ put $\varrho = |x'|$ and $x' \cdot a' = \varrho \cos \beta$, and let $v = 1 - \cos \beta \in [0, 2]$. In polar coordinates the volume element of $\mathbb{R}^3$, after integration over the angle around the axis $a'$, is $2\pi \varrho^2 \, d\varrho \, dv$.

The squared distance of $a$ from the point $(x', \varrho)$ of the upper sheet is
$$ \varrho^2 - 2 \varrho \cos \beta + 1 + (\varrho - 1)^2 = 2 (\varrho - 1)^2 + 2 \varrho v , $$
and from the point $(x', -\varrho)$ of the lower sheet it is $2(\varrho - 1)^2 + 2\varrho v + 4\varrho$. Put $A = r/\sqrt2$ and $D = 2A^2 - 2(\varrho - 1)^2$. For $D < 0$ no point with this $\varrho$ is in the ball. For $D \ge 0$ the upper sheet is in the ball for $v \le \frac{D}{2\varrho}$, and the lower sheet for $v \le \frac{D}{2\varrho} - 2$. Since $v$ runs over $[0, 2]$, the two lengths of $v$ add up to $\min(4, \frac{D}{2\varrho})$: the second sheet begins when the first is complete. The value $4$ is reached for $D \ge 8 \varrho$, which means $A \ge \varrho + 1$. With the factor $\sqrt2$ we get
$$ \nu(\overline{B}(a, r)) = 2 \sqrt2 \, \pi \int_{|\varrho - 1| \le A , \, \varrho > 0} \min \big( 4 \varrho^2, \ \varrho \, (A^2 - (\varrho - 1)^2) \big) \, d\varrho . $$ {#eq:mdns-cone-integral}

Let $A \le 1$. The second term is the minimum, and with $\varrho = 1 + t$ the integral is $\int_{-A}^{A} (1 + t)(A^2 - t^2) \, dt = \frac43 A^3$.

Let $A > 1$. On $(0, A - 1)$ the minimum is $4\varrho^2$, with the integral $\frac43 (A - 1)^3$. The rest is $J(A) = \int_{A-2}^{A} (1 + t)(A^2 - t^2) \, dt$. The integrand is $0$ at $t = A$, so
$$ J'(A) = 2A \int_{A-2}^{A} (1 + t) \, dt - (A - 1) \big( A^2 - (A - 2)^2 \big) = 4A^2 - 4 (A - 1)^2 . $$
With $J(1) = \frac43$ this gives $J(A) = \frac43 A^3 - \frac43 (A - 1)^3$. So the integral in @eq:mdns-cone-integral is $\frac43 A^3$ again. In both cases the measure is $2\sqrt2 \, \pi \cdot \frac43 A^3 = \frac{4\pi}{3} r^3$.

The support of $\nu$ is $K$, and $K$ lies in no affine plane of dimension $3$. So $\nu$ is not flat.
:::

@fig:mdns-light-cone shows a profile of the cone with three balls. The computation is exact, and the program of @sec:mdns-computing checks it by numerical integration at the radii $0.3$, $1$, $1.5$ and $3.7$ around a point with $|a'| = 1$.

::: figure fig:mdns-light-cone {fig=n20-mdns-light-cone width=0.95}
(a) The light cone in the coordinates $|x'|$ and $x_4$, with a ball at the vertex, a small ball that meets one sheet and a larger ball that meets both. (b) The part of the mass on each sheet, as a function of $r$, for a ball around a point with $|a'| = 1$. The sum is always $\frac{4\pi}{3} r^3$.
:::

Since $tK = K$ for all $t > 0$, each tangent measure of $\nu$ at $0$ is a multiple of $\nu$. So the density can be $1$ at every point, and still there is a point without a tangent plane. The set $K$ is $3$-rectifiable all the same, because it is the union of two Lipschitz graphs.

There are more examples in higher dimensions. If $\nu$ is $m$-uniform on $\mathbb{R}^n$ with the constant $c$, then the product of $\nu$ with Lebesgue measure on $\mathbb{R}^k$ gives the ball of radius $r$ around $(a, u)$ the mass $\int_{|t| \le r} c \, (r^2 - |t|^2)^{m/2} \, dt$. This is a multiple of $r^{m+k}$. So for every $m \ge 3$ there is an $m$-uniform measure in $\mathbb{R}^{m+1}$ that is not flat. Kowalski and Preiss showed that in codimension one these are all.

::: theorem thm:mdns-kowalski-preiss (Kowalski and Preiss)
Let $n \ge 2$, and let $\nu$ be an $(n-1)$-uniform measure on $\mathbb{R}^n$. Then $\nu$ is flat, or $n \ge 4$ and $\nu$ is a multiple of $\mathcal{H}^{n-1}$ on an isometric copy of $K \times \mathbb{R}^{n-4}$.
:::

We state this theorem and the next two without proof [@kowalskipreiss1987; @delellis2008], and no later proof uses them. A complete list of the uniform measures in all codimensions is not part of these results.

## A density implies rectifiability

What does a positive finite density of dimension $m$ say about a measure? By @prop:mdns-uniform almost all tangent measures are $m$-uniform. If they are all flat, we can hope for tangent planes, and then for rectifiability. Two difficulties remain. The planes can turn when the radius tends to $0$, since a tangent measure sees only one sequence of radii. And for $m \ge 3$ a uniform measure need not be flat.

For the sets of @eq:mdns-regular the first theorem of this kind is due to Besicovitch, for sets of finite length in the plane [@besicovitch1938]. Marstrand and Mattila extended it.

::: theorem thm:mdns-marstrand-mattila (Regular sets are rectifiable)
Let $1 \le m \le n$, and let $E \subset \mathbb{R}^n$ be a Borel set with $\mathcal{H}^m(E) < \infty$. Suppose that $\Theta^m(\mathcal{H}^m \llcorner E, x) = 1$ for $\mathcal{H}^m$-almost every $x \in E$. Then $E$ is $m$-rectifiable.
:::

With @thm:rcfb-tangent we get an equivalence: a Borel set of finite positive measure $\mathcal{H}^m$ is regular if and only if it is $m$-rectifiable [@mattila1995]. For the density, no tangent plane is needed. The numbers $\mathcal{H}^m(E \cap \overline{B}(x, r))$ decide.

::: theorem thm:mdns-preiss (Preiss)
Let $1 \le m \le n$, and let $\mu$ be a Radon measure on $\mathbb{R}^n$. Suppose that $\Theta^m(\mu, x)$ exists with $0 < \Theta^m(\mu, x) < \infty$ for $\mu$-almost every $x$. Then there is an $m$-rectifiable Borel set $E$ with $\mu(B) = \int_{B \cap E} \Theta^m(\mu, x) \, d\mathcal{H}^m(x)$ for every Borel set $B$.
:::

This is **Preiss's theorem** [@preiss1987]. Here the density is any positive number that can change from point to point, and it is not assumed to be $1$. The proof must show that the tangent measures at almost every point are flat, although other uniform measures exist. Together with @thm:mdns-marstrand the result is complete: if a measure has a positive finite density of dimension $s$ almost everywhere, then $s$ is a whole number and the measure lives on countably many surfaces of class $C^1$.

The hypothesis concerns the limit. The four-corner set has positive and finite upper and lower densities, and it is purely unrectifiable.

::: check chk:mdns-uniform
1. What is $\nu(\overline{B}(a, r))$ for a point $a$ of the light cone, if we count only the sheet of $a$ and $r$ is small?
2. For which $r$ does the ball around a point with $|a'| = 1$ and $a_4 = 1$ meet the lower sheet?
3. Which set shows that @thm:mdns-preiss fails if we ask only that both densities are positive and finite, but not that they are equal?
:::
