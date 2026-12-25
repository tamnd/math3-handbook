---
title: Compactness
---

A sequence of surfaces of bounded area can develop many small holes and folds. The space of varifolds is large enough to have a limit for each such sequence. The first theorem needs only the compactness of Radon measures.

::: theorem thm:vrfd-compactness (Compactness of varifolds) {lean="none: Mathlib has no varifolds"}
Let $V_1, V_2, \dots$ be $m$-dimensional varifolds in $U$ with $\sup_j \lVert V_j \rVert(K) < \infty$ for each compact $K \subset U$.

1. A subsequence converges to a varifold $V$ in $U$.
2. If $V_j \to V$, then $\delta V_j(X) \to \delta V(X)$ for every $X \in C_c^1(U; \mathbb{R}^n)$, and $|\delta V|(W) \le \liminf_j |\delta V_j|(W)$ for every open $W \subset U$.
3. If $V_j \to V$ and each $V_j$ has mean curvature bounded by $\Lambda_j$ with $\Lambda_j \to \Lambda$, then $V$ has mean curvature bounded by $\Lambda$.
:::

::: proof
*Part 1.* Regard $V_j$ as a Radon measure on the open set $U \times \mathbb{R}^{n \times n}$ that lives on the closed subset $U \times \mathbf{G}(n, m)$. The masses of compact sets are bounded, so @thm:hcov-weak-compactness gives a subsequence with a weak-star limit $V$. The complement of $U \times \mathbf{G}(n, m)$ is open, so $V$ gives it the measure $0$ by @prop:hcov-weak-limits.

*Part 2.* The function $(x, S) \mapsto \operatorname{div}_S X(x)$ is continuous and has compact support. This gives the convergence. For $|X| \le 1$ with support in $W$ we get $\delta V(X) = \lim_j \delta V_j(X) \le \liminf_j |\delta V_j|(W)$. Take the supremum over $X$.

*Part 3.* Let $j \to \infty$ in $|\delta V_j(X)| \le \Lambda_j \int |X| \, d\lVert V_j \rVert$. The function $|X|$ is continuous with compact support, so the right side converges too. This is @eq:vrfd-bounded-curvature for $V$.
:::

In particular a limit of stationary varifolds is stationary. For sets of finite perimeter and for currents the same step gives only a surface whose area can be smaller than the limit of the areas. Here the areas converge.

What does the limit look like? @ex:vrfd-zigzag gives a limit that is not rectifiable, but the first variations there are not bounded. Two theorems of Allard say that a bound on the first variation excludes this. We state them. No proof in this volume uses them.

::: theorem thm:vrfd-rectifiability (Rectifiability, Allard) {lean="none: Mathlib has no varifolds"}
Let $V$ be a varifold in $U$ with locally bounded first variation, and let $\Theta^{*m}(\lVert V \rVert, x) > 0$ for $\lVert V \rVert$-almost every $x$. Then $V$ is rectifiable.
:::

::: theorem thm:vrfd-integral-compactness (Compactness of integral varifolds, Allard) {lean="none: Mathlib has no varifolds"}
Let $V_1, V_2, \dots$ be integral varifolds in $U$ with $\sup_j ( \lVert V_j \rVert(W) + |\delta V_j|(W) ) < \infty$ for each open $W \Subset U$. Then a subsequence converges to an integral varifold in $U$.
:::

Both are in [@allard1972], and Simon's lectures have proofs too [@simon1983a]. For the first theorem one shows that at almost every point the magnified pictures of $V$ converge to a plane with constant density, and then @thm:rcfb-measure applies. De Philippis, De Rosa and Ghiraldin extended the theorem to energies that depend on the direction of the tangent plane [@dephilippisderosaghiraldin2018].

::: example ex:vrfd-two-planes (Multiplicity appears in the limit)
Let $V_j$ consist of the two parallel planes $\{ x_3 = \pm \frac1j \}$ in $\mathbb{R}^3$ with multiplicity $1$. All $V_j$ are stationary. The limit is the plane $\{ x_3 = 0 \}$ with multiplicity $2$. The catenoids $\{ x : jx \in M \}$ for the catenoid $M$ of @ex:vrfd-catenoid have the same limit. Near $0$ they are not graphs over the plane for any $j$. So a surface close to a plane as a varifold need not be a graph, if the plane has the multiplicity $2$. This is why the theorem of Allard has a condition on the mass.
:::

## Varifolds with one direction

The next lemma is the limit case of the theorem of Allard. All tangent planes are parallel, and the mass is at most that of a disc. We use only the monotonicity formula and test fields.

::: lemma lem:vrfd-one-direction (One direction and little mass) {lean="none: Mathlib has no varifolds"}
Let $V = \mu \otimes \delta_T$ be a stationary varifold in $B(0, 1)$ with $T \in \mathbf{G}(n, m)$. Suppose that $\mu(B(0, 1)) \le \omega_m$ and $\mu(B(0, r)) \ge \omega_m r^m$ for all $r \in (0, 1)$. Then $\mu = \mathcal{H}^m \llcorner (T \cap B(0, 1))$.
:::

::: proof
For $r < 1$ the quotient $r^{-m} \mu(B(0, r))$ is at least $\omega_m$. By @thm:vrfd-monotonicity it is at most its limit for $r \to 1$, which is $\mu(B(0, 1)) \le \omega_m$. So it is constant, and the integral @eq:vrfd-increase is $0$ for all $0 < \rho < \sigma < 1$. The only plane is $T$, so $P_{T^\perp} y = 0$ for $\mu$-almost every $y$. Hence $\mu$ lives on $T \cap B(0, 1)$, which we regard as the unit ball of $\mathbb{R}^m$.

Let $e \in T$ and $\zeta \in C_c^1(B(0, 1))$, and take the field $X = \zeta e$. Then $\operatorname{div}_T X = \partial_e \zeta$, so
$$ \int \partial_e \zeta \, d\mu = 0 . $$ {#eq:vrfd-invariant}
Let $\rho_\varepsilon$ be an even mollifier on $T$. For $|z| < 1 - \varepsilon$ the function $u_\varepsilon(z) = \int \rho_\varepsilon(z - y) \, d\mu(y)$ has the derivatives $0$ by @eq:vrfd-invariant. So $u_\varepsilon$ is a constant $c_\varepsilon$. For $\zeta \in C_c(T \cap B(0, 1))$ we get $c_\varepsilon \int \zeta \, d\mathcal{H}^m = \int \rho_\varepsilon * \zeta \, d\mu \to \int \zeta \, d\mu$ for $\varepsilon \to 0$. So $\mu = c \, \mathcal{H}^m \llcorner (T \cap B(0, 1))$, and $\mu(B(0, r)) = \omega_m r^m$ gives $c = 1$.
:::

::: check chk:vrfd-compactness
1. Why does the area of a varifold converge under $V_j \to V$, while the perimeter in Chapter 6 is only lower semicontinuous?
2. In @lem:vrfd-one-direction, leave out the bound $\mu(B(0, 1)) \le \omega_m$. Give an example with $\mu \ne \mathcal{H}^m \llcorner T$.
3. Which hypothesis of @thm:vrfd-integral-compactness fails for the zigzags?
:::
