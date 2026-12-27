---
title: A random plane
---

Two unit vectors in the plane have an angle of 60 degrees. We draw a line through the center in a random direction. When does it separate the two tips? Exactly when it passes through the angle between them. Turn the line through a half circle, 180 degrees. It passes through the angle for 60 of the 180 degrees, so the probability is $\frac{60}{180} = \frac13$.

In more dimensions a plane through the center plays the part of the line. Such a set $\{ z : g \cdot z = 0 \}$ with a vector $g \neq 0$ is called a hyperplane. To choose it at random, choose $g$ at random, and give $i$ the sign of $g \cdot v_i$, where 0 counts as plus. This is called **random hyperplane rounding**. We need vectors $g$ that prefer no direction.

## A vector without a preferred direction

Fill $g = (g_1, \dots, g_r)$ with independent standard normal numbers. For two of them the joint density is
$$ \frac{1}{\sqrt{2\pi}} e^{-a^2/2} \cdot \frac{1}{\sqrt{2\pi}} e^{-b^2/2} = \frac{1}{2\pi} e^{-(a^2 + b^2)/2} . $$ {#eq:sdpr-density}
It depends only on the distance from the origin. So a rotation of the plane does not change it. This is the whole reason why we take normal numbers. Numbers that are uniform on $[-1, 1]$ would prefer the corners of a square.

::: figure fig:sdpr-plane {fig=c7-sdpr-plane width=0.9}
(a) A random plane and its normal vector $g$ separate $u$ from $v$. (b) The view in the plane of $u$ and $v$. The projection of $g$ has a direction $\varphi$ that is uniform on the circle. If it is in one of the two dark arcs of length $\theta$, then $g \cdot u$ and $g \cdot v$ have different signs.
:::

::: lemma lem:sdpr-angle (The angle decides) {lean="none: Mathlib has InnerProductGeometry.angle, but no statement about the signs of a normal random vector"}
Let $u, v \in \mathbb{R}^r$ be unit vectors with the angle $\theta \in [0, \pi]$, so $\cos \theta = u \cdot v$. Let the entries of $g \in \mathbb{R}^r$ be independent standard normal numbers. Then $g \cdot u$ and $g \cdot v$ are different from 0 with the probability 1, and they have different signs with the probability $\frac{\theta}{\pi}$.
:::

::: proof
*Turning.* We turn the space until $u$ and $v$ are in a simple position. A rotation in the plane of two coordinates $i, j$ replaces $(g_i, g_j)$ by a pair with the same joint density @eq:sdpr-density, by @thm:jd-change-of-variables. So the new pair is again independent and standard normal (@thm:independence-product-density). It is computed from $g_i$ and $g_j$ only, so it is independent of the other coordinates. If we turn $g$, $u$ and $v$ together, the inner products $g \cdot u$ and $g \cdot v$ stay the same.

Let $r \ge 2$. A rotation can turn a pair $(a, b)$ into $(\sqrt{a^2 + b^2}, 0)$. So rotations of the coordinates $1, k$ for $k = 2, \dots, r$ make $u = (1, 0, \dots, 0)$. Then rotations of the coordinates $2, k$ for $k = 3, \dots, r$ do not move $u$, and they make $v = (\cos\theta, \pm\sin\theta, 0, \dots, 0)$. If the sign is minus, replace $g_2$ by $-g_2$ and the second entry of $v$ by its negative. This changes no inner product, and $-g_2$ is standard normal too.

*Two dimensions.* Now $g \cdot u = g_1$ and $g \cdot v = g_1 \cos\theta + g_2 \sin\theta$. In polar coordinates $(g_1, g_2) = R \, (\cos\varphi, \sin\varphi)$ with $R > 0$, and the angle $\varphi$ is uniform on $(0, 2\pi)$ (@ex:jd-polar-normal). Hence
$$ g \cdot u = R \cos \varphi , \qquad g \cdot v = R \cos(\varphi - \theta) . $$
Each of them is 0 for only two angles $\varphi$, which have the probability 0. The first number is positive on the half circle around the direction 0, the second one on the half circle around the direction $\theta$. The two half circles differ in two arcs of length $\theta$, see @fig:sdpr-plane. So the signs differ with the probability $\frac{2\theta}{2\pi} = \frac\theta\pi$. This also holds for $\theta = 0$ and for $\theta = \pi$. If $r = 1$, then $u$ and $v$ are $1$ or $-1$. The two signs are always equal for $\theta = 0$ and always different for $\theta = \pi$, unless $g = 0$.
:::

## The algorithm

::: algorithm alg:sdpr-goemans-williamson (Goemans and Williamson)
**Input.** A graph with weights $w \ge 0$.

**Output.** A cut $\delta(U)$.

1. Solve the program @eq:sdpr-cut-program. Take a solution $v_1, \dots, v_n \in \mathbb{R}^r$.
2. Choose $g \in \mathbb{R}^r$ with independent standard normal entries.
3. Return $\delta(U)$ for $U = \{ i : g \cdot v_i \ge 0 \}$.
:::

The program does the steps 2 and 3 several times and keeps the best cut. The function `Side` computes $U$.

```go file=examples/C7/maxcut/rounding.go region=random-plane
for range planes {
    g := RandomVector(len(v[0]), rng)
    side := Side(v, g)
    cuts = append(cuts, Cut(edges, side))
    if best == nil || Cut(edges, side) > Cut(edges, best) {
        best = side
    }
}
```

For each edge we now have two numbers. The program counts $\frac12 (1 - \cos\theta)$ for an edge with the angle $\theta$, and the random plane separates it with the probability $\frac\theta\pi$. How much can we lose on one edge? The worst quotient has a name:
$$ \alpha_{\mathrm{GW}} = \min_{0 < \theta \le \pi} \frac{\theta / \pi}{(1 - \cos\theta)/2} = \min_{0 < \theta \le \pi} \frac{2}{\pi} \cdot \frac{\theta}{1 - \cos\theta} > 0.87856 . $$ {#eq:sdpr-alpha}
The minimum exists, because the quotient is continuous and goes to infinity for $\theta \to 0$. @prop:sdpr-constant computes it.

::: theorem thm:sdpr-goemans-williamson (Goemans and Williamson) {lean="none: Mathlib has no approximation algorithms; the parts are @lem:sdpr-angle and @prop:sdpr-constant"}
Let $w \ge 0$ be weights on the edges of a graph, and let $v_1, \dots, v_n$ be unit vectors with the value $Z = \sum_{ij} w_{ij} \frac12 (1 - v_i \cdot v_j)$ in @eq:sdpr-cut-program. Then random hyperplane rounding gives a cut with an expected weight of
$$ \mathbb{E}[w(\delta(U))] = \sum_{ij} w_{ij} \frac{\theta_{ij}}{\pi} \ge \alpha_{\mathrm{GW}} \, Z , \qquad \theta_{ij} = \arccos(v_i \cdot v_j) . $$
For an optimal solution of the program, this is at least $\alpha_{\mathrm{GW}} \operatorname{sdp}(G, w) \ge \alpha_{\mathrm{GW}} \operatorname{opt}$.
:::

::: proof
The weight of the cut is the sum of $w_{ij}$ over the separated edges. By @lem:sdpr-angle the edge $ij$ is separated with the probability $\frac{\theta_{ij}}{\pi}$. The expected value of a sum is the sum of the expected values (@thm:linearity-expectation), which gives the equation. We do not need that the events for different edges are independent, and they are not.

By @eq:sdpr-alpha, $\frac{\theta}{\pi} \ge \alpha_{\mathrm{GW}} \frac{1 - \cos\theta}{2}$ for $0 < \theta \le \pi$. For $\theta = 0$ both sides are 0. Multiply by $w_{ij} \ge 0$ and add over all edges. The last sentence follows from $\operatorname{opt} \le \operatorname{sdp}(G, w)$.
:::

The theorem compares the cut with the value of the program, not only with the optimum. So the number 0.878 has two uses. The cut is good, and the bound is good as well: from $\operatorname{opt} \ge \mathbb{E}[w(\delta(U))]$ we get
$$ \alpha_{\mathrm{GW}} \operatorname{sdp}(G, w) \le \operatorname{opt} \le \operatorname{sdp}(G, w) . $$ {#eq:sdpr-sandwich}

::: example ex:sdpr-pentagon (The cycle with five vertices)
Take the vectors of @fig:sdpr-opening. All five angles are $\frac{4\pi}{5}$. The expected cut is $5 \cdot \frac45 = 4$, and the value of the program is $5 \cdot \frac12 (1 - \cos \frac{4\pi}{5}) = 4.5225\ldots$ The quotient is $0.88445\ldots$, a little above $\alpha_{\mathrm{GW}}$.
:::

::: pitfall pit:sdpr-negative (Negative weights)
The proof multiplies an inequality by $w_{ij}$, so it needs $w_{ij} \ge 0$. Take a triangle with $w_{12} = 1$ and $w_{13} = w_{23} = -1$. If 1 and 2 are separated, then 3 is separated from one of them, and the cut has the weight 0. All other cuts have at most the weight 0. Now let $v_3$ be a unit vector in the plane, and turn it by 60 degrees to the left and to the right for $v_1$ and $v_2$. The value is $\frac34 - \frac14 - \frac14 = \frac14$. So $\operatorname{opt} = 0$ and $\operatorname{sdp}(G, w) \ge \frac14$, and no positive constant can stand in the place of $\alpha_{\mathrm{GW}}$.
:::

## One run and many runs

The theorem speaks about a mean. What does a single run promise? Let $W = \sum_{ij} w_{ij}$ be the total weight, $W > 0$, and let $m$ be the expected weight of the cut. We have $\operatorname{opt} \ge \frac12 W$ by @eq:sdpr-coin, so $m \ge \frac12 \alpha_{\mathrm{GW}} W > 0.43 \, W$. The missing weight $W - w(\delta(U))$ is at least 0. By Markov's inequality (@thm:markov-inequality), for $0 < \varepsilon \le 1$ a run stays below $(1 - \varepsilon) m$ with a probability of at most
$$ \frac{W - m}{W - (1 - \varepsilon) m} = 1 - \frac{\varepsilon m}{W - (1 - \varepsilon) m} \le 1 - 0.43 \, \varepsilon . $$ {#eq:sdpr-runs}
So 1000 independent runs with $\varepsilon = 0.01$ all fail with a probability of at most $0.9957^{1000} < 0.014$. In practice a few runs are enough. @exr:sdpr-derandomize shows how to replace the random plane by a computation.

A normal number and a random plane with real coordinates are ideals. A machine has pseudorandom numbers with finitely many digits. A rounding error can put $i$ on the wrong side only if $g \cdot v_i$ is near 0. The density of $g \cdot v_i$ is below $0.4$, so $\lvert g \cdot v_i \rvert \le 10^{-10}$ has a probability below $10^{-10}$, and for 1000 vertices such an event has a probability below $10^{-7}$. We do not count this error in the theorems of this chapter.

::: check chk:sdpr-rounding
1. Two vectors have the inner product 0. How much does the program count for an edge between them, and what is the probability that a random plane separates them?
2. In a bipartite graph the program has an optimal solution with $v_i = \pm e$ for one unit vector $e$. What does @alg:sdpr-goemans-williamson return for this solution?
3. All vectors of a solution are equal. Which cut comes out, and why does this not contradict the theorem?
4. For which angle $\theta \in (0, \pi]$ do the program and the plane count the same?
:::
