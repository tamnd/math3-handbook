---
title: Projective spaces and hypersurfaces
---

This section computes the Chern classes of the tangent bundle of $\mathbb{C}P^n$. Then it treats the zero set $X$ of a homogeneous polynomial of degree $d$. If $X$ is smooth, it is the zero set of a transverse section of a line bundle. So its normal bundle is known, and the Whitney formula gives the Chern classes of $TX$. The top class then gives the Euler characteristic of $X$, with no triangulation of $X$.

In this section $n \geq 1$, $\gamma$ is the tautological line bundle over $\mathbb{C}P^n$, and $h = c_1(\gamma^*) \in H^2(\mathbb{C}P^n)$, as in @eq:chcl-dual-line. By @eq:chcl-cpn-ring, $H^*(\mathbb{C}P^n) = \mathbb{Z}[h] / (h^{n+1})$. We view $\mathbb{C}P^n$ as $\operatorname{Gr}_1(\mathbb{C}^{n+1})$, with the complex charts and the orientation of @prop:chcl-charts. By the remark after that proposition, these are the holomorphic charts of Section 3.6, and $\langle h^n, [\mathbb{C}P^n] \rangle = 1$.

## The tangent bundle

::: proposition prop:chcl-projective (The Chern classes of projective space) {lean="none: Mathlib has no singular cohomology and no tangent bundle of complex projective space as a complex bundle"}
Let $n \geq 1$, and give $T\mathbb{C}P^n$ the complex structure of part 1 of @prop:chcl-charts.

1. $T\mathbb{C}P^n \oplus \varepsilon^1 \cong \gamma^* \oplus \cdots \oplus \gamma^*$, with $n + 1$ summands, as complex bundles.
2. $c(T\mathbb{C}P^n) = (1 + h)^{n+1}$, so $c_i(T\mathbb{C}P^n) = \binom{n+1}{i} h^i$ for each $i$.
3. $\langle c_n(T\mathbb{C}P^n), [\mathbb{C}P^n] \rangle = n + 1 = \chi(\mathbb{C}P^n)$.
:::

::: proof
*Part 1.* Let $\gamma^\perp$ be the complement of $\gamma$ in $\varepsilon^{n+1} = \mathbb{C}P^n \times \mathbb{C}^{n+1}$. By part 2 of @prop:chcl-charts, $T\mathbb{C}P^n \cong \operatorname{Hom}(\gamma, \gamma^\perp)$. The bundle $\operatorname{Hom}(\gamma, \gamma)$ has the section $\mathrm{id}$, with no zeros. So the map $(b, \lambda) \mapsto \lambda \, \mathrm{id}_{\gamma_b}$ from $\varepsilon^1$ is an isomorphism on each fibre, and it is an isomorphism $\varepsilon^1 \cong \operatorname{Hom}(\gamma, \gamma)$ by @lem:vbd-fibrewise-iso.

The natural isomorphism $\operatorname{Hom}(V, W \oplus W') \cong \operatorname{Hom}(V, W) \oplus \operatorname{Hom}(V, W')$ of linear algebra gives an isomorphism of bundles, as in Section 1.2. With part 3 of @prop:clsp-metric and @prop:clsp-functors, this gives
$$ T\mathbb{C}P^n \oplus \varepsilon^1 \cong \operatorname{Hom}(\gamma, \gamma^\perp) \oplus \operatorname{Hom}(\gamma, \gamma) \cong \operatorname{Hom}(\gamma, \gamma \oplus \gamma^\perp) \cong \operatorname{Hom}(\gamma, \varepsilon^{n+1}) . $$
The same isomorphism for $\varepsilon^{n+1} = \varepsilon^1 \oplus \cdots \oplus \varepsilon^1$ and the definition $\gamma^* = \operatorname{Hom}(\gamma, \varepsilon^1)$ give $\operatorname{Hom}(\gamma, \varepsilon^{n+1}) \cong \gamma^* \oplus \cdots \oplus \gamma^*$. All these maps are complex linear on the fibres.

*Part 2.* The space $\mathbb{C}P^n$ is a finite CW complex, so it is a base. By part 1 and @thm:chcl-axioms, $c(T\mathbb{C}P^n) = c(T\mathbb{C}P^n) \, c(\varepsilon^1) = c(\gamma^*)^{n+1} = (1 + h)^{n+1}$. The part of degree $2i$ is $\binom{n+1}{i} h^i$.

*Part 3.* By part 2, $c_n(T\mathbb{C}P^n) = (n + 1) h^n$, and $\langle h^n, [\mathbb{C}P^n] \rangle = 1$. By part 1 of @prop:chcl-real, $c_n(T\mathbb{C}P^n)$ is the Euler class of $T\mathbb{C}P^n$ with its complex orientation. This is the orientation of $\mathbb{C}P^n$, as Section 5.4 shows before @prop:chcl-charts. So @thm:thsm-tangent gives $\chi(\mathbb{C}P^n) = n + 1$.
:::

Milnor and Stasheff prove part 2 by the same isomorphisms, from $\operatorname{Hom}(\gamma, \gamma^\perp)$
 [@milnorstasheff1974, Theorem 14.10, p. 169]. The cells of $\mathbb{C}P^n$ give $\chi(\mathbb{C}P^n) = n + 1$ directly, since there is one cell in each even dimension from $0$ to $2n$. So part 3 is a check of the signs: the complex orientation, the normalization $c_1(\gamma^*) = h$ and the sign of $\langle h^n, [\mathbb{C}P^n] \rangle$ all agree.

Here are three consequences. First, $c_1(T\mathbb{C}P^n) = (n + 1) h \neq 0$. So $T\mathbb{C}P^n$ is not trivial, and no sum $T\mathbb{C}P^n \oplus \varepsilon^m$ is trivial. Second, part 2 of @prop:chcl-real gives $w(T\mathbb{C}P^n) = (1 + \bar h)^{n+1}$, where $\bar h$ is the reduction of $h$ modulo $2$. In particular $w_2(T\mathbb{C}P^n) = (n + 1) \bar h$, which is $0$ exactly if $n$ is odd. Third, for $n = 1$ part 2 reads $c_1(T\mathbb{C}P^1) = 2h$, and $\langle 2h, [\mathbb{C}P^1] \rangle = 2 = \chi(S^2)$.

For $n = 2$ we get $c(T\mathbb{C}P^2) = 1 + 3h + 3h^2$. The bundle $T\mathbb{C}P^2 \oplus \varepsilon^1$ is a sum of three line bundles, by part 1. An exercise shows that $T\mathbb{C}P^2$ itself is not a sum of two line bundles.

## Line bundles and homogeneous polynomials

For an integer $d \geq 1$, let $E_d = (\gamma^*)^{\otimes d}$. By @eq:chcl-tensor-lines and @eq:chcl-dual-line,
$$ c_1(E_d) = d h . $$ {#eq:chcl-ed}
Let $f$ be a homogeneous polynomial of degree $d$ in $z_0, \dots, z_n$, with complex coefficients. As in @eq:chcl-binary-section, for a line $L$ and a vector $v \neq 0$ of $L$ we put $s_f(L) = f(v) \, (v^*)^{\otimes d}$, where $v^* \in L^*$ is the form with $v^*(v) = 1$. The factors $\lambda^d$ and $\lambda^{-d}$ cancel again, so $s_f(L)$ depends only on $L$. The section $s_f$ is $0$ at $L$ exactly if $f$ is $0$ on $L$.

We make $E_d$ a smooth complex bundle. Let $U_j$ be the set of the lines $L = \mathbb{C} z$ with $z_j \neq 0$, and let $v_j(L) = z / z_j$, the vector of $L$ with the coordinate $1$ at $j$. On $U_j$ the chart of @prop:chcl-charts has the coordinates $w_l = z_l / z_j$ for $l \neq j$. The map $v_j$ is a frame of $\gamma$ over $U_j$, so $(v_j^*)^{\otimes d}$ is a frame of $E_d$, by @prop:clsp-functors. On $U_j \cap U_k$ we have $v_k = (z_j / z_k) \, v_j$, so
$$ (v_k^*)^{\otimes d} = (z_k / z_j)^d \, (v_j^*)^{\otimes d} . $$
The function $z_k / z_j$ is the coordinate $w_k$ of the chart on $U_j$, and it has no zero on $U_j \cap U_k$. So the transition functions are smooth, and these frames make $E_d$ a smooth complex bundle. In the frame $(v_j^*)^{\otimes d}$ the section $s_f$ is the function $\sigma_j = f(v_j)$. In the chart it is a polynomial in the coordinates $w_l$, so $s_f$ is smooth.

For $i = 0, \dots, n$ let $\partial_i f$ be the derivative of $f$ by $z_i$. We differentiate $f(t z) = t^d f(z)$ by $t$ at $t = 1$, and we get *Euler's formula*
$$ \sum_{i=0}^n z_i \, \partial_i f(z) = d \, f(z) . $$ {#eq:chcl-euler-formula}
We call the zero set $X = \{ \mathbb{C} z : f(z) = 0 \}$ a *smooth hypersurface of degree $d$* if the derivatives $\partial_0 f, \dots, \partial_n f$ have no common zero in $\mathbb{C}^{n+1} \setminus 0$. For $n = 1$ this condition says that $f$ has no multiple root on $\mathbb{C}P^1$, as in Section 5.1. For example, the *Fermat polynomial* $z_0^d + \cdots + z_n^d$ gives a smooth hypersurface, since its derivatives $d z_i^{d-1}$ are $0$ together only at $z = 0$.

## Smooth hypersurfaces

Let $X$ be a smooth hypersurface of degree $d$ in $\mathbb{C}P^n$, and let $i \colon X \to \mathbb{C}P^n$ be the inclusion. For $j = 0, \dots, n - 1$ let $a_j$ be the integer coefficients with
$$ (1 + h)^{n+1} (1 + d h)^{-1} = \sum_{j=0}^{n} a_j h^j \quad \text{in } H^*(\mathbb{C}P^n) . $$ {#eq:chcl-hyper-series}
The inverse exists, since $(1 + d h)^{-1} = \sum_{j=0}^n (-d h)^j$ because $h^{n+1} = 0$.

::: proposition prop:chcl-hypersurface (Smooth hypersurfaces) {lean="none: Mathlib has no singular cohomology and no complex submanifolds of projective space"}
Let $X \subseteq \mathbb{C}P^n$ be a smooth hypersurface of degree $d \geq 1$.

1. The section $s_f$ of $E_d$ is transverse to the zero section, and its zero set is $X$. So $X$ is a compact submanifold of real codimension $2$. It has a complex atlas, of complex dimension $n - 1$, and for $n = 1$ it is finite.
2. Orient $X$ by its complex atlas, and points with the sign $+1$. Then $X$ has the orientation of part 2 of @thm:thsm-zeros, for the complex orientation of $E_d$. So $d h \frown [\mathbb{C}P^n] = i_* [X]$, and $\langle i^* h^{n-1}, [X] \rangle = d$. For $n = 1$ the set $X$ has exactly $d$ points.
3. $TX \oplus (E_d|_X) \cong i^* T\mathbb{C}P^n$ as complex bundles. So $c(TX) = i^* \bigl( (1 + h)^{n+1} (1 + d h)^{-1} \bigr)$, and $c_j(TX) = a_j \, i^* h^j$.
4. $\chi(X) = d \, a_{n-1}$.
:::

::: proof
The plan of the proof is as follows.

1. Euler's formula shows that the derivative of $s_f$ at each zero is onto. The implicit function theorem gives complex charts of $X$.
2. The derivative of $s_f$ is complex linear, so the orientation rule @eq:thsm-normal-first gives the complex orientation.
3. Then @thm:thsm-zeros makes $d h$ the dual class of $X$, and a cap product gives the value $d$.
4. The derivative of $s_f$ splits $i^* T\mathbb{C}P^n$, and the Whitney formula and @thm:thsm-tangent give parts 3 and 4.

*Step 1.* Let $L \in X$. After a permutation of the coordinates, $L \in U_0$. In the chart on $U_0$, $v_0 = (1, w)$ with $w \in \mathbb{C}^n$, and $\sigma_0(w) = f(1, w)$. Its derivative at $w$ is the complex linear map $\dot w \mapsto \sum_{i \geq 1} \partial_i f(1, w) \, \dot w_i$. Suppose that it is $0$ at a zero $w$ of $\sigma_0$. Then $\partial_i f(1, w) = 0$ for $i \geq 1$, and @eq:chcl-euler-formula gives $\partial_0 f(1, w) = d f(1, w) = 0$. This is a common zero of all $\partial_i f$, which cannot occur. So the derivative is a complex linear map $\mathbb{C}^n \to \mathbb{C}$ other than $0$, and it is onto. Thus $s_f$ is transverse to the zero section. By part 2 of @thm:thsm-zeros, $X$ is a compact submanifold of real codimension $2$. For $n = 1$ it has the dimension $0$, so it is finite.

Let $n \geq 2$. After a second permutation, $\partial_n f(1, w) \neq 0$ at the point $w$. By the implicit function theorem, near $w$ the set $X$ is the graph of a smooth function $w_n = g(w_1, \dots, w_{n-1})$. Its derivative is $dg = - \partial_n f(1, w)^{-1} \sum_{i < n} \partial_i f(1, w) \, dw_i$, which is complex linear, so $g$ is holomorphic. So the map $(w_1, \dots, w_n) \mapsto (w_1, \dots, w_{n-1})$ is a chart of $X$ with values in $\mathbb{C}^{n-1}$, and its inverse is holomorphic. The transition map between two such charts is a composition of the inverse of one chart, a transition map of $\mathbb{C}P^n$ and a linear projection. So it is holomorphic, and these charts form a complex atlas. The tangent space $T_L X$ is the kernel of $ds_L$, a complex subspace of $T_L \mathbb{C}P^n$.

*Step 2.* Let $L \in X$. By Step 1, $ds_L \colon T_L \mathbb{C}P^n \to (E_d)_L$ is complex linear and onto, with the kernel $T_L X$. Choose $u$ with $ds_L(u) = e \neq 0$, and a complex basis $y_1, \dots, y_{n-1}$ of $T_L X$. The complex orientation of $(E_d)_L$ has the positive basis $e, i e$. By part 2 of @thm:thsm-zeros, the normal space $\nu_L$ is oriented by the isomorphism $ds_L|_{\nu_L}$. So its positive basis is $m_1, m_2$, with $ds_L(m_1) = e$ and $ds_L(m_2) = i e$. Both $m_1 - u$ and $m_2 - i u$ lie in the kernel $T_L X$.

So the basis $m_1, m_2, y_1, i y_1, \dots, y_{n-1}, i y_{n-1}$ comes from $u, i u, y_1, i y_1, \dots, y_{n-1}, i y_{n-1}$ by a change of basis with a triangular matrix and $1$ on the diagonal. Its determinant is $1$. The second basis is positive for the complex orientation of $T_L \mathbb{C}P^n$, which is the orientation of $\mathbb{C}P^n$. So the complex orientation of $T_L X$ satisfies @eq:thsm-normal-first. For $n = 1$, $\nu_L = T_L \mathbb{C}P^1$, and $ds_L$ preserves the complex orientations, so each point has the sign $+1$. The complex orientation of $TX$ is the orientation of $X$ by its atlas, as in Section 5.4.

*Step 3.* By part 1 of @prop:chcl-real and @eq:chcl-ed, the Euler class of $E_d$ with its complex orientation is $c_1(E_d) = d h$. By Step 2 and part 3 of @thm:thsm-zeros, $d h \frown [\mathbb{C}P^n] = i_* [X]$. So
$$ \langle i^* h^{n-1}, [X] \rangle = \langle h^{n-1}, i_* [X] \rangle = \langle h^{n-1}, d h \frown [\mathbb{C}P^n] \rangle = d \, \langle h^n, [\mathbb{C}P^n] \rangle = d , $$
by the rule $\langle b, a \frown x \rangle = \langle a \cup b, x \rangle$ of part 2 of @prop:pdual-cap-cup. For $n = 1$, $h^0 = 1$, and $\langle 1, [X] \rangle$ is the number of points of $X$, since each has the sign $+1$.

*Step 4.* Let $n \geq 2$. The manifold $X$ is compact, so $i^* T\mathbb{C}P^n$ has a Hermitian metric, by part 1 of @prop:clsp-metric. In a chart of Step 1 the inverse chart is $\psi(w') = (w', g(w'))$, with $w' = (w_1, \dots, w_{n-1})$. The derivatives $\partial \psi / \partial w_l$ for $l < n$ form a frame of $TX$ over the chart. So $TX$ is a complex subbundle of $i^* T\mathbb{C}P^n$. By part 3 of @prop:clsp-metric, $i^* T\mathbb{C}P^n \cong TX \oplus TX^\perp$. In the frames of Step 1, $ds_L$ is the matrix of the derivatives of $\sigma_0$ at $L$, which is continuous in $L$. So $ds$ is a bundle map $TX^\perp \to E_d|_X$. It is complex linear on each fibre, and injective since $TX^\perp$ meets the kernel $TX$ only in $0$. The fibres have the same dimension, so it is an isomorphism by @lem:vbd-fibrewise-iso. This proves the isomorphism of part 3.

Now $X$ is a base by @prop:clsp-bases. The Whitney formula and naturality give $i^* c(T\mathbb{C}P^n) = c(TX) \, c(E_d|_X) = c(TX) \, i^*(1 + d h)$. Multiply by $i^* (1 + d h)^{-1}$, and use part 2 of @prop:chcl-projective. This gives $c(TX) = i^* \sum_j a_j h^j$.

For part 4, the top class $c_{n-1}(TX)$ is the Euler class of $TX$ with the complex orientation, by part 1 of @prop:chcl-real. This is the orientation of $X$. The real dimension of $X$ is $2n - 2 \geq 2$, so @thm:thsm-tangent and Step 3 give
$$ \chi(X) = \langle c_{n-1}(TX), [X] \rangle = a_{n-1} \, \langle i^* h^{n-1}, [X] \rangle = d \, a_{n-1} . $$
For $n = 1$, $a_0 = 1$, and $\chi(X)$ is the number $d$ of the points of $X$.
:::

The case $n = 1$ completes the count of Section 5.1. A binary form of degree $d$ with no multiple root has exactly $d$ zeros on $\mathbb{C}P^1$, and $\langle e((\gamma^*)^{\otimes d}), [\mathbb{C}P^1] \rangle = d$. For each $n$, part 2 shows that $i_*[X] \neq 0$, so $X$ is not empty. The number $d = \langle i^* h^{n-1}, [X] \rangle$ is the *degree* of $X$. The proposition says nothing about the connectedness of $X$, and the rest of the chapter does not use it.

## Curves, surfaces and a threefold

@fig:chcl-euler shows the values of part 4 for curves and surfaces. For a curve in $\mathbb{C}P^2$ we have $(1 + h)^3 (1 - d h) = 1 + (3 - d) h$ modulo $h^2$. So
$$ c_1(TX) = (3 - d) \, i^* h , \qquad \chi(X) = d (3 - d) . $$
For $d = 1$ and $d = 2$ we get $\chi = 2$. For $d = 3$ we get $\chi = 0$, and $c_1(TX) = 0$. For $d = 4$ we get $\chi = -4$. A connected closed oriented surface of genus $g$ has $\chi = 2 - 2g$, and an exercise uses this to find the genus of a connected plane curve.

For a surface in $\mathbb{C}P^3$, $(1 + h)^4 (1 - d h + d^2 h^2) = 1 + (4 - d) h + (d^2 - 4 d + 6) h^2$ modulo $h^3$. So
$$ c(TX) = 1 + (4 - d) \, i^* h + (d^2 - 4 d + 6) \, i^* h^2 , \qquad \chi(X) = d (d^2 - 4 d + 6) . $$ {#eq:chcl-surface-chi}
For $d = 1, \dots, 6$ this gives $\chi = 3, 4, 9, 24, 55, 108$. For $d = 1$ the surface is a plane, a copy of $\mathbb{C}P^2$, and $\chi = 3$ agrees with part 3 of @prop:chcl-projective. For $d = 3$ we get the cubic surfaces of Section 5.1, with $\chi = 9$. For $d = 4$ we get $c_1(TX) = 0$ again.

::: figure fig:chcl-euler {fig=g11-chcl-euler width=0.9}
The Euler characteristic of a smooth hypersurface against its degree $d$. (a) Curves in $\mathbb{C}P^2$, with $\chi = d (3 - d)$. (b) Surfaces in $\mathbb{C}P^3$, with $\chi = d (d^2 - 4d + 6)$. The marked points have $c_1(TX) = 0$, that is, $d = n + 1$.
:::

For a threefold in $\mathbb{C}P^4$ of degree $5$, the series are $(1 + h)^5 = 1 + 5h + 10 h^2 + 10 h^3$ and $(1 + 5h)^{-1} = 1 - 5h + 25 h^2 - 125 h^3$ modulo $h^4$. Their product is $1 + 10 h^2 - 40 h^3$. So
$$ c(TX) = 1 + 10 \, i^* h^2 - 40 \, i^* h^3 , \qquad \chi(X) = 5 \cdot (-40) = -200 . $$
This is the quintic threefold of Section 5.1. In general $c_1(TX) = (n + 1 - d) \, i^* h$, so $c_1(TX) = 0$ exactly if $d = n + 1$. Section 5.9 computes these numbers with a program.

::: check chk:chcl-projective

1. Compute $c(T\mathbb{C}P^4)$, and check part 3 of @prop:chcl-projective for $n = 4$.
2. For which $n$ is $w_2(T\mathbb{C}P^n) = 0$? Use part 2 of @prop:chcl-real.
3. Let $X \subseteq \mathbb{C}P^2$ be a smooth conic, of degree $2$. Compute $c_1(TX)$ and $\langle c_1(TX), [X] \rangle$, and compare with $\mathbb{C}P^1$.
4. Show that $z_0 z_1 - z_2 z_3$ gives a smooth surface in $\mathbb{C}P^3$, and compute its Euler characteristic.
:::
