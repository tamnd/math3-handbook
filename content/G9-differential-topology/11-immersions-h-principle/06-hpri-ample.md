---
title: The theorem for ample relations
---

Corrugation repairs the derivative in one direction. This section applies it to one coordinate after another, and then to one chart after another. The result is a theorem on all relations that give the loops enough room.

## Ample relations

::: definition def:hpri-ample (Ample relation) {lean="none: Mathlib has no jets and no ample relations; the Lean project on the sphere eversion defines them outside of Mathlib"}
Let $\mathcal{R} \subseteq J^1(M, N)$. Let $x \in M$ and $y \in N$, let $L \colon T_xM \to T_yN$ be linear, let $H \subset T_xM$ be a hyperplane, and let $v \in T_xM$ be a vector outside $H$. The *slice* $\mathcal{R}(L, H, v)$ is the set of all $w \in T_yN$ for which the linear map $L'$ with $L'|_H = L|_H$ and $L'(v) = w$ satisfies $(x, y, L') \in \mathcal{R}$.

The relation $\mathcal{R}$ is an **ample relation** if for all these data the convex hull of each component of $\mathcal{R}(L, H, v)$ is all of $T_yN$. An empty slice has no component, so it is allowed.
:::

The slice depends on $L|_H$ only. The choice of $v$ does not matter. Another vector outside $H$ is $v' = av + z$ with $a \neq 0$ and $z \in H$, and $L'(v') = a L'(v) + L(z)$. So the slice for $v'$ is the image of the slice for $v$ under the affine bijection $w \mapsto aw + L(z)$. This map sends components to components and convex hulls to convex hulls.

::: example ex:hpri-slices (Three slices)
@fig:hpri-ample shows three slices.

- Immersions of a curve in the plane, $m = 1$ and $n = 2$. Here $H = \{0\}$, and the slice is $\mathbb{R}^2 \setminus \{\mathbf{0}\}$. It is connected, and its hull is the plane.
- Immersions of a surface in space, $m = 2$ and $n = 3$. If $L$ is injective on the line $H$, the slice is the complement of the line $L(H)$ in $\mathbb{R}^3$. It is connected, and its hull is $\mathbb{R}^3$.
- Immersions of a surface in the plane, $m = n = 2$. The slice is the complement of a line in $\mathbb{R}^2$. It has two components, and each is a half plane and its own hull. So this relation is not ample.

For functions on the circle with $f' \neq 0$ the slice is $\mathbb{R} \setminus \{0\}$, which has two half lines as components. This relation is not ample either.
:::

::: figure fig:hpri-ample {fig=g9-hpri-ample width=1.0}
Three slices of the relation of immersions. (a) For a curve in the plane the slice is the plane without a point: ample. (b) For a surface in space it is the space without a line: ample. (c) For a surface in the plane it is the plane without a line. The two half planes are convex, so the relation is not ample.
:::

## The theorem

::: theorem thm:hpri-ample (The h-principle for open ample relations) {lean="none: Mathlib does not have it; the Lean project on the sphere eversion proves it outside of Mathlib"}
Let $P$, $M$ and $N$ be manifolds without boundary, compact or not, where $N$ is a submanifold of some $\mathbb{R}^K$ and closed as a subset. Let $\mathcal{R} \subseteq J^1(M, N)$ be open and ample. Let $F_p = (f_p, A_p)$, $p \in P$, be a family of formal solutions of $\mathcal{R}$ that is smooth in $(p, x)$. Let $C \subseteq P \times M$ be closed, and let $F_p$ be holonomic at $x$ for all $(p, x)$ in a neighbourhood of $C$. Let $\delta \colon P \times M \to (0, \infty)$ be continuous.

Then there are formal solutions $F_{p,t} = (f_{p,t}, A_{p,t})$ of $\mathcal{R}$ for $p \in P$ and $0 \leq t \leq 1$, smooth in $(p, x, t)$, such that

1. $F_{p,0} = F_p$, and $F_{p,1}$ is holonomic for each $p$;
2. $F_{p,t} = F_p$ at $x$ for all $t$ and all $(p, x)$ in a neighbourhood of $C$;
3. $|f_{p,t}(x) - f_p(x)| < \delta(p, x)$ for all $(p, x, t)$.
:::

So an open ample relation satisfies the h-principle in all the versions of @def:hpri-h-principle. This way to solve a relation is Gromov's method of **convex integration** [@gromov1973]. For a single formal solution take a point for $P$. The proof has a local step and a global step. We write $q = (p, x)$ for the points of $Q = P \times M$, and we regard the family as one map $f \colon Q \to N$ with linear maps $A_q \colon T_xM \to T_{f(q)}N$. No condition is put on derivatives in the direction of $P$.

::: proposition prop:hpri-local (The local step) {lean="none: Mathlib does not have it; the Lean project on the sphere eversion has a local statement of this kind outside of Mathlib"}
In the situation of @thm:hpri-ample let $U \subseteq Q$ be open with a chart that is a product of a chart of $P$ and a chart of $M$. Suppose that $f(U)$ lies in the domain of a chart of $N$. Let $K \subset U$ be compact and $\varepsilon > 0$. Then there is a homotopy $F^t = (f^t, A^t)$, $0 \leq t \leq 1$, of families of formal solutions with $F^0 = F$ such that

1. $F^1$ is holonomic at all points near $C \cup K$;
2. $F^t = F$ near $C$ and outside a compact subset of $U$, for all $t$;
3. $|f^t - f| < \varepsilon$.
:::

::: proof
*Plan.* In the charts we treat the directions $1, \dots, m$ one after another. In each step we take loops from the old derivative $A_j$ with the mean $\partial_jf$, and we corrugate. The homotopy of the linear maps runs along the loops.

*In charts.* Now $U$ is an open subset of $\mathbb{R}^d \times \mathbb{R}^m$ with points $q = (p, x)$, and $f$ and the columns $A_1, \dots, A_m$ of $A$ are smooth maps from $U$ to $\mathbb{R}^n$. The jets $(q, f(q), A(q))$ lie in an open set, which we still call $\mathcal{R}$. Holonomic means $A_i = \partial_i f$ for $i = 1, \dots, m$. Choose compact sets
$$ K = K_m \subset \operatorname{int} K_{m-1} \subset \dots \subset \operatorname{int} K_0 \subset K_0 \subset U . $$
We construct homotopies from $F = F^{(0)}$ to $F^{(1)}$, from $F^{(1)}$ to $F^{(2)}$ and so on up to $F^{(m)}$. They are constant near $C$ and outside $K_0$, and
$$ A^{(j)}_i = \partial_i f^{(j)} \quad \text{near } K_j \text{ for } i = 1, \dots, j . $$ {#eq:hpri-induction}
For $j = m$ this is the first claim near $K$. Near $C$ nothing changes, so $F^{(m)}$ is holonomic there too.

*The step $j$.* Let $F^{(j-1)}$ be given, and write $(f, A)$ for it. For $q \in U$ let $\Omega_q$ be the set of the vectors $w$ for which $A(q)$ with the column $A_j(q)$ replaced by $w$ gives a jet in $\mathcal{R}$. This is a slice of $\mathcal{R}$, where $H$ is spanned by the directions $i \neq j$. The set $\Omega = \{(q, w) : w \in \Omega_q\}$ is open, and $b(q) = A_j(q) \in \Omega_q$. Since $\mathcal{R}$ is ample, the component of $b(q)$ in $\Omega_q$ has the convex hull $\mathbb{R}^n$. So it contains $g(q) = \partial_j f(q)$, and near $C$ we have $g = b$. By @lem:hpri-loop there are loops $\gamma_q$ in $\Omega_q$, smooth in $(q, s)$, with
$$ \gamma_q(0) = A_j(q), \qquad \overline{\gamma_q} = \partial_j f(q), \qquad \gamma_q \text{ constant for } q \text{ near } C . $$
Choose smooth functions $\chi_1, \chi \colon U \to [0, 1]$ with compact supports in $\operatorname{int} K_{j-1}$ such that $\chi_1 = 1$ near $K_j$ and $\chi = 1$ near the support of $\chi_1$. Let $f_N$ be the corrugation @eq:hpri-corrugation with $\chi$. For $0 \leq t \leq 1$ put
$$ \begin{aligned} f^t &= f + t (f_N - f) , \\ A_j^t &= \gamma_q(t \chi_1 N x_j) + t \chi_1 \bigl( \partial_j f_N - \gamma_q(N x_j) \bigr) , \\ A_i^t &= A_i + t \chi_1 (\partial_i f_N - \partial_i f) \quad \text{for } i < j , \qquad A_i^t = A_i \quad \text{for } i > j . \end{aligned} $$ {#eq:hpri-step}

*The ends.* At $t = 0$ we have $A_j^0 = \gamma_q(0) = A_j$, so we start at $(f, A)$. At $t = 1$ and near $K_j$, where $\chi_1 = 1$, we get $A_j^1 = \partial_j f_N$. For $i < j$ we have $A_i = \partial_i f$ near $K_{j-1}$ by @eq:hpri-induction for $j - 1$, so $A_i^1 = \partial_i f_N$ near $K_j$. This is @eq:hpri-induction for $j$. Where $\chi = 0$, also $\chi_1 = 0$, and nothing changes. For $q$ near $C$ the loop is constant, so $\Gamma(q, u) = 0$, $f_N = f$ and $A_j^t = A_j + t\chi_1(\partial_j f - A_j) = A_j$. So nothing changes near $C$.

*The jets stay in $\mathcal{R}$.* On the support of $\chi_1$ we have $\chi = 1$. So @prop:hpri-corrugation, applied to the compact support of $\chi$, gives a constant $c$ with
$$ |f_N - f| \leq \frac{c}{N}, \qquad \chi_1 |\partial_i f_N - \partial_i f| \leq \frac{c}{N} \ (i < j), \qquad \chi_1 |\partial_j f_N - \gamma_q(N x_j)| \leq \frac{c}{N} . $$
So the jet $(q, f^t, A^t)$ is as near as we like to the jet $\bigl(q, f(q), A(q) \text{ with the column } \gamma_q(t\chi_1 N x_j) \text{ in place of } A_j \bigr)$. The set of all jets $(q, f(q), A(q)$ with the column $\gamma_q(s)$ in place of $A_j)$ for $q \in \operatorname{supp} \chi$ and $s \in [0, 1]$ is compact, and it lies in the open set $\mathcal{R}$. So for $N$ large the jets $(q, f^t, A^t)$ lie in $\mathcal{R}$ for all $q$ and $t$. For $N$ large we also have $|f^t - f| < \varepsilon/m$.

At the end we join the $m$ homotopies with the step $h$ of @eq:pou-step into one smooth homotopy.
:::

The two cut-off functions solve the problem of the last section. In the region where $\chi_1$ is between $0$ and $1$, the new column is not a mixture of $A_j$ and $\gamma_q(Nx_j)$. It is a point of the loop at an earlier time, so it stays in $\Omega_q$ up to $O(1/N)$. In this region the pair is not holonomic, and it need not be.

::: proof (Proof of the theorem)
*Plan.* We cover $Q$ by small charts and apply the local step in each of them. A later step must not leave the chart of $N$ that belongs to it, and it must not destroy what the earlier steps have done.

*The cover.* Each point of $Q$ has an open neighbourhood with a compact closure that lies in a product chart and that $f$ maps into the domain of one chart of $N$. As in Step 2 of the proof of @lem:hpri-loop, a partition of unity gives a locally finite cover of $Q$ by countably many such open sets $U_1, U_2, \dots$ and closed sets $K_i \subset U_i$ that still cover $Q$. The $K_i$ are compact. Let $V_i$ be the domain of the chart of $N$ with $f(\overline{U_i}) \subset V_i$. Since $f(\overline{U_i})$ is compact, there is an $\varepsilon_i > 0$ such that each map $\tilde{f} \colon Q \to N$ with $|\tilde{f} - f| < \varepsilon_i$ on $\overline{U_i}$ satisfies $\tilde{f}(\overline{U_i}) \subset V_i$. We also take $\varepsilon_i \leq \delta$ on $\overline{U_i}$. Each point of $Q$ has a neighbourhood that meets only finitely many of the $\overline{U_i}$. So @lem:trnv-small-function gives a continuous function $\eta > 0$ on $Q$ with $\eta \leq \varepsilon_i$ on $\overline{U_i}$ for all $i$.

*The stages.* Let $F^{(0)} = F$. Suppose that $F^{(i-1)}$ is a family of formal solutions that is holonomic near $C_i = C \cup K_1 \cup \dots \cup K_{i-1}$, with $|f^{(i-1)} - f| < (1 - 2^{1-i}) \eta$ if $i > 1$. Then $f^{(i-1)}$ maps $U_i$ into $V_i$. Apply @prop:hpri-local to $F^{(i-1)}$, the open set $U_i$, the compact set $K_i$, the closed set $C_i$ and the number $\varepsilon = 2^{-i} \min_{\overline{U_i}} \eta$. The result $F^{(i)}$ is holonomic near $C_i \cup K_i$, and $|f^{(i)} - f| < (1 - 2^{-i})\eta$. The homotopy is constant near $C_i$ and outside a compact subset of $U_i$.

*The limit.* Run the homotopy of the stage $i$ for $t$ in the interval $[1 - 2^{1-i}, 1 - 2^{-i}]$, with the step $h$ so that it is constant near the ends. A point of $Q$ has a neighbourhood that meets only finitely many $U_i$. There only finitely many stages change something, so the family $F_{p,t}$ is constant for $t$ near $1$. It extends to $t = 1$ and is smooth in $(p, x, t)$. If $q \in K_i$, then $F^{(i)}$ is holonomic near $q$, and the later stages do not change it near $q$. So $F_{p,1}$ is holonomic everywhere. Near $C$ all stages are constant. More exactly, near a point of $C$ only finitely many stages act, and each is constant near this point. The distance is less than $\eta \leq \delta$.
:::

If $P \times M$ is compact, finitely many stages are enough. The theorem says nothing on manifolds with boundary, and we do not need them.

::: pitfall pit:hpri-order (The order of the choices)
In the step $j$ the number $N$ is chosen after the loops, and the loops are chosen after the step $j - 1$. The derivatives in the directions $i < j$ change a little in each later step. So $A_i$ must follow them, as @eq:hpri-step does. If we forget this, the pair is holonomic in the last direction only.
:::

::: check chk:hpri-ample
1. Let $\mathcal{R}$ be the relation $\partial_1 f \neq 0$ for maps $f \colon \mathbb{R}^2 \to \mathbb{R}^2$. Is it ample?
2. Is the relation of short maps $\mathbb{R} \to \mathbb{R}^2$ ample?
3. In the proof of @prop:hpri-local, why is $A_j^t$ defined with $\gamma_q(t \chi_1 N x_j)$ and not with $\gamma_q(tNx_j)$?
:::
