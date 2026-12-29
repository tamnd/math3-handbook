---
title: Steiner symmetrization
---

The proof in @sec:isym-theorem rests on the Brunn-Minkowski inequality. This section gives a second route to the same inequality. It moves a body step by step towards a ball, and no step increases the surface area or changes the volume.

## The symmetral of a convex body

Let $u$ be a unit vector, let $u^\perp$ be the hyperplane of the vectors orthogonal to $u$, and let $K | u^\perp$ be the orthogonal projection of a convex body $K$ onto $u^\perp$. For $x' \in K | u^\perp$ the line $x' + \mathbb{R}u$ meets $K$ in a compact segment
$$ \{ x' + tu : a(x') \le t \le b(x') \} , $$
with the length $\ell(x') = b(x') - a(x')$. The Steiner symmetrization of @def:hcov-steiner in the direction $u$ replaces this segment by the segment of the same length with its midpoint on $u^\perp$. For a convex body we write
$$ \operatorname{St}_u K = \big\{ x' + tu : x' \in K | u^\perp , \ |t| \le \tfrac12 \ell(x') \big\} . $$ {#eq:isym-steiner}
We call $\operatorname{St}_u K$ the Steiner symmetral of $K$ in the direction $u$. Let $\sigma_u(x) = x - 2\langle x, u \rangle u$ be the reflection in $u^\perp$.

We also need two radii. They measure how far a body is from a ball.

::: definition def:isym-radii (Inradius and circumradius) {lean="none: Mathlib has Metric.diam, and no inradius or circumradius of a convex body"}
Let $K \subseteq \mathbb{R}^n$ be a convex body. Its **inradius** $r(K)$ is the supremum of the numbers $r \ge 0$ such that $x + rB \subseteq K$ for some $x$. Its **circumradius** $R(K)$ is the infimum of the numbers $R \ge 0$ such that $K \subseteq x + RB$ for some $x$. We also write $\rho(K) = \max_{x \in K} |x|$.
:::

Then $r(K) \le R(K) \le \rho(K)$, and $\rho(K)$ depends on the position of $K$, while $r(K)$ and $R(K)$ do not.

::: proposition prop:isym-steiner (Properties of the Steiner symmetral) {lean="none: Mathlib has no Steiner symmetrization"}
Let $K$ and $L$ be convex bodies in $\mathbb{R}^n$, and let $u$ be a unit vector. Then:

1. $\operatorname{St}_u K$ is a convex body.
2. $\operatorname{vol}(\operatorname{St}_u K) = \operatorname{vol}(K)$.
3. $\operatorname{St}_u K + tB \subseteq \operatorname{St}_u(K + tB)$ for $t \ge 0$, and $S(\operatorname{St}_u K) \le S(K)$.
4. $\operatorname{diam} \operatorname{St}_u K \le \operatorname{diam} K$, $R(\operatorname{St}_u K) \le R(K)$ and $\rho(\operatorname{St}_u K) \le \rho(K)$.
5. If $K \subseteq L$, then $\operatorname{St}_u K \subseteq \operatorname{St}_u L$.
6. $\operatorname{St}_u (\lambda K) = \lambda \operatorname{St}_u K$ for $\lambda > 0$, and $\operatorname{St}_u (K + v) = \operatorname{St}_u K + (v - \langle v, u \rangle u)$ for $v \in \mathbb{R}^n$. Also $\sigma_u(\operatorname{St}_u K) = \operatorname{St}_u K$.
:::

::: proof
We write $K' = K | u^\perp$ and $\pi(x) = x - \langle x, u \rangle u$.

Part 1. Let $x', y' \in K'$, $0 \le \lambda \le 1$ and $z' = \lambda x' + (1 - \lambda) y'$. The points $x' + a(x')u$ and $y' + a(y')u$ lie in $K$, and so does their combination $z' + (\lambda a(x') + (1 - \lambda) a(y'))u$. So $a(z') \le \lambda a(x') + (1 - \lambda) a(y')$, and $a$ is convex. In the same way $b$ is concave, so $\ell = b - a$ is concave on the convex set $K'$. Now let $x' + tu$ and $y' + su$ be points of $\operatorname{St}_u K$. Then
$$ |\lambda t + (1 - \lambda) s| \le \tfrac12 \big( \lambda \ell(x') + (1 - \lambda) \ell(y') \big) \le \tfrac12 \ell(z') , $$
so $\operatorname{St}_u K$ is convex. It is bounded, since $|x'| \le \rho(K)$ and $\ell(x') \le 2\rho(K)$. It is closed: let $x'_k + t_k u \to x' + tu$ with $|t_k| \le \frac12 \ell(x'_k)$. Then $x' \in K'$, since $K'$ is compact. Pass to a subsequence with $a(x'_k) \to \alpha$ and $b(x'_k) \to \beta$. The points $x'_k + a(x'_k)u$ of $K$ tend to $x' + \alpha u$, which lies in $K$ because $K$ is closed. So $a(x') \le \alpha$, and in the same way $b(x') \ge \beta$. Thus $\ell(x') \ge \beta - \alpha = \lim \ell(x'_k) \ge 2|t|$.

Part 2. Volume does not change under rotations by @prop:cvar-rotation, so we may let $u = e_n$. By @thm:fub-tonelli both $\operatorname{vol}(K)$ and $\operatorname{vol}(\operatorname{St}_u K)$ are equal to $\int_{K'} \ell(x') \, dx'$.

Part 3. Let $x = x' + su \in \operatorname{St}_u K$, and let $y = v' + ru \in tB$ with $v' \in u^\perp$, so that $|v'|^2 + r^2 \le t^2$. Put $\tau = \sqrt{t^2 - |v'|^2}$. For $|q| \le \tau$ the vector $v' + qu$ lies in $tB$. So the line over $x' + v'$ meets $K + tB$ in the points $x' + v' + (a(x') + q)u$ and $x' + v' + (b(x') + q)u$, and its chord in $K + tB$ contains the interval from $a(x') - \tau$ to $b(x') + \tau$. This chord has a length of at least $\ell(x') + 2\tau$, and $|s + r| \le \frac12 \ell(x') + \tau$. So $x + y = (x' + v') + (s + r)u$ lies in $\operatorname{St}_u (K + tB)$. With part 2,
$$ \operatorname{vol}(\operatorname{St}_u K + tB) - \operatorname{vol}(\operatorname{St}_u K) \le \operatorname{vol}(K + tB) - \operatorname{vol}(K) . $$
Divide by $t$ and let $t \downarrow 0$. Part 2 of @prop:isym-surface-area gives $S(\operatorname{St}_u K) \le S(K)$.

Part 4. Let $x = x' + su$ and $y = y' + ru$ be points of $\operatorname{St}_u K$. Write $a_1, b_1$ for the ends of the chord over $x'$ and $a_2, b_2$ for those over $y'$. Then
$$ |s - r| \le \tfrac12 (b_1 - a_1) + \tfrac12 (b_2 - a_2) = \tfrac12 (b_1 - a_2) + \tfrac12 (b_2 - a_1) \le \max(|b_1 - a_2|, |b_2 - a_1|) . $$
If the maximum is $|b_1 - a_2|$, the points $x' + b_1 u$ and $y' + a_2 u$ of $K$ have the distance $\sqrt{|x' - y'|^2 + (b_1 - a_2)^2} \ge |x - y|$, and the other case is the same. So $\operatorname{diam} \operatorname{St}_u K \le \operatorname{diam} K$. Next let $K \subseteq c + RB$, and write $c = c' + \gamma u$ with $c' \in u^\perp$. For $x' \in K'$ put $\tau = \sqrt{R^2 - |x' - c'|^2}$. The chord over $x'$ lies in the interval from $\gamma - \tau$ to $\gamma + \tau$, so $\ell(x') \le 2\tau$. Then each $x' + tu$ with $|t| \le \frac12 \ell(x')$ has $|x' + tu - c'|^2 \le |x' - c'|^2 + \tau^2 = R^2$. So $\operatorname{St}_u K \subseteq c' + RB$. This gives $R(\operatorname{St}_u K) \le R(K)$, and with $c = 0$ and $R = \rho(K)$ it gives $\rho(\operatorname{St}_u K) \le \rho(K)$.

Part 5. If $K \subseteq L$, then $K' \subseteq L'$, and the chord of $K$ over $x'$ lies in the chord of $L$ over $x'$. So $\ell_K \le \ell_L$ on $K'$.

Part 6. The chords of $\lambda K$ are the chords of $K$ scaled by $\lambda$. The body $K + v$ has the chord of $K$ over $x'$, moved by $\langle v, u \rangle u$, over the point $x' + \pi(v)$, and this move does not change its length. Finally $\sigma_u(x' + tu) = x' - tu$.
:::

The symmetral does not depend on the position of $K$ along $u$, and it is the same set as $K^s$ in @def:hcov-steiner. For a ball, $\operatorname{St}_u (rB) = rB$.

::: example ex:isym-steiner-triangle (A triangle in two steps)
Let $T$ be the triangle with the corners $(0, 0)$, $(2, 0)$ and $(0, 1)$. Its chord over $x$ in the direction $e_2$ has the length $1 - \frac{x}{2}$ for $0 \le x \le 2$. So $\operatorname{St}_{e_2} T$ is the triangle with the corners $(0, \pm\frac12)$ and $(2, 0)$. Its chord at the height $y$ in the direction $e_1$ has the length $2 - 4|y|$ for $|y| \le \frac12$. So $\operatorname{St}_{e_1} \operatorname{St}_{e_2} T$ is the rhombus $|x| \le 1 - 2|y|$ with the corners $(\pm 1, 0)$ and $(0, \pm\frac12)$. @fig:isym-steiner shows the three bodies.

| Body | Area | Perimeter | Diameter |
|:--|--:|--:|--:|
| $T$ | $1$ | $3 + \sqrt5 = 5.2361$ | $\sqrt5 = 2.2361$ |
| $\operatorname{St}_{e_2} T$ | $1$ | $1 + \sqrt{17} = 5.1231$ | $\frac12\sqrt{17} = 2.0616$ |
| $\operatorname{St}_{e_1} \operatorname{St}_{e_2} T$ | $1$ | $2\sqrt5 = 4.4721$ | $2$ |

The disc of area $1$ has the perimeter $2\sqrt{\pi} = 3.5449$, so the rhombus is not yet close to the disc.
:::

::: figure fig:isym-steiner {fig=g26-isym-steiner width=0.95}
Two Steiner steps. Left: the triangle $T$ and its vertical chords. Middle: each chord moved so that its midpoint is on the horizontal axis. Right: the rhombus after the second step in the horizontal direction. The area stays $1$, and the perimeter falls from $5.2361$ to $4.4721$.
:::

A program can do these steps for any convex polygon. The chord length is a linear function between the projections of the corners, so the symmetral of a polygon is a polygon whose corners lie over these projections.

```go file=examples/G26/isoperimetric/isoperimetric.go region=symmetrize
// Symmetrize returns the Steiner symmetral of the convex polygon p in the
// direction of the unit vector u. Write x = s v + t u with v orthogonal to u.
// The chord of p over s has a length l(s) that is linear between the values
// s of the corners, so the symmetral has the corners s v + l(s)/2 u and
// s v - l(s)/2 u at these values s.
func Symmetrize(p []Point, u Point) []Point {
    v := Point{-u.Y, u.X}
    var ss []float64
    for _, c := range p {
        ss = append(ss, c.Dot(v))
    }
    sort.Float64s(ss)
    var upper, lower []Point
    for i, s := range ss {
        if i > 0 && s-ss[i-1] < 1e-12 {
            continue
        }
        lo, hi := chord(p, u, v, s)
        h := (hi - lo) / 2
        upper = append(upper, v.Scale(s).Add(u.Scale(h)))
        if h > 1e-12 {
            lower = append(lower, v.Scale(s).Sub(u.Scale(h)))
        }
    }
    // Run along the lower side for increasing s, then back along the upper side.
    q := append([]Point{}, lower...)
    for i := len(upper) - 1; i >= 0; i-- {
        q = append(q, upper[i])
    }
    if Area(q) < 0 { // (v, u) is a left-handed frame, so turn the order
        for i, j := 0, len(q)-1; i < j; i, j = i+1, j-1 {
            q[i], q[j] = q[j], q[i]
        }
    }
    return q
}
```

We applied it to $T$ with the directions at the angles $j \cdot \pi(\sqrt5 - 1)/2$, $j = 1, 2, \dots$, which do not repeat. In the plane $S(K)$ is the perimeter $L$, and the table gives the quotient $L^2/(4\pi A)$ of @eq:isym-isoperimetric and $\rho$. @fig:isym-sequence shows the polygons.

| Steps | Corners | $L^2 / (4\pi A)$ | $\rho$ |
|--:|--:|--:|--:|
| $0$ | $3$ | $2.1817$ | $2.0000$ |
| $2$ | $6$ | $1.3678$ | $0.9969$ |
| $4$ | $18$ | $1.1162$ | $0.7308$ |
| $8$ | $258$ | $1.0251$ | $0.6287$ |
| $10$ | $1026$ | $1.0141$ | $0.6092$ |

The disc of area $1$ about $0$ has $\rho = 1/\sqrt{\pi} = 0.5642$.

::: figure fig:isym-sequence {fig=g26-isym-sequence width=0.95}
The triangle $T$ after $1$, $2$, $4$ and $8$ Steiner steps with directions that do not repeat. The dashed circle is the boundary of the disc of area $1$ about $0$.
:::

## Continuity

::: pitfall pit:isym-steiner-jump (The symmetral is not continuous everywhere)
Let $e \perp u$ be unit vectors. The segment $[0, u]$ has the symmetral $[-\frac12 u, \frac12 u]$. The segments $K_i = [0, u + \frac1i e]$ tend to $[0, u]$, but each line parallel to $u$ meets $K_i$ in at most one point. So $\operatorname{St}_u K_i = [0, \frac1i e]$, and these symmetrals tend to $\{0\}$ and not to $[-\frac12 u, \frac12 u]$.
:::

At bodies with interior points this cannot happen.

::: lemma lem:isym-continuity (Continuity at bodies with interior points) {lean="none: Mathlib has no Steiner symmetrization"}
Let $K$ be a convex body with interior points, let $u$ be a unit vector, and let $K_i \to K$ in $d_H$. Then $\operatorname{St}_u K_i \to \operatorname{St}_u K$.
:::

::: proof
A translation by $v$ moves all the symmetrals by the same vector, by part 6 of @prop:isym-steiner. So we may let $\rho_0 B \subseteq K$ for some $\rho_0 > 0$. Then $h_K(w) \ge \rho_0$ for all unit vectors $w$. For a large $i$ let $\varepsilon = d_H(K_i, K) < \rho_0$ and $\delta = \varepsilon / \rho_0$. By @eq:cbod-metric,
$$ h_{K_i} \ge h_K - \varepsilon \ge (1 - \delta) h_K \quad \text{and} \quad h_{K_i} \le h_K + \varepsilon \le (1 + \delta) h_K $$
on unit vectors. By @eq:cbod-body-of-h this gives $(1 - \delta) K \subseteq K_i \subseteq (1 + \delta) K$. Parts 5 and 6 of @prop:isym-steiner give
$$ (1 - \delta) M \subseteq \operatorname{St}_u K_i \subseteq (1 + \delta) M , \qquad M = \operatorname{St}_u K . $$
The chord of $K$ over $0$ contains $0$, so $0 \in M$. For each $x \in M$ we have $(1 + \delta)x = x + \delta x$ and $x = (1 - \delta)x + \delta x$ with $|\delta x| \le \delta \rho(M)$. So $(1 + \delta) M \subseteq M + \delta\rho(M) B$ and $M \subseteq (1 - \delta) M + \delta \rho(M) B$. Thus $d_H(\operatorname{St}_u K_i, M) \le \delta \rho(M)$, which tends to $0$.
:::

## Convergence to a ball

::: theorem thm:isym-convergence (Steiner symmetrizations converge to a ball) {lean="none: Mathlib has no Steiner symmetrization"}
Let $K \subseteq \mathbb{R}^n$ be a convex body with interior points, and let $r_K = (\operatorname{vol}(K) / \kappa_n)^{1/n}$. There are unit vectors $u_1, u_2, \dots$ such that the bodies $K_0 = K$ and $K_j = \operatorname{St}_{u_j} K_{j-1}$ tend to the ball $r_K B$ in $d_H$.
:::

The plan of the proof has four lines.

1. Among the bodies that finitely many steps make from $K$, take a sequence with $\rho$ tending to its infimum $\rho^*$, and a limit $L$ by Blaschke's theorem.
2. If $L$ is not the ball $\rho^* B$, a cap of the sphere $|x| = \rho^*$ misses $L$.
3. Finitely many reflections move this cap over the whole sphere, and the matching steps give a body with $\rho < \rho^*$, which is a contradiction.
4. So $\rho^* = r_K$, and a body of volume $\kappa_n r_K^n$ inside a ball of radius slightly larger than $r_K$ is close to $r_K B$.

::: proof
Each body in this proof has the volume $\operatorname{vol}(K) > 0$ by part 2 of @prop:isym-steiner, so it has interior points, and @lem:isym-continuity applies to it. Let $\mathcal{K}(K)$ be the set of the bodies $\operatorname{St}_{u_m} \cdots \operatorname{St}_{u_1} K$ with $m \ge 0$ and unit vectors $u_1, \dots, u_m$. Let $\rho^*$ be the infimum of $\rho$ on $\mathcal{K}(K)$.

Step 1. Choose $L_j \in \mathcal{K}(K)$ with $\rho(L_j) \to \rho^*$. All $L_j$ lie in $\rho(K) B$ by part 4 of @prop:isym-steiner. By @thm:cbod-blaschke a subsequence, which we again call $L_j$, tends to a convex body $L$. We have $|\rho(M) - \rho(N)| \le d_H(M, N)$, since $M \subseteq N + \varepsilon B$ gives $\rho(M) \le \rho(N) + \varepsilon$. So $\rho(L) = \rho^*$, and $\operatorname{vol}(L) = \operatorname{vol}(K)$ by @prop:cbod-volume.

Step 2. Suppose that $L \ne \rho^* B$. Since $L \subseteq \rho^* B$ is convex, it cannot contain the whole sphere $\Sigma = \{x : |x| = \rho^*\}$. So there is a point $z \in \Sigma \setminus L$, and since $L$ is closed, there is an $\eta > 0$ such that the cap $C(z, \eta) = \{x \in \Sigma : |x - z| < \eta\}$ misses $L$.

Step 3. First a fact about one step. Let $A \subseteq \rho^* B$ be a convex body, and let $x \in \operatorname{St}_u A$ with $|x| = \rho^*$. We claim that $x$ and $\sigma_u x$ lie in $A$. Write $x = x' + tu$ and $\tau = \sqrt{(\rho^*)^2 - |x'|^2}$, so that $|t| = \tau$. The chord of $A$ over $x'$ lies in the interval from $-\tau$ to $\tau$, since $A \subseteq \rho^* B$. Its length is at least $2|t| = 2\tau$, so it is the whole interval. Thus $x' + \tau u$ and $x' - \tau u$ lie in $A$, and these points are $x$ and $\sigma_u x$.

So if $A \subseteq \rho^* B$ misses a set $U \subseteq \Sigma$, then $\operatorname{St}_u A \subseteq \rho^* B$ misses $U \cup \sigma_u(U)$. Now cover the compact set $\Sigma$ by finitely many caps $C(y_1, \eta), \dots, C(y_m, \eta)$ with $y_i \in \Sigma$. For $y_i \ne z$ let $u_i = (z - y_i)/|z - y_i|$. Since $|z| = |y_i|$, the reflection $\sigma_{u_i}$ maps $z$ to $y_i$. It is an orthogonal map, so it maps $C(z, \eta)$ onto $C(y_i, \eta)$. For $y_i = z$ let $u_i$ be any unit vector. Put $A_0 = L$ and $A_i = \operatorname{St}_{u_i} A_{i-1}$. By induction $A_i$ misses $C(z, \eta) \cup C(y_1, \eta) \cup \dots \cup C(y_i, \eta)$. So $A_m$ is a compact subset of $\rho^* B$ that misses $\Sigma$, and $\rho(A_m) < \rho^*$.

The map $A \mapsto \operatorname{St}_{u_m} \cdots \operatorname{St}_{u_1} A$ is continuous at $L$ by @lem:isym-continuity, used $m$ times. So the bodies $\operatorname{St}_{u_m} \cdots \operatorname{St}_{u_1} L_j$ tend to $A_m$, and for a large $j$ they have $\rho < \rho^*$. But they lie in $\mathcal{K}(K)$. This contradiction shows $L = \rho^* B$. Comparing the volumes gives $\rho^* = r_K$.

Step 4. We claim: for each $\eta > 0$ there is a $\delta > 0$ such that each convex body $M \subseteq (1 + \delta) r_K B$ with $\operatorname{vol}(M) = \kappa_n r_K^n$ has $d_H(M, r_K B) < \eta$. If not, there are convex bodies $M_i \subseteq (1 + \frac1i) r_K B$ with this volume and $d_H(M_i, r_K B) \ge \eta$. By @thm:cbod-blaschke and @prop:cbod-volume a subsequence tends to a convex body $M$ with $\operatorname{vol}(M) = \kappa_n r_K^n$ and $d_H(M, r_K B) \ge \eta$. The limit $M$ lies in each closed ball $(1 + \frac1i) r_K B$, so $M \subseteq r_K B$, and $M \ne r_K B$. As in step 2, some point $z$ with $|z| = r_K$ has a ball $z + \varepsilon B$ that misses $M$. This ball meets the interior of $r_K B$ in an open set, so $\operatorname{vol}(M) < \kappa_n r_K^n$, which is a contradiction.

Step 5. The class $\mathcal{K}(M)$ of a body $M \in \mathcal{K}(K)$ lies in $\mathcal{K}(K)$, and steps 1 to 3 for $M$ give $\inf_{\mathcal{K}(M)} \rho = r_K$. So we can choose finite lists of directions one after the other: the list number $k$ takes the last body $M_{k-1}$ to a body $M_k$ with $\rho(M_k) < (1 + \frac1k) r_K$. Put all the lists in one sequence $u_1, u_2, \dots$. By part 4 of @prop:isym-steiner, $\rho(K_j)$ does not increase with $j$. It is at least $r_K$, since $K_j \subseteq \rho(K_j) B$ has the volume $\kappa_n r_K^n$. So $\rho(K_j) \to r_K$, and step 4 gives $K_j \to r_K B$.
:::

The theorem gives a second proof of @eq:isym-isoperimetric for a body $K$ with interior points. By part 3 of @prop:isym-steiner, $S(K_j) \le S(K)$ for all $j$. By part 1 of @prop:isym-surface-area, $S(K_j) \to S(r_K B)$. So $S(r_K B) \le S(K)$, and this is @eq:isym-isoperimetric. The second proof gives no case of equality, since a strict inequality $S(K_j) < S(K)$ does not survive the limit. In the same way part 4 of @prop:isym-steiner gives $\operatorname{diam} K_j \le \operatorname{diam} K$. Since $|\operatorname{diam} M - \operatorname{diam} N| \le 2 d_H(M, N)$, the limit gives $2 r_K \le \operatorname{diam} K$. This is the isodiametric inequality of the next section.

::: check chk:isym-steiner

1. Find $\operatorname{St}_{e_2} Q$ for the square $Q$ with the corners $(0, 0)$, $(1, 0)$, $(1, 1)$ and $(0, 1)$.
2. Why does the proof of step 3 need $A \subseteq \rho^* B$?
3. Give a convex body $K$ and a direction $u$ with $\operatorname{St}_u K = K$ that is not a ball.
:::
