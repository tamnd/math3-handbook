---
title: Injectivity radius and curvature
---

An upper bound $K \le 1$ prevents conjugate points before the distance $\pi$. It does not prevent short closed geodesics: a thin flat torus has $K = 0$ and a small injectivity radius. In even dimension positive curvature excludes them.

## The injectivity radius is attained

::: lemma lem:rtop-attained (The nearest cut point)
Let $M$ be compact and connected. There are points $p$ and $q \in \operatorname{Cut}(p)$ with $d(p, q) = \operatorname{inj}(p) = \operatorname{inj}(M)$.
:::

::: proof
Let $i_0 = \operatorname{inj}(M)$, which is positive and finite (@prop:rgeo-injectivity-compact). Choose $p_j$ with $\operatorname{inj}(p_j) \to i_0$, and unit vectors $\xi_j$ at $p_j$ whose cut distance is $t_j = \operatorname{inj}(p_j)$ (@thm:svar-cut-domain, @lem:svar-cut-continuous). Pass to a subsequence with $p_j \to p$ and $\xi_j \to \xi$. We show that $c(\xi) \le i_0$. Then $i_0 \le \operatorname{inj}(p) \le c(\xi) \le i_0$, and $q = \exp_p(i_0 \xi)$ is the point.

By @thm:svar-cut-characterization we may pass to a subsequence with one of two properties. Either $d\exp_{p_j}$ is not invertible at $t_j \xi_j$ for all $j$. Then $d\exp_p$ is not invertible at $i_0 \xi$, and $c(\xi) \le i_0$. Or there are unit vectors $\zeta_j \ne \xi_j$ at $p_j$ with $\exp_{p_j}(t_j \zeta_j) = \exp_{p_j}(t_j \xi_j)$. We may assume that $\zeta_j \to \zeta$. If $\zeta \ne \xi$, then two geodesics of length $i_0$ lead from $p$ to $\exp_p(i_0\xi)$, and $c(\xi) \le i_0$. If $\zeta = \xi$, then the map $F(x, v) = (x, \exp_x v)$ from $TM$ to $M \times M$ is not injective near $(p, i_0 \xi)$. So its derivative there is not invertible (@thm:bder-inverse-function). In local coordinates the matrix of this derivative has the blocks $1$ and $d(\exp_p)_{i_0 \xi}$ on its diagonal and $0$ above it. So $d(\exp_p)_{i_0 \xi}$ is not invertible, and again $c(\xi) \le i_0$.
:::

## Even dimension

::: theorem thm:rtop-klingenberg (Klingenberg)
Let $M$ be a compact connected oriented Riemannian manifold of even dimension with $0 < K \le 1$. Then $\operatorname{inj}(M) \ge \pi$.
:::

If $0 < K \le b$, multiply the metric by $b$. The result is $\operatorname{inj}(M) \ge \pi/\sqrt{b}$.

::: proof
*Plan: if the claim is false, a closed geodesic has only two shortest geodesics between its opposite points. Shorter loops near it produce a third one.*

*A closed geodesic.* Suppose that $i_0 = \operatorname{inj}(M) < \pi$, and let $p$ and $q$ be as in @lem:rtop-attained. By @cor:rtop-conjugate-distance no point is conjugate to another one along a geodesic of length $i_0$. So by @lem:svar-klingenberg there are exactly two shortest geodesics from $p$ to $q$, and their velocities at $q$ are opposite. Since $p \in \operatorname{Cut}(q)$ and $d(p, q) = i_0 \le \operatorname{inj}(q)$, the lemma also holds with $p$ and $q$ exchanged. So the two geodesics form a closed geodesic $c \colon [0, 2i_0] \to M$ of unit speed with $c(0) = p$ and $c(i_0) = q$.

*Shorter loops.* Let $P$ be the parallel transport around $c$, and $Q$ its restriction to $c'(0)^\perp$. Since $M$ is oriented, $\det Q = \det P = 1$. The dimension $n - 1$ is odd, so $1$ is an eigenvalue of $Q$, as in the proof of @thm:svar-synge. Hence there is a closed parallel unit field $E \perp c'$ along $c$. Let $c_s(t) = \exp(sE(t))$. By @lem:svar-synge $L(c_s) < 2i_0$ for small $s > 0$ (@fig:rtop-klingenberg).

*The farthest point.* Let $x_s = c_s(0)$, and let $y_s = c_s(t_s)$ be a point of $c_s$ with the largest distance $r_s$ from $x_s$. The loop has two parts from $x_s$ to $y_s$, so $0 < r_s \le \frac12 L(c_s) < i_0 \le \operatorname{inj}(x_s)$. Thus there is only one shortest geodesic $\sigma_s$ of unit speed from $x_s$ to $y_s$, and $d(x_s, \cdot)$ is smooth near $y_s$ with the gradient $\sigma_s'(r_s)$. Its restriction to $c_s$ has a maximum at $t_s$, and $0 < t_s < 2i_0$. So $\sigma_s'(r_s) \perp c_s'(t_s)$.

*The limit.* Let $s \to 0$ along a sequence for which $t_s \to t_*$ and the vectors $\sigma_s'(0)$ converge to a unit vector $\xi \in T_pM$. The functions $t \mapsto d(x_s, c_s(t))$ converge uniformly to $d(p, c(t)) = \min(t, 2i_0 - t)$. So $t_*$ is the maximum of this function, which means that $t_* = i_0$, and $r_s \to i_0$. Therefore $\sigma(t) = \exp_p(t\xi)$, $0 \le t \le i_0$, is a geodesic from $p$ to $q$ of length $i_0 = d(p, q)$, and $\sigma'(i_0) \perp c'(i_0)$. But the two shortest geodesics from $p$ to $q$ have the velocities $\pm c'(i_0)$ at $q$. So $\sigma$ is a third one, a contradiction.
:::

::: figure fig:rtop-klingenberg {fig=g8-rtop-klingenberg width=1.0}
The farthest points on the spheroid with the half axes $1$, $1$, $0.6$. (a) The equator $c$ and the loops $c_s$ for $s = 0.2$, $0.4$ and $0.6$. The shortest geodesic from $x_s$ to the farthest point $y_s$ of the loop meets it at a right angle. (b) The distance in the surface from $x_s$ to $c_s(t)$. The highest curve is for $s = 0$, the lowest for $s = 0.6$. Each has its maximum at $t = \pi$. For $s \to 0$ the geodesics go to a half meridian of length $2.5527$. So the halves of the equator, of length $\pi$, are not shortest.
:::

::: example ex:rtop-injectivity (The hypotheses)
*The bound is exact.* On $S^n$ we have $\operatorname{inj} = \pi$. The metric of $\mathbb{C}P^n$ with $1 \le K \le 4$ has $\operatorname{inj} = \frac{\pi}{2}$ (@ex:rgeo-cpn). Multiplied by $4$ it has $\frac14 \le K \le 1$ and $\operatorname{inj} = \pi$.

*Orientable.* The plane $\mathbb{R}P^2$ with $K = 1$ has $\operatorname{inj} = \frac{\pi}{2}$. Its closed geodesic of length $\pi$ reverses the orientation, so $Q = -1$, and no parallel normal field closes.

*Even dimension.* The group of order $m$ generated by $(z, w) \mapsto (e^{2\pi i/m} z, e^{2\pi i/m} w)$ acts on $S^3$. The quotient has $K = 1$, is orientable, and has closed geodesics of length $\frac{2\pi}{m}$. So its injectivity radius is at most $\frac{\pi}{m}$.
:::

## Odd dimension

In odd dimension we have to assume that $M$ is simply connected, and even this is not enough. Berger found metrics on $S^3$ with $\varepsilon^2 \le K \le 4 - 3\varepsilon^2$ and closed geodesics of length $2\pi\varepsilon$, for each $\varepsilon \in (0, 1]$ [@abreschmeyer1997, Section 1]. For $\varepsilon \to 0$ the injectivity radius goes to $0$, while $0 < K \le 4$. A lower bound for $K$ helps. Klingenberg proved the following with other methods [@klingenberg1961]. *Let $M$ be a compact simply connected Riemannian manifold with $\frac14 < K \le 1$. Then $\operatorname{inj}(M) \ge \pi$.* We use this statement without proof, and only for odd $n$. The survey [@abreschmeyer1997, Theorem 1.6] states it and describes the proof.

::: check chk:rtop-klingenberg
1. Let $M$ be a compact connected oriented surface with $0 < K \le 4$. Find a lower bound for its injectivity radius and for its diameter.
2. Where does the proof of @thm:rtop-klingenberg use $K > 0$, and where $K \le 1$?
3. Why can the third geodesic not be one half of $c$ again?
:::
