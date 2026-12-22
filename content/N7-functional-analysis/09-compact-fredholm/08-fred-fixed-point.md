---
title: Schauder's fixed point theorem
---

Compactness also helps with equations that are not linear. N3 stated Brouwer's theorem: each continuous map of the closed unit ball of $\mathbb{R}^n$ into itself has a fixed point (@thm:cmap-brouwer). Schauder proved the same for compact convex sets of Banach spaces in 1930 [@schauder1930]. The proof approximates the map by maps on sets of finite dimension. In this section the scalars are real. A complex normed space is also a real one, so this is no restriction.

::: lemma lem:fred-brouwer-convex (Brouwer's theorem for compact convex sets) {lean="none: Mathlib has no fixed point theorem of Brouwer"}
Let $E$ be a real normed space of finite dimension, and let $C \subseteq E$ be nonempty, compact and convex. Then each continuous map $f \colon C \to C$ has a fixed point.
:::

::: proof
A basis of $E$ gives a linear bijection of $E$ onto $\mathbb{R}^n$. It is a homeomorphism by @cor:nsp-finite-dim, so we may take $E = \mathbb{R}^n$ with the Euclidean norm. Then $C$ lies in a closed ball $\bar B$, and Brouwer's theorem holds for $\bar B$, since $\bar B$ is homeomorphic to the unit ball. For $x \in \bar B$ let $r(x)$ be the point of $C$ nearest to $x$ (@thm:lsp-projection). For $x, x' \in \bar B$, part 2 of that theorem gives $\langle x - r(x), r(x') - r(x) \rangle \le 0$ and $\langle x' - r(x'), r(x) - r(x') \rangle \le 0$. Adding them,
$$ \lVert r(x) - r(x') \rVert^2 \le \langle x - x', r(x) - r(x') \rangle \le \lVert x - x' \rVert \, \lVert r(x) - r(x') \rVert . $$
So $r$ is continuous, and $f \circ r$ maps $\bar B$ continuously into $C \subseteq \bar B$. It has a fixed point $x$. Then $x \in C$, so $r(x) = x$, and $f(x) = x$.
:::

@fig:fred-schauder shows a map of a convex set into itself with its fixed point, and the finite-dimensional approximation of the next proof.

::: figure fig:fred-schauder {fig=n7-fred-schauder width=0.95}
Left: a continuous map $f$ of a closed disc into itself, drawn as arrows from points $p$ to $f(p)$, and its fixed point. Right: the approximation in the proof of @thm:fred-schauder-fixed-point. The points $x_i$ form an $\varepsilon$-net of the set, and $P_\varepsilon(x)$ is an average of the $x_i$ within the distance $\varepsilon$ of $x$, so it lies in their convex hull.
:::

::: theorem thm:fred-schauder-fixed-point (Schauder's fixed point theorem) {lean="none: the proof needs the fixed point theorem of Brouwer, which Mathlib does not have"}
1. Let $C$ be a nonempty compact convex subset of a normed space $X$. Each continuous map $f \colon C \to C$ has a fixed point.
2. Let $D$ be a nonempty closed bounded convex subset of a Banach space $X$, and let $f \colon D \to D$ be continuous with $f(D)$ relatively compact. Then $f$ has a fixed point.
:::

This is the **Schauder fixed point theorem**.

::: proof
1. Let $\varepsilon > 0$. Since $C$ is compact, it has points $x_1, \dots, x_m \in C$ such that each $x \in C$ has $\lVert x - x_i \rVert < \varepsilon$ for some $i$. Put $\mu_i(x) = \max(0, \varepsilon - \lVert x - x_i \rVert)$. Each $\mu_i$ is continuous, and $\sum_i \mu_i(x) > 0$ for $x \in C$. Let
$$ P_\varepsilon(x) = \frac{\sum_i \mu_i(x) \, x_i}{\sum_i \mu_i(x)} . $$
$P_\varepsilon$ is continuous on $C$, with values in the convex hull $C_\varepsilon$ of $x_1, \dots, x_m$. $C_\varepsilon$ lies in $C$, and it is compact as the image of the standard simplex of $\mathbb{R}^m$ under a continuous map. Also $\lVert P_\varepsilon(x) - x \rVert < \varepsilon$, since $P_\varepsilon(x)$ is a convex combination of points $x_i$ with $\lVert x_i - x \rVert < \varepsilon$. By @lem:fred-brouwer-convex in the span of the $x_i$, the map $P_\varepsilon \circ f$ of $C_\varepsilon$ into itself has a fixed point $x_\varepsilon$. Then $\lVert f(x_\varepsilon) - x_\varepsilon \rVert = \lVert f(x_\varepsilon) - P_\varepsilon(f(x_\varepsilon)) \rVert < \varepsilon$. Take $\varepsilon = 1/k$. A subsequence of the $x_{1/k}$ converges to some $x \in C$, and $f(x) = x$ by continuity.
2. Let $C_0$ be the closure of the convex hull of $f(D)$. Since $D$ is closed and convex, $C_0 \subseteq D$, and $f(C_0) \subseteq f(D) \subseteq C_0$. The set $f(D)$ is totally bounded. Let $N$ be a finite $\varepsilon$-net of it. The convex hull of $N$ is compact, as in part 1, so it has a finite $\varepsilon$-net. Each convex combination $\sum_j t_j s_j$ of points of $f(D)$ lies within $\varepsilon$ of $\sum_j t_j n_j$, where $n_j \in N$ is within $\varepsilon$ of $s_j$. So that net is a $2 \varepsilon$-net of the convex hull of $f(D)$. Thus $C_0$ is closed and totally bounded, and compact by @cor:cpt-closed-totally-bounded. Apply part 1 to $f$ on $C_0$.
:::

## Two equations

N3 proved Peano's theorem with Euler polygons (@thm:asc-peano, and @exr:asc-peano-rn for systems). Schauder's theorem gives a second proof, with no approximate solutions.

::: corollary cor:fred-peano (Peano's theorem for systems) {lean="none: the proof needs the fixed point theorem of Schauder; Mathlib has only the theorem of Picard and Lindelöf, which needs a Lipschitz condition"}
Let $t_0 \in \mathbb{R}$, $u_0 \in \mathbb{R}^n$ and $a, r, b > 0$. Let $G$ be continuous on $R = [t_0, t_0 + a] \times \{ u : |u - u_0| \le r \}$, with $|G| \le b$ on $R$. Put $h = \min(a, r/b)$. Then the problem $u' = G(t, u)$, $u(t_0) = u_0$ has a solution on $J = [t_0, t_0 + h]$.
:::

::: proof
Let $D$ be the set of the continuous $u \colon J \to \mathbb{R}^n$ with $|u(t) - u_0| \le r$ for all $t$. It is a closed bounded convex subset of the Banach space $C(J, \mathbb{R}^n)$ with the supremum norm. For $u \in D$ put
$$ (\Phi u)(t) = u_0 + \int_{t_0}^t G(s, u(s)) \, ds . $$
Then $|(\Phi u)(t) - u_0| \le b h \le r$, so $\Phi(D) \subseteq D$. Also $|(\Phi u)(t) - (\Phi u)(t')| \le b |t - t'|$. So $\Phi(D)$ is bounded and equicontinuous, and relatively compact by @thm:asc-arzela-ascoli, applied to each coordinate. $G$ is uniformly continuous on the compact set $R$. So $u_k \to u$ uniformly gives $G(s, u_k(s)) \to G(s, u(s))$ uniformly, and $\Phi u_k \to \Phi u$. By @thm:fred-schauder-fixed-point, $\Phi u = u$ for some $u \in D$, and this $u$ solves the problem.
:::

The theorem gives existence only. The problem $u' = 2 \sqrt{|u|}$, $u(0) = 0$ has the solutions $u = 0$ and $u = t^2$, so the contraction principle, which gives exactly one solution, does not apply to it.

::: corollary cor:fred-nonlinear (A nonlinear integral equation) {lean="none: an application of the fixed point theorem of Schauder, which Mathlib does not have"}
Let $k$ be continuous on $[0, 1]^2$, and let $g \in C[0, 1]$, with real values. Then the equation
$$ u(x) = g(x) + \int_0^1 k(x, y) \sin u(y) \, dy $$
has a solution $u \in C[0, 1]$.
:::

::: proof
Let $\Phi u$ be the right side, and let $m = \max |k|$. Then $\lVert \Phi u \rVert_\infty \le \lVert g \rVert_\infty + m$ for each $u \in C[0, 1]$. So $\Phi$ maps the closed ball $D$ of radius $\lVert g \rVert_\infty + m$ into itself. Let $T$ be the integral operator of $k$ on $C[0, 1]$, compact by @thm:asc-integral-operator. Then $\Phi u = g + T(\sin \circ u)$, and $\sin \circ u$ lies in the closed unit ball. So $\Phi(D)$ is relatively compact. Since $|\sin s - \sin t| \le |s - t|$, the map $u \mapsto \sin \circ u$ is continuous, and so is $\Phi$. Apply @thm:fred-schauder-fixed-point.
:::

The kernel can be as large as we like. The contraction principle of N3 applies when $m < 1$. For $k = 3$ and $g = 0$, each solution is a constant $c$ with $c = 3 \sin c$. So there are three solutions: $c = 0$ and $c = \pm c^*$ with $c^* \approx 2.2789$. This keeps the promise of N3 Section 8.7: Brouwer's theorem extends to compact convex sets, and it solves differential equations whose right sides are continuous and not Lipschitz.

::: check chk:fred-fixed-point
1. On the closed unit ball of $\ell^2$, let $f(x) = (\sqrt{1 - \lVert x \rVert^2}, x_1, x_2, \ldots)$. Show that $f$ is continuous, maps the ball into itself and has no fixed point. Which hypothesis of @thm:fred-schauder-fixed-point fails?
2. Find a solution of $u' = 2 \sqrt{|u|}$, $u(0) = 0$ other than $0$ and $t^2$.
3. Find all solutions $u \in C[0, 1]$ of $u(x) = \int_0^1 \sin u(y) \, dy$.
:::
