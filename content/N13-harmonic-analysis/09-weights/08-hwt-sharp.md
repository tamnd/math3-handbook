---
title: How the constant grows
---

The constants of @thm:hwt-muckenhoupt depend on $[w]_{A_p}$ in a complicated way, because they pass through @thm:hwt-reverse-holder. How large must they be? We first find the exact power of $[w]_{A_p}$ for $M$, and then the power for sparse operators, which model singular integrals.

## The maximal function

::: theorem thm:hwt-buckley (Buckley's theorem) {lean="none: new; Mathlib has no weighted bound of a maximal function"}
Let $1 < p < \infty$ and $w \in A_p$. Then
$$ \lVert Mf \rVert_{L^p(w)} \le C \, [w]_{A_p}^{1/(p-1)} \, \lVert f \rVert_{L^p(w)} \qquad (f \in L^p(w)) , $$ {#eq:hwt-buckley}
where $C$ depends only on $n$ and $p$.
:::

The proof is due to Lerner [@lerner2008]. The maximal functions of the measures $w \, dx$ and $v \, dx$ over dyadic cubes have bounds that do not depend on $w$. One estimate at each point reduces $M$ to these two. For this we need the condition $A_p$ once in each cube, and no reverse Hölder inequality.

::: proof
Let $f \ge 0$. By @eq:hmx-balls-cubes and @lem:hmx-shifted-grids, $Mf \le \frac{2^n}{\omega_n} \, 6^n \max_\tau M^\tau f$. Here $M^\tau f(x)$ is the supremum of $f_Q$ over the cubes $Q \ni x$ of the grid $\mathcal{D}^\tau$, $\tau \in \{0, \frac13\}^n$. So it is enough to bound one $M^\tau$. For a Radon measure $\mu$ let $M_\mu^\tau$ be the maximal function of $\mu$ over the cubes of $\mathcal{D}^\tau$. By @thm:hmx-dyadic for this grid its norm on $L^q(\mu)$ is at most $q'$.

*One cube.* Let $v = w^{1 - p'}$, let $Q \in \mathcal{D}^\tau$ and $x \in Q$. Put $G = M_v^\tau(f v^{-1})$. The mean of $f v^{-1}$ over $Q$ for the measure $v \, dx$ is at most $G(y)$ for each $y \in Q$. So
$$ (f_Q)^{p-1} = (v_Q)^{p-1} \Big( \frac{1}{v(Q)} \int_Q f v^{-1} \, v \, dy \Big)^{p-1} \le \frac{[w]_{A_p}}{w_Q} \cdot \frac{1}{|Q|} \int_Q G^{p-1} \, dy . $$
The right side is $[w]_{A_p}$ times the mean of $G^{p-1} w^{-1}$ over $Q$ for the measure $w \, dx$. The supremum over $Q$ gives
$$ (M^\tau f)^{p-1} \le [w]_{A_p} \, M_w^\tau \big( G^{p-1} w^{-1} \big) . $$ {#eq:hwt-lerner}

*The norms.* We raise @eq:hwt-lerner to the power $\frac{p}{p-1} = p'$ and integrate with $w \, dx$. The norm of $M_w^\tau$ on $L^{p'}(w)$ is at most $p$, and $(G^{p-1} w^{-1})^{p'} w = G^p w^{1-p'} = G^p v$. The norm of $M_v^\tau$ on $L^p(v)$ is at most $p'$, and $(f v^{-1})^p v = f^p v^{1-p} = f^p w$. Hence
$$ \int (M^\tau f)^p \, w \, dx \le [w]_{A_p}^{p'} \, p^{p'} \int G^p \, v \, dx \le [w]_{A_p}^{p'} \, p^{p'} \, (p')^p \int f^p \, w \, dx . $$
The root of order $p$ is $\lVert M^\tau f \rVert_{L^p(w)} \le p' \, p^{1/(p-1)} \, [w]_{A_p}^{1/(p-1)} \lVert f \rVert_{L^p(w)}$. The $p$th power of the maximum over $\tau$ is at most the sum of $2^n$ such powers.
:::

For the dyadic maximal function on $L^2(w)$ the constant is $4 [w]_{A_2}$. This is a second proof that $M$ is bounded on $L^p(w)$, and it does not use Section 9.4. The exponent $\frac{1}{p-1}$ cannot be smaller (@exr:hwt-sharp-exponent). @fig:hwt-growth shows the growth for power weights.

::: figure fig:hwt-growth {fig=n13-hwt-growth width=0.8}
The norm of $M_d$ on $L^2(w)$ for the weights $w = |x|^a$ on the line, restricted to functions that are constant on the intervals $[2^{-j-1}, 2^{-j})$, against the dyadic characteristic. Both axes have a logarithmic scale. For $a \to 1$ the points follow a line of slope $1$, as @thm:hwt-buckley allows.
:::

## Sparse operators

For singular integrals the first power of $[w]_{A_2}$ was an open problem for some years. The present proofs compare $T$ with positive operators of a simple form.

::: definition def:hwt-sparse (Sparse family) {lean="none: new; the Carleson project works with other families of cubes"}
Let $0 < \eta \le 1$. A family $\mathcal{S}$ of cubes of a dyadic grid is a **sparse family** with the constant $\eta$ if each $Q \in \mathcal{S}$ has a measurable subset $E_Q$ with $|E_Q| \ge \eta |Q|$, and the sets $E_Q$ are disjoint. The sparse operator of $\mathcal{S}$ is
$$ \mathcal{A}_{\mathcal{S}} f = \sum_{Q \in \mathcal{S}} f_Q \, 1_Q . $$ {#eq:hwt-sparse-operator}
:::

The cubes of $\mathcal{S}$ may lie inside each other, but each one keeps a fixed share for itself (@fig:hwt-sparse). Stopping cubes have this property. In the proof of @thm:hwt-reverse-holder the cubes of all $U_k$ form a sparse family with $E_{Q_j} = Q_j \setminus U_{k+1}$ and $\eta = \frac12$.

::: figure fig:hwt-sparse {fig=n13-hwt-sparse width=0.95}
A sparse family of eight dyadic intervals in $[0, 1)$ in four rows by size. The thick part of each interval is its set $E_Q$. The sets $E_Q$ are disjoint, and each has at least half of the length of its interval.
:::

::: theorem thm:hwt-sparse (Sparse operators on $L^2(w)$) {lean="none: new; Mathlib has no classes of weights"}
Let $\mathcal{S}$ be a sparse family with the constant $\eta$ in a dyadic grid, and let $w \in A_2$. Then for $f \in L^2(w)$ the sum @eq:hwt-sparse-operator converges absolutely almost everywhere, and
$$ \lVert \mathcal{A}_{\mathcal{S}} f \rVert_{L^2(w)} \le \frac4\eta \, [w]_{A_2} \, \lVert f \rVert_{L^2(w)} . $$ {#eq:hwt-sparse}
:::

::: proof
We may assume $f \ge 0$. Let $h \ge 0$ be in $L^2(w)$, and let $v = \frac1w$. Let $M_v$ and $M_w$ be the maximal functions of the measures $v \, dx$ and $w \, dx$ over the cubes of the grid. For $Q \in \mathcal{S}$
$$ f_Q \int_Q h \, w \, dx = \Big( \frac{1}{v(Q)} \int_Q \frac fv \, v \, dx \Big) \Big( \frac{1}{w(Q)} \int_Q h \, w \, dx \Big) \, \frac{v(Q) \, w(Q)}{|Q|} . $$
The last factor is $v_Q w_Q |Q| \le [w]_{A_2} |Q| \le \frac1\eta [w]_{A_2} |E_Q|$. The two means are at most $M_v(\frac fv)(x)$ and $M_w h(x)$ for each $x \in E_Q$. As the sets $E_Q$ are disjoint, the sum over $Q$ gives
$$ \int \mathcal{A}_{\mathcal{S}} f \cdot h \, w \, dx \le \frac{[w]_{A_2}}{\eta} \sum_{Q \in \mathcal{S}} \int_{E_Q} M_v \Big( \frac fv \Big) M_w h \, dx \le \frac{[w]_{A_2}}{\eta} \int M_v \Big( \frac fv \Big) v^{1/2} \cdot M_w h \, w^{1/2} \, dx , $$
because $v w = 1$. By the Cauchy-Schwarz inequality and @thm:hmx-dyadic with $p = 2$ the last integral is at most
$$ 2 \, \Big\lVert \frac fv \Big\rVert_{L^2(v)} \cdot 2 \, \lVert h \rVert_{L^2(w)} = 4 \, \lVert f \rVert_{L^2(w)} \lVert h \rVert_{L^2(w)} . $$
@lem:hip-converse gives @eq:hwt-sparse. In particular the sum of the terms $\ge 0$ is finite almost everywhere.
:::

The proof uses the condition $A_2$ once for each cube of the family, and all other bounds do not depend on $w$. This gives the first power.

## The $A_2$ theorem {#sec:hwt-n37-link}

Let $T$ be a Calderón-Zygmund operator. Lerner proved in 2013 [@lerner2013] that
$$ \lVert Tf \rVert_{L^2(w)} \le C \, \sup_{\mathcal{S}} \, \lVert \mathcal{A}_{\mathcal{S}} |f| \, \rVert_{L^2(w)} $$ {#eq:hwt-domination}
for each weight $w$ and each bounded $f$ with compact support. Here $\mathcal{S}$ runs through the sparse families with a fixed constant $\eta$ in all dyadic grids, and $C$ depends only on $T$ and $n$. Together with @thm:hwt-sparse this gives the $A_2$ theorem:
$$ \lVert Tf \rVert_{L^2(w)} \le C \, [w]_{A_2} \, \lVert f \rVert_{L^2(w)} \qquad (w \in A_2) . $$ {#eq:hwt-a2-theorem}
Hytönen proved it first in 2012, by another method [@hytonen2012]. We state both results without proof. N37 proves them, together with bounds at a single point by sparse operators.

What does @thm:hwt-extrapolation say about the power for other $p$? Its proof can be done with care for the constants. From @eq:hwt-a2-theorem one gets the power $\max(1, \frac{1}{p-1})$ of $[w]_{A_p}$ on $L^p(w)$, and this is the best power for the Hilbert transform [@hytonen2012].

::: check chk:hwt-sharp
1. Which power of $[w]_{A_p}$ does @thm:hwt-buckley give for $p = 3$ and for $p = \frac32$?
2. Is the family of all dyadic intervals in $[0, 1)$ sparse?
3. Where does the proof of @thm:hwt-buckley use dyadic cubes?
:::
