---
title: Conjugate points and shortest curves
---

From here on $\gamma \colon [0, b] \to M$ is a geodesic of unit speed from $p = \gamma(0)$. A Jacobi field is the solution of a differential equation. We show that it is also the solution of a minimum problem, as long as there is no conjugate point.

## The index lemma

::: lemma lem:svar-index-lemma (Index lemma)
Suppose that no point $\gamma(t)$ with $0 < t \le b$ is conjugate to $p$ along $\gamma$. Let $V$ be a piecewise smooth field along $\gamma$ with $V \perp \gamma'$, and let $J$ be the Jacobi field with $J(0) = V(0)$ and $J(b) = V(b)$. Then
$$ I(J, J) \le I(V, V) , $$ {#eq:svar-index-lemma}
with equality only for $V = J$. In particular $I(V, V) > 0$ for each $V \ne 0$ in $\mathcal{V}$.
:::

::: proof
*Plan: compare $V$ with the Jacobi fields that start at $0$, by the method of variation of constants. The integrand becomes a square plus a derivative.*

The field $J$ exists and is unique by @exr:jac-boundary-values. By @eq:jac-tangential $\langle J, \gamma' \rangle$ is linear in $t$ and $0$ at both ends, so $J \perp \gamma'$.

*The case $V(0) = 0$.* In a parallel orthonormal frame $E_1, \dots, E_{n-1}$ of the space orthogonal to $\gamma'$, $V = \sum_a v_a E_a$ with a vector function $v$. Let $r$ be the matrix of $R_\gamma$ and $A$ the matrix of @eq:jac-matrix, so that $A'' + rA = 0$, $A(0) = 0$ and $A'(0) = 1$. There is no conjugate point, so $A(t)$ is invertible for $0 < t \le b$, and we may write
$$ v = Aw , \qquad w = A^{-1} v . $$ {#eq:svar-constants}
The function $w$ is piecewise smooth on $(0, b]$. It is smooth also at $0$: near $0$ both $A$ and $v$ are smooth and vanish at $0$, so $A(t) = tB(t)$ and $v(t) = tv_1(t)$ with smooth $B$ and $v_1$, and $B(0) = A'(0) = 1$. So $w = B^{-1} v_1$ near $0$.

We have $v' = A'w + Aw'$. By @eq:jac-lagrange $\langle Aw, A'w' \rangle = \langle A'^{\mathsf{T}} A w, w' \rangle = \langle A^{\mathsf{T}} A' w, w' \rangle = \langle A'w, Aw' \rangle$. Hence
$$ \langle Aw, A'w \rangle' = |A'w|^2 + 2 \langle A'w, Aw' \rangle - \langle rAw, Aw \rangle , $$ {#eq:svar-derivative}
$$ |v'|^2 - \langle rv, v \rangle = |Aw'|^2 + \langle Aw, A'w \rangle' . $$ {#eq:svar-square}
The function $\langle Aw, A'w \rangle$ is continuous and is $0$ at $t = 0$. So
$$ I(V, V) = \int_0^b |Aw'|^2 \, dt + \langle v(b), A'(b) w(b) \rangle . $$ {#eq:svar-index-square}
The field $J$ has the constant function $w(b)$ in place of $w$, since $Aw(b)$ gives a Jacobi field with the right values at $0$ and $b$. So $I(V, V) - I(J, J) = \int_0^b |Aw'|^2 \, dt \ge 0$. If this is $0$, then $w' = 0$, so $w = w(b)$ and $V = J$. For $V(b) = 0$ we have $J = 0$, and the last claim follows.

*The general case.* The field $W = V - J$ is in $\mathcal{V}$. By @eq:svar-parts $I(J, W) = 0$, so $I(V, V) = I(J, J) + I(W, W)$. By the first case $I(W, W) \ge 0$, with equality only for $W = 0$.
:::

The proof has the pattern of @lem:jac-wronskian: the symmetry of $A'^{\mathsf{T}} A$ is what makes the mixed terms a derivative. Chapters 8 and 9 use the lemma for fields with $V(0) = 0$.

## Before the first conjugate point

::: proposition prop:svar-near (Shortest among near curves)
Suppose that no $\gamma(t)$ with $0 < t \le b$ is conjugate to $p$ along $\gamma$. Then there is an $\varepsilon > 0$ such that $L(c) \ge b$ for each piecewise smooth curve $c \colon [0, b] \to M$ from $\gamma(0)$ to $\gamma(b)$ with $d(c(t), \gamma(t)) < \varepsilon$ for all $t$.
:::

::: proof
*Plan: lift the near curves to the tangent space, and use the lemma of Gauss there.* Let $\xi = \gamma'(0)$, and let $\Phi(t, u) = (t, \exp_p u)$ for $u$ in the domain of $\exp_p$. By @thm:jac-conjugate-critical the derivative of $\exp_p$ is invertible at each $t\xi$ with $0 \le t \le b$. So $\Phi$ is a local diffeomorphism at each point of the compact set $C = \{(t, t\xi) : 0 \le t \le b\}$, and it is injective on $C$.

Then $\Phi$ is injective on an open set that contains $C$. If not, there are points $x_k \ne y_k$ with $\Phi(x_k) = \Phi(y_k)$ whose distances from $C$ go to $0$. For a subsequence $x_k \to x \in C$ and $y_k \to y \in C$. So $\Phi(x) = \Phi(y)$ and $x = y$. But $\Phi$ is injective near $x$, a contradiction. So $\Phi$ maps an open set $U \supset C$ diffeomorphically onto an open set $W$. The set $W$ contains the compact set of the points $(t, \gamma(t))$. So for some $\varepsilon > 0$ it contains all $(t, q)$ with $0 \le t \le b$ and $d(q, \gamma(t)) < \varepsilon$.

For a curve $c$ as in the claim let $(t, u(t)) = \Phi^{-1}(t, c(t))$. Then $u$ is a piecewise smooth curve in $T_pM$ with $c = \exp_p \circ \, u$, $u(0) = 0$ and $u(b) = b\xi$. Where $u \ne 0$, the lemma of Gauss gives $|c'| \ge \big| |u|' \big|$, as in the proof of @thm:rgeo-locally-shortest. After the last zero of $u$ the function $|u|$ grows from $0$ to $b$, so $L(c) \ge b$.
:::

"Near" is needed. On the cylinder $S^1 \times \mathbb{R}$ no geodesic has a conjugate point. But a circle that goes more than half around is longer than the way on the other side.

## After the first conjugate point

::: theorem thm:svar-jacobi (Jacobi)
Let $\gamma(t_0)$ be conjugate to $\gamma(0)$ along $\gamma$, with $0 < t_0 < b$. Then for each $\varepsilon > 0$ there is a curve $c$ from $\gamma(0)$ to $\gamma(b)$ that is shorter than $\gamma$ and satisfies $d(c(t), \gamma(t)) < \varepsilon$ for all $t$. In particular $d(\gamma(0), \gamma(b)) < b$.
:::

::: proof
*Plan: a field that follows a Jacobi field up to $t_0$ and is $0$ afterwards has $I = 0$ and a corner. We gain by cutting the corner.*

Let $J \ne 0$ be a Jacobi field with $J(0) = 0$ and $J(t_0) = 0$. It is orthogonal to $\gamma'$, and $J'(t_0) \ne 0$, since $J \ne 0$. Let $V = J$ on $[0, t_0]$ and $V = 0$ on $[t_0, b]$. Then $V \in \mathcal{V}$, and its only jump is $\Delta V'(t_0) = -J'(t_0)$. By @eq:svar-parts
$$ I(V, W) = \langle J'(t_0), W(t_0) \rangle \qquad \text{for } W \in \mathcal{V} , $$ {#eq:svar-corner}
and so $I(V, V) = 0$. Choose a $W \in \mathcal{V}$ with $W(t_0) = -J'(t_0)$. For $\eta > 0$
$$ I(V + \eta W, V + \eta W) = -2\eta \, |J'(t_0)|^2 + \eta^2 I(W, W) , $$ {#eq:svar-gain}
which is negative for small $\eta$. By @cor:svar-minimum the curves $\exp(s(V + \eta W))$ are shorter than $\gamma$ for small $s \ne 0$. For $s \to 0$ they go to $\gamma$ uniformly in $t$.
:::

On the sphere the argument is visible (@fig:svar-corner). All half great circles from $p$ to $-p$ have the same length. Go to $-p$ along another half circle, and then on along $\gamma$. This broken curve is as long as $\gamma$. Its corner at $-p$ can be cut, which makes it shorter.

::: figure fig:svar-corner {fig=g8-svar-corner width=1.0}
(a) The geodesic $\gamma$ of length $4$ on $S^2$ passes the conjugate point $-p$. The dashed curve goes to $-p$ along another half circle, at the angle $0.5$ from $\gamma$, and has the length $4$ too. The short cut near the corner makes it shorter. (b) The corner in the plane of the coordinates along $\gamma$ and across it, with the length of the three parts.
:::

At the conjugate point itself, for $b = t_0$, nothing is decided. A half great circle on $S^2$ is still a shortest curve. But take a surface and a direction $\alpha$ where the distance $\rho(\alpha)$ to the first conjugate point $c(\alpha)$ has $\rho'(\alpha) \ne 0$. By @eq:jac-envelope a neighbouring geodesic, followed by a part of the conjugate locus, leads to $c(\alpha)$ and has the same length $\rho(\alpha)$. The conjugate locus is not a geodesic there: otherwise all geodesics that touch it would be the same. So this curve can be made shorter, and $\gamma_\alpha$ is not shortest among near curves up to its first conjugate point.

::: check chk:svar-jacobi
1. In the index lemma for $\mathbb{R}^n$, $A(t) = t$. What is $w$ for $V(t) = t^2 E$ on $[0, 1]$, and what are $I(V, V)$ and $I(J, J)$?
2. A geodesic of unit speed in $\mathbb{C}P^2$ has the length $1.6$. Is it a shortest curve?
3. A complete manifold has $K \le 0$. Can a geodesic in it fail to be shortest between its ends? Can it fail to be shortest among near curves?
:::
