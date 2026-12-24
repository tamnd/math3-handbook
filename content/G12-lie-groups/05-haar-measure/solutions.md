---
title: Answers and solutions
---

## Check yourself

::: answer chk:lhaa-opening
1. Yes. By @eq:lhaa-angle the probability is $1 - (\frac{\pi}{2} - 1)/\pi = \frac12 + \frac1\pi \approx 0.818$.
2. The points whose real part is at least $\cos 5^\circ$ in absolute value, because $q$ and $-q$ give the same rotation.
3. Yes. The map $q \mapsto qp$ is linear on $\mathbb{R}^4$ and preserves the length too, so it preserves $\sigma$.
:::

::: answer chk:lhaa-existence
1. In the two exchanges of the integrals, and where we show that $D$ is a Borel function. Each time @thm:fub-tonelli needs σ-finite measures.
2. The form $a^{-1}da \wedge a^{-1}db$. Both factors are left-invariant.
3. For $h \in H$ and a Borel set $A \subseteq H$ we have $hA \subseteq H$ and $\mu_G(hA) = \mu_G(A)$. Compact subsets of $H$ have a finite measure, and $\mu_G(H) > 0$ because $H$ is open and not empty.
:::

::: answer chk:lhaa-modular
1. $3$, $6$ and $\frac32$.
2. By @prop:lhaa-modular and @eq:gliea-ad-exp $\Delta_G(\exp X) = e^{-\operatorname{tr}\operatorname{ad} X}$. If $\Delta_G = 1$, all these traces are $0$. If they are $0$, then $\Delta_G = 1$ at all $\exp X$, and these elements generate $G$.
3. For $n \ge 2$ the algebra $\mathfrak{sl}(n, \mathbb{R})$ is semisimple, and for $n = 1$ the group has one element. For $GL(n, \mathbb{R})$ the map $\operatorname{Ad}(g)$ is $X \mapsto gXg^{-1}$ on the $n \times n$ matrices. Its determinant is $(\det g)^n(\det g)^{-n} = 1$.
:::

::: answer chk:lhaa-formulas
1. Those with $\beta$ near $0$ or $\pi$. They leave $\mathbf{e}_3$ almost fixed or almost reverse it.
2. $j(X) = |(1 - e^{-x})/x|$ with the value $1$ at $x = 0$. The right Haar measure has the density $j(-X) = |(e^x - 1)/x|$.
3. The map $\exp$ is not injective there. The turn about $\mathbf{n}$ by $\theta > \pi$ is the turn about $-\mathbf{n}$ by $2\pi - \theta$. The formula would count almost all rotations twice and give the total mass $16\pi^2$.
:::

::: answer chk:lhaa-quotients
1. $\mu_G$ is Lebesgue measure, and $\mu_H$ is the number of the elements. So $\lambda$ is Lebesgue measure on the square $[0, 1)^2$, and the formula says $\int_{\mathbb{R}^2} f \, dx = \int_{[0,1)^2} \sum_{k \in \mathbb{Z}^2} f(x + k) \, dx$.
2. $G/H$ is a Lie group by @cor:gsub-quotient-group. An element $g$ acts on it as the left multiplication by $gH$. So the left Haar measure of $G/H$ is $G$-invariant, and @thm:lhaa-quotient-measure gives $\Delta_G = \Delta_H$ on $H$.
3. No. If the two points have the angles $s$ and $t$, then $|p| = r|\cos\frac{s - t}{2}|$. This is not uniform on $[0, r]$. For example, $|p| \le r/2$ has the probability $\frac13$ and not $\frac12$.
:::

::: answer chk:lhaa-averaging
1. The integral is finite because the integrand is continuous on a compact set of finite measure. The measure is right-invariant because $G$ is unimodular.
2. The mean commutes with all rotations, so it is $cI$ by @ex:lhaa-trace. It has the trace of $B$. So it is $\frac13(\operatorname{tr} B)I$.
3. No. The center is $0$, so $\kappa$ would be negative definite by @thm:lhaa-compact-algebra. But for $v_2$ with $[v_1, v_2] = v_2$ we have $(\operatorname{ad} v_2)^2 = 0$, so $\kappa(v_2, v_2) = 0$.
:::

::: answer chk:lhaa-random
1. It is $0$. Multiply from the right by $\operatorname{diag}(-1, 1, \dots, 1)$. This changes the sign of $g_{11}$ and not that of $g_{12}$.
2. The step "Invariant", for $n \ge 2$. The density is constant on a cube and $0$ outside, and $M \mapsto AM$ does not preserve the cube.
3. For $i \ne j$ the mean of $g_{ii}g_{jj}$ is $0$, by a change of the sign of the $i$-th row. So the mean is $n \cdot \frac1n = 1$.
:::

::: answer chk:lhaa-computing
1. For odd $n$, because the determinant is $(-1)^{n-1}$ with probability $1$.
2. $2 + 3 + \dots + n = \frac{n(n + 1)}{2} - 1$ numbers against $n^2$.
3. Those with $|x| > 1$, and $x = 0$. The other points are uniform in the ball, so their direction is uniform on $S^3$.
:::

## Exercises

::: solution exr:lhaa-real-complex
Multiplication by $c$ has the determinant $c$ on $\mathbb{R}$ and $|c|^2$ on $\mathbb{C} = \mathbb{R}^2$. So $\frac{dx}{|x|}$ and $\frac{dx \, dy}{x^2 + y^2}$ are Haar measures by @thm:cvar-change-of-variables.
:::

::: solution exr:lhaa-other-coordinates
As in @ex:lhaa-axb the measures $da \, db/a^2$ and $da \, db/|a|$ are left and right Haar measures for $a \ne 0$. Here $b = as$. For fixed $a$ we have $db = |a| \, ds$ as measures, so $da \, db = |a| \, da \, ds$. The left Haar measure is $\frac{da \, ds}{|a|}$, and the right one is $da \, ds$.
:::

::: solution exr:lhaa-gl
In the order $x_{11}, x_{21}, x_{12}, x_{22}$ of the entries the map $x \mapsto gx$ has the matrix $\begin{pmatrix} g & 0 \\ 0 & g \end{pmatrix}$. In the order $x_{11}, x_{12}, x_{21}, x_{22}$ the map $x \mapsto xg$ has the matrix $\begin{pmatrix} g^{\mathsf{T}} & 0 \\ 0 & g^{\mathsf{T}} \end{pmatrix}$. Both have the determinant $(\det g)^2$. The factor $|\det x|^{-2}$ is multiplied by $|\det g|^{-2}$ in both cases, so the measure is invariant.

A complex linear map with the determinant $d$ has the real determinant $|d|^2$. So $x \mapsto gx$ on $\mathbb{C}^{n^2}$ has the real determinant $|\det g|^{2n}$, and the Haar measure is $|\det x|^{-2n} \, dx$.
:::

::: solution exr:lhaa-traces
Let $c = \cos\theta$, so $\operatorname{tr} g = 1 + 2c$ with the density $(1 - c)/\pi$ of $\theta$. On $[0, \pi]$ the means of $c$, $c^2$ and $c^3$ for the uniform density $1/\pi$ are $0$, $\frac12$ and $0$. We have $(1 + 2c)(1 - c) = 1 + c - 2c^2$ with the mean $0$, and $(1 + 2c)^2(1 - c) = 1 + 3c - 4c^3$ with the mean $1$. The second number agrees with @ex:lhaa-trace.
:::

::: solution exr:lhaa-triangular
$G$ is an open set in the space of the upper triangular matrices. Let $g \in G$ have the diagonal $s_1, \dots, s_n$. The map $x \mapsto gx$ acts on the column $(x_{1j}, \dots, x_{jj})$ by the upper left $j \times j$ block of $g$. Its determinant is $\prod_j s_1 \cdots s_j = \prod_i s_i^{n-i+1}$. The map $x \mapsto xg$ acts on the row $(x_{ii}, \dots, x_{in})$ by the lower right block, so its determinant is $\prod_i s_i \cdots s_n = \prod_i s_i^i$. The product $gx$ has the diagonal $s_it_i$. So a left and a right Haar measure are
$$ \prod_i t_i^{-(n-i+1)} \, dx \qquad \text{and} \qquad \prod_i t_i^{-i} \, dx . $$
By part 2 of @prop:lhaa-modular the second is $\Delta_G^{-1}$ times the first, up to a factor that is $1$ at $e$. So $\Delta_G(x) = \prod_i t_i^{2i-n-1}$. For $n = 2$ this is $t_2/t_1$.
:::

::: solution exr:lhaa-small-angle
By @eq:lhaa-angle the probability is $(t - \sin t)/\pi$. Since $\sin t = t - t^3/6 + \cdots$, this is about $t^3/(6\pi)$. In the ball of rotation vectors the density @eq:lhaa-so3-density is near $1$ for small $\theta$. The ball of radius $t$ has the volume $\frac43\pi t^3$, and the total mass is $8\pi^2$. The quotient is $t^3/(6\pi)$.

For the median we solve $t - \sin t = \frac{\pi}{2}$ and get $t \approx 2.30988$, which is $132.35^\circ$.
:::

::: solution exr:lhaa-line-measure
The group $M$ acts transitively on the lines, and the lines with $\varphi$ and $p$ are the points of $M/H$, where $H$ is the closed group of the motions that map one line to itself. The measure $dp \, d\varphi$ is an invariant Radon measure by @ex:lhaa-lines. So by @thm:lhaa-quotient-measure each other one is a multiple of it.

The measure $|p| \, dp \, d\varphi$ is not invariant. The lines with $|p| \le 1$ have the measure $\pi$ for it. A translation by $v$ with $0 < |v| \le 1$ maps them to the lines with $|p - s| \le 1$, where $s = v_1\cos\varphi + v_2\sin\varphi$. For fixed $\varphi$ we have $\int_{s-1}^{s+1} |p| \, dp = 1 + s^2$. So the measure after the translation is $\int_0^\pi (1 + s^2) \, d\varphi > \pi$. This measure belongs to another random choice: the foot of the perpendicular from $0$ is a uniform point of the disk.
:::

::: solution exr:lhaa-perfect
$\Delta_G$ is a homomorphism to a commutative group. So it is $1$ on each commutator $xyx^{-1}y^{-1}$, and hence on the group that they generate.

If $\mathfrak{g} = [\mathfrak{g}, \mathfrak{g}]$, then each $\operatorname{ad} X$ is a sum of maps $\operatorname{ad}[Y, Z] = \operatorname{ad} Y\operatorname{ad} Z - \operatorname{ad} Z\operatorname{ad} Y$, and these have the trace $0$. So $\det\operatorname{Ad}(\exp X) = e^{\operatorname{tr}\operatorname{ad} X} = 1$. The elements $\exp X$ generate the connected group $G$, and $\Delta_G = 1$.
:::

::: solution exr:lhaa-unique-product
Let $\langle\ ,\ \rangle$ and $\langle\ ,\ \rangle'$ be invariant scalar products. There is a map $S$ of $\mathfrak{g}$, symmetric for the first one, with $\langle X, Y \rangle' = \langle SX, Y \rangle$. For all $X, Y, Z$
$$ \langle S[X, Y], Z \rangle = \langle [X, Y], Z \rangle' = -\langle Y, [X, Z] \rangle' = -\langle SY, [X, Z] \rangle = \langle [X, SY], Z \rangle . $$
So $S$ commutes with all $\operatorname{ad} X$. $S$ has a real eigenvalue $c$, and its eigenspace is an ideal and not $0$. So it is $\mathfrak{g}$, and $\langle X, Y \rangle' = c\langle X, Y \rangle$.

On $\mathfrak{su}(2) \cong \mathbb{R}^3$ with the vector product, an ideal that contains $X \ne 0$ contains all vectors orthogonal to $X$, and then all vectors. So the first part applies. Both $-\kappa$ and $-\operatorname{tr}(XY) = \operatorname{tr}(XY^*)$ are invariant scalar products. Let $X = \frac12\operatorname{diag}(i, -i)$. The eigenvalues of $\operatorname{ad} X$ are $0$ and $\pm i$, so $\kappa(X, X) = -2$. Also $\operatorname{tr} X^2 = -\frac12$. So $-\kappa(X, Y) = -4\operatorname{tr}(XY)$.
:::

::: solution exr:lhaa-su2-mass
We take the basis $i, j, k$ of the imaginary quaternions. It is orthonormal in $\mathbb{R}^4$, and left multiplication preserves the length, so $|\omega|$ is the surface measure $\sigma$. For a unit vector $\mathbf{n}$ we have $\exp(t\mathbf{n}) = \cos t + \sin t \, \mathbf{n}$. So $\exp$ is injective on the ball $|X| < \pi$, and its image is $S^3$ without the point $-1$. Since $[X, Y] = XY - YX = 2X \times Y$, the eigenvalues of $\operatorname{ad} X$ for $|X| = t$ are $0$ and $\pm 2it$. So $j(X) = (\sin t/t)^2$, and the total mass is
$$ \int_0^\pi 4\pi t^2 \, \frac{\sin^2 t}{t^2} \, dt = 4\pi \cdot \frac{\pi}{2} = 2\pi^2 . $$
The homomorphism $\rho$ maps $\exp(t\mathbf{n})$ to the turn by $2t$ about $\mathbf{n}$. So $d\rho$ doubles each vector and multiplies the volume by $8$, and $\rho$ takes each value twice. This gives $\frac12 \cdot 8 \cdot 2\pi^2 = 8\pi^2$.
:::

::: solution exr:lhaa-first-coordinate
We argue as in @ex:lhaa-angle. Let $u_1 = \cos\psi$ with $0 < \psi < \pi$. The points with a fixed $\psi$ form a sphere of dimension $n - 2$ and radius $\sin\psi$. So the density of $\psi$ is a multiple of $\sin^{n-2}\psi$. With $x = \cos\psi$ and $|dx| = \sin\psi \, d\psi$ the density of $u_1$ is a multiple of $(1 - x^2)^{(n-3)/2}$ on $(-1, 1)$. The total mass must be $1$, so we get
$$ n = 2 \colon \; \frac{1}{\pi\sqrt{1 - x^2}} , \qquad n = 3 \colon \; \frac12 , \qquad n = 4 \colon \; \frac2\pi\sqrt{1 - x^2} . $$
Only for $n = 3$ is $u_1$ uniform. This fits with $\cos\beta$ in @ex:lhaa-euler.
:::

::: solution exr:lhaa-fixed-point
Choose $x_0 \in C$, and let $p = \int_G gx_0 \, dg \in \mathbb{R}^N$.

*$p$ is in $C$.* If not, let $c$ be the point of $C$ that is nearest to $p$, and let $\ell(x) = \langle x - c, p - c \rangle$. Then $\ell \le 0$ on $C$ because $C$ is convex, and $\ell(p) > 0$. But $\ell(p) = \int_G \ell(gx_0) \, dg \le 0$, a contradiction.

*$p$ is fixed.* Let $h \in G$. We extend $x \mapsto hx$ to an affine map. Choose affinely independent points $c_0, \dots, c_k$ in $C$ with the same affine span $E$ as $C$, and let $T$ be the affine map on $E$ with $Tc_i = hc_i$. A point $x \in C$ is $\sum_i s_ic_i$ with $\sum_i s_i = 1$. We move the terms with $s_i < 0$ to the side of $x$ and divide by the sum of the numbers on one side. Then two combinations of points of $C$ with factors $\ge 0$ and sum $1$ are equal. The map $h$ respects such combinations, by induction on the number of the points. So $hx = \sum_i s_i \, hc_i = Tx$. Now
$$ hp = Tp = \int_G T(gx_0) \, dg = \int_G hgx_0 \, dg = p . $$

*The theorem.* $G$ acts linearly on the space of the symmetric (or Hermitian) forms $B$ on $V$ by $(gB)(v, w) = B(\rho(g)^{-1}v, \rho(g)^{-1}w)$. Let $B_0$ be a scalar product, and let $C$ be the closure of the set of all sums $\sum_i s_i \, g_iB_0$ with $s_i \ge 0$ and $\sum_i s_i = 1$. It is convex, and $G$ preserves it. The orbit of $B_0$ is compact, so $C$ is bounded and hence compact. Fix a norm on $V$. The continuous function $(gB_0)(v, v)$ on the compact set of all $g \in G$ and $|v| = 1$ has a minimum $m > 0$. So $B(v, v) \ge m$ for all $B \in C$ and $|v| = 1$. A fixed point in $C$ is an invariant scalar product.
:::

::: solution exr:lhaa-spheres
$S^0 = \{1, -1\}$, $S^1$ and $S^3 = SU(2)$ are Lie groups. Let $G$ be a Lie group that is diffeomorphic to $S^n$ with $n \ge 2$. It is compact and connected.

1. Let $\alpha$ be a linear form on $\mathfrak{g}$ that is $0$ on all brackets. As a left-invariant $1$-form it is closed by @eq:lgp-maurer-cartan, which says $d\alpha(X, Y) = -\alpha([X, Y])$. Since $H^1(S^n) = 0$ (@thm:drc-spheres), $\alpha = df$ for a function $f$. At a maximum of $f$ the form $\alpha$ is $0$, and since it is left-invariant, $\alpha = 0$. So $[\mathfrak{g}, \mathfrak{g}] = \mathfrak{g}$.
2. Take a scalar product that is invariant under $\operatorname{Ad}(G)$, and let $\varphi(X, Y, Z) = \langle [X, Y], Z \rangle$. It changes its sign if we exchange $X$ and $Y$. By @eq:lhaa-invariant $\varphi(X, Y, Z) = -\langle Y, [X, Z] \rangle = -\varphi(X, Z, Y)$. So $\varphi$ is alternating. It is not $0$, because some $[X, Y]$ is not $0$, and we can take $Z = [X, Y]$. Let $\varphi$ also denote the left-invariant $3$-form with this value at $e$. By the proof of @prop:lhaa-modular $R_g^*\varphi$ is the left-invariant form with the value $\varphi(\operatorname{Ad}(g^{-1})X, \operatorname{Ad}(g^{-1})Y, \operatorname{Ad}(g^{-1})Z)$ at $e$. This is $\varphi(X, Y, Z)$, since $\operatorname{Ad}(g^{-1})$ preserves the bracket and the scalar product.
3. Let $\omega$ be a $k$-form that is invariant from both sides, and $\iota(g) = g^{-1}$. Since $\iota \circ L_g = R_{g^{-1}} \circ \iota$ and $\iota \circ R_g = L_{g^{-1}} \circ \iota$, the form $\iota^*\omega$ is invariant from both sides too. The differential of $\iota$ at $e$ is $-1$. So $\iota^*\omega = (-1)^k\omega$ at $e$, and hence everywhere. The form $d\omega$ is a $(k + 1)$-form that is invariant from both sides. So $(-1)^{k+1}d\omega = \iota^*d\omega = d\iota^*\omega = (-1)^kd\omega$, and $d\omega = 0$.
4. Suppose that $\varphi = d\eta$. Let $\bar\eta = \int_G\int_G L_g^*R_h^*\eta \, dg \, dh$, with the integral taken in the values at each point. The integrand is smooth and $G$ is compact, so we can differentiate under the integral. We get $d\bar\eta = \int_G\int_G L_g^*R_h^*\varphi \, dg \, dh = \varphi$. The form $\bar\eta$ is invariant from both sides, because $dg$ and $dh$ are. By step 3 it is closed, so $\varphi = 0$, a contradiction.

So $\varphi$ is a closed form that is not exact, and $H^3(S^n) \ne 0$. By @thm:drc-spheres $n = 3$.
:::

::: solution exr:lhaa-finite-quotient
By @thm:lhaa-quotient-measure $\Delta_G = \Delta_H = 1$ on $H$. So $\delta(gH) = \Delta_G(g)$ is a continuous function on $G/H$. Let $\nu(B) = \lambda(\delta^{-1}(B))$ for Borel sets $B \subseteq (0, \infty)$. This is a finite measure and not $0$. Since $\delta(g \cdot xH) = \Delta_G(g)\delta(xH)$ and $\lambda$ is invariant, $\nu(\Delta_G(g)B) = \nu(B)$ for all $g \in G$.

Suppose that $\Delta_G$ is not $1$ everywhere. Then there is a $g$ with $c = \Delta_G(g) > 1$. The intervals $[c^k, c^{k+1})$ with $k \in \mathbb{Z}$ are disjoint, cover $(0, \infty)$ and have the same measure for $\nu$. So $\nu$ has the total mass $0$ or $\infty$, a contradiction.

A discrete subgroup $\Gamma$ is closed and unimodular. The group $G$ of the maps $ax + b$ is not unimodular. So for no discrete subgroup $\Gamma$ does $G/\Gamma$ have an invariant measure with a finite total mass that is not $0$.
:::

::: solution exr:lhaa-crofton
1\. Let $u(\varphi) = (\cos\varphi, \sin\varphi)$ and $h_\varphi(s) = c(s) \cdot u(\varphi)$. Then $n(p, \varphi)$ is the number of the $s$ with $h_\varphi(s) = p$. Cut $[0, L]$ into $2^m$ disjoint intervals $I_1, \dots, I_{2^m}$ of length $L/2^m$, each half of one of the step before. Let $N_m(p, \varphi)$ be the number of the $j$ with $p \in h_\varphi(I_j)$. The numbers $N_m$ increase to $n$, because different solutions $s$ are in different intervals if $m$ is large.

The set of the $(p, \varphi)$ with $p \in h_\varphi(I_j)$ is the image of $I_j \times [0, \pi)$ under a continuous map. $I_j \times [0, \pi)$ is a countable union of compact sets, so the image is a Borel set. Hence $N_m$ and $n$ are Borel functions. For fixed $\varphi$ and $h = h_\varphi$ the set $h(I_j)$ is an interval, and its length $l_j$ satisfies
$$ |h(b_j) - h(a_j)| \le l_j \le \int_{I_j} |h'(s)| \, ds , $$
where $a_j$ and $b_j$ are the ends of $I_j$. By the mean value theorem the left side is $|h'(\xi_j)|(b_j - a_j)$ with $\xi_j$ between $a_j$ and $b_j$. So the sum over $j$ of the left sides is a Riemann sum of $|h'|$, and it tends to $\int_0^L |h'| \, ds$. By monotone convergence
$$ \int_{\mathbb{R}} n(p, \varphi) \, dp = \lim_m \sum_j l_j = \int_0^L |c'(s) \cdot u(\varphi)| \, ds . $$
Let $c'(s) = u(\psi)$. Then $c'(s) \cdot u(\varphi) = \cos(\varphi - \psi)$, and $\int_0^\pi |\cos(\varphi - \psi)| \, d\varphi = 2$. So @thm:fub-tonelli gives
$$ \int_0^\pi\int_{\mathbb{R}} n(p, \varphi) \, dp \, d\varphi = \int_0^L\int_0^\pi |c'(s) \cdot u(\varphi)| \, d\varphi \, ds = 2L . $$

2\. Fix $\varphi$. The values $x \cdot u(\varphi)$ for $x \in B$ form an interval $[p_1, p_2]$, and those for interior points $x$ are the open interval $(p_1, p_2)$. So for almost all lines that meet $B$, the line $\ell$ contains an interior point $x$. Then $\ell \cap B$ is a segment with $x$ in its interior. All points of the segment except its ends are interior points of $B$, because $B$ contains the convex set that is spanned by the end and a disk about $x$. So $\ell$ meets the boundary in exactly two points. The curve passes each boundary point once, except the point $c(0) = c(L)$. The lines through $c(0)$ have measure zero, since there is one $p$ for each $\varphi$. So $n = 2$ for almost all lines that meet $B$. Lines that do not meet $B$ have $n = 0$. By step 1 the measure of the lines that meet $B$ is $\frac12 \cdot 2L = L$.

3\. Each line that meets $B_1$ meets $B_2$. So $L_1 \le L_2$ by step 2.
:::

::: solution exr:lhaa-unitary-moments
The means do not change if we multiply $u$ from the left or from the right by a fixed unitary matrix. With permutation matrices this means that we can permute the rows and the columns.

1. Multiply by $e^{it}I$. The mean of $u_{ij}$ is multiplied by $e^{it}$ for all $t$, so it is $0$. Multiply from the left by $\operatorname{diag}(e^{it_1}, \dots, e^{it_n})$. The mean of $u_{ij}\overline{u_{kl}}$ is multiplied by $e^{i(t_i - t_k)}$, so it is $0$ for $i \ne k$. From the right we get the same for $j \ne l$. The means of $|u_{ij}|^2$ are all equal, and the sum over $j$ is $1$. So the mean of $u_{ij}\overline{u_{kl}}$ is $\frac1n$ for $(i, j) = (k, l)$ and $0$ otherwise.
2. Let $a$ and $b$ be the means of $|u_{11}|^4$ and, for $n \ge 2$, of $|u_{11}|^2|u_{12}|^2$. Turning the first two columns by $45^\circ$ replaces $u_{11}$ by $(x + y)/\sqrt2$ with $x = u_{11}$, $y = u_{12}$. So $4a$ is the mean of
$$ |x + y|^4 = |x|^4 + |y|^4 + 2|x|^2|y|^2 + 4(\operatorname{Re} x\bar y)^2 + 4(|x|^2 + |y|^2)\operatorname{Re} x\bar y . $$
We can multiply $x$ by $e^{it}$ and not change the means. So the last term has the mean $0$, and $4(\operatorname{Re} x\bar y)^2 = 2|x|^2|y|^2 + 2\operatorname{Re}(x^2\bar y^2)$ has the mean $2b$. We get $4a = 2a + 4b$, that is, $a = 2b$. The mean of $|u_{11}|^2\sum_j |u_{1j}|^2 = |u_{11}|^2$ is $a + (n - 1)b = \frac1n$. So $b = \frac{1}{n(n + 1)}$ and $a = \frac{2}{n(n + 1)}$. For $n = 1$ the second formula gives $a = 1$, which is correct.
3. The same steps with rows and columns exchanged show that the mean of $|u_{11}|^2|u_{21}|^2$ is $b$ too. Let $e$ be the mean of $|u_{11}|^2|u_{22}|^2$. The mean of $|u_{11}|^2\sum_j |u_{2j}|^2 = |u_{11}|^2$ is $b + (n - 1)e = \frac1n$. So $e = \frac{1}{n^2 - 1}$. The first two rows are orthogonal, so $\sum_j u_{1j}\overline{u_{2j}} = 0$. We multiply this by $u_{22}\overline{u_{12}}$ and take the mean. The term with $j = 2$ gives $b$. Each of the other $n - 1$ terms gives the same mean $f$ as the term with $j = 1$, which is the product in question. So $b + (n - 1)f = 0$ and $f = -\frac{1}{n(n^2 - 1)}$.
:::

::: solution exr:lhaa-two-laws
The package `examples/G12/haar` has the functions `AxisAngle` for the first law, `RandomRotation` for the second one, `Turn` for the turn $h$, and `Times` and `Angle`. With the seed $1$ the test `TestTwoLaws` finds these mean angles:

| law | mean angle of $g$ | mean angle of $hg$ |
| --- | --- | --- |
| uniform axis and angle | $89.92^\circ$ | $114.15^\circ$ |
| Haar measure | $126.34^\circ$ | $126.57^\circ$ |

The standard errors are between $0.11^\circ$ and $0.17^\circ$. So the first law is not invariant. For the second law both means agree with $126.48^\circ$ within $1.3$ standard errors.
:::

::: solution exr:lhaa-lean
The library has the substitution $x \to cx$ for integrals over $(0, \infty)$. We apply it to $f(x)/x$ and use $\frac{1}{cx} = \frac1c \cdot \frac1x$.

```lean
import Mathlib.MeasureTheory.Integral.IntegralEqImproper

open MeasureTheory Set

example (f : ℝ → ℝ) {c : ℝ} (hc : 0 < c) :
    ∫ x in Ioi 0, f (c * x) * x⁻¹ = ∫ x in Ioi 0, f x * x⁻¹ := by
  have h := integral_comp_mul_left_Ioi (fun x => f x * x⁻¹) 0 hc
  have e : ∀ x, f (c * x) * (c * x)⁻¹ = c⁻¹ * (f (c * x) * x⁻¹) := by
    intro x
    rw [mul_inv]
    ring
  simp only [e, integral_const_mul, mul_zero, smul_eq_mul] at h
  exact mul_left_cancel₀ (inv_ne_zero hc.ne') h
```
:::
