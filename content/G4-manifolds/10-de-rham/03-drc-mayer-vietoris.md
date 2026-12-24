---
title: The Mayer-Vietoris sequence
---

The circle is the union of two open arcs $U$ and $V$. Each arc is diffeomorphic to an interval, so it has no cohomology in degree $1$. The overlap $U \cap V$ has two components. A closed form on $S^1$ is exact on $U$ and on $V$, and the two primitives differ by a constant on each component of $U \cap V$. If the two constants differ, the primitives do not glue. The class of the form is this difference. This section turns the argument into an exact sequence that computes the de Rham groups of a union from those of its pieces.

## A short exact sequence of forms

Let $M = U \cup V$ with $U$ and $V$ open. Restriction gives the linear maps
$$ 0 \to \Omega^k(M) \xrightarrow{\ \alpha\ } \Omega^k(U) \oplus \Omega^k(V) \xrightarrow{\ \beta\ } \Omega^k(U \cap V) \to 0 , $$ {#eq:drc-short-exact}
$$ \alpha(\omega) = (\omega|_U, \ \omega|_V), \qquad \beta(\mu, \nu) = \nu|_{U \cap V} - \mu|_{U \cap V} . $$

::: lemma lem:drc-short-exact (Exactness) {lean="none: the statement uses the exterior derivative on a manifold, which this library has not defined yet"}
The sequence @eq:drc-short-exact is exact, and $\alpha$ and $\beta$ commute with $d$.
:::

::: proof
Restriction commutes with $d$, since $d$ is local. If $\alpha(\omega) = 0$, then $\omega = 0$ on $U$ and on $V$, so $\omega = 0$. Next $\beta \circ \alpha = 0$. If $\beta(\mu, \nu) = 0$, then $\mu$ and $\nu$ agree on $U \cap V$ and glue to a form $\omega$ on $M$ with $\alpha(\omega) = (\mu, \nu)$. So the sequence is exact at the middle. For the last place, let $\{\rho_U, \rho_V\}$ be a partition of unity with $\operatorname{supp} \rho_U \subseteq U$ and $\operatorname{supp} \rho_V \subseteq V$ (@thm:pou-partition-exists). Let $\sigma \in \Omega^k(U \cap V)$. The form $\rho_V \sigma$ is $0$ near each point of $U \setminus V$, so its extension by $0$ is a smooth form on $U$. In the same way $\rho_U \sigma$ extends by $0$ to $V$. Then
$$ \beta(-\rho_V \sigma, \ \rho_U \sigma) = \rho_U \sigma + \rho_V \sigma = \sigma , $$
and $\beta$ is onto.
:::

Note the crossed indices: the function $\rho_V$, supported in $V$, multiplies $\sigma$ to give a form on $U$.

## The connecting map

Let $\sigma$ be a closed $k$-form on $U \cap V$. Lift it as in the proof: $\beta(-\rho_V\sigma, \rho_U\sigma) = \sigma$. Apply $d$. The pair $\big( -d(\rho_V\sigma), \ d(\rho_U\sigma) \big)$ has the image $d\sigma = 0$ under $\beta$. So by exactness it comes from one form $\omega$ on $M$. On $U \cap V$, $d\rho_V = -d\rho_U$ since $\rho_U + \rho_V = 1$, so
$$ \omega = \begin{cases} d\rho_U \wedge \sigma & \text{on } U \cap V , \\ 0 & \text{outside } U \cap V . \end{cases} $$ {#eq:drc-connecting}
Indeed $d(\rho_U\sigma) = d\rho_U \wedge \sigma$, and $d\rho_U$ is $0$ outside $\operatorname{supp}\rho_U \cap \operatorname{supp}\rho_V \subseteq U \cap V$. The form $\omega$ is closed, since $\alpha(d\omega) = 0$.

::: definition def:drc-connecting-map (Connecting map) {lean="none: the definition uses de Rham cohomology, which Mathlib does not have"}
The connecting map of the cover $\{U, V\}$ is the linear map $\delta \colon H^k(U \cap V) \to H^{k+1}(M)$ given by $\delta[\sigma] = [\omega]$, with $\omega$ the form @eq:drc-connecting.
:::

It is a case of the connecting homomorphism of homological algebra (@thm:exsq-long-exact). The class $[\omega]$ does not depend on the choices. Any lift of $\sigma$ differs from $(-\rho_V\sigma, \rho_U\sigma)$ by $\alpha(\tau)$ for a form $\tau$ on $M$, and this changes $\omega$ by the exact form $d\tau$. If $\sigma = d\lambda$ is exact, the pair $d(-\rho_V\lambda, \rho_U\lambda)$ is a lift of $\sigma$ whose $d$ is $0$. So then $\omega$ is exact, and $\delta[\sigma] = 0$.

## The long exact sequence

::: theorem thm:drc-mayer-vietoris (Mayer-Vietoris sequence) {lean="none: the statement uses de Rham cohomology, which Mathlib does not have"}
Let $M = U \cup V$ with $U$ and $V$ open. The sequence
$$ \cdots \to H^k(M) \xrightarrow{\ \alpha^*\ } H^k(U) \oplus H^k(V) \xrightarrow{\ \beta^*\ } H^k(U \cap V) \xrightarrow{\ \delta\ } H^{k+1}(M) \xrightarrow{\ \alpha^*\ } \cdots $$ {#eq:drc-mayer-vietoris}
is exact. It starts with $0 \to H^0(M)$, and $\alpha^*$, $\beta^*$ are the maps induced by $\alpha$ and $\beta$.
:::

This is the **Mayer-Vietoris sequence**. The exact sequences are those of @def:quo-exact-sequence: the image of each map is the kernel of the next. @fig:drc-staircase draws the sequence as a staircase, with one step for each degree.

::: proof
1. At $H^k(U) \oplus H^k(V)$. Since $\beta \circ \alpha = 0$, the image of $\alpha^*$ lies in the kernel of $\beta^*$. Let $(\mu, \nu)$ be closed with $\beta(\mu, \nu) = d\lambda$ on $U \cap V$. Write $\lambda = \beta(\lambda_U, \lambda_V)$ by @lem:drc-short-exact. Then $(\mu - d\lambda_U, \nu - d\lambda_V)$ is closed and has the image $0$ under $\beta$. So it is $\alpha(\omega)$ for a closed form $\omega$ on $M$, and $\alpha^*[\omega] = [(\mu, \nu)]$.
2. At $H^k(U \cap V)$. If $\sigma = \beta(\mu, \nu)$ with $\mu, \nu$ closed, choose this lift. Its $d$ is $0$, so $\omega = 0$ and $\delta[\sigma] = 0$. Conversely, let $\delta[\sigma] = 0$, so the form $\omega$ of @eq:drc-connecting is $d\tau$. Then the pair $(-\rho_V\sigma, \rho_U\sigma) - \alpha(\tau)$ is closed and its image under $\beta$ is $\sigma$.
3. At $H^{k+1}(M)$. For $\omega$ as in @eq:drc-connecting, $\alpha(\omega) = d(-\rho_V\sigma, \rho_U\sigma)$ is exact, so $\alpha^* \circ \delta = 0$. Conversely, let $\omega$ be closed with $\alpha(\omega) = d(\mu, \nu)$. Then $\sigma = \beta(\mu, \nu)$ has $d\sigma = \beta(\alpha(\omega)) = 0$. With the lift $(\mu, \nu)$ of $\sigma$, the connecting map gives back $\omega$, so $\delta[\sigma] = [\omega]$.
4. At $H^0(M)$. A function on $M$ that is $0$ on $U$ and on $V$ is $0$.
:::

::: figure fig:drc-staircase {fig=g4-drc-staircase width=1.0}
The Mayer-Vietoris sequence of $S^2 = U \cup V$, where $U$ and $V$ are the sphere without the north and the south pole. Each row is one degree, with $H^k(S^2)$, $H^k(U) \oplus H^k(V)$ and $H^k(U \cap V)$, and the connecting map $\delta$ steps down to the next row. The dimensions are written in the boxes. The step from $H^1(U \cap V) \cong \mathbb{R}$ to $H^2(S^2)$ is an isomorphism.
:::

## The circle again

Let $U$ and $V$ be the circle without the point $(0, -1)$ and without $(0, 1)$. Then $U \cap V = A \sqcup B$, with $A$ the open right half and $B$ the open left half, as in @fig:drc-mayer-vietoris. Each of $U$ and $V$ is an arc, diffeomorphic to $\mathbb{R}$, so its cohomology is $\mathbb{R}$ in degree $0$ and $0$ in degree $1$. The sequence reads
$$ 0 \to H^0(S^1) \to \mathbb{R}^2 \xrightarrow{\ \beta^*\ } \mathbb{R}^2 \xrightarrow{\ \delta\ } H^1(S^1) \to 0 . $$
The map $\beta^*$ sends the pair of constants $(a, b)$ to the function $b - a$ on $A$ and on $B$, so its image is the diagonal, of dimension $1$. By exactness $\delta$ is onto with a kernel of dimension $1$, and $H^1(S^1) \cong \mathbb{R}^2 / \text{diagonal} \cong \mathbb{R}$. This agrees with @prop:drc-circle.

::: figure fig:drc-mayer-vietoris {fig=g4-drc-mayer-vietoris width=1.0}
The connecting map of the circle. (a) The arcs $U$ and $V$ and their overlap, with the two components $A$ on the right and $B$ on the left. (b) The function $\rho_U$ of a partition of unity, against the angle. It is $0$ near the bottom point, rises to $1$ in $A$, and falls back to $0$ in $B$. (c) The form $\omega = d\rho_U \wedge \sigma$ for the function $\sigma$ equal to $1$ on $A$ and $0$ on $B$. It is a bump in $A$ with the integral $1$.
:::

The connecting map can be computed. Let $\sigma$ be $1$ on $A$ and $0$ on $B$, a closed $0$-form on $U \cap V$. By @eq:drc-connecting, $\delta[\sigma]$ is the class of the $1$-form $d\rho_U$ on $A$, extended by $0$. The function $\rho_U$ vanishes near the bottom point, which $U$ misses. Since $\rho_U = 1 - \rho_V$, it equals $1$ near the top point, which $V$ misses. Going counterclockwise through $A$, $\rho_U$ rises from $0$ near the bottom to $1$ near the top. So
$$ \int_{S^1} \delta[\sigma] = \int_A d\rho_U = 1 - 0 = 1 , $$
and $\delta[\sigma] = \frac{1}{2\pi}[d\theta]$ by @prop:drc-circle. A bump form with the integral $1$ generates $H^1(S^1)$, as $d\theta$ does.

::: check chk:drc-mayer-vietoris
1. In the circle example, find the kernel of $\delta$ in $H^0(U \cap V) \cong \mathbb{R}^2$ directly.
2. Let $M = U \sqcup V$ be a disjoint union. What does the Mayer-Vietoris sequence say?
3. Why does the proof of @lem:drc-short-exact multiply $\sigma$ by $\rho_V$, and not by $\rho_U$, to get a form on $U$?
:::
