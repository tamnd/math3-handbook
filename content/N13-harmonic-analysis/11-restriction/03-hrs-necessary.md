---
title: What must hold
---

## A constant function

We test the extension operator on simple functions. The first one is $g = 1$.

::: example ex:hrs-constant (The constant $1$ on the sphere)
For the unit sphere in $\mathbb{R}^3$, @eq:hos-sphere-three gives
$$ E1(x) = \hat\sigma(x) = \frac{2 \sin(2\pi |x|)}{|x|} . $$ {#eq:hrs-constant}
In polar coordinates $\int |E1|^q \, dx$ is a multiple of $\int_0^\infty r^{2-q} |{\sin(2\pi r)}|^q \, dr$. This is finite if and only if $q > 3$. So $E$ does not map $L^\infty(\sigma)$ to $L^3(\mathbb{R}^3)$.
:::

In $\mathbb{R}^n$ the asymptotic formula @eq:hos-sphere gives in the same way that $E1 \in L^q$ if and only if $q > \frac{2n}{n-1}$ (@exr:hrs-constant). By @eq:hrs-dual-bounds a bound for the restriction to the sphere needs $E1 \in L^{p'}$. This is the condition $p' > \frac{2n}{n-1}$, that is, $p < \frac{2n}{n+1}$, for each exponent $q$ on the sphere.

## A small cap

The second test is the indicator function of a small cap. For $\delta > 0$ let $S_\delta$ be the part of the unit sphere within the distance $\delta$ of a point $\xi_0$. Its diameter is about $2\delta$, but its thickness in the direction $\xi_0$ is only $\frac{\delta^2}{2}$. The waves $e^{2\pi i x \cdot \xi}$ with $\xi \in S_\delta$ are almost in phase as long as $x$ is in the dual tube (@fig:hrs-knapp). Up to constants, this tube has the length $\delta^{-2}$ in the direction $\xi_0$ and the width $\delta^{-1}$.

::: figure fig:hrs-knapp {fig=n13-hrs-knapp width=0.95}
A cap of radius $\delta$ on the unit circle (left) and its dual tube (right), for $\delta = \frac12$. The thickness of the cap is $\frac{\delta^2}{2} = \frac18$. The sides of the tube are in the ratio of $\delta^{-1} = 2$ to $\delta^{-2} = 4$. The narrow side of the cap has the direction of the long side of the tube.
:::

Let us write $x = x' + t \xi_0$ with $x' \perp \xi_0$, and suppose that $|x'| \le \frac{1}{12\delta}$ and $|t| \le \frac{1}{6\delta^2}$. Then $|x \cdot (\xi - \xi_0)| \le |x'| \, \delta + |t| \, \frac{\delta^2}{2} \le \frac16$ for $\xi \in S_\delta$. So the real part of $e^{2\pi i x \cdot (\xi - \xi_0)}$ is at least $\frac12$, and
$$ |E 1_{S_\delta}(x)| = \Big| \int_{S_\delta} e^{2\pi i x \cdot (\xi - \xi_0)} \, d\sigma(\xi) \Big| \ge \tfrac12 \, \sigma(S_\delta) \ge c \, \delta^{n-1} . $$ {#eq:hrs-knapp}
The volume of the tube is $c \, \delta^{-(n-1)} \, \delta^{-2} = c \, \delta^{-(n+1)}$. Suppose that $\lVert Eg \rVert_{s} \le C \lVert g \rVert_{L^2(\sigma)}$ for some $s < \infty$. For $g = 1_{S_\delta}$ this gives $\delta^{n-1} \, \delta^{-(n+1)/s} \le C \delta^{(n-1)/2}$. We let $\delta \to 0$ and get $\frac{n+1}{s} \le \frac{n-1}{2}$. This is the **Knapp example**. The same test works for the restriction operator, for each surface and each exponent on it.

::: proposition prop:hrs-knapp (The condition of Knapp) {lean="none: Mathlib has no restriction estimates"}
Let $S$ be a smooth hypersurface in $\mathbb{R}^n$, $n \ge 2$, and let $\mu = \psi\sigma$ with a continuous function $\psi \ge 0$ on $S$ with compact support that is not $0$. If @eq:hrs-restriction holds with $1 < p \le \infty$ and $1 \le q < \infty$, then
$$ \frac{n+1}{p'} \le \frac{n-1}{q} . $$ {#eq:hrs-knapp-condition}
For $q = 2$ this is $p' \ge \frac{2(n+1)}{n-1}$, or $p \le \frac{2(n+1)}{n+3}$.
:::

The proof is @exr:hrs-knapp. It takes a function $f$ whose transform is $1$ on a box around the cap. The test uses only that $S$ is close to its tangent plane. If $S$ is flat, the cap is thinner and the condition is stronger. In the limit we have the hyperplane.

We draw the two conditions in the square of the points $(\frac1p, \frac1q)$, see @fig:hrs-diagram. For the sphere no bound can hold outside the region of points that satisfy both of them. The theorem of the next section gives the point with $\frac1q = \frac12$ on the line of Knapp.

::: figure fig:hrs-diagram {fig=n13-hrs-diagram width=0.95}
The points $(\frac1p, \frac1q)$ for the unit sphere, $n = 2$ (left) and $n = 3$ (right). The slanted line is equality in @eq:hrs-knapp-condition, and the dashed vertical line is $\frac1p = \frac{n+1}{2n}$. The dark region is proved in this chapter. The light strip for $n = 3$ is allowed by both conditions but not proved here. The dot is the exponent of @thm:hrs-stein-tomas.
:::

The bound for $p = 1$ and $q = \infty$ is trivial. So the Riesz-Thorin theorem gives the points of the segment between $(1, 0)$ and the dot. If a bound holds at $(\frac1p, \frac1q)$, it holds for the same $p$ and all smaller $q$, because $\mu$ is finite. This gives all points above the segment.

::: check chk:hrs-necessary
1. For which $n$ is the dot in @fig:hrs-diagram on the dashed line?
2. Let the curve in $\mathbb{R}^2$ be $\xi_2 = \xi_1^4$ near $0$. What is the size of the dual tube of the part $|\xi_1| \le \delta$, and which condition replaces $p' \ge 6$ for $q = 2$?
3. The set where $|E1_{S_\delta}|$ is large in @eq:hrs-knapp is a tube around $0$. How do we move it to another center $x_0$?
:::
