---
title: Stopping cubes
---

## Cut, look, stop

A *cube* in this chapter has its sides parallel to the axes. For a cube $Q$ let $f_Q = \frac{1}{|Q|} \int_Q f \, dx$ be the mean of $f$.

Let $f$ be integrable on a cube $Q_0$, and let $t$ be a height above the mean of $|f|$. Cut $Q_0$ into $2^n$ equal cubes. Look at each one: if its mean of $|f|$ is above $t$, stop and keep the cube. If not, cut it again. Go on forever.

A cube that stops has a mean above $t$, but not much above. The cube from which it was cut did not stop. So the mean there was at most $t$, and a part of $\frac{1}{2^n}$ of the volume can raise it to $2^n t$ at most. At a point that is in no stopping cube, all the means are at most $t$ in the limit. So $|f| \le t$ there. The cubes that stop are the **stopping cubes** of $f$ at the height $t$. @fig:ecz-cubes shows them for a function in the plane.

::: figure fig:ecz-cubes {fig=n11-ecz-cubes width=0.95}
The stopping cubes of one function on the unit square at two heights. The function is large near two points and along an arc; dark means large. (a) $t = 2$. (b) $t = 5$. Each cube at the larger height lies in a cube at the smaller height.
:::

::: lemma lem:ecz-stopping-cubes (Stopping cubes)
Let $Q_0$ be a cube, $f \in L^1(Q_0)$, $t > 0$ and $t \ge |f|_{Q_0}$, or let $Q_0 = \mathbb{R}^n$, $f \in L^1(\mathbb{R}^n)$ and $t > 0$. There are countably many cubes $Q_1, Q_2, \dots$ in $Q_0$ without common interior points such that
$$ t < |f|_{Q_k} \le 2^n t \quad \text{for all } k , \qquad |f| \le t \quad \text{almost everywhere outside } \textstyle\bigcup_k Q_k . $$ {#eq:ecz-stop}
In particular
$$ \sum_k |Q_k| \le \frac1t \int_{\bigcup Q_k} |f| \, dx \le \frac{\lVert f \rVert_1}{t} . $$ {#eq:ecz-stop-volume}
Moreover $f = g + b$, where $g = f$ outside the cubes and $g = f_{Q_k}$ on $Q_k$. These functions satisfy
$$ |g| \le 2^n t \ \text{ almost everywhere} , \qquad \lVert g \rVert_1 \le \lVert f \rVert_1 , \qquad \int_{Q_k} b \, dx = 0 , \qquad \lVert b \rVert_1 \le 2 \lVert f \rVert_1 . $$ {#eq:ecz-split}
:::

::: proof
*The start.* For $Q_0 = \mathbb{R}^n$ cover the space by equal cubes with a volume of at least $\lVert f \rVert_1 / t$. The mean of $|f|$ over each of them is at most $t$. So we can treat each of them as $Q_0$.

*The cubes.* Cut and stop as above. Each stopping cube $Q$ was cut from a cube $Q'$ with $|f|_{Q'} \le t$. So
$$ t < |f|_Q \le \frac{1}{|Q|} \int_{Q'} |f| \, dx = 2^n |f|_{Q'} \le 2^n t . $$
There are countably many cubes in all steps together, and two stopping cubes have no common interior point.

*Outside.* Let $x$ be in no stopping cube. Then $x$ is in a cube $Q^{(m)}$ of each step $m$, and $|f|_{Q^{(m)}} \le t$. These cubes shrink nicely to $x$. If $x$ is a Lebesgue point of $|f|$, the means converge to $|f(x)|$ by @prop:ldiff-nicely, so $|f(x)| \le t$. Almost every point is a Lebesgue point (@thm:ldiff-lebesgue-differentiation).

*The volume and the split.* Sum $|Q_k| < \frac1t \int_{Q_k} |f| \, dx$ over $k$. On $Q_k$ we have $|g| = |f_{Q_k}| \le |f|_{Q_k} \le 2^n t$, and $\int_{Q_k} |g| \, dx \le \int_{Q_k} |f| \, dx$. The integral of $b = f - f_{Q_k}$ over $Q_k$ is $0$.
:::

The part $g$ is the *good* part. It is bounded, and it is still integrable, so it is in $L^2$ with
$$ \lVert g \rVert_2^2 \le 2^n t \, \lVert f \rVert_1 . $$ {#eq:ecz-good-l2}
The part $b$ is the *bad* part. It can be large, but it lives on a set of small measure, and it has the mean $0$ on each cube (@fig:ecz-split). The good part goes to the theory in $L^2$. For the bad part we use that the sum of a function with mean $0$ against a smooth kernel nearly cancels.

::: figure fig:ecz-split {fig=n11-ecz-split width=0.95}
The split of a function on $(0, 1)$ at the height $t = 1$ (dashed). (a) $f$, with its stopping intervals shaded. (b) The good part $g$, which is at most $2t$. (c) The bad part $b$, whose integral over each stopping interval is $0$.
:::

::: example ex:ecz-root (One interval)
Let $f(x) = x^{-1/2}$ on $Q_0 = (0, 1)$ and $t = 2$. The mean of $f$ over $(0, a)$ is $2 a^{-1/2}$. For $a = 1$ it is $2 = t$, so we may start. The first cut gives $(0, \frac12)$ with the mean $2\sqrt2 \approx 2.83 > 2$. This interval stops. In $(\frac12, 1)$ we have $f \le \sqrt2$, so nothing stops there. There is one stopping interval, $(0, \frac12)$. The good part is $2\sqrt2$ on it and $x^{-1/2}$ on the rest, and $2\sqrt2 \le 2t = 4$.
:::

The set where $|f| > t$ is $(0, \frac14)$ in the example, and the stopping interval is twice as long. This is the general picture. The stopping cubes cover $\{ |f| > t \}$ up to a null set, and they can be larger, because the cubes must have room for a mean near $t$. Up to constants they are the set where the maximal function of $f$ is large (@exr:ecz-cubes-maximal).

::: check chk:ecz-cubes
1. Find the stopping intervals of the indicator function of $(0, \frac12)$ on $(0, 1)$ at the heights $\frac12$ and $\frac34$.
2. In @ex:ecz-root take $t = 4$. Which interval stops?
3. Why does @lem:ecz-stopping-cubes need $t \ge |f|_{Q_0}$ for a cube $Q_0$?
4. Let $s < t$. Show that each stopping cube at the height $t$ lies in a stopping cube at the height $s$.
:::
