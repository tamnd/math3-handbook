---
title: Liebmann's theorem
---

The sphere has constant curvature, and Heinrich Liebmann proved in 1899 that it is the only compact surface with this property [@liebmann1899]. This is **Liebmann's theorem**. Two years later Hilbert gave a short proof, from a lemma on the largest and the smallest principal curvature [@hilbert1901]. This section proves the lemma, the theorem, and a second theorem on surfaces with constant mean curvature.

## Charts by lines of curvature

Near each point we can choose a unit normal, and with it the principal curvatures $k_1 \ge k_2$ of @def:gmap-principal-curvatures. By @prop:gcv-principal-from-kh they are $k_{1,2} = H \pm \sqrt{H^2 - K}$, so they are continuous. Away from the umbilical points $k_1 > k_2$, and then they are smooth. The proofs of this section and the next use two charts that fit the shape of the surface. We state their existence and do not prove it.

::: lemma lem:ccs-special-charts (Charts by lines of curvature and by asymptotic curves)
1. Near a point that is not umbilical there is a chart whose coordinate curves are lines of curvature. In it $F = f = 0$.
2. Near a point with $K < 0$ there is a chart whose coordinate curves are asymptotic curves. In it $e = g = 0$.
:::

Both parts come from the theorem that two independent smooth fields of directions are, near a point, the coordinate directions of a chart [@docarmo2016, Section 3-4]. In a chart of the first kind with $\mathbf{x}_u$ in the direction of $k_1$, the matrix of $-d\mathbf{N}$ is diagonal, so $e = k_1E$ and $g = k_2G$. The Codazzi-Mainardi equations (@thm:egr-codazzi) with $F = f = 0$ become
$$ e_v = \frac{E_v}{2}\Big( \frac{e}{E} + \frac{g}{G} \Big) , \qquad g_u = \frac{G_u}{2}\Big( \frac{e}{E} + \frac{g}{G} \Big) . $$ {#eq:ccs-codazzi-lines}
Put $e = k_1E$ into the first one. Then $(k_1)_vE + k_1E_v = \tfrac12 E_v(k_1 + k_2)$, and the second one is the same with $g = k_2G$. So
$$ E_v = -\frac{2E\,(k_1)_v}{k_1 - k_2} , \qquad G_u = \frac{2G\,(k_2)_u}{k_1 - k_2} . $$ {#eq:ccs-ev-gu}

## Hilbert's lemma

::: theorem thm:ccs-hilbert-lemma (Hilbert's lemma)
Let $p$ be a point of $S$ that is not umbilical, so that $k_1 > k_2$ at $p$. If $k_1$ has a local maximum at $p$ and $k_2$ has a local minimum at $p$, then $K(p) \le 0$.
:::

::: proof
Take a chart of lines of curvature around $p = \mathbf{x}(u_0, v_0)$ as in @lem:ccs-special-charts, with $\mathbf{x}_u$ in the direction of $k_1$, so small that $k_1 > k_2$ on it. At $p$ the first derivatives of $k_1$ and $k_2$ are $0$, so $E_v = G_u = 0$ at $p$ by @eq:ccs-ev-gu. The function $v \mapsto k_1(u_0, v)$ has a local maximum at $v_0$, so $(k_1)_{vv} \le 0$ there. In the same way $(k_2)_{uu} \ge 0$ at $p$. Differentiate @eq:ccs-ev-gu. All terms that contain $(k_1)_v$ or $(k_2)_u$ vanish at $p$, and
$$ E_{vv} = -\frac{2E\,(k_1)_{vv}}{k_1 - k_2} \ge 0 , \qquad G_{uu} = \frac{2G\,(k_2)_{uu}}{k_1 - k_2} \ge 0 \qquad \text{at } p . $$
The formula for orthogonal coordinates (@thm:egr-orthogonal) is
$$ K = -\frac{1}{2\sqrt{EG}} \Big[ \Big( \frac{E_v}{\sqrt{EG}} \Big)_v + \Big( \frac{G_u}{\sqrt{EG}} \Big)_u \Big] . $$
At $p$ the terms with $E_v$ and $G_u$ vanish, so $K(p) = -(E_{vv} + G_{uu})/(2EG) \le 0$.
:::

The lemma says that at a point with $K > 0$ the larger principal curvature cannot have a maximum while the smaller one has a minimum, unless the point is umbilical. @fig:ccs-hilbert-lemma shows a point where the hypotheses hold, on a torus.

::: figure fig:ccs-hilbert-lemma {fig=g3-ccs-hilbert-lemma width=1.0}
Left: the torus $\big( (2 + \cos v)\cos u, \ (2 + \cos v)\sin u, \ \sin v \big)$ with its inner equator $v = \pi$. Right: the principal curvatures $k_1 = 1$ and $k_2 = \cos v/(2 + \cos v)$ and the Gauss curvature $K = k_1k_2$ against $v$. On the inner equator $k_1$ has a maximum, $k_2$ has a minimum, and $K = -1 \le 0$, as Hilbert's lemma says.
:::

## The theorems

::: theorem thm:ccs-liebmann (Liebmann)
A compact connected regular surface $S$ with constant Gauss curvature $K$ is a sphere of radius $1/\sqrt{K}$.
:::

::: proof
By @thm:gcv-compact-elliptic, $S$ has a point where $K > 0$, so the constant $K$ is positive. Then $H^2 \ge K > 0$, so $H \ne 0$. At each point choose the unit normal with $H > 0$. With this choice $k_1 = H + \sqrt{H^2 - K}$ and $k_2 = K/k_1$ are continuous functions on $S$ with $k_1 \ge k_2 > 0$.

The surface is compact, so $k_1$ has a maximum at some point $p$. Since $k_2 = K/k_1$ and $K$ is constant, $k_2$ has its minimum at $p$. If $p$ were not umbilical, Hilbert's lemma would give $K(p) \le 0$. So $p$ is umbilical, and for each $q \in S$
$$ k_1(p) \ge k_1(q) \ge k_2(q) \ge k_2(p) = k_1(p) . $$
So each point of $S$ is umbilical, and by @thm:gmap-umbilical the connected surface $S$ lies in a plane or in a sphere $\Sigma$. Since $K > 0$, it lies in a sphere, of radius $1/\sqrt{K}$. The set $S$ is compact, so it is closed in $\Sigma$. The inclusion of $S$ in $\Sigma$ is a local diffeomorphism by @thm:rsf-inverse-function, since its differential is the identity of $T_pS = T_p\Sigma$. So $S$ is open in $\Sigma$. The sphere is connected, so $S = \Sigma$.
:::

The same proof works when $H$ is constant instead of $K$.

::: theorem thm:ccs-constant-mean (Compact surfaces with constant mean curvature)
A compact connected regular surface $S$ with $K > 0$ and constant mean curvature $H$ is a sphere.
:::

::: proof
Choose the normal with $H > 0$ at each point, as before. Then $k_1 = H + \sqrt{H^2 - K}$ is largest where $K$ is smallest, and $k_2 = 2H - k_1$ is smallest there. Let $p$ be a point where $K$ has its minimum on $S$. If $p$ were not umbilical, Hilbert's lemma would give $K(p) \le 0$. So $p$ is umbilical, $H^2 - K(p) = 0$, and $H^2 - K(q) \le H^2 - K(p) = 0$ for each $q \in S$. So each point is umbilical, and the end of the last proof applies.
:::

A soap bubble has constant mean curvature, since the difference of the pressures inside and outside is a constant multiple of $H$, by the law of Young and Laplace. Alexandrov proved in 1962 that each compact embedded surface with constant $H$ is a sphere, without the condition $K > 0$ [@alexandrov1962]. The condition that the surface does not meet itself cannot be dropped: Wente found in 1986 a torus with constant mean curvature that meets itself [@wente1986].

::: check chk:ccs-liebmann
1. Why does Liebmann's theorem not apply to the spindle of @sec:ccs-revolution, or to the cylinder?
2. Where does $k_2$ have its maximum on the torus of @fig:ccs-hilbert-lemma, and what is $K$ there? Why does Hilbert's lemma say nothing at that point?
3. The ellipsoid $x^2 + y^2 + z^2/4 = 1$ is compact and has $K > 0$. What does @thm:ccs-constant-mean say about its mean curvature?
:::
