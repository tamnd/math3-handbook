---
title: The Bergman space and its kernel
---

Let $\Omega \subseteq \mathbb{C}^n$ be a nonempty open set. We do not ask that $\Omega$ is bounded or connected.

::: definition def:berg-space (Bergman space) {lean="none: not in Mathlib"}
The **Bergman space** $A^2(\Omega)$ is the set of all $f \in \mathcal{O}(\Omega)$ with $\lVert f \rVert^2 = \int_\Omega \lvert f \rvert^2 \, d\lambda < \infty$. It is a linear subspace of $L^2(\Omega)$ with the inner product
$$ (g, f) = \int_\Omega \overline{g} \, f \, d\lambda . $$ {#eq:berg-inner}
:::

A continuous function is fixed by its class in $L^2(\Omega)$, so we may treat the elements as functions. If $\Omega$ is bounded, all polynomials lie in $A^2(\Omega)$. For large $\Omega$ the space can be small: $A^2(\mathbb{C}^n) = \{0\}$ (@exr:berg-entire).

::: proposition prop:berg-space (A closed subspace) {lean="none: not in Mathlib"}
1. For each compact set $Q \subset \Omega$ there is a number $C_Q$ with
$$ \sup_Q \lvert f \rvert \le C_Q \lVert f \rVert \qquad \text{for all } f \in A^2(\Omega) . $$ {#eq:berg-compact}
2. $A^2(\Omega)$ is a closed subspace of $L^2(\Omega)$, so it is a Hilbert space. If $f_k \to f$ in $A^2(\Omega)$, then $f_k \to f$ locally uniformly on $\Omega$.
3. Each complete orthonormal system of $A^2(\Omega)$ is countable.
:::

::: proof
*Part 1.* The compact set $Q$ has a positive distance from the complement of $\Omega$. So there is $\delta > 0$ such that for each $z \in Q$ the polydisc around $z$ with all radii $\delta$ lies in $\Omega$. By @eq:hsev-l2-bound we can take $C_Q = (\pi \delta^2)^{-n/2}$.

*Part 2.* Let $f_k \in A^2(\Omega)$ and $f_k \to f$ in $L^2(\Omega)$. By part 1 the sequence $(f_k)$ is a Cauchy sequence for uniform convergence on each compact set. By @thm:hsev-weierstrass it converges locally uniformly to some $h \in \mathcal{O}(\Omega)$. For compact $Q$ we have
$$ \int_Q \lvert f - h \rvert^2 \, d\lambda \le 2 \int_Q \lvert f - f_k \rvert^2 \, d\lambda + 2 \int_Q \lvert f_k - h \rvert^2 \, d\lambda \to 0 . $$
So $f = h$ almost everywhere, and $f$ lies in $A^2(\Omega)$. The space $L^2(\Omega)$ is complete by @thm:lsp-riesz-fischer, and a closed subspace is complete too.

*Part 3.* Let $(e_i)_{i \in I}$ be an orthonormal family, $z \in \Omega$, and $F \subseteq I$ finite. For $f = \sum_{i \in F} \overline{e_i(z)} \, e_i$ we have $f(z) = \lVert f \rVert^2 = \sum_{i \in F} \lvert e_i(z) \rvert^2$. By part 1 for $Q = \{z\}$ this sum is at most $C_Q^2$. So $e_i(z) \ne 0$ for at most countably many $i$. Now let $z$ run through a countable dense subset of $\Omega$. Each $e_i$ is a continuous function that is not 0, so it is not 0 at some point of this subset. Hence $I$ is a countable union of countable sets.
:::

## The kernel

By part 1 the map $f \mapsto f(w)$ is a bounded linear functional on $A^2(\Omega)$ for each $w \in \Omega$. The theorem of Riesz and Fréchet, @thm:hilb-riesz-frechet, gives exactly one function $K_w \in A^2(\Omega)$ with
$$ f(w) = (K_w, f) = \int_\Omega \overline{K_w} \, f \, d\lambda \qquad \text{for all } f \in A^2(\Omega) . $$ {#eq:berg-riesz}

::: definition def:berg-kernel (Bergman kernel) {lean="none: Mathlib has the general notion as RKHS.kernel, not the space of holomorphic functions"}
The **Bergman kernel** of $\Omega$ is the function $K_\Omega(z, w) = K_w(z)$ on $\Omega \times \Omega$.
:::

A Hilbert space of functions in which the evaluation at each point is bounded is called a space with a reproducing kernel. The theorem below uses only this property, except where it says that something is holomorphic.

::: theorem thm:berg-kernel (Properties of the Bergman kernel) {lean="none: Mathlib has parts for general spaces with a reproducing kernel, such as RKHS.kerFun_inner"}
Let $\Omega \subseteq \mathbb{C}^n$ be open and not empty.

1. For all $z, w \in \Omega$ and $f \in A^2(\Omega)$,
$$ K_\Omega(w, z) = \overline{K_\Omega(z, w)} , \qquad f(z) = \int_\Omega K_\Omega(z, w) \, f(w) \, d\lambda(w) . $$ {#eq:berg-reproduce}
Further $K_\Omega(z, z) = \lVert K_z \rVert^2 \ge 0$.
2. The function $(z, w) \mapsto K_\Omega(z, \bar w)$ is holomorphic on the open set $\{ (z, w) : z \in \Omega, \ \bar w \in \Omega \}$ of $\mathbb{C}^{2n}$. In particular $K_\Omega$ is of class $C^\infty$.
3. For each complete orthonormal system $(e_j)$ of $A^2(\Omega)$
$$ K_\Omega(z, w) = \sum_j e_j(z) \, \overline{e_j(w)} , $$ {#eq:berg-series}
and the series converges absolutely, and uniformly on each compact subset of $\Omega \times \Omega$.
4. For each $z \in \Omega$ the number $K_\Omega(z, z)$ is the largest value of $\lvert f(z) \rvert^2$ for $f \in A^2(\Omega)$ with $\lVert f \rVert \le 1$. If $K_\Omega(z, z) > 0$, the functions with this value are $c \, K_z / \sqrt{K_\Omega(z, z)}$ with $\lvert c \rvert = 1$.
5. If $\Omega_0 \subseteq \Omega$ is open and not empty, then $K_\Omega(z, z) \le K_{\Omega_0}(z, z)$ for all $z \in \Omega_0$.
:::

::: proof
*Part 1.* With $f = K_z$ in @eq:berg-riesz we get $K_\Omega(w, z) = K_z(w) = (K_w, K_z)$. The other order is $K_\Omega(z, w) = (K_z, K_w)$, the conjugate number. For $w = z$ this is $\lVert K_z \rVert^2$. In $f(z) = \int \overline{K_z(w)} f(w) \, d\lambda(w)$ the factor $\overline{K_z(w)} = \overline{K_\Omega(w, z)}$ is $K_\Omega(z, w)$.

*Part 2.* For fixed $w$ the function $z \mapsto K_\Omega(z, \bar w)$ is holomorphic. For fixed $z$ we have $K_\Omega(z, \bar w) = \overline{K_z(\bar w)}$ by part 1, and this is holomorphic in $w$. If $z$ and $\bar w$ lie in a compact set $Q$, then
$$ \lvert K_\Omega(z, \bar w) \rvert = \lvert (K_z, K_{\bar w}) \rvert \le \lVert K_z \rVert \, \lVert K_{\bar w} \rVert \le C_Q^2 , $$
since $\lVert K_z \rVert^2 = K_z(z) \le C_Q \lVert K_z \rVert$. So the function is locally bounded and holomorphic in each variable, and part 2 of @prop:hsev-osgood applies.

*Part 3.* By @prop:berg-space the system is countable. The coefficients of $K_w$ are $(e_j, K_w) = \overline{(K_w, e_j)} = \overline{e_j(w)}$. So part 4 of @thm:hilb-parseval, used for $(K_z, K_w)$, is @eq:berg-series, and for $w = z$ we get $\sum_j \lvert e_j(z) \rvert^2 = K_\Omega(z, z)$. By the inequality of Cauchy and Schwarz
$$ \sum_j \lvert e_j(z) \, e_j(w) \rvert \le \sqrt{K_\Omega(z, z)} \, \sqrt{K_\Omega(w, w)} . $$ {#eq:berg-absolute}
Hence the partial sums are holomorphic in $(z, \bar w)$, locally bounded by one bound, and converge at each point. By @thm:hsev-montel each subsequence of the partial sums has a subsequence that converges locally uniformly, and its limit must be $K_\Omega$. So the whole sequence converges uniformly on compact sets.

*Part 4.* For $\lVert f \rVert \le 1$ we have $\lvert f(z) \rvert = \lvert (K_z, f) \rvert \le \lVert K_z \rVert = \sqrt{K_\Omega(z, z)}$. If $K_z \ne 0$, equality holds only if $f = c K_z / \lVert K_z \rVert$ with $\lvert c \rvert = 1$, and for these $f$ it holds.

*Part 5.* Let $f \in A^2(\Omega)$ with $\lVert f \rVert \le 1$. Its restriction to $\Omega_0$ has norm at most 1. So the largest value in part 4 for $\Omega_0$ is a maximum over at least the same values.
:::

So the number $m_\Omega(a)$ of Section 11.1 is $K_\Omega(a, a)$. It is 0 exactly if all $f \in A^2(\Omega)$ are 0 at $a$. For bounded $\Omega$ the constant functions give $K_\Omega(z, z) \ge 1 / \lambda(\Omega) > 0$. For the disc the functions $e_k = \sqrt{(k+1)/\pi} \, z^k$ are a complete orthonormal system by @eq:berg-disc-norm, and
$$ K_\Delta(z, w) = \frac1\pi \sum_{k=0}^\infty (k+1) (z \bar w)^k = \frac{1}{\pi (1 - z \bar w)^2} . $$ {#eq:berg-disc-kernel}

## The rule for biholomorphic maps

::: theorem thm:berg-transform (Transformation rule) {lean="none: not in Mathlib"}
Let $F \colon \Omega \to \Omega'$ be a biholomorphic map between nonempty open sets of $\mathbb{C}^n$. Then $T g = (g \circ F) \cdot \det F'$ is a unitary map from $A^2(\Omega')$ onto $A^2(\Omega)$, and for all $z, w \in \Omega$
$$ K_\Omega(z, w) = \det F'(z) \; K_{\Omega'}\bigl( F(z), F(w) \bigr) \; \overline{\det F'(w)} . $$ {#eq:berg-transform}
:::

::: proof
By @prop:hsev-jacobian the real Jacobian determinant of $F$ is $\lvert \det F' \rvert^2$. The change of variables @thm:cvar-change-of-variables gives
$$ \int_\Omega \lvert g(F(z)) \rvert^2 \, \lvert \det F'(z) \rvert^2 \, d\lambda(z) = \int_{\Omega'} \lvert g \rvert^2 \, d\lambda . $$ {#eq:berg-unitary}
So $T$ keeps norms, and then also inner products. The same construction for $F^{-1}$ gives the inverse of $T$, because $\det (F^{-1})'(F(z)) \cdot \det F'(z) = 1$. So $T$ is unitary, and it maps a complete orthonormal system $(e_j)$ of $A^2(\Omega')$ to one of $A^2(\Omega)$. Put $T e_j = (e_j \circ F) \det F'$ into @eq:berg-series.
:::

## The projection

::: definition def:berg-projection (Bergman projection) {lean="none: Mathlib has the projection to a closed subspace as Submodule.starProjection"}
The **Bergman projection** $P_\Omega \colon L^2(\Omega) \to A^2(\Omega)$ is the orthogonal projection of $L^2(\Omega)$ onto its closed subspace $A^2(\Omega)$ (@thm:hilb-decomposition).
:::

The kernel of the space is also the integral kernel of this operator. For $f \in L^2(\Omega)$ the function $f - P_\Omega f$ is orthogonal to $K_z$, so $P_\Omega f(z) = (K_z, P_\Omega f) = (K_z, f)$, that is
$$ P_\Omega f(z) = \int_\Omega K_\Omega(z, w) \, f(w) \, d\lambda(w) . $$ {#eq:berg-projection}

::: example ex:berg-projection (Two projections on the disc)
Let $\Omega = \Delta$. In polar coordinates $\int_\Delta \bar z^k \cdot \bar z \, d\lambda = 0$ for all $k \ge 0$, so $\bar z$ is orthogonal to $A^2(\Delta)$ and $P_\Delta \bar z = 0$. The function $\lvert z \rvert^2$ is orthogonal to $z^k$ for $k \ge 1$. Its projection is the constant $\frac1\pi \int_\Delta \lvert z \rvert^2 \, d\lambda = \frac12$.
:::

If $f$ is also of class $C^1$, then $u = f - P_\Omega f$ satisfies $\bar\partial u = \bar\partial f$, and $u$ is orthogonal to all holomorphic functions in $L^2(\Omega)$. So $u$ is the minimal solution of this equation in the sense of @def:dbar-minimal. The projection and the $\bar\partial$-equation contain the same information.

## Weights

Chapter 12 needs the kernel for spaces with a weight that may have the value $-\infty$ at some points. There we put $e^{-\varphi} = \infty$, and $0 \cdot \infty = 0$.

::: proposition prop:berg-weight (The kernel with a weight) {lean="none: not in Mathlib"}
Let $\Omega \subseteq \mathbb{C}^n$ be open and not empty. Let $\varphi \colon \Omega \to [-\infty, \infty)$ be measurable and bounded above on each compact subset of $\Omega$. Let $A^2(\Omega, \varphi)$ be the space of all $f \in \mathcal{O}(\Omega)$ with $\lVert f \rVert_\varphi^2 = \int_\Omega \lvert f \rvert^2 e^{-\varphi} \, d\lambda < \infty$, and $(g, f)_\varphi = \int_\Omega \bar g f e^{-\varphi} \, d\lambda$.

1. $A^2(\Omega, \varphi)$ is a Hilbert space. For each compact $Q \subset \Omega$ there is $C$ with $\sup_Q \lvert f \rvert \le C \lVert f \rVert_\varphi$ for all $f \in A^2(\Omega, \varphi)$.
2. For each $w \in \Omega$ there is exactly one $K_{\varphi, w} \in A^2(\Omega, \varphi)$ with $f(w) = (K_{\varphi, w}, f)_\varphi$ for all $f \in A^2(\Omega, \varphi)$. With $K_\varphi(z, w) = K_{\varphi, w}(z)$ and the norm $\lVert \cdot \rVert_\varphi$, parts 1 to 4 of @thm:berg-kernel hold, with
$$ f(z) = \int_\Omega K_\varphi(z, w) \, f(w) \, e^{-\varphi(w)} \, d\lambda(w) . $$ {#eq:berg-weight}
3. Let $\Omega_0 \subseteq \Omega$ be open and not empty, and let $\varphi_0$ be such a weight on $\Omega_0$ with $\varphi \le \varphi_0$ on $\Omega_0$. Then $K_\varphi(z, z) \le K_{\varphi_0}(z, z)$ for all $z \in \Omega_0$.
4. The function $z \mapsto \log K_\varphi(z, z)$, with $\log 0 = -\infty$, is plurisubharmonic on $\Omega$. It may be $-\infty$ on a whole component.
:::

::: proof
*Part 1.* Choose $\delta > 0$ such that the set $Q_\delta$ of all points in the closed polydiscs with radii $\delta$ around the points of $Q$ is a compact subset of $\Omega$, and let $\varphi \le M$ on $Q_\delta$. Then $\lvert f \rvert^2 \le e^M \lvert f \rvert^2 e^{-\varphi}$ on $Q_\delta$. So @eq:hsev-l2-mean on these polydiscs gives the bound with $C^2 = e^M (\pi \delta^2)^{-n}$. In particular $\lVert f \rVert_\varphi = 0$ only for $f = 0$. A Cauchy sequence $(f_k)$ converges locally uniformly to some $f \in \mathcal{O}(\Omega)$. By @thm:mct-fatou $\lVert f - f_k \rVert_\varphi^2 \le \liminf_{l} \lVert f_l - f_k \rVert_\varphi^2$, and this tends to 0 for $k \to \infty$. So $f \in A^2(\Omega, \varphi)$ and $f_k \to f$ in this space.

*Parts 2 and 3.* The proofs of part 3 of @prop:berg-space and of @thm:berg-kernel use only the bound on compact sets and the completeness. In part 3 the restriction of $f$ to $\Omega_0$ does not have a larger norm, since $e^{-\varphi_0} \le e^{-\varphi}$.

*Part 4.* We have $\log K_\varphi(z, z) = \sup \{ \log \lvert f(z) \rvert^2 : \lVert f \rVert_\varphi \le 1 \}$. Each function $\log \lvert f \rvert^2$ is plurisubharmonic. The function $K_\varphi(z, z)$ is continuous and finite, so its logarithm is upper semicontinuous and less than $\infty$. Now use part 2 of @prop:plsh-calculus.
:::

::: example ex:berg-weight (A weight with a pole)
Let $\Omega = \Delta$ and $\varphi = \log \lvert z \rvert^2$. By @lem:dbar-vanish each $f \in A^2(\Delta, \varphi)$ has $f(0) = 0$. So $f = z g$, and $\lVert f \rVert_\varphi = \lVert g \rVert$ with $g \in A^2(\Delta)$. Hence the powers $z^k$ with $k \ge 1$ are a complete orthogonal system, with $\lVert z^k \rVert_\varphi^2 = \int_\Delta \lvert z \rvert^{2k-2} \, d\lambda = \frac{\pi}{k}$. So
$$ K_\varphi(z, w) = \frac1\pi \sum_{k=1}^\infty k \, (z \bar w)^k = \frac{z \bar w}{\pi (1 - z \bar w)^2} . $$
Here $K_\varphi(0, 0) = 0$, and $\log K_\varphi(z, z)$ is $-\infty$ at 0. On $\Delta$ we have $\varphi \le 0$, and indeed $K_\varphi(z, z) \le K_\Delta(z, z)$.
:::

::: check chk:berg-kernel
1. Let $f(z) = 1 + 2 i z$ on $\Delta$. Compute $(f, z)$ and $(z, f)$, and find the function $K_w$ for $w = \frac{i}{2}$.
2. Let $\Omega$ be the union of two disjoint open sets $\Omega_1$ and $\Omega_2$. What is $K_\Omega(z, w)$ for $z \in \Omega_1$ and $w \in \Omega_2$, and for $z, w \in \Omega_1$?
3. Which part of the proof of @prop:berg-weight fails if $\varphi$ is not bounded above near a point?
:::
