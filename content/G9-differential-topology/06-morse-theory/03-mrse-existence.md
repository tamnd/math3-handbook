---
title: There are many Morse functions
---

The lying ring is an exception. This section shows that a small linear change makes each function a Morse function. Then it separates the critical values, and it treats manifolds with a boundary.

## Linear changes

::: theorem thm:mrse-existence (Almost every linear change gives a Morse function) {lean="none: Mathlib has no Morse functions"}
Let $M \subseteq \mathbb{R}^N$ be a submanifold without boundary, compact or not, and let $f \colon M \to \mathbb{R}$ be smooth. For $\mathbf{a} \in \mathbb{R}^N$ let $l_{\mathbf{a}}(\mathbf{x}) = \mathbf{a} \cdot \mathbf{x}$. The set of all $\mathbf{a}$ for which $f + l_{\mathbf{a}}|_M$ is not a Morse function has measure zero in $\mathbb{R}^N$.
:::

::: proof
Let $n = \dim M$. For $n = 0$ each function is a Morse function. Let $n \geq 1$ and $p \in M$. The differentials $dx_1, \dots, dx_N$ span the dual space of $T_pM$, so $n$ of them are a basis of it. By the inverse function theorem these $n$ coordinates of $\mathbb{R}^N$ give a chart of $M$ on a neighbourhood $U$ of $p$. Countably many such sets $U$ cover $M$, since $M$ is second countable. So it is enough to show that the set $S$ of all $\mathbf{a}$ for which $f + l_{\mathbf{a}}$ has a degenerate critical point in $U$ has measure zero.

After a permutation let $x_1, \dots, x_n$ be the chart on $U$, with the open image $\Omega \subseteq \mathbb{R}^n$. On $U$ we regard $f$ and $x_{n+1}, \dots, x_N$ as functions of $\mathbf{u} = (x_1, \dots, x_n) \in \Omega$. Write $\mathbf{a} = (\mathbf{b}, \mathbf{c})$ with $\mathbf{b} \in \mathbb{R}^n$ and $\mathbf{c} \in \mathbb{R}^{N-n}$. Fix $\mathbf{c}$ and let $g = f + c_1 x_{n+1} + \dots + c_{N-n} x_N$. Then
$$ f + l_{\mathbf{a}} = g(\mathbf{u}) + \mathbf{b} \cdot \mathbf{u} . $$
A point $\mathbf{u}$ is critical exactly if $\nabla g(\mathbf{u}) = -\mathbf{b}$. The Hessian matrix there is the derivative of the map $\nabla g \colon \Omega \to \mathbb{R}^n$. So a degenerate critical point exists exactly if $-\mathbf{b}$ is a critical value of $\nabla g$. By Sard's theorem (@thm:msrd-morse-sard) the set of these $\mathbf{b}$ has measure zero.

So each slice of $S$ for a fixed $\mathbf{c}$ has measure zero. The set $S$ is the image under the projection to $\mathbb{R}^N$ of the set of all $(\mathbf{u}, \mathbf{a}) \in \Omega \times \mathbb{R}^N$ where the gradient of $f + l_{\mathbf{a}}$ and the determinant of its Hessian matrix vanish. This set is closed in $\Omega \times \mathbb{R}^N$, so it is a countable union of compact sets. Hence $S$ is one too, and @lem:msrd-slices shows that $S$ has measure zero. For $N = n$ there is no $\mathbf{c}$, and Sard's theorem is enough.
:::

For $f = 0$ the theorem says that the height is a Morse function for almost every direction in which we call a point high. For the ring of @ex:mrse-torus only two directions fail, the two along its axis.

*How near is $f + l_{\mathbf{a}}$ to $f$?* On a compact subset of $M$ all derivatives of $l_{\mathbf{a}}$ up to a given order tend to $0$ with $\mathbf{a}$. So on a compact $M$ there are Morse functions near $f$ in each distance $d_r$ of Chapter 2. By @cor:trnv-generic each function that is $C^2$-near to a Morse function on a compact $M$ is a Morse function too. On a noncompact $M$ the function $l_{\mathbf{a}}$ can be unbounded, and we have the approximation on compact subsets only.

::: figure fig:mrse-tilt {fig=g9-mrse-tilt width=0.95}
Level curves of the height on the torus, in the coordinates $u$ and $v$ of @eq:mrse-torus. (a) The lying ring has two circles of critical points. (b) After a tilt with $\sin\alpha = 0.15$ and $r/R = 0.4$ there are four critical points, with the indices as shown.
:::

::: corollary cor:mrse-proper (Squared distances) {lean="none: Mathlib has no Morse functions"}
Let $M \subseteq \mathbb{R}^N$ be a submanifold without boundary that is a closed subset. For almost every $\mathbf{p} \in \mathbb{R}^N$ the function $L_{\mathbf{p}}(\mathbf{x}) = |\mathbf{x} - \mathbf{p}|^2$ on $M$ is a proper Morse function with values in $[0, \infty)$. In particular each manifold without boundary has a proper Morse function that is bounded below.
:::

::: proof
We have $L_{\mathbf{p}} = |\mathbf{x}|^2 + l_{\mathbf{a}}(\mathbf{x}) + |\mathbf{p}|^2$ with $\mathbf{a} = -2\mathbf{p}$. By @thm:mrse-existence for $f = |\mathbf{x}|^2$ it is a Morse function for almost every $\mathbf{p}$. The set $L_{\mathbf{p}} \leq c$ in $M$ is closed and bounded in $\mathbb{R}^N$, so it is compact. By @thm:msrd-whitney each manifold without boundary is diffeomorphic to such an $M$.
:::

## Different critical values

::: lemma lem:mrse-distinct (Moving critical values) {lean="none: Mathlib has no Morse functions"}
Let $f$ be a Morse function with finitely many critical points $p_1, \dots, p_k$, let $U_i$ be a neighbourhood of $p_i$, and let $\varepsilon > 0$. There is a Morse function $g$ with $|f - g| < \varepsilon$ that has the same critical points with the same indices, such that $g(p_1), \dots, g(p_k)$ are all different. Moreover $g = f$ outside $U_1 \cup \dots \cup U_k$, and $g - f$ is constant near each $p_i$.
:::

::: proof
We change the value at one critical point $p = p_i$ and leave the others. In a chart at $p$ take balls $B_1 \subset B_2$ around $p$, with $\overline{B_2}$ compact, contained in $U_i$ and without other critical points. Let $\beta$ be a smooth function with values in $[0, 1]$ that is $1$ on a neighbourhood of $\overline{B_1}$ and $0$ outside a compact subset of $B_2$. On the compact set $\overline{B_2} \setminus B_1$ the length of $df$ in the chart is at least some $m > 0$, and the length of $d\beta$ is at most some $K$. Take $c$ with $|c| < \varepsilon/k$ and $|c| K < m$. The function $f + c\beta$ has no critical point in $\overline{B_2} \setminus B_1$. In $B_1$ it differs from $f$ by a constant, so there $p$ is its only critical point, with the same Hessian. Its value at $p$ is $f(p) + c$, and we can choose $c$ such that this value differs from the finitely many other critical values. Do this for $p_1, \dots, p_k$ one after another.
:::

## Manifolds with boundary

Chapter 7 cuts a manifold with boundary into pieces. For this it needs a function that is constant on each part of the boundary.

::: corollary cor:mrse-cobordism (A Morse function between two boundaries) {lean="none: Mathlib has no Morse functions and no collar of a boundary"}
Let $X$ be a compact manifold with $\partial X = V \sqcup V'$, where $V$ and $V'$ are open and closed in $\partial X$ and may be empty. There is a Morse function $f \colon X \to [0, 1]$ with $f^{-1}(0) = V$ and $f^{-1}(1) = V'$, without critical points on a neighbourhood of $\partial X$. It has finitely many critical points, and their values are all different.
:::

::: proof
*A function with the correct boundary values.* Let $\kappa \colon \partial X \times [0, 1) \to X$ be a collar (@thm:tubn-collar). The sets $O = \kappa(V \times [0, 1))$, $O' = \kappa(V' \times [0, 1))$ and $X \setminus \partial X$ are open and cover $X$. Let $(\psi, \psi', \psi_0)$ be a subordinate partition of unity. With the collar coordinate $s$ let
$$ g = \psi \, s + \psi' \, (1 - s) + \tfrac12 \psi_0 . $$
The supports of $\psi_0$ and of $\psi'$ do not meet the compact set $V$, so $\psi = 1$ near $V$. In the same way $\psi' = 1$ near $V'$. So there is a $\delta \in (0, 1)$ with $g = s$ on $\kappa(V \times [0, \delta])$ and $g = 1 - s$ on $\kappa(V' \times [0, \delta])$. Outside $\partial X$ the value of $g$ is a mean of numbers in $(0, 1)$, so it lies in $(0, 1)$.

*Nondegenerate critical points.* By @thm:msrd-whitney we may regard $X \setminus \partial X$ as a submanifold of some $\mathbb{R}^N$. For $0 < t \leq \delta$ let $K_t = X \setminus \kappa(\partial X \times [0, t))$, a compact subset of $X \setminus \partial X$. Let $\beta$ be a smooth function on $X$ with values in $[0, 1]$ that is $1$ on $K_{\delta/2}$ and $0$ outside $K_{\delta/4}$. Put $f = g + \beta l_{\mathbf{a}}$.

- On $\kappa(\partial X \times [0, \delta/4))$ we have $f = g$, and $dg \neq 0$.
- On the compact set $\kappa(\partial X \times [\delta/4, \delta/2])$ the length of $dg$ in some Riemannian metric has a positive lower bound. For small $\mathbf{a}$ the length of $d(\beta l_{\mathbf{a}})$ is smaller. So $df \neq 0$ there.
- On $K_{\delta/2}$ we have $f = g + l_{\mathbf{a}}$. By @thm:mrse-existence its critical points are nondegenerate for almost every $\mathbf{a}$.

On the compact set $K_{\delta/4}$ the values of $g$ have a positive distance from $0$ and $1$, and for small $\mathbf{a}$ the same holds for $f$. So a small $\mathbf{a}$ outside a set of measure zero gives all properties but the last one. The critical points are isolated and lie in the compact set $K_{\delta/2}$, so they are finite in number. Now @lem:mrse-distinct, with small $\varepsilon$ and with neighbourhoods $U_i$ inside $X \setminus \partial X$, separates the values.
:::

For $\partial X = \emptyset$ the corollary gives a Morse function on a closed manifold with different critical values. If $X \neq \emptyset$ and $V = \emptyset$, then $f$ has a minimum in the interior, a critical point of index $0$. If $V$ and $V'$ are not empty, there can be functions without any critical point, for example on $V \times [0, 1]$. The next section shows that this is the only example.

::: check chk:mrse-existence
1. Let $M$ be the parabola $y = x^2$ in the plane. For which directions $(a, b)$ is $ax + by$ a Morse function on $M$?
2. On the sphere $S^2 \subset \mathbb{R}^3$, which linear functions are not Morse functions? Compare with the ring.
3. Why does the proof of @cor:mrse-cobordism use $\beta$, and not $g + l_{\mathbf{a}}$ on all of $X$?
:::
