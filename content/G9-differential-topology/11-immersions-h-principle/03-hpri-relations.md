---
title: Relations and formal solutions
---

Immersion is one condition on the first derivatives of a map. What can we say about other conditions of this kind? This section puts them into one language and shows that the step from formal to true solutions sometimes works and sometimes fails.

## A condition as a set of jets

A point of $J^1(M, N)$ is a triple $(x, y, L)$ with $x \in M$, $y \in N$ and a linear map $L \colon T_xM \to T_yN$ (@def:trnv-jet). A smooth map $f \colon M \to N$ gives the points $j^1f(x) = (x, f(x), df_x)$.

::: definition def:hpri-relation (Relations of first order) {lean="none: Mathlib has no manifold of jets, so it has no relations as sets of jets"}
A **partial differential relation** of first order for maps from $M$ to $N$ is a subset $\mathcal{R} \subseteq J^1(M, N)$. A *solution* of $\mathcal{R}$ is a smooth map $f$ with $j^1f(x) \in \mathcal{R}$ for all $x \in M$.

A *formal solution* of $\mathcal{R}$ is a pair $F = (f, A)$ of a smooth map $f \colon M \to N$ and a smooth bundle homomorphism $A \colon TM \to TN$ over $f$ with $(x, f(x), A_x) \in \mathcal{R}$ for all $x \in M$. We call $f$ the *base map* of $F$. The pair $F$ is *holonomic* at $x$ if $A_x = df_x$. A *homotopy of formal solutions* is a family $(f_t, A_t)$ of formal solutions that depends smoothly on $(x, t)$.
:::

A formal solution that is holonomic at each point is the same as a solution. The relation is *open* if $\mathcal{R}$ is an open subset of $J^1(M, N)$.

Some relations have names. For the relation of immersions $\mathcal{R}_{\mathrm{imm}}$ the map $L$ is injective, and its formal solutions are the formal immersions. For submersions $L$ is onto. For functions $f \colon M \to \mathbb{R}$ without critical points $L \neq 0$. These three relations are open. If $M$ and $N$ have [[riemannian-metric|Riemannian metrics]], the condition $|L(v)| < |v|$ for all $v \neq 0$ is open too, and its solutions are the *short* maps. The condition $|L(v)| = |v|$ is not open. Its solutions are the maps that preserve the length of each curve.

::: definition def:hpri-h-principle (The h-principle) {lean="none: Mathlib has no jets and no statement on homotopies of formal solutions"}
The relation $\mathcal{R}$ satisfies the **h-principle** if each formal solution of $\mathcal{R}$ can be joined to a holonomic one by a homotopy of formal solutions.

- It holds *near the base map* if for each formal solution $(f, A)$ and each continuous $\delta \colon M \to (0, \infty)$ the base maps $f_t$ of such a homotopy can be chosen with $|f_t(x) - f(x)| < \delta(x)$. Here $N$ is a submanifold of some $\mathbb{R}^K$ and closed as a subset.
- It holds *relative to closed sets* if the homotopy can be chosen constant near a closed set $C \subseteq M$, for each formal solution that is holonomic at all points of a neighbourhood of $C$.
- It holds *with parameters* if the following is true for each manifold $P$. Let $F_p$, $p \in P$, be a family of formal solutions that is smooth in $(p, x)$. Then there are homotopies $F_{p,t}$, smooth in $(p, x, t)$, from $F_{p,0} = F_p$ to holonomic $F_{p,1}$. In the relative form $C$ is a closed subset of $P \times M$.
:::

The letter h stands for homotopy. The principle reduces a question on derivatives to a question on continuous maps. For the parameters $P = \mathbb{R}$ it says when two solutions can be joined through solutions, as @sec:hpri-immersions shows.

## Two relations where it holds

::: example ex:hpri-line (Functions on the line with $f' \neq 0$)
A formal solution is a pair $(f, a)$ of smooth functions on $\mathbb{R}$, where $a$ has no zero. Put $g(x) = f(0) + \int_0^x a(s) \, ds$. Then $g' = a$, so $(g, a)$ is holonomic. The homotopy $\bigl( (1 - t) f + t g, \ a \bigr)$ joins $(f, a)$ to it. So the h-principle holds. The formula also works with parameters. But it does not hold near the base map. Take $f(x) = x^2$ and $a = 1$. Each solution is monotone, so no solution stays within the distance $1$ of $f$.
:::

::: example ex:hpri-circle-plane (Immersions of the circle in the plane)
A formal immersion of $S^1$ in $\mathbb{C}$ is a pair $(f, a)$ of smooth functions $S^1 \to \mathbb{C}$, where $a$ has no zero. Let $k$ be the degree of the loop $a/|a|$. Take a regular closed curve $c$ with $\operatorname{tn}(c) = k$ (@ex:hpri-turning). Write $a = |a| e^{i\alpha}$ and $c' = |c'| e^{iu}$ with angles that both grow by $2\pi k$ over a period. Then $(1 - t)\alpha + tu$ also grows by $2\pi k$. So
$$ f_t = (1 - t) f + t c, \qquad a_t = |a|^{1 - t} |c'|^t e^{i((1 - t)\alpha + tu)} $$
is a homotopy of formal immersions from $(f, a)$ to the holonomic $(c, c')$. The h-principle holds.

Two formal immersions $(f_0, a_0)$ and $(f_1, a_1)$ are homotopic exactly if the two degrees are equal, by the same formula and @lem:fgrp-degree-homotopy. So @thm:hpri-whitney-graustein says: two immersions of the circle in the plane are regularly homotopic if and only if their differentials are homotopic as formal immersions.
:::

## A relation where it fails

::: example ex:hpri-circle-functions (Functions on the circle with $f' \neq 0$)
Let $M = S^1$ and $N = \mathbb{R}$, with the relation $f' \neq 0$. The pair $(0, 1)$ of constant functions is a formal solution. But there is no solution, since a smooth function on the circle has a maximum, and there $f' = 0$. The h-principle fails.

The difference from @ex:hpri-circle-plane is in the set of the allowed derivatives. In the plane it is $\mathbb{C} \setminus \{0\}$. A loop in this set can have the mean $0$, and the derivative of a function on the circle must have the mean $0$. In the present example it is $\mathbb{R} \setminus \{0\}$. A loop in this set stays on one side of $0$, so its mean is not $0$. The next sections turn this remark into a theorem.
:::

::: pitfall pit:hpri-principle (The h-principle does not say that solutions exist)
It says that solutions exist if formal solutions exist. There may be no formal solution. An immersion of $S^2$ in $\mathbb{R}^2$ needs isomorphisms $T_xS^2 \to \mathbb{R}^2$ that depend smoothly on $x$, and such isomorphisms would make $TS^2$ trivial. It is not trivial (@thm:vbd-ts2-nontrivial).
:::

## Continuous formal solutions are enough

Homotopies often come from topology, and then they are only continuous. For open relations this does no harm.

::: lemma lem:hpri-smoothing (Smooth formal solutions) {lean="none: Mathlib has no jets and no approximation theorem for maps into a manifold"}
Let $\mathcal{R} \subseteq J^1(M, N)$ be open.

1. Let $(f, A)$ be a pair of a continuous map and a continuous bundle homomorphism with values in $\mathcal{R}$. Let it be smooth near a closed set $C \subseteq M$. Then it can be joined to a smooth formal solution through continuous pairs with values in $\mathcal{R}$. This homotopy can be chosen constant near $C$, and with $|f_t - f| < \delta$ for a given continuous $\delta \colon M \to (0, \infty)$.
2. If two formal solutions can be joined by a continuous homotopy with values in $\mathcal{R}$, then they can be joined by a homotopy of formal solutions as in @def:hpri-relation.
:::

::: proof
*Plan.* We write $A$ as a matrix, so that $(f, A)$ becomes a map into a manifold. We approximate this map and project the result back to maps between tangent spaces.

1. By @thm:msrd-whitney we may take $M \subseteq \mathbb{R}^k$ and $N \subseteq \mathbb{R}^K$ as submanifolds that are closed as subsets. Let $\pi_x$ be the orthogonal projection $\mathbb{R}^k \to T_xM$, and $\kappa_y$ the one of $\mathbb{R}^K$ onto $T_yN$. They depend smoothly on $x$ and $y$. Let $E$ be the space of the linear maps $\mathbb{R}^k \to \mathbb{R}^K$. The pair $(f, A)$ gives the continuous map
$$ \Psi \colon M \to N \times E, \qquad \Psi(x) = (f(x), A_x \circ \pi_x) , $$
which is smooth near $C$. For $(x, y, B) \in M \times N \times E$ let $r(x, y, B) = \bigl( x, y, \kappa_y \circ B|_{T_xM} \bigr) \in J^1(M, N)$. The map $r$ is smooth, and $r(x, \Psi(x)) = (x, f(x), A_x)$. So the open set $r^{-1}(\mathcal{R})$ contains the graph of $\Psi$. Each point of $M$ has a neighbourhood $V_i$ and a number $c_i > 0$ such that $(x, z) \in r^{-1}(\mathcal{R})$ if $x \in V_i$ and $|z - \Psi(x)| < c_i$. We can also take $c_i \leq \delta$ on $V_i$. By @lem:trnv-small-function there is a continuous $\eta \colon M \to (0, \infty)$ with $\eta \leq \delta$ such that $(x, z) \in r^{-1}(\mathcal{R})$ for all $z \in N \times E$ with $|z - \Psi(x)| < \eta(x)$. Now apply @thm:trnv-whitney-approximation to $\Psi$, with the function $\eta$ and the closed set $C$. It gives a homotopy $\Psi_t$ from $\Psi$ to a smooth map, constant near $C$. The jets $r(x, \Psi_t(x))$ lie in $\mathcal{R}$, and they are the homotopy that we want.

2. Let $(f_t, A_t)$ be the continuous homotopy. As in @cor:trnv-smooth-homotopy we make it constant for $t \leq 1/3$ and for $t \geq 2/3$, and we extend it to all $t \in \mathbb{R}$. Consider the manifold $M \times \mathbb{R}$ and the relation $\mathcal{R}'$ of all $((x, t), y, L)$ with $(x, y, L|_{T_xM}) \in \mathcal{R}$. It is open. The maps $f_t(x)$, together with $A_t$ on $T_xM$ and $0$ on the direction of $t$, have values in $\mathcal{R}'$. They are smooth near the closed set where $t \leq 0$ or $t \geq 1$. Part 1 gives a smooth pair with values in $\mathcal{R}'$ and with the same ends. Its restrictions to $T_xM$ are the homotopy that we want.
:::

::: check chk:hpri-relations
1. Write the relation "$f \colon \mathbb{R}^2 \to \mathbb{R}$ is increasing in the first variable" as a set of jets. Is it open? Does the h-principle hold?
2. Give a formal solution of the relation of submersions $S^2 \to \mathbb{R}$, or explain why there is none.
3. Which step of part 1 of @lem:hpri-smoothing fails for the relation $|L(v)| = |v|$?
:::
