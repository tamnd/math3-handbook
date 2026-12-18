---
title: Solutions
---

## Check yourself

::: answer chk:vbd-pictures
1. Yes: $[-\pi, -2] = [-\pi + 2\pi, 2] = [\pi, 2]$ by the rule $[t + 2\pi, -v] = [t, v]$. No: $[3\pi, 2] = [\pi, -2]$, which is not $[\pi, 2]$.
2. A function $f$ gives a section when $[t + 2\pi, f(t + 2\pi)] = [t, f(t)]$, that is, $f(t + 2\pi) = -f(t)$. This holds for $\sin(t/2)$, which vanishes at $t = 0$, over the point $(1, 0)$. It fails for $\sin t$, which has the period $2\pi$.
3. At $(0, 1)$ the field $\partial_\theta = (-y, x)$ is $(-1, 0)$, so $c = 3$.
:::

::: answer chk:vbd-definition
1. $\Phi_\alpha \circ \Phi_\beta^{-1}(p, v) = (p, v/2)$, so $g_{\alpha\beta} = 1/2$.
2. With $\lVert \mathbf{u} \rVert^2 = 4$ and $\mathbf{u}\mathbf{u}^{\mathsf T} = \operatorname{diag}(4, 0)$, $g_{SN} = (4I - \operatorname{diag}(8, 0))/16 = \operatorname{diag}(-\tfrac14, \tfrac14)$. Its determinant is $-\tfrac{1}{16} = -1/\lVert \mathbf{u} \rVert^4$.
3. The Möbius band again. Replace $\Phi_1$ by $-\Phi_1$. The new transition function is $-g_{12}$, which is $1$ on $A$ and $-1$ on $B$, the cocycle @eq:vbd-mobius-cocycle.
:::

::: answer chk:vbd-sections
1. At $p = (\cos\theta, \sin\theta)$, $fs = (2 + \cos\theta)\,\partial_\theta$, so $c(p) = 2 + \cos\theta$. It is never $0$, so the single section $fs$ is a global frame of the line bundle $TS^1$.
2. At $x = 0$ the vector $x\,\partial/\partial y$ is $0$, so the first pair is not a basis there. For the second pair, the matrix of the components is $\begin{pmatrix} 1 & x \\ 0 & 1 \end{pmatrix}$, with determinant $1$ at each point.
3. At $q = 1$, $X_1 = i$, $X_2 = j$, $X_3 = k$, that is, $(0, 1, 0, 0)$, $(0, 0, 1, 0)$ and $(0, 0, 0, 1)$. They are a basis of $T_1S^3 = \{ x_1 = 0 \}$.
:::

::: answer chk:vbd-constructions
1. The ranks are $k + l$, $k$, $kl$ and $kl$.
2. Over $B$ the transition function is $\operatorname{diag}(-1, 1)$: the block $-1$ of $E_1$ and the block $1$ of $E_0$.
3. $v + cp = (1, 2, 2)$ with $v \perp p = (0, 0, 1)$ gives $c = 2$ and $v = (1, 2, 0)$.
:::

::: answer chk:vbd-normal
1. A curve in $\mathbb{R}^3$ has a normal bundle of rank $3 - 1 = 2$, and a surface in $\mathbb{R}^4$ one of rank $4 - 2 = 2$.
2. The frame is $p \mapsto (p, p)$, the gradient of $x^2 + y^2$ divided by $2$. Here $E(p, tp) = (1 + t)p$ is injective for $\lvert t \rvert < 1$, and fails for each larger $\varepsilon$, as for $S^2$. So the largest $\varepsilon$ is $1$, the radius of curvature.
3. $\cos\tfrac{t + 2\pi}{2} = -\cos\tfrac{t}{2}$ and $\sin\tfrac{t + 2\pi}{2} = -\sin\tfrac{t}{2}$, while $\cos t$ and $\sin t$ do not change. So each entry of $\mathbf{n}$ changes its sign.
:::

::: answer chk:vbd-tautological
1. $g_{12} = x^1/x^2 = 1/(-2) = -\tfrac12$.
2. Yes: changing $\mathbf{x}$ to $\lambda\mathbf{x}$ changes $x^1 \mathbf{x}/\lvert \mathbf{x} \rvert^2$ by the factor $\lambda^2/\lambda^2 = 1$. It vanishes on the set $\{ x^1 = 0 \}$, a copy of $\mathbb{R}P^{n-1}$, as @prop:vbd-tautological-nontrivial predicts.
3. The rank is $2$ and the base $\mathrm{Gr}(2, \mathbb{R}^4)$ has the dimension $2 \cdot 2 = 4$.
:::

::: answer chk:vbd-clutching
1. The loop $\operatorname{diag}(e^{s\cos\theta}, 1)\,R_3(\theta)$, for $0 \le s \le 1$, deforms $R_3$ to the given loop through invertible matrices, so by @lem:vbd-winding-homotopy the winding number is $w(R_3) = 3$.
2. $\epsilon(L) = (-1)(-1)(1) = 1$, so $L$ is trivial, the cylinder.
3. $R_m(\theta) R_l(\theta) = R_{m + l}(\theta)$, since rotations add their angles, so $w(R_m R_l) = m + l$ by @ex:vbd-winding-examples.
:::

## Exercises

::: solution exr:vbd-ts1-angle
The map is smooth and linear on each fibre, and it is a bijection on each fibre, since $\partial_\theta|_p \ne 0$ spans the line $T_pS^1$. By @lem:vbd-fibrewise-iso it is an isomorphism. It is the trivialization of @thm:vbd-frame-trivial for the frame $\partial_\theta$. Its inverse is $(p, c) \mapsto (p, c(-y, x))$ for $p = (x, y)$, a smooth map into $S^1 \times \mathbb{R}^2$.
:::

::: solution exr:vbd-mobius-not-cylinder
1. In $E_0 = S^1 \times \mathbb{R}$, the sign of $v$ is a continuous function with no zero on the complement of the zero section. So it is constant on each component, and both signs occur. Each of the two sets $S^1 \times (0, \infty)$ and $S^1 \times (-\infty, 0)$ is connected.
2. The path $\tau \mapsto [t + \tau, 1]$, for $0 \le \tau \le 2\pi$, avoids the zero section and ends at $[t + 2\pi, 1] = [t, -1]$. Each point $[s, v]$ with $v \ne 0$ is joined to $[s, \pm 1]$ by a segment in its fibre, and to $[t, \pm 1]$ along the band. So the complement is connected.
3. An isomorphism maps the zero section onto the zero section, since it is linear on each fibre. So it would map the complement in $E_0$ homeomorphically onto the complement in $E_1$, which is impossible by 1 and 2.
:::

::: solution exr:vbd-rank-sum
$TM \oplus T^*M$: rank $2n$, total space of dimension $3n$. $\mathrm{Hom}(TM, TM)$: rank $n^2$, dimension $n + n^2$. $TM \otimes TM \otimes T^*M$: rank $n^3$, dimension $n + n^3$. $\gamma^1_n$: rank $1$, dimension $n + 1$. $\gamma^2(\mathbb{R}^5)$: rank $2$ over a base of dimension $2 \cdot 3 = 6$, so dimension $8$. The normal bundle of a surface in $\mathbb{R}^5$: rank $3$, dimension $5$, the same as $\mathbb{R}^5$, as @thm:vbd-tubular needs.
:::

::: solution exr:vbd-frames
1. The components form the matrix
$$ g(p) = \begin{pmatrix} x/r & -y \\ y/r & x \end{pmatrix} , \qquad \det g(p) = \frac{x^2 + y^2}{r} = r > 0 . $$
So the two fields, which are smooth on $M$, are a basis at each point.
2. $\Phi^{-1}(p, \mathbf{c}) = c^1 X_1 + c^2 X_2$, whose components in the standard frame are $g(p)\mathbf{c}$. So $\Psi \circ \Phi^{-1}(p, \mathbf{c}) = (p, g(p)\mathbf{c})$, with the matrix above, and $\det g = r$.
3. On the unit circle the first column is $(\cos\theta, \sin\theta)$, so the winding number is $1$. By @lem:vbd-winding-homotopy this loop cannot be deformed to a constant inside $\mathrm{GL}(2, \mathbb{R})$.
:::

::: solution exr:vbd-tt2
1. The partial derivatives $\mathbf{x}_u$ and $\mathbf{x}_v$ of @eq:smf-torus are $2\pi$-periodic in $u$ and in $v$, so their values at a point do not depend on the angles chosen. Near each point, $(u, v)$ is a chart with the smooth inverse $\mathbf{x}$, and in this chart the fields are the coordinate fields $\partial/\partial u$ and $\partial/\partial v$, which are smooth.
2. $\mathbf{x}_u = (a + b\cos v)(-\sin u, \cos u, 0)$ and $\mathbf{x}_v = b(-\sin v\cos u, -\sin v\sin u, \cos v)$. They are orthogonal, and their lengths $a + b\cos v \ge a - b > 0$ and $b$ are positive. So they are a basis of each tangent plane, and @thm:vbd-frame-trivial applies.
3. On $T^n$ the fields $\partial_{\theta_m}$, the rotation field of the factor $m$, are smooth and a basis of $T_p T^n = T_{p_1}S^1 \oplus \dots \oplus T_{p_n}S^1$ at each point.
:::

::: solution exr:vbd-tm-cocycle
1. On $U_\alpha \cap U_\beta \cap U_\gamma$, $\varphi_\alpha \circ \varphi_\gamma^{-1} = (\varphi_\alpha \circ \varphi_\beta^{-1}) \circ (\varphi_\beta \circ \varphi_\gamma^{-1})$ near $\varphi_\gamma(p)$. The chain rule gives the Jacobian at $\varphi_\gamma(p)$ as the product of the Jacobian of the first factor at $\varphi_\beta(p)$ and that of the second at $\varphi_\gamma(p)$, which is $g_{\alpha\gamma} = g_{\alpha\beta} \, g_{\beta\gamma}$. Also $g_{\alpha\alpha}$ is the Jacobian of the identity, $I$.
2. $h_{\alpha\beta} h_{\beta\gamma} = (g_{\alpha\beta}^{-1})^{\mathsf T}(g_{\beta\gamma}^{-1})^{\mathsf T} = \big( g_{\beta\gamma}^{-1} g_{\alpha\beta}^{-1} \big)^{\mathsf T} = \big( (g_{\alpha\beta} g_{\beta\gamma})^{-1} \big)^{\mathsf T} = h_{\alpha\gamma}$.
3. $\det$ is multiplicative, so $\det g_{\alpha\beta} \det g_{\beta\gamma} = \det g_{\alpha\gamma}$. For the stereographic charts, $\det g_{SN} = -1/\lVert \mathbf{u} \rVert^4$ at each $\mathbf{u} \ne \mathbf{0}$, not only at the point of @chk:vbd-definition. Indeed $g_{SN} = (\lVert \mathbf{u} \rVert^2 I - 2\mathbf{u}\mathbf{u}^{\mathsf T})/\lVert \mathbf{u} \rVert^4$ by @eq:vbd-ts2-transition. The matrix in the numerator has the eigenvalues $-\lVert \mathbf{u} \rVert^2$ on $\mathbf{u}$ and $\lVert \mathbf{u} \rVert^2$ on $\mathbf{u}^\perp$, so its determinant is $-\lVert \mathbf{u} \rVert^4$. Dividing a $2 \times 2$ matrix by $\lVert \mathbf{u} \rVert^4$ divides the determinant by $\lVert \mathbf{u} \rVert^8$. So it is negative on the whole overlap. Chapter 9 reads this sign: the two charts have opposite orientations.
:::

::: solution exr:vbd-tautological-rp1
1. $U_1 = \{ [x^1 : x^2] : x^1 \ne 0 \}$ and $U_2 = \{ x^2 \ne 0 \}$. Their overlap is the set of the lines that are neither the $x^1$-axis nor the $x^2$-axis. The function $x^1/x^2$ is continuous on it with no zero. It takes both signs, at $[1 : 1]$ and $[1 : -1]$, so the overlap is not connected. It has the two components $\{ x^1/x^2 > 0 \}$ and $\{ x^1/x^2 < 0 \}$, each a copy of an open interval of angles.
2. This is the description of the components in 1.
3. Under $h$, the point $(\cos t, \sin t)$ goes to $[\cos\tfrac{t}{2} : \sin\tfrac{t}{2}]$, and $x^1/x^2 = \cot\tfrac{t}{2}$. This is positive for $0 < t < \pi$, the upper arc $A$, and negative for $\pi < t < 2\pi$, the lower arc $B$. Also $h^{-1}(U_1) = \{ t \ne \pi \}$ and $h^{-1}(U_2) = \{ t \ne 0 \}$, the sets $U_2$ and $U_1$ of @prop:vbd-mobius in the other order. With the signs $+$ on $A$ and $-$ on $B$, the pulled back cocycle is @eq:vbd-mobius-cocycle up to positive factors, as @prop:vbd-tautological-mobius predicts.
:::

::: solution exr:vbd-pullback-double
1. The fibre of $f^*E_1$ at $q$ is the fibre of $E_1$ at $f(q) = (\cos 2s, \sin 2s)$, which contains $[2s, 1]$. The angle $s$ is defined up to $2\pi$, and $s + 2\pi$ gives $[2s + 4\pi, 1] = [2s + 2\pi, -1] = [2s, 1]$. So $\sigma$ is well defined. It is smooth, since locally $s$ is a smooth function of $q$.
2. $\sigma$ has no zero, so $f^*E_1$ is trivial by @thm:vbd-frame-trivial.
3. No. For $f(z) = z^3$, a section is $q \mapsto (q, [3s, \lambda(s)])$, and $[3s + 6\pi, \lambda] = [3s, -\lambda]$. So $\lambda(s + 2\pi) = -\lambda(s)$, and $\lambda$ has a zero by the intermediate value theorem, as in @ex:vbd-mobius-section. In general $f^*E_1$ for $f(z) = z^m$ is trivial exactly when $m$ is even.
:::

::: solution exr:vbd-normal-level-set
1. This is the proof of @prop:vbd-normal-subbundle with the global map $F$ in place of the local one. Since $c$ is a regular value, the rows of $DF(p)$ are linearly independent at each $p \in M$, and they span $(\ker dF_p)^\perp = N_pM$.
2. For $S^{n-1} = F^{-1}(1)$ with $F = \lvert \mathbf{x} \rvert^2$ on $\mathbb{R}^n$, the frame is $\nabla F = 2p$. For the torus, with $\rho = \sqrt{x^2 + y^2}$ and $F = (\rho - 2)^2 + z^2$, it is $\nabla F = 2\big( (\rho - 2)x/\rho, \ (\rho - 2)y/\rho, \ z \big)$, which is not zero on the torus.
3. At $s = 0$,
$$ \mathbf{x}_t \times \mathbf{x}_s = 2\big( \cos t \sin\tfrac{t}{2}, \ \sin t \sin\tfrac{t}{2}, \ -\cos\tfrac{t}{2} \big) , $$
a vector of length $2$. The change $t \mapsto t + 2\pi$ changes the signs of $\sin\tfrac{t}{2}$ and $\cos\tfrac{t}{2}$, so $\mathbf{N}(t + 2\pi) = -\mathbf{N}(t)$. If the surface were $F^{-1}(c)$ for a regular value $c$, then $\nabla F / \lvert \nabla F \rvert$ would be a continuous unit normal on it. The function $t \mapsto \mathbf{N}(t) \cdot \nabla F / \lvert \nabla F \rvert$ at $\mathbf{x}(t, 0)$ takes the values $\pm 1$ and is continuous, so it is constant. But its values at $t$ and $t + 2\pi$, at the same point, are opposite.
:::

::: solution exr:vbd-tsn-sum
The proof of @prop:vbd-ts2-sum works word for word: if $v + cp = 0$ with $v \perp p$ and $\lvert p \rvert = 1$, then $c = 0$ and $v = 0$, and both fibres have dimension $n + 1$. Since $NS^n$ is the trivial line bundle with the frame $p \mapsto (p, p)$, $TS^n \oplus NS^n \cong TS^n \oplus \varepsilon^1$ is trivial. So $TS^n$ is stably trivial. It is trivial for $n = 1$ and $n = 3$ by @sec:vbd-sections, for $n = 7$ by the octonions, and for no other $n \ge 1$, by the theorem of Bott, Milnor and Kervaire quoted there. This chapter proves that $TS^2$ is not trivial.
:::

::: solution exr:vbd-ts3-quaternion
1. $qi = (x_1 + x_2 i + x_3 j + x_4 k)i = -x_2 + x_1 i + x_4 j - x_3 k$, since $ji = -k$ and $ki = j$. In the same way $qj = -x_3 - x_4 i + x_1 j + x_2 k$ and $qk = -x_4 + x_3 i - x_2 j + x_1 k$. So
$$ Y_1 = (-x_2, x_1, x_4, -x_3) , \quad Y_2 = (-x_3, -x_4, x_1, x_2) , \quad Y_3 = (-x_4, x_3, -x_2, x_1) . $$
As in @prop:vbd-ts3-trivial, $\langle qa, qb \rangle = \operatorname{Re}(qa\bar{b}\bar{q}) = \operatorname{Re}(a\bar{b})$ for $\lvert q \rvert = 1$, so $q, qi, qj, qk$ are orthonormal, and $Y_1, Y_2, Y_3$ is a global frame.
2. $q e_m = (q e_m \bar{q}) q$ for $e_m \in \{ i, j, k \}$, and $q e_m \bar{q}$ is an imaginary quaternion, $\sum_l A_{lm} e_l$. So $Y_m = \sum_l A_{lm} e_l q = \sum_l A_{lm} X_l$.
3. With $q = \cos\alpha + i\sin\alpha$: $qi\bar{q} = i$, $qj\bar{q} = \cos 2\alpha \, j + \sin 2\alpha \, k$ and $qk\bar{q} = -\sin 2\alpha \, j + \cos 2\alpha \, k$. So
$$ A(q) = \begin{pmatrix} 1 & 0 & 0 \\ 0 & \cos 2\alpha & -\sin 2\alpha \\ 0 & \sin 2\alpha & \cos 2\alpha \end{pmatrix} , $$
the rotation about the axis $i$ by the angle $2\alpha$. The two frames agree at $q = \pm 1$ and turn against each other twice as fast as $q$ moves.
:::

::: solution exr:vbd-tube-curve
1. $(U \cdot T)' = U' \cdot T + U \cdot T' = -(U \cdot T') + U \cdot T' = 0$, since $T \cdot T = 1$. So $U \cdot T = 0$. Then $(U \cdot U)' = 2U \cdot U' = -2(U \cdot T')(U \cdot T) = 0$. For $W$: $W' = T' \times U + T \times U' = T' \times U$, since $U'$ is parallel to $T$. Write $T' = (T' \cdot U)U + (T' \cdot W)W$, which holds since $T' \perp T$. Then $T' \times U = (T' \cdot W)\,W \times U = -(T' \cdot W)\,T$.
2. $U(L)$ is a unit vector orthogonal to $T(L) = T(0)$, and $U(0), W(0)$ is an orthonormal basis of that plane.
3. By uniqueness, the solution $U$ continued past $L$ satisfies $U(t + L) = \cos\alpha \, U(t) + \sin\alpha \, W(t)$, and $W(t + L) = -\sin\alpha \, U(t) + \cos\alpha \, W(t)$, since both sides solve the same linear equation with the same value at $t = 0$. Then
$$ V(t + L) = \cos(\tfrac{\alpha t}{L} + \alpha)\big( \cos\alpha \, U + \sin\alpha \, W \big) - \sin(\tfrac{\alpha t}{L} + \alpha)\big( -\sin\alpha \, U + \cos\alpha \, W \big) = V(t) , $$
by the addition formulas. So $V$ is a smooth unit normal field on $C$, and $V, T \times V$ is an orthonormal frame of $NC$.
4. The frame gives the trivialization $NC \cong C \times \mathbb{R}^2$, $(p, aV + bZ) \mapsto (p, (a, b))$ with $Z = T \times V$. It sends $NC_\varepsilon$ onto $C \times \{ a^2 + b^2 < \varepsilon^2 \}$, a copy of $S^1 \times D^2$. By @thm:vbd-tubular, $E$ maps $NC_\varepsilon$ diffeomorphically onto the tube $U_\varepsilon$ for small $\varepsilon$.
:::

::: solution exr:vbd-line-bundles
1. Let $(\Phi_\alpha)$ be the trivializations, over $U_\alpha$, and $\sigma_\alpha = \Phi_\alpha^{-1}(\cdot, 1)$. Let $(\psi_\alpha)$ be a smooth partition of unity with $\operatorname{supp}\psi_\alpha \subseteq U_\alpha$, by @thm:pou-partition-exists, and $s = \sum_\alpha \psi_\alpha \sigma_\alpha$, a locally finite sum. At $p \in U_\beta$, $\Phi_\beta(s(p)) = (p, \sum_\alpha \psi_\alpha(p) g_{\beta\alpha}(p))$, a sum of terms that are not negative, with at least one positive term. So $s$ has no zero.
2. If $L$ has the transition functions $g_{\alpha\beta}$, then $L \otimes L$ has $g_{\alpha\beta}^2 > 0$, so 1 applies.
3. At $t + 2\pi$ the vector $(\cos\tfrac{t + 2\pi}{2}, \sin\tfrac{t + 2\pi}{2})$ is $-(\cos\tfrac{t}{2}, \sin\tfrac{t}{2})$, so $s_1[t + 2\pi] = [t + 2\pi, -(\cos\tfrac{t}{2}, \sin\tfrac{t}{2})] = s_1[t]$. The same holds for $s_2$. The two vectors are orthonormal, so $s_1, s_2$ is a global frame, and $E_1 \oplus E_1$ is trivial by @thm:vbd-frame-trivial. The frame turns through half a revolution as $t$ goes round, exactly the twist that each copy of $E_1$ needs.
:::

::: solution exr:vbd-clutching-ts2
1. The transition from $\varphi_N$ to $\bar\varphi_S$ is $\rho \circ (\mathbf{u} \mapsto \mathbf{u}/\lVert \mathbf{u} \rVert^2)$, whose Jacobian is $\rho \, g_{SN}$, since $\rho$ is linear. On the equator,
$$ \rho \, c_{TS^2}(\theta) = \begin{pmatrix} -\cos 2\theta & -\sin 2\theta \\ \sin 2\theta & -\cos 2\theta \end{pmatrix} , $$
which is the rotation by the angle $\alpha$ with $\cos\alpha = -\cos 2\theta$ and $\sin\alpha = \sin 2\theta$, that is, $\alpha = \pi - 2\theta$.
2. Its first column $(\cos(\pi - 2\theta), \sin(\pi - 2\theta))$ turns twice clockwise, so the winding number is $-2$, and the determinant of a rotation is $1$.
3. The first column of $BA$ is $B$ applied to the first column of $A$. A reflection reverses the sense of the turning, so $w(BA) = -w(A)$. The first column of $AB$ is $A(B\mathbf{e}_1)$. The winding number of the loop $A(\theta)\mathbf{v}$ does not depend on the fixed vector $\mathbf{v} \ne \mathbf{0}$: move $\mathbf{e}_1$ to $\mathbf{v}$ along a path $\mathbf{v}_s$ that avoids $\mathbf{0}$. The loops $A(\theta)\mathbf{v}_s$ avoid $\mathbf{0}$, and the proof of @lem:vbd-winding-homotopy applies to them. So $w(AB) = w(A)$. The sign of the winding number depends on the orientation of the chart that reads it.
4. The derivative of $1/u$ is $-1/u^2$, and on $u = e^{i\theta}$ this is $-e^{-2i\theta} = e^{i(\pi - 2\theta)}$. Multiplication by $e^{i\alpha}$ is the rotation by $\alpha$, which agrees with 1.
:::

::: solution exr:vbd-steenrod
In Part I Steenrod defines a coordinate bundle by a bundle space $B$, a base space $X$, a projection $p$, a fibre $Y$ and a group $G$ of homeomorphisms of $Y$. It also has a covering of $X$ by open sets $V_j$ and coordinate functions $\phi_j \colon V_j \times Y \to p^{-1}(V_j)$. Over $x \in V_i \cap V_j$ the map $g_{ji}(x) = \phi_{j, x}^{-1} \phi_{i, x}$ is an element of $G$, and it depends continuously on $x$. These coordinate transformations satisfy $g_{kj}(x) g_{ji}(x) = g_{ki}(x)$ on triple overlaps, which is @eq:vbd-cocycle with the group $G$ in place of $\mathrm{GL}(k, \mathbb{R})$ and the indices in the other order. In the existence theorem he builds the bundle space from the disjoint union of the sets $V_j \times Y$, by gluing the points over the same $x$ through the coordinate transformations, the construction of @thm:vbd-cocycle. In Part II he covers a sphere $S^n$ by two sets whose overlap contains the equator $S^{n-1}$. The bundle is fixed by one coordinate transformation on the equator $S^{n-1}$, and Steenrod calls a map $T \colon S^{n-1} \to G$ of this kind its characteristic map. For $n = 2$ and $G = \mathrm{GL}(k, \mathbb{R})$ this is the clutching function of @def:vbd-clutching, and Steenrod classifies the bundles over $S^n$ by the homotopy classes of characteristic maps, up to the action of the components of $G$.
:::

::: solution exr:vbd-milnorstasheff
Section 2 defines a real vector bundle by a total space, a base space, a projection and a vector space structure on each fibre, with local triviality. The first examples are the trivial bundle, the tangent bundle and the normal bundle of a smooth manifold in a Euclidean space, and the canonical line bundle $\gamma^1_n$ over $\mathbb{R}P^n$, the bundle of @def:vbd-tautological. The proof that $\gamma^1_n$ is not trivial for $n \ge 1$ is the proof of @prop:vbd-tautological-nontrivial: a section gives a continuous function on $S^n$ with $t(-x) = -t(x)$, which has a zero since $S^n$ is connected. They also prove that a bundle of rank $n$ is trivial exactly when it has $n$ sections that are linearly independent at each point, @thm:vbd-frame-trivial. Section 3 builds new bundles: the restriction to a subset, the induced bundle $f^*\xi$, the Cartesian product $\xi_1 \times \xi_2$ over $B_1 \times B_2$, and the Whitney sum. The Whitney sum of two bundles over $B$ is the pullback of $\xi_1 \times \xi_2$ by the diagonal map $d(b) = (b, b)$. Its fibre over $b$ is the fibre of the product over $(b, b)$, which is $F_b(\xi_1) \times F_b(\xi_2)$, the sum of @def:vbd-whitney-sum. In local trivializations the transition functions are the block matrices @eq:vbd-sum-transition, so the two definitions give isomorphic bundles.
:::

::: solution exr:vbd-compute
1. The true step from one sample to the next is $4\pi/n$, and the code reads it in $(-\pi, \pi]$. For $n = 5$, $8$ and $100$ the true step is less than $\pi$, the code reads it correctly, and the sum of the $n$ steps is $4\pi$, so the output is $2$. For $n = 3$ the true step $4\pi/3$ is read as $4\pi/3 - 2\pi = -2\pi/3$, and three such steps give $-2\pi$, so the output is $-1$. For $n = 4$ the true step is exactly $\pi$, the edge of the interval. Here the cross product of two samples is $0$ in exact arithmetic, and its sign after rounding decides whether the step reads $\pi$ or $-\pi$. In the test run the output is $2.000000$, but this is luck, not a reliable answer. For a loop that turns at constant speed, like this one, the rule is that $n$ must be larger than twice the winding number. For other loops $n$ must be much larger.
2. The loop `func(t float64) Mat2 { return Mul(Mat2{{1, 0}, {0, -1}}, TS2Clutching(1)(t)) }` gives `-2.000000000000` with the determinant sign $1$ for $n = 100$, as in @exr:vbd-clutching-ts2. The test `TestWinding` checks this value.
3. The loop $R_1 \operatorname{diag}(1, -1) R_1^{-1}$ is the reflection in the line at the angle $\theta$, the matrix $\begin{pmatrix} \cos 2\theta & \sin 2\theta \\ \sin 2\theta & -\cos 2\theta \end{pmatrix}$. Its first column $(\cos 2\theta, \sin 2\theta)$ turns twice, so `Winding` returns $2$ with the sign $-1$. It is $-c_{TS^2}$, the clutching function @eq:vbd-ts2-clutching times the constant matrix $-I$, which is the rotation by $\pi$. A constant rotation turns each first column by the same angle, so it does not change the winding number.
:::

::: solution exr:vbd-lean
The instance `Bundle.Trivial.vectorBundle` of Mathlib proves the statement, and `inferInstance` finds it.

```lean
example (B F : Type*) [TopologicalSpace B] [NormedAddCommGroup F] [NormedSpace ℝ F] :
    VectorBundle ℝ F (Bundle.Trivial B F) :=
  Bundle.Trivial.vectorBundle ℝ B F
```

The product bundle has one trivialization, `Bundle.Trivial.trivialization B F`, over all of $B$. Its coordinate change with itself is the identity of $F$, the constant cocycle $I$ of @ex:vbd-product. The smooth version, for a manifold $B$, is the instance `Bundle.Trivial.contMDiffVectorBundle`.
:::
