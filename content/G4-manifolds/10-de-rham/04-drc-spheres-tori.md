---
title: Spheres, tori and Betti numbers
---

Chapter 9 showed that the area form of $S^2$ is closed and not exact, since its integral is $4\pi$. So $H^2(S^2) \ne 0$. The Mayer-Vietoris sequence now gives the whole answer for every sphere, by induction on the dimension.

## The spheres

::: theorem thm:drc-spheres (Cohomology of the spheres)
Let $n \ge 1$. Then $H^k(S^n) \cong \mathbb{R}$ for $k = 0$ and $k = n$, and $H^k(S^n) = 0$ for all other $k$. The class of the volume form of $S^n$ spans $H^n(S^n)$.
:::

::: proof
The case $n = 1$ is @prop:drc-circle. Let $n \ge 2$, and assume the result for $S^{n-1}$. Let $U = S^n \setminus \{N\}$ and $V = S^n \setminus \{S\}$, the sphere without the north and the south pole. The stereographic projections are diffeomorphisms of $U$ and $V$ onto $\mathbb{R}^n$, and they map $U \cap V$ onto $\mathbb{R}^n \setminus \{0\}$. So $U$ and $V$ have cohomology $\mathbb{R}$ in degree $0$ and $0$ above (@thm:drc-poincare-lemma), and $H^k(U \cap V) \cong H^k(S^{n-1})$ by @eq:drc-punctured.
1. For $k \ge 1$, the part $H^k(U) \oplus H^k(V) \to H^k(U \cap V) \to H^{k+1}(S^n) \to H^{k+1}(U) \oplus H^{k+1}(V)$ of @eq:drc-mayer-vietoris has $0$ at both ends. So $\delta \colon H^k(S^{n-1}) \cong H^{k+1}(S^n)$. By the induction hypothesis this gives $H^n(S^n) \cong \mathbb{R}$ and $H^{k+1}(S^n) = 0$ for $1 \le k \le n - 2$.
2. In degree $0$ the sequence is $0 \to H^0(S^n) \to \mathbb{R}^2 \to H^0(U \cap V) \to H^1(S^n) \to 0$. Here $U \cap V$ is connected and $H^0(U \cap V) \cong \mathbb{R}$. The map $\beta^*(a, b) = b - a$ is onto, so $H^1(S^n) = 0$, and $H^0(S^n) \cong \mathbb{R}$.
3. Above degree $n$ all groups are $0$. The volume form has a positive integral, so it is not exact (@prop:stk-exact-zero), and its class spans the line $H^n(S^n)$.
:::

@fig:drc-staircase draws the case $n = 2$. Two consequences follow at once. First, $H^{n-1}(\mathbb{R}^n \setminus \{0\}) \cong \mathbb{R}$ for $n \ge 2$, by @eq:drc-punctured. Second, if $m \ne n$, the spheres $S^m$ and $S^n$ are not homotopy equivalent, since their de Rham groups differ. So $\mathbb{R}^m$ and $\mathbb{R}^n$ are not diffeomorphic. A diffeomorphism $F$ would map $\mathbb{R}^m \setminus \{0\}$ onto $\mathbb{R}^n \setminus \{F(0)\}$, and @eq:drc-punctured would give $H^*(S^{m-1}) \cong H^*(S^{n-1})$.

## The torus

The torus $T^2 = S^1 \times S^1$ has the angle coordinates $\theta$ and $\varphi$, defined up to multiples of $2\pi$. The forms $d\theta$ and $d\varphi$ are closed $1$-forms on $T^2$, and $d\theta \wedge d\varphi$ is a $2$-form. Let $a$ be the loop $t \mapsto (t, 0)$ and $b$ the loop $t \mapsto (0, t)$ for $t \in [0, 2\pi]$, the two loops of @fig:drc-opening.

::: proposition prop:drc-torus (The torus)
$H^0(T^2) \cong \mathbb{R}$. $H^1(T^2) \cong \mathbb{R}^2$, with the basis $[d\theta], [d\varphi]$, and the class of a closed $1$-form $\omega$ is $\frac{1}{2\pi} \big( \int_a \omega \big) [d\theta] + \frac{1}{2\pi} \big( \int_b \omega \big) [d\varphi]$. $H^2(T^2) \cong \mathbb{R}$, spanned by $[d\theta \wedge d\varphi]$.
:::

::: proof
1. The torus is connected. Let $\omega$ be a closed $1$-form, and let $\omega' = \omega - \frac{1}{2\pi} (\int_a \omega) d\theta - \frac{1}{2\pi} (\int_b \omega) d\varphi$. Then $\omega'$ is closed with $\int_a \omega' = \int_b \omega' = 0$. Let $P \colon \mathbb{R}^2 \to T^2$ be the covering $P(s, t) = (s, t)$ in the angles. By @thm:drc-poincare-lemma, $P^*\omega' = df$ for a function $f$ on $\mathbb{R}^2$, with $f(s, t) = \int_\gamma \omega'$ along a path $\gamma$ from $(0, 0)$ to $(s, t)$ by @eq:drc-ray-primitive.
2. The function $g(s, t) = f(s + 2\pi, t) - f(s, t)$ has $dg = 0$, so it is constant. Its value at $(0, 0)$ is $\int_a \omega' = 0$. In the same way $f(s, t + 2\pi) = f(s, t)$. So $f$ is the pullback of a function $\bar{f}$ on $T^2$, and $P^*(d\bar{f}) = P^*\omega'$. Since $P$ is a local diffeomorphism, $d\bar{f} = \omega'$. This proves the formula for $[\omega]$, so $[d\theta]$ and $[d\varphi]$ span $H^1(T^2)$.
3. They are independent, since $\int_a d\theta = 2\pi$, $\int_b d\theta = 0$, $\int_a d\varphi = 0$, $\int_b d\varphi = 2\pi$, and the integral of a closed form over a loop depends only on its class.
4. For $H^2$, cut the torus along the circles $\theta = 0$ and $\theta = \pi$. Let $U$ and $V$ be the torus without the first and without the second circle. Each is a cylinder $(\text{interval}) \times S^1$, homotopy equivalent to $S^1$, and $U \cap V$ is two such cylinders. The end of @eq:drc-mayer-vietoris reads $H^1(U) \oplus H^1(V) \to H^1(U \cap V) \to H^2(T^2) \to 0$, that is $\mathbb{R}^2 \to \mathbb{R}^2 \to H^2(T^2) \to 0$. Each $H^1$ is spanned by the class of $d\varphi$, and the first map is $(a, b) \mapsto (b - a, b - a)$, of rank $1$. So $H^2(T^2) \cong \mathbb{R}$. The form $d\theta \wedge d\varphi$ has the integral $4\pi^2 \ne 0$, so its class spans.
:::

The ring structure @eq:drc-wedge is visible here: $[d\theta] \wedge [d\varphi]$ spans $H^2(T^2)$, while $[d\theta] \wedge [d\theta] = 0$. @exr:drc-torus-mv computes $H^1(T^2)$ from the same cover.

The same pattern holds for products in general. If $M$ and $N$ have finite good covers (@def:drc-good-cover), then the Künneth formula
$$ H^k(M \times N) \cong \bigoplus_{i + j = k} H^i(M) \otimes H^j(N) $$ {#eq:drc-kunneth}
holds, with $[\omega] \otimes [\eta] \mapsto [\pi_M^*\omega \wedge \pi_N^*\eta]$. We do not prove it here [@bott1982, Section 5]. For the torus $T^n = (S^1)^n$ it gives $\dim H^k(T^n) = \binom{n}{k}$, with the basis of the classes $[d\theta^{i_1} \wedge \dots \wedge d\theta^{i_k}]$ for $i_1 < \dots < i_k$.

## Betti numbers

::: definition def:drc-betti-number (Betti number)
Let $M$ be a manifold. If $H^k(M)$ has finite dimension, the **Betti number** $b_k(M) = \dim H^k(M)$. If all the Betti numbers are finite, the **Euler characteristic of a manifold** $M$ of dimension $n$ is
$$ \chi(M) = \sum_{k=0}^n (-1)^k b_k(M) . $$ {#eq:drc-euler-characteristic}
:::

So far: $b_0$ counts components, $\chi(S^n) = 1 + (-1)^n$, and $\chi(T^2) = 1 - 2 + 1 = 0$. The closed surface $\Sigma_g$ of genus $g$ is connected and orientable, with $b_0 = b_2 = 1$ and $b_1 = 2g$. For $g = 1$ this is @prop:drc-torus. For $g \ge 2$, write $\Sigma_g$ as $\Sigma_{g-1}$ and a torus, each without a disc, glued along a circle, and use Mayer-Vietoris (@exr:drc-genus-two). So $\chi(\Sigma_g) = 2 - 2g$, the value of G3 (@def:ggb-euler-characteristic). @sec:drc-link-g3 explains why the two definitions agree. @fig:drc-betti-table lists the Betti numbers that this chapter computes. On a compact manifold all the Betti numbers are finite (@sec:drc-de-rham-theorem).

::: figure fig:drc-betti-table {fig=g4-drc-betti-table width=1.0}
The Betti numbers $b_0, b_1, b_2, b_3$ of six compact manifolds, drawn as bars, with the Euler characteristic under each: $S^1$, $S^2$, the torus $T^2$, the surface $\Sigma_2$ of genus $2$, the projective plane $\mathbb{R}P^2$ and $SO(3) \cong \mathbb{R}P^3$. For the orientable ones the row of bars is symmetric about the middle, as Poincaré duality says. $\mathbb{R}P^2$ is not orientable, and its row is not symmetric.
:::

::: check chk:drc-spheres-tori
1. Use @thm:drc-spheres to find the de Rham groups of $\mathbb{R}^3$ without the origin, and of the closed ball without its centre.
2. Find $\chi(T^3)$ and $\chi(S^2 \times S^2)$ from @eq:drc-kunneth.
3. Show that $\omega = \cos\theta \, d\theta + 3 \, d\varphi$ on $T^2$ is closed, and write its class in the basis $[d\theta], [d\varphi]$.
:::
