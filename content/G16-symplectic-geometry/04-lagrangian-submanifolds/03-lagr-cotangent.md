---
title: In a cotangent bundle
---

Let $Q$ be a manifold of dimension $n$, and let $\pi \colon T^*Q \to Q$ be its [[cotangent-bundle|cotangent bundle]]. We write a point of it as $(q, p)$ with $q \in Q$ and $p \in T_q^*Q$. The tautological one-form is $\lambda_{(q, p)}(v) = p(d\pi v)$, and in coordinates it is $\sum_i p_i\,dq_i$. The symplectic form is $\omega = -d\lambda$, by @thm:dfm-symplectic-canonical.

Two kinds of Lagrangian submanifolds are visible at once. A fiber $T_q^*Q$ is one, because $d\pi$ is zero on its tangent vectors, so $\lambda$ is zero on it. The zero section $\{ p = 0 \}$ is one, because $\lambda$ is zero at its points. It is a copy of $Q$, and we often write $Q$ for it.

## Closed forms

A $1$-form $\alpha$ on $Q$ chooses a point $\alpha_q \in T_q^*Q$ for each $q$. So it is a map $s_\alpha \colon Q \to T^*Q$, $s_\alpha(q) = (q, \alpha_q)$. Its image $\Gamma_\alpha$ is the graph of $\alpha$.

::: proposition prop:lagr-tautological (Why the form is called tautological) {lean="none: Mathlib has no differential forms on cotangent bundles of manifolds"}
For each $1$-form $\alpha$ on $Q$ we have $s_\alpha^*\lambda = \alpha$.
:::

::: proof
Let $u \in T_qQ$. Since $\pi \circ s_\alpha$ is the identity of $Q$,
$$ (s_\alpha^*\lambda)_q(u) = \lambda_{(q, \alpha_q)}(ds_\alpha u) = \alpha_q\bigl( d\pi\,ds_\alpha u \bigr) = \alpha_q(u) . $$
:::

::: proposition prop:lagr-graph (Graphs of forms) {lean="none: Mathlib has no differential forms on cotangent bundles of manifolds"}
The graph $\Gamma_\alpha$ is a Lagrangian submanifold of $T^*Q$ exactly if $d\alpha = 0$.
:::

::: proof
The map $s_\alpha$ is a smooth embedding, because $\pi$ is a smooth left inverse of it. So $\Gamma_\alpha$ is an embedded submanifold of dimension $n$. By @thm:dfm-pullback-d and @prop:lagr-tautological,
$$ s_\alpha^*\omega = -d(s_\alpha^*\lambda) = -d\alpha . $$ {#eq:lagr-graph}
The left side is zero exactly if $\omega$ is zero on the tangent spaces of $\Gamma_\alpha$.
:::

So a closed $1$-form *is* a Lagrangian submanifold, namely one that meets each fiber in one point, and there the two tangent spaces have only $0$ in common. A zero of $\alpha$ is a point where the graph meets the zero section. If $\alpha = dS$ is exact, these points are the critical points of $S$.

::: example ex:lagr-gradient (The graph of an exact form)
On $\mathbb{R}^2$ let $S = q_1^2q_2$. Then $dS = 2q_1q_2\,dq_1 + q_1^2\,dq_2$, and the graph is the surface
$$ p_1 = 2q_1q_2 , \quad p_2 = q_1^2 . $$
At $q = (1, 2)$ the tangent vectors are $(1, 0, 4, 2)$ and $(0, 1, 2, 0)$ in the order $(q_1, q_2, p_1, p_2)$. The form $\omega_0$ gives $(1 \cdot 2 - 4 \cdot 0) + (0 \cdot 0 - 2 \cdot 1) = 0$. The two planes $(q_1, p_1)$ and $(q_2, p_2)$ contribute $2$ and $-2$. For $\alpha = q_2\,dq_1$, which is not closed, the vectors are $(1, 0, 0, 0)$ and $(0, 1, 1, 0)$, and the value is $1$.
:::

The [[hamilton-jacobi-equation|Hamilton-Jacobi equation]] $H(q, dS_q) = E$ of @sec:hjac-equation says in this language that the Lagrangian submanifold $\Gamma_{dS}$ lies in the level $\{ H = E \}$.

A form also moves points. Let $T_\alpha(q, p) = (q, p + \alpha_q)$. Then $T_\alpha^*\lambda = \lambda + \pi^*\alpha$, so $T_\alpha$ is a symplectomorphism exactly if $\alpha$ is closed. It takes the zero section to $\Gamma_\alpha$. For $\alpha = dS$ it is the flow of $H = -S \circ \pi$ at the time $1$, since $q' = 0$ and $p' = dS_q$. The [[cotangent-lift|cotangent lift]] $\hat h$ of a diffeomorphism $h$ of $Q$ is another symplectomorphism. It even keeps $\lambda$, by @prop:cano-cotangent-lift, and it maps the zero section and the set of the fibers to themselves.

## Conormal bundles

A graph comes from a form. The next examples come from submanifolds of $Q$ of any dimension.

::: definition def:lagr-conormal (Conormal bundle) {lean="none: Mathlib has no conormal bundles of submanifolds"}
Let $K \subseteq Q$ be an embedded submanifold. Its **conormal bundle** is
$$ N^*K = \{ (q, p) \in T^*Q : q \in K, \; p(u) = 0 \text{ for all } u \in T_qK \} . $$ {#eq:lagr-conormal}
:::

::: proposition prop:lagr-conormal (Conormal bundles are Lagrangian) {lean="none: Mathlib has no conormal bundles of submanifolds"}
$N^*K$ is an embedded submanifold of dimension $n$, and $\lambda$ is zero on it. So it is a Lagrangian submanifold of $T^*Q$.
:::

::: proof
Let $k = \dim K$. By @thm:sie-slice-chart, each point of $K$ has a chart $(q_1, \dots, q_n)$ of $Q$ around it in which $K$ is the set $q_{k+1} = \dots = q_n = 0$. There $T_qK$ is spanned by $\partial_{q_1}, \dots, \partial_{q_k}$. In the canonical coordinates of $T^*Q$ over this chart, $N^*K$ is the set
$$ q_{k+1} = \dots = q_n = 0 , \quad p_1 = \dots = p_k = 0 . $$
This is a coordinate subspace of dimension $k + (n - k) = n$, so $N^*K$ is an embedded submanifold. A tangent vector $v$ of $N^*K$ at $(q, p)$ has $d\pi v \in T_qK$. Hence $\lambda(v) = p(d\pi v) = 0$, and $\omega = -d\lambda$ is zero on $N^*K$.
:::

The conormal bundle of a point is the fiber over it, and the conormal bundle of $Q$ is the zero section. The other submanifolds $K$ lie between these two extremes. If we move $K$ by a diffeomorphism $h$ of $Q$, then $N^*K$ moves by the lift, $\hat h(N^*K) = N^*h(K)$.

::: example ex:lagr-circle-conormal (A circle in the plane)
Let $K_r \subset \mathbb{R}^2$ be the circle of radius $r$. In complex notation $N^*K_r$ consists of the pairs $q = re^{i\theta}$ and $p = se^{i\theta}$ with $s \in \mathbb{R}$. It is a cylinder with the coordinates $(\theta, s)$. On it
$$ \lambda = \operatorname{Re}(\bar p\,dq) = \operatorname{Re}\bigl( se^{-i\theta} \cdot ire^{i\theta} \bigr)\,d\theta = 0 . $$
For $p \ne 0$ let $H = |p|$. Its flow is $q' = p/|p|$, $p' = 0$. It moves $(q, p)$ to $(q + tp/|p|, p)$. So the part $s > 0$ of $N^*K_r$ goes to the part $s > 0$ of $N^*K_{r+t}$, and the part $s < 0$ goes to $N^*K_{r-t}$ for $t < r$. This is how a wave front moves in a homogeneous medium: outward and inward with the speed $1$. At $t = r$ the inner front shrinks to a point. The Lagrangian submanifold does not notice it. The part $s < 0$ goes to the set of all $(0, p)$ with $p \ne 0$, which lies in the conormal bundle of the point $0$.
:::

@fig:lagr-conormal shows conormal directions and the moving front.

::: figure fig:lagr-conormal {fig=g16-lagr-conormal width=0.95}
Conormal directions along a curve in the plane, with covectors drawn as arrows. (a) An ellipse $K$. At each point the covectors that are zero on the tangent line form a line. Together these lines are the surface $N^*K$ in $\mathbb{R}^4$. (b) The flow of $H = |p|$ on the conormal bundle of the circle of radius $1$, for the time $t = \frac12$. The covectors that point outward go to the circle of radius $\frac32$, and those that point inward go to the circle of radius $\frac12$.
:::

::: check chk:lagr-cotangent
1. For which constants $a$ and $b$ is the graph of $\alpha = q_2\,dq_1 + aq_1\,dq_2 + b\,dq_1$ on $\mathbb{R}^2$ Lagrangian? Find $S$.
2. Where does the graph of $dS$ for $S = q_1^2q_2$ meet the zero section?
3. Describe $N^*K$ for a line $K$ in $\mathbb{R}^3$. Which dimension do the fibers of $N^*K \to K$ have?
4. Is the graph of a closed form that is not zero ever a conormal bundle?
:::
