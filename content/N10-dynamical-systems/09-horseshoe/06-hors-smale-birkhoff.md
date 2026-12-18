---
title: Homoclinic points make horseshoes
---

Chapter 3 found transverse homoclinic points in the Poincaré map of the forced Duffing equation (@ex:stm-duffing), and showed that the orbit of such a point folds the unstable manifold into a tangle (@prop:stm-homoclinic-accumulates). This section shows that a horseshoe hides in every such tangle. The tool is a lemma about curves that cross a stable manifold.

## The lambda lemma

@fig:hors-lambda shows what happens to a curve $\Delta$ that crosses the stable manifold of a saddle. Its images are pulled towards the saddle along $W^s$ and stretched along $W^u$. The **lambda lemma** says that they line up with the unstable manifold, both in position and in direction.

::: figure fig:hors-lambda {fig=n10-hors-lambda panels=1 width=0.8}
The lambda lemma for $f(x, y) = (2x, \frac12 y)$. The segment $\Delta$ crosses the stable manifold $W^s$, the $y$-axis, at $(0, 1)$. Its image $f^n(\Delta)$ crosses at $(0, 2^{-n})$ with the slope $-4^{-n}$, so the images approach the unstable manifold $W^u$, the $x$-axis, in position and in slope.
:::

::: theorem thm:hors-lambda-lemma (The lambda lemma)
Let $p$ be a hyperbolic saddle fixed point of a $C^1$ diffeomorphism $f$ of the plane, and let $\Delta$ be a $C^1$ curve that crosses $W^s(p)$ transversally at a point. Let $B$ be a compact arc of $W^u(p)$ that contains $p$. For every $\varepsilon > 0$ and all large $n$, the curve $f^n(\Delta)$ contains an arc that is $\varepsilon$-close to $B$ in the $C^1$ sense. That is, there are parametrizations of the two arcs that differ by less than $\varepsilon$, with derivatives that differ by less than $\varepsilon$.
:::

This is stated without proof; see [@palis1982, Chapter 2] and [@katok1995, Chapter 6]. For the linear map of @fig:hors-lambda it is a calculation. The segment $\Delta$ from $(-\frac12, \frac32)$ to $(\frac12, \frac12)$ has the slope $-1$. The map multiplies slopes by $\frac14$ and heights by $\frac12$, so $f^n(\Delta)$ is the segment of slope $-4^{-n}$ through $(0, 2^{-n})$, from $x = -2^{n-1}$ to $x = 2^{n-1}$. On any interval $\lvert x \rvert \le r$ it converges to the $x$-axis, together with its slope. In general the map is not linear, and the proof controls the slopes with invariant cones, as in @prop:hors-cones.

## The theorem of Smale and Birkhoff

::: theorem thm:hors-smale-birkhoff (Homoclinic points make horseshoes)
Let $q$ be a transverse homoclinic point (@def:stm-homoclinic-point, @def:stm-transverse) of a hyperbolic saddle fixed point $p$ of a $C^1$ diffeomorphism $f$ of the plane. Then for every neighbourhood $V$ of the set $\{ p \} \cup \{ f^k(q) : k \in \mathbb{Z} \}$ there are an $M \ge 1$ and a compact set $\Lambda \subset V$ with $f^M(\Lambda) = \Lambda$. The set $\Lambda$ is a hyperbolic set of $f^M$, and $f^M$ on $\Lambda$ is conjugate to the two-sided shift on two symbols.
:::

Birkhoff had found periodic orbits that accumulate on a transverse homoclinic point. Smale saw the horseshoe behind them and proved the theorem [@smale1965]. Moser's lectures give a proof by sequences [@moser1973], and another is in [@katok1995, Chapter 6]. We prove the theorem in a model, where $f$ is linear near $p$ and the excursion of $q$ away from $p$ is a translation. The general proof follows the same picture, with the lambda lemma and cones in place of the exact formulas.

*The model.* Let $\kappa \ge 2$ and $0 < \delta < \frac13$, and let $f$ be a diffeomorphism of the plane with $f(x, y) = (\kappa x, y / \kappa)$ on the strip $\{ \lvert x \rvert \le (1 + \delta)/\kappa, \ \lvert y \rvert \le 1 + \delta \}$. So $p = 0$ is a saddle, with the axes as local manifolds. Suppose that for some $N \ge 1$
$$ f^N(x, y) = (x - 1, \ y + 1) \qquad \text{on } B_u = [1 - \delta, 1 + \delta] \times [-\delta, \delta] . $$ {#eq:hors-excursion}
Then $q_u = (1, 0) \in W^u(p)$ is mapped by $f^N$ to $q_s = (0, 1) \in W^s(p)$, so $q_s$ is a homoclinic point. The image of the horizontal axis near $q_u$ is horizontal near $q_s$, and crosses the vertical axis $W^s$ there transversally. @fig:hors-homoclinic (a) shows the picture for $\kappa = 3$, $\delta = 0.2$ and $N = 1$.

::: figure fig:hors-homoclinic {fig=n10-hors-homoclinic panels=2 width=1.0}
The model of the theorem of Smale and Birkhoff, with $\kappa = 3$, $\delta = 0.2$, $n = 2$ and $N = 1$. (a) The box $U = [-\delta, 1 + \delta]^2$, the saddle $0$ with its unstable axis and stable axis, the homoclinic points $q_u$ and $q_s$, the box $B_u$ and its image $B_s = f^N(B_u)$, and the strip $D$. (b) The strip $D$ magnified, with the thin strips $D_0$ and $D_1$ and their images under $F = f^3$, which cross $D$ the other way.
:::

Choose $n \ge 1$ with $\kappa^{-n} (1 + \delta) \le \delta$, let $M = n + N$, and let $D = [-\delta, \delta] \times [-\delta, 1 + \delta]$, a strip along the stable axis that contains $q_s$. Let
$$ D_0 = \{ (x, y) \in D : \lvert x \rvert \le \delta \kappa^{-M} \} , \qquad D_1 = \{ (x, y) \in D : x \in \kappa^{-n} [1 - \delta, 1 + \delta] \} . $$
The two strips are disjoint, and $D_1$ lies in $D$ because $\kappa^{-n}(1 + \delta) \le \delta$. A point of $D_0$ stays in the linear strip for $M$ steps, so $f^M(x, y) = (\kappa^M x, \kappa^{-M} y)$ on $D_0$. A point of $D_1$ stays in the linear strip for $n$ steps and lands in $B_u$, since $\kappa^{-n}(1 + \delta) \le \delta$; then the excursion takes it back near $q_s$. So
$$ F = f^M = \begin{cases} (\kappa^M x, \ \kappa^{-M} y) & \text{on } D_0 , \\ (\kappa^n x - 1, \ \kappa^{-n} y + 1) & \text{on } D_1 . \end{cases} $$ {#eq:hors-model-map}
Each branch is affine, stretches $x$ and shrinks $y$, and maps its strip onto a horizontal strip of $D$:
$$ F(D_0) = [-\delta, \delta] \times \kappa^{-M} [-\delta, 1 + \delta] , \qquad F(D_1) = [-\delta, \delta] \times \big( 1 + \kappa^{-n} [-\delta, 1 + \delta] \big) . $$
@fig:hors-homoclinic (b) shows the four rectangles where $D_0 \cup D_1$ meets $F(D_0) \cup F(D_1)$. This is the horseshoe of Section 9.1 with other ratios.

*Proof of @thm:hors-smale-birkhoff in the model.* The first coordinate under $F$ is the map $X$ with the two branches $x \mapsto \kappa^M x$ and $x \mapsto \kappa^n x - 1$. They are defined on two disjoint subintervals of $I = [-\delta, \delta]$, and each maps its interval onto $I$ by an expanding affine map. The second coordinate under $F^{-1}$ is the map $Y$ with the branches $y \mapsto \kappa^M y$ and $y \mapsto \kappa^n (y - 1)$ on two disjoint subintervals of $J = [-\delta, 1 + \delta]$, each mapped onto $J$. The proof of @lem:hors-tent-itinerary uses only these properties of $T$. So the points of $I$ whose $X$-orbits stay in the domain form a Cantor set $C_X$, and the itinerary is a homeomorphism from $C_X$ onto $\Sigma_2$. The same holds for $Y$ and a Cantor set $C_Y$. As in @prop:hors-product-cantor and @thm:hors-horseshoe-conjugacy, the points whose $F$-orbits stay in $D_0 \cup D_1$ form $\Lambda = C_X \times C_Y$, and the code is a conjugacy from $F$ on $\Lambda$ to the two-sided shift. The derivative of $F$ is diagonal, with the entries $\kappa^M$ and $\kappa^{-M}$ on $D_0$ and $\kappa^n$ and $\kappa^{-n}$ on $D_1$, so $\Lambda$ is hyperbolic for $F$. It remains to see that the orbit of $\Lambda$ under $f$ stays near the loop. Outside the boxes $f^j(B_u)$ with $0 < j < N$, which shrink to the points $f^j(q_u)$ as $\delta \to 0$, a point of this orbit has the form $(\kappa^k x_0, \kappa^{-k} y_0)$ with $(x_0, y_0) \in \Lambda$ and $0 \le k \le M$. Here $y_0$ lies within $\delta$ of $0$ or of $1$. A check of the cases shows that such a point lies within $\delta + 2\kappa^{-n/2}$ in the max norm of $p$, of a point $f^{k-n}(q_u) = (\kappa^{k-n}, 0)$ or of a point $f^k(q_s) = (0, \kappa^{-k})$. For small $\delta$ and large $n$ the orbit lies in $V$. $\square$

For $\kappa = 3$, $\delta = 0.2$, $n = 2$ and $N = 1$, the fixed point of $F$ in $D_1$ solves $9x - 1 = x$ and $\frac19 y + 1 = y$, so it is $(\frac18, \frac98)$. Its orbit under $f$ is
$$ \big( \tfrac18, \tfrac98 \big) \mapsto \big( \tfrac38, \tfrac38 \big) \mapsto \big( \tfrac98, \tfrac18 \big) \mapsto \big( \tfrac18, \tfrac98 \big) , $$
a periodic orbit of $f$ of period $3$ that runs once along the homoclinic loop. The code $0^k 1$ gives orbits that wait $kM$ steps near the saddle before each trip round the loop. These are the periodic orbits that Birkhoff found near a homoclinic orbit.

## The Duffing equation

For the forced, damped Duffing equation of @ex:stm-duffing with $\omega = 1$, Melnikov's theorem (@thm:stm-melnikov) gives transverse homoclinic points of the Poincaré map for all small $\varepsilon \ne 0$ when $\gamma / \delta > 0.7530$, by @eq:stm-duffing-threshold. By @thm:hors-smale-birkhoff an iterate of the Poincaré map then has a horseshoe. So the oscillator has periodic solutions of infinitely many periods, all multiples of the period of the force. For each two-sided sequence of zeros and ones it has a solution that waits near the saddle or makes a trip round the homoclinic loop, in the order the sequence prescribes. The horseshoe is not an attractor, so a typical solution may still settle on a periodic motion after a long irregular transient.

Such behaviour was first met in the forced van der Pol equation. Cartwright and Littlewood found periodic solutions of two widely different periods side by side [@cartwright1945]. Levinson simplified the equation to a piecewise linear one and found infinitely many periodic solutions coded by sequences of symbols [@levinson1949], and the horseshoe grew out of Smale's reading of his paper.

::: check chk:hors-smale-birkhoff
1. In the model with $\kappa = 3$, $\delta = 0.2$, $n = 2$ and $N = 1$, compute $D_0$, $D_1$, $F(D_0)$ and $F(D_1)$.
2. Find the fixed point of $F$ in $D_0$. Which orbit of $f$ is it?
3. For $\kappa = 2$ and $\delta = 0.2$, what is the smallest $n$ with $\kappa^{-n}(1 + \delta) \le \delta$?
:::
