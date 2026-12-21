---
title: Solutions
---

## Check yourself

::: answer chk:sptr-examples
1. $(z - A)^{-1}$ is diagonal with the entries $1/(z - 1)$ and $1/(z + 1)$, so its norm is the larger of $1/|z - 1|$ and $1/|z + 1|$. At $z = 0$ the norm is $1$. At $z = 2i$ both distances are $\sqrt5$, and the norm is $1/\sqrt5$.
2. If $(z - M) f = 0$, then $(z - x) f(x) = 0$ for almost every $x$, and $z - x = 0$ at one point at most, so $f = 0$ almost everywhere. The inverse of $2 - M$ is the multiplication by $1/(2 - x)$, which takes values in $[\frac12, 1]$ on $[0, 1]$. Its norm is at most $1$, and the functions $\sqrt{n} \, \mathbb{1}_{[1 - 1/n, 1]}$ show that it is $1$.
3. The range of $S$ is $\{ y : y_1 = 0 \}$. For such $y$, $\lVert e_1 - y \rVert^2 = 1 + \sum_{k \ge 2} |y_k|^2 \ge 1$, with equality at $y = 0$. So $e_1$ has the distance $1$ from the range.
:::

::: answer chk:sptr-adjoint
1. $(i S)^* = - i S^*$ by part 3 of @thm:sptr-adjoint, and $(S^2)^* = (S^*)^2$, the map $(y_1, y_2, \ldots) \mapsto (y_3, y_4, \ldots)$.
2. $V^* 1 (y) = \int_y^1 1 \, dx = 1 - y$. Since $V 1 (x) = x$, $V^* V 1 (y) = \int_y^1 x \, dx = (1 - y^2)/2$.
3. Yes. By @prop:sptr-kernel-range, the closure of the range of $T^*$ is $(\ker T)^\perp = \{0\}^\perp = H_1$.
:::

::: answer chk:sptr-spectrum
1. Let $E$ be the range of $P$. A vector of $E$ other than $0$ is an eigenvector for $1$, and a vector of $E^\perp$ other than $0$ is an eigenvector for $0$. For $z \ne 0, 1$, let $Q = \frac1z (I - P) + \frac{1}{z - 1} P$. Since $P^2 = P$, $(z - P)(I - P) = z (I - P)$ and $(z - P) P = (z - 1) P$. So $(z - P) Q = (I - P) + P = I$, and in the same way $Q (z - P) = I$. Thus $\sigma(P) = \{0, 1\}$ and $R(z) = Q$.
2. $z - 2 S = 2 (\frac{z}{2} - S)$, so $z \in \sigma(2 S)$ exactly when $\frac{z}{2} \in \sigma(S)$, and the same holds for each part. By @prop:sptr-shift, $\sigma(2 S)$ is the closed disc of radius $2$, the residual spectrum is the open disc of radius $2$, the continuous spectrum is the circle of radius $2$, and the point spectrum is empty.
3. Let $|z| > \lVert T \rVert$. Then $\lVert (z - T) x \rVert \ge |z| \lVert x \rVert - \lVert T x \rVert \ge (|z| - \lVert T \rVert) \lVert x \rVert$, so $\lVert (z - T) x_n \rVert$ cannot tend to $0$ for unit vectors $x_n$.
:::

::: answer chk:sptr-nonempty
1. For $T = 0$, $R(z) = \frac1z I$ for $z \ne 0$. Then $R(z) - R(w) = \big( \frac1z - \frac1w \big) I = \frac{w - z}{z w} I = (w - z) R(z) R(w)$.
2. Here $g(z) = \frac{1}{z - 1}$. By the series of @ex:sptr-means-diagonal with $a = 1$, $m(r) = -1$ for $0 < r < 1$ and $m(r) = 0$ for $r > 1$.
3. It is used in the last step, to find $x$ with $T^{-1} x \ne 0$. On $X = \{0\}$ the only operator is $0$, and $z - 0$ is a bijection of $\{0\}$ with the bounded inverse $0$ for every $z$. So $\sigma(0) = \emptyset$ there.
:::

::: answer chk:sptr-radius
1. With $p(z) = z^2 + z$, @prop:sptr-polynomial-mapping gives $\sigma(S^2 + S) = \{ z^2 + z : |z| \le 1 \}$. Since $p$ increases on $[0, 1]$ from $0$ to $2$, $\sigma(M^2 + M) = p([0, 1]) = [0, 2]$.
2. $\{ z^m : z \in \sigma(T) \} = \sigma(T^m) = \sigma(0) = \{0\}$, so $\sigma(T) \subseteq \{0\}$. It is not empty by @thm:sptr-nonempty, so $\sigma(T) = \{0\}$.
3. $\lVert (S^*)^n \rVert = 1$, since $(S^*)^n e_{n+1} = e_1$ and $\lVert S^* \rVert = 1$. So $\lVert (2 S^*)^n \rVert^{1/n} = 2$ and $r(2 S^*) = 2$, the largest modulus in $2 \overline{\mathbb{D}}$. $M^n$ is the multiplication by $x^n$, with the norm $1$, so $r(M) = 1$, the largest point of $[0, 1]$.
:::

::: answer chk:sptr-self-adjoint
1. $\langle x, T x \rangle = |x_1|^2 + i |x_2|^2$ with $|x_1|^2 + |x_2|^2 = 1$. So $W(T)$ is the segment from $1$ to $i$.
2. $(S + S^*)^* = S^* + S^{**} = S^* + S$. By @thm:sptr-self-adjoint, $\sigma(T)$ is real, and it lies in the disc of radius $\lVert T \rVert \le 2$. So $\sigma(T) \subseteq [-2, 2]$.
3. $\langle f, M^2 f \rangle = \int_0^1 x^2 |f(x)|^2 \, dx$ lies in $[0, 1]$ for $\lVert f \rVert = 1$. The functions $\sqrt{n} \, \mathbb{1}_{[0, 1/n]}$ and $\sqrt{n} \, \mathbb{1}_{[1 - 1/n, 1]}$ give values that tend to $0$ and to $1$. So $a = 0$ and $b = 1$.
:::

::: answer chk:sptr-link-n5
1. $F_x(z) = \sum_{k \ge 2} 2^{2-k} z^{k-1} = z/(1 - \frac{z}{2})$. First, $S^* x = (1, \frac12, \frac14, \ldots)$, with the function $1/(1 - \frac{z}{2})$. Second, $(F_x(z) - F_x(0))/z = 1/(1 - \frac{z}{2})$.
2. $E = \{ F_x : x_1 = x_2 = 0 \}$, the kernel of two bounded functionals, so it is closed. The shift keeps $x_1 = x_2 = 0$. The function $u = z^2$ is inner, and $z^2 H^2 = \{ F_x : x_1 = x_2 = 0 \} = E$.
3. The zeros are $0$, of order $1$, and $\frac12$. So $B(z) = z \, \frac{\frac12 - z}{1 - \frac{z}{2}}$, and $u = h/B = -(1 - \frac{z}{2}) = \frac{z}{2} - 1$, which has no zero in $\mathbb{D}$. On the circle $|h| = |z - \frac12|$, with the largest value $\frac32$ at $z = -1$, so $c = \frac32$ by @cor:cif-maximum-boundary. Also $\sup_{\mathbb{D}} |u| = \frac32$.
:::

## Exercises

::: solution exr:sptr-integral-adjoint
1. The function $\overline{g(x)} k(x, y) f(y)$ is integrable on $[0, 1]^2$, since $|k|$ is bounded and $\lVert g \rVert_1 \lVert f \rVert_1 \le \lVert g \rVert \lVert f \rVert$. By Fubini's theorem,
$$ \langle g, T_k f \rangle = \int_0^1 \overline{ \Big( \int_0^1 \overline{k(x, y)} \, g(x) \, dx \Big) } f(y) \, dy . $$
So $(T_k^* g)(y) = \int_0^1 \overline{k(x, y)} \, g(x) \, dx$, the integral operator with the kernel $(y, x) \mapsto \overline{k(x, y)}$. Renaming the variables, the kernel of $T_k^*$ at $(x, y)$ is $\overline{k(y, x)}$.
2. By @ex:sptr-volterra-adjoint, $(V f)(x) + (V^* f)(x) = \int_0^x f + \int_x^1 f = \int_0^1 f = \langle 1, f \rangle$.
3. $\langle f, (V + V^*) f \rangle = \langle f, \langle 1, f \rangle 1 \rangle = \langle 1, f \rangle \langle f, 1 \rangle = |\langle 1, f \rangle|^2$. Also $\langle f, V^* f \rangle = \langle V f, f \rangle$, the conjugate of $\langle f, V f \rangle$. So the left side is $2 \operatorname{Re} \langle f, V f \rangle$, and $\operatorname{Re} w \ge 0$ for each $w \in W(V)$.
:::

::: solution exr:sptr-diagonal
1. $D e_k = d_k e_k$, so each $d_k$ is an eigenvalue. If $(z - D) x = 0$ with $x \ne 0$, then $(z - d_k) x_k = 0$ for all $k$, and $x_k \ne 0$ for some $k$, so $z = d_k$.
2. $\sigma(D)$ is closed and contains each $d_k$, so it contains the closure $C$ of $\{ d_k \}$. If $z \notin C$, then $\delta = \inf_k |z - d_k| > 0$, and $(z - D)^{-1} x = \big( x_k/(z - d_k) \big)_k$ is bounded with norm at most $1/\delta$. So $\sigma(D) = C$.
3. $C = \{ 1/k : k \ge 1 \} \cup \{0\}$, and $\sigma_p(D) = \{ 1/k \}$. Since $d_k \ne 0$, $D$ is one to one. $D$ is self-adjoint, since the $d_k$ are real, so its range is dense by @prop:sptr-kernel-range. Thus $\sigma_c(D) = \{0\}$ and $\sigma_r(D) = \emptyset$.
:::

::: solution exr:sptr-isometry
1. By the polarization identity of A2, $\langle T x, T y \rangle$ is a combination of the numbers $\lVert T (x + i^k y) \rVert^2 = \lVert x + i^k y \rVert^2$, $k = 0, 1, 2, 3$. So $\langle T x, T y \rangle = \langle x, y \rangle$, that is, $\langle x, T^* T y \rangle = \langle x, y \rangle$ for all $x$, and $T^* T = I$.
2. Let $P = T T^*$. Then $P^* = P$ and $P^2 = T (T^* T) T^* = P$. So $\langle P u, y - P y \rangle = \langle u, P y - P^2 y \rangle = 0$, and $P$ is the orthogonal projection onto its range. The range lies in $T(H)$, and $P T x = T (T^* T) x = T x$, so it is $T(H)$. This set is closed, since $T$ keeps distances and $H$ is complete.
3. A unitary $T$ is onto. Conversely, if $T(H) = H$, then $T T^* = I$ by part 2, and $T^* T = I$ by part 1.
4. $S^* S = I$, so $\sigma(S^* S) = \{1\}$. $S S^*$ is the projection onto $\{ x : x_1 = 0 \}$, which is neither $\{0\}$ nor $\ell^2$. By the first check of Section 8.3, $\sigma(S S^*) = \{0, 1\}$.
:::

::: solution exr:sptr-shift-other-spaces
1. $L x = z x$ says $x_{k+1} = z x_k$, so $x = x_1 (1, z, z^2, \ldots)$. This lies in $\ell^1$ with $x \ne 0$ exactly when $|z| < 1$ and $x_1 \ne 0$. So $\sigma_p(L) = \mathbb{D}$. Since $\lVert L \rVert \le 1$ and the spectrum is closed, $\sigma(L) = \overline{\mathbb{D}}$.
2. The same sequence is bounded exactly when $|z| \le 1$. For $|z| > 1$ there is no eigenvalue, since $\lVert L \rVert \le 1$. So $\sigma_p(L) = \overline{\mathbb{D}}$.
3. $S x = z x$ gives $0 = z x_1$ and $x_k = z x_{k+1}$, and as in @ex:sptr-shift-no-eigenvalue $x = 0$. Let $|z| \le 1$ and $b = (1, z, z^2, \ldots) \in \ell^\infty$, with the functional $g(x) = \sum_k b_k x_k$ on $\ell^1$. Then $g((z - S) x) = ((z - S)' g)(x)$, and $(z - S)' g$ belongs to $z b - L b = 0$. So $g \ne 0$ vanishes on the range of $z - S$. Its kernel is a closed subspace other than $\ell^1$ that contains the range, so the range is not dense.
:::

::: solution exr:sptr-dual-spectrum
Let $A = z - T$, so $A' = z - T'$. If $A$ has the bounded inverse $B$, then $B' A' = (A B)' = I$ and $A' B' = (B A)' = I$, so $z \notin \sigma(T')$.

Conversely, let $A'$ have a bounded inverse. For $x \in X$ with $x \ne 0$, part 2 of @thm:hahn-norming, in its complex form (@exr:hahn-complex-real), gives $h \in X^*$ with $\lVert h \rVert = 1$ and $h(x) = \lVert x \rVert$. Let $g = (A')^{-1} h$. Then $\lVert x \rVert = g(A x) \le \lVert (A')^{-1} \rVert \lVert A x \rVert$. So $A$ is bounded below, and its range is closed by @thm:bop-closed-range. If the range $N$ were not all of $X$, take $x_0 \notin N$. Since $N$ is closed, $\operatorname{dist}(x_0, N) > 0$, and the complex form of @prop:hahn-distance (@exr:hahn-complex-real) gives $g \in N^0$ with $g(x_0) \ne 0$. Then $A' g = g \circ A = 0$, against the injectivity of $A'$. So $A$ is onto, and its inverse is bounded by @thm:bop-closed-range. Thus $z \notin \sigma(T)$.
:::

::: solution exr:sptr-multiplication-continuous
1. $\langle h, g f \rangle = \int_0^1 \overline{h} g f = \langle \overline{g} h, f \rangle$, so $M_g^* = M_{\overline{g}}$. The set $g([0, 1])$ is compact. If $z$ is not in it, then $1/(z - g)$ is continuous, and its multiplication is a bounded inverse of $z - M_g$. If $z = g(x_0)$, take intervals $I_n \subseteq [0, 1]$ of length $1/n$ that contain $x_0$, and $\varepsilon_n = \max_{I_n} |z - g|$, which tends to $0$ by continuity. Then $f_n = \sqrt{n} \, \mathbb{1}_{I_n}$ has $\lVert (z - M_g) f_n \rVert \le \varepsilon_n$. So $z$ is an approximate eigenvalue, and $\sigma(M_g) = g([0, 1])$.
2. $(z - g) f = 0$ almost everywhere says that $f = 0$ almost everywhere off the closed set $\{ g = z \}$. If this set has positive length, its indicator is an eigenvector. If it has length $0$, then $f = 0$ almost everywhere.
3. $g([0, 1]) = [0, 1]$. The set $\{ g = 1 \} = [\frac12, 1]$ has positive length, and $\{ g = z \} = \{ z/2 \}$ for $0 \le z < 1$. So $\sigma_p(M_g) = \{1\}$. Since $g$ is real, $M_g$ is self-adjoint, and for real $z$ the range of $z - M_g$ is dense when $z - M_g$ is one to one. So $\sigma_c(M_g) = [0, 1)$ and $\sigma_r(M_g) = \emptyset$.
:::

::: solution exr:sptr-weighted-shift
For $n \ge 1$, $Z^n e_j = c_j e_{j+n}$ with $c_j = a_j a_{j+1} \cdots a_{j+n-1}$. Distinct $j$ go to distinct unit vectors, so $\lVert Z^n x \rVert^2 = \sum_j c_j^2 |x_j|^2$, and $\lVert Z^n \rVert = \sup_j c_j$.

1. Here $c_j = 1/(j (j+1) \cdots (j + n - 1)) \le 1/n!$, with equality at $j = 1$. So $\lVert Z^n \rVert = 1/n!$, and $r(Z) = \lim (1/n!)^{1/n} = 0$ by @thm:sptr-gelfand. With @thm:sptr-nonempty, $\sigma(Z) = \{0\}$. If $Z x = 0$, then $x_k / k = 0$ for all $k$, so $0$ is not an eigenvalue. Since $\sigma(Z) = \{0\}$, $Z$ has no eigenvalues. The range lies in $\{ y : y_1 = 0 \}$, which is not dense, so $0 \in \sigma_r(Z)$.
2. Among $n$ consecutive weights $2, 1, 2, 1, \ldots$ there are $\lceil n/2 \rceil$ twos when the first one is a $2$, and $\lfloor n/2 \rfloor$ otherwise. So $\lVert Z^n \rVert = 2^{\lceil n/2 \rceil}$, and $r(Z) = \lim 2^{\lceil n/2 \rceil / n} = \sqrt2$.
:::

::: solution exr:sptr-bilateral-shift
1. $\lVert U x \rVert^2 = \sum_k |x_{k-1}|^2 = \lVert x \rVert^2$, and the shift $(L x)_k = x_{k+1}$ satisfies $U L = L U = I$. So $U$ is a bijection that keeps the norm. For all $x$ and $y$, $\langle y, U x \rangle = \sum_k \overline{y_k} \, x_{k-1} = \sum_k \overline{y_{k+1}} \, x_k = \langle L y, x \rangle$. So $U^* = L = U^{-1}$, and $U$ is unitary.
2. Since $\lVert U \rVert = 1$, @thm:sptr-closed-bounded puts $\sigma(U)$ in the closed unit disc. Let $|z| < 1$. Then $- U (I - z U^*) = z U U^* - U = z - U$. Since $\lVert z U^* \rVert = |z| < 1$, the factor $I - z U^*$ is invertible by @prop:cmap-neumann, and $U$ is invertible. So $z \notin \sigma(U)$.
3. Let $U x = z x$. Then $x_{k-1} = z x_k$ for all $k$. If $z = 0$, then $x = 0$. Otherwise $x_k = z^{-k} x_0$, so $|x_k| = |z|^{-k} |x_0|$. These moduli do not tend to $0$ as $k \to \infty$ or as $k \to -\infty$, unless $x_0 = 0$. So $x = 0$.
4. $((z - U) x)_k = z x_k - x_{k-1}$. For $2 \le k \le n$ this is $(z^{1-k} - z^{1-k})/\sqrt{n} = 0$. At $k = 1$ it is $1/\sqrt{n}$, at $k = n + 1$ it is $- z^{-n}/\sqrt{n}$, and it is $0$ elsewhere. So $\lVert (z - U) x \rVert = \sqrt{2/n}$, while $\lVert x \rVert = 1$. Thus each $z$ on the circle is an approximate eigenvalue, and $\sigma(U)$ is the circle by part 2. A unitary operator is normal, so $U$ has no residual spectrum by @thm:sptr-normal-radius. With part 3, $\sigma(U) = \sigma_c(U)$. The right shift $S$ on $\ell^2$ has the whole closed disc as its spectrum, and the open disc is its residual spectrum. On $\ell^2(\mathbb{Z})$ the shift is onto, and the open disc leaves the spectrum.
:::

::: solution exr:sptr-jordan-three
1. Let $D = \operatorname{diag}(1, e^{it}, e^{2it})$. The only entries of $D^* J D$ that are not $0$ are $e^{-i(j-1)t} \, e^{ijt} = e^{it}$ at the places $(j, j+1)$, so $D^* J D = e^{it} J$. Since $\langle x, D^* J D x \rangle = \langle D x, J D x \rangle$ and $D$ maps the unit sphere onto itself, $W(e^{it} J) = W(J)$, that is, $e^{it} W(J) = W(J)$. The set $W(J)$ is compact, as the continuous image of the unit sphere, it is convex by @exr:cip-numerical-range, and it contains $0 = \langle e_1, J e_1 \rangle$. Let $s$ be its largest modulus. Then it contains the circle of radius $s$, and each point of the disc of radius $s$ lies on a chord of that circle. So $W(J)$ is the closed disc of radius $s$.
2. By rotation, $s$ is the largest value of $\operatorname{Re} \langle x, J x \rangle = \langle x, \frac12 (J + J^*) x \rangle$ on unit vectors, which is the largest eigenvalue of $G = \frac12 (J + J^*)$ by the Rayleigh quotient. The matrix $G$ has $\frac12$ next to the diagonal and $0$ elsewhere, and $\det(\lambda - G) = \lambda^3 - \frac12 \lambda$. So $s = 1/\sqrt2 = \frac{\sqrt2}{2}$.
:::

::: solution exr:sptr-products
1. Since $(I - A C) E = I$, $E - A C E = I$, and
$$ (I - C A)(I + C E A) = I - C A + C (E - A C E) A = I - C A + C A = I . $$
In the same way $E (I - A C) = I$ gives $(I + C E A)(I - C A) = I - C A + C (E - E A C) A = I$.
2. For $z \ne 0$, $z - A C = z \big( I - (A/z) C \big)$ and $z - C A = z \big( I - C (A/z) \big)$. By part 1, applied to $A/z$ and $C$ and also to $C$ and $A/z$, one has a bounded inverse exactly when the other has. So the two spectra agree off $0$.
3. Suppose $A C - C A = I$. Then $z - A C = (z - 1) - C A$, so $\sigma(A C) = \Lambda + 1$ with $\Lambda = \sigma(C A)$. By part 2, $\Lambda \cup \{0\} = (\Lambda + 1) \cup \{0\}$, and $\Lambda$ is compact and not empty by @thm:sptr-nonempty. Let $z \in \Lambda$ have the greatest real part $s$. Then $z + 1 \in \Lambda \cup \{0\}$, and $z + 1 \notin \Lambda$, so $z + 1 = 0$ and $s = -1$. Now let $w \in \Lambda$ have the least real part $q \le -1$. Then $w \ne 0$, so $w = v + 1$ with $v \in \Lambda$, and $\operatorname{Re} v = q - 1 < q$. This contradicts the choice of $w$.
:::

::: solution exr:sptr-radius-rules
1. $(A C)^n = A (C A)^{n-1} C$, so $\lVert (A C)^n \rVert^{1/n} \le (\lVert A \rVert \lVert C \rVert)^{1/n} \big( \lVert (C A)^{n-1} \rVert^{1/(n-1)} \big)^{(n-1)/n}$. If $A = 0$ or $C = 0$, both radii are $0$. Otherwise the right side tends to $r(C A)$, so $r(A C) \le r(C A)$, and the other inequality follows by symmetry.
2. Since $A C = C A$, $(A C)^n = A^n C^n$, and $\lVert (A C)^n \rVert^{1/n} \le \lVert A^n \rVert^{1/n} \lVert C^n \rVert^{1/n} \to r(A) r(C)$. For the sum, let $a > r(A)$ and $c > r(C)$. By @thm:sptr-gelfand there is $m$ with $\lVert A^k \rVert \le m a^k$ and $\lVert C^k \rVert \le m c^k$ for all $k \ge 0$. The binomial theorem holds for commuting operators, so
$$ \lVert (A + C)^n \rVert \le \sum_{k=0}^{n} \binom{n}{k} \lVert A^k \rVert \lVert C^{n-k} \rVert \le m^2 (a + c)^n . $$
So $r(A + C) \le a + c$, and $r(A + C) \le r(A) + r(C)$.
3. $A = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ and $C = \begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix}$ have $A^2 = C^2 = 0$, so $r(A) = r(C) = 0$. The sum has the eigenvalues $\pm 1$, and $A C = \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}$, so $r(A + C) = r(A C) = 1$.
:::

::: solution exr:sptr-self-adjoint
1. $\langle x, (z - T) x \rangle = z \lVert x \rVert^2 - \langle x, T x \rangle$, and $\langle x, T x \rangle$ is real. So the imaginary part is $t \lVert x \rVert^2$, and by the Cauchy-Schwarz inequality $|t| \lVert x \rVert^2 \le \lVert x \rVert \lVert (z - T) x \rVert$.
2. For a unit vector $x$, $c = \langle x, T x \rangle \in [a, b]$, and $\lVert (z - T) x \rVert \ge |\langle x, (z - T) x \rangle| = |z - c| \ge \operatorname{dist}(z, [a, b])$. Scale to all $x$.
3. Let $d = \operatorname{dist}(z, [a, b]) > 0$. By part 2, $z - T$ is one to one, and its range is closed by @thm:bop-closed-range. Its adjoint is $\overline{z} - T$, and $\operatorname{dist}(\overline{z}, [a, b]) = d$, so the adjoint is one to one, and the range of $z - T$ is dense by @prop:sptr-kernel-range. So $z - T$ is onto, with an inverse of norm at most $1/d$.
4. The form $[x, y] = \langle x, P y \rangle$ is conjugate linear in $x$, linear in $y$, has $[y, x] = \overline{[x, y]}$ since $P^* = P$, and $[x, x] \ge 0$. Choose $\gamma$ with $|\gamma| = 1$ and $\gamma [x, y] = |[x, y]|$. For real $\tau$,
$$ 0 \le [x + \tau \gamma y, x + \tau \gamma y] = [x, x] + 2 \tau \, |[x, y]| + \tau^2 [y, y] . $$
If $[y, y] > 0$, the discriminant of this quadratic is at most $0$. If $[y, y] = 0$, the linear function of $\tau$ cannot change sign, so $[x, y] = 0$. In both cases $|[y, x]|^2 \le [x, x] [y, y]$. Take unit vectors $x_n$ with $\langle x_n, T x_n \rangle \to b$, so that $[x_n, x_n] \to 0$, and $y = P x_n$:
$$ \lVert P x_n \rVert^4 = |[P x_n, x_n]|^2 \le [x_n, x_n] \, \langle P x_n, P^2 x_n \rangle \le [x_n, x_n] \, \lVert P \rVert^3 \to 0 . $$
So $(b - T) x_n \to 0$, $b$ is an approximate eigenvalue, and $b \in \sigma(T)$. For $a$, apply this to $-T$, whose greatest value is $-a$.
:::

::: solution exr:sptr-boundary
1. Since $\sigma(T)$ is closed, $z \in \sigma(T)$, and $\operatorname{dist}(z_n, \sigma(T)) \le |z_n - z|$. By @eq:sptr-distance, $\lVert R(z_n) \rVert \ge 1/|z_n - z| \to \infty$.
2. Such $y_n$ exist by the definition of the norm. Write $(z - T) x_n = (z - z_n) x_n + (z_n - T) x_n$, where $(z_n - T) x_n = y_n / \lVert R(z_n) y_n \rVert$. So $\lVert (z - T) x_n \rVert \le |z - z_n| + 2/\lVert R(z_n) \rVert \to 0$.
3. $\lVert (z - S) x \rVert \ge \big| \lVert S x \rVert - |z| \lVert x \rVert \big| = |1 - |z|| \, \lVert x \rVert$. So an approximate eigenvalue of $S$ lies on the circle, and by @prop:sptr-boundary so does each boundary point of $\sigma(S)$. Thus $\sigma(S) \cap \mathbb{D}$ is open, and it is closed in $\mathbb{D}$. It contains $0$, since $S$ is not onto. The disc $\mathbb{D}$ is connected, so $\mathbb{D} \subseteq \sigma(S)$. Since $\sigma(S)$ is closed and $\lVert S \rVert = 1$, $\sigma(S) = \overline{\mathbb{D}}$.
:::

::: solution exr:sptr-numerical-range-operators
1. Let $\lVert f \rVert = 1$. Then $\langle f, M f \rangle = \int_0^1 x |f(x)|^2 \, dx$ and $1 - \langle f, M f \rangle = \int_0^1 (1 - x) |f(x)|^2 \, dx$. Since $x > 0$ and $1 - x > 0$ for $0 < x < 1$, each integral is $0$ only if $f = 0$ almost everywhere. So both integrals are positive, and $W(M) \subseteq (0, 1)$. Let $0 < t < 1$, and take $n$ with $I = [t - \frac{1}{2n}, t + \frac{1}{2n}] \subseteq [0, 1]$. For $f = \sqrt{n} \, \mathbb{1}_I$, $\lVert f \rVert = 1$ and $\langle f, M f \rangle = n \int_I x \, dx = t$. So $W(M) = (0, 1)$, which is not closed. Its closure is $[0, 1] = \sigma(M)$, and the values $a = 0$ and $b = 1$ of @thm:sptr-self-adjoint are not attained.
2. Since $(S x)_k = x_{k-1}$ with $x_0 = 0$ and $(S^* x)_k = x_{k+1}$,
$$ \langle x, T x \rangle = \sum_{k \ge 2} \overline{x_k} \, x_{k-1} + \sum_{k \ge 1} \overline{x_k} \, x_{k+1} = \sum_{k \ge 1} \overline{x_{k+1}} \, x_k + \overline{\sum_{k \ge 1} \overline{x_{k+1}} \, x_k} , $$
which is $2 \operatorname{Re} \sum_{k \ge 1} \overline{x_{k+1}} \, x_k$. By $2 p q \le p^2 + q^2$,
$$ |\langle x, T x \rangle| \le \sum_{k \ge 1} 2 |x_k| |x_{k+1}| \le \sum_{k \ge 1} \big( |x_k|^2 + |x_{k+1}|^2 \big) \le 2 \lVert x \rVert^2 . $$
If $|\langle x, T x \rangle| = 2 \lVert x \rVert^2$, then the middle inequality is an equality, so $|x_k| = |x_{k+1}|$ for all $k$. Then $|x_k|$ is constant, so it is $0$, since $x \in \ell^2$. So $|\langle x, T x \rangle| < 2$ for a unit vector $x$.
3. By part 2, $\langle u, T u \rangle = 2 \sum_{k=1}^{n-1} \frac1n = \frac{2 (n - 1)}{n}$. For $v$ each term changes its sign, since $(-1)^{k+1} (-1)^k = -1$, so $\langle v, T v \rangle = - \frac{2 (n - 1)}{n}$. Let $n \ge 2$. Then $u$ and $v$ are linearly independent, so $x_s = ((1 - s) u + s v)/\lVert (1 - s) u + s v \rVert$ is a unit vector for $0 \le s \le 1$, and it depends continuously on $s$. The function $s \mapsto \langle x_s, T x_s \rangle$ is continuous and real, since $T$ is self-adjoint. By the intermediate value theorem it takes each value between $- \frac{2(n - 1)}{n}$ and $\frac{2(n - 1)}{n}$. Let $n \to \infty$. With part 2, $W(T) = (-2, 2)$.
4. By part 3, the numbers $a$ and $b$ of @thm:sptr-self-adjoint are $-2$ and $2$, so both lie in $\sigma(T)$. A unit eigenvector $x$ for $\pm 2$ would give $\langle x, T x \rangle = \pm 2$, against part 2. So $\pm 2$ are not eigenvalues. By @thm:sptr-normal-radius, $T$ has no residual spectrum, so $\pm 2$ lie in $\sigma_c(T)$.
:::

::: solution exr:sptr-toeplitz-hausdorff
1. Let $\alpha = \langle u, T u \rangle$ and $\beta = \langle v, T v \rangle$. If $v = c u$, then $|c| = 1$ and $\beta = \alpha$. Otherwise $E$ has dimension $2$. For $x \in E$, $\langle x, P T x \rangle = \langle P x, T x \rangle = \langle x, T x \rangle$. So the numerical range of $P T$ on $E$ lies in $W(T)$ and contains $\alpha$ and $\beta$. By @exr:cip-numerical-range it is convex, so it contains the segment from $\alpha$ to $\beta$.
2. For a unit vector $x$, $|\langle x, (z - T) x \rangle| = |z - \langle x, T x \rangle| \ge d$, and the Cauchy-Schwarz inequality gives $\lVert (z - T) x \rVert \ge d$. Since $\langle x, T^* x \rangle = \langle T x, x \rangle$ is the conjugate of $\langle x, T x \rangle$, $W(T^*)$ is the conjugate of $W(T)$, and $\overline{z}$ has the distance $d$ from its closure. The same argument applies.
3. By part 2 and @thm:bop-closed-range, $z - T$ is one to one with a closed range. Its adjoint $\overline{z} - T^*$ is one to one, so the range is dense by @prop:sptr-kernel-range. So $z - T$ is invertible, and $z \notin \sigma(T)$.
4. For a unit vector $x$, $|\langle x, S x \rangle| \le \lVert x \rVert \lVert S x \rVert = 1$, with equality only if $S x$ is a multiple of $x$, which @ex:sptr-shift-no-eigenvalue excludes. So $W(S) \subseteq \mathbb{D}$, and by part 3 $\overline{\mathbb{D}} = \sigma(S) \subseteq \overline{W(S)} \subseteq \overline{\mathbb{D}}$. The unitary $U = \operatorname{diag}(e^{ikt})$ gives $U^* S U = e^{-it} S$, so $W(S)$ is invariant under rotations, as in @exr:sptr-jordan-three. Let $w \in \mathbb{D}$. Some $p \in W(S)$ has $|p| > |w|$, since $\overline{W(S)} = \overline{\mathbb{D}}$. The circle of radius $|p|$ lies in $W(S)$, and $w$ lies on a chord of that circle. By part 1, $w \in W(S)$. So $W(S) = \mathbb{D}$.
:::

::: solution exr:sptr-gelfand-ring
1. If $\lVert 1 - b \rVert < 1$, the Neumann series $\sum_n (1 - b)^n$ converges in $A$, since $\lVert (1 - b)^n \rVert \le \lVert 1 - b \rVert^n$, and its sum is an inverse of $b$. The proof of @thm:sptr-closed-bounded then works word for word with $z 1 - a$ in place of $z - T$.
2. The resolvent identity and @lem:sptr-cauchy-riemann hold with $g(z) = f(R(z))$ for $f \in A^*$, by the same proofs. If $\sigma(a)$ is empty, the means give $f(a^{-1}) = 0$ for all $f$, so $a^{-1} = 0$ by the norming functionals, against $a^{-1} a = 1 \ne 0$. For the formula, the factorization in @prop:sptr-polynomial-mapping gives $z^n \in \sigma(a^n)$ for $z \in \sigma(a)$, so $|z|^n \le \lVert a^n \rVert$. The proof of @thm:sptr-gelfand with $h(z) = z^{n+1} f(R(z))$ gives $|f(a^n)| \le C_\rho \rho^{n+1} \lVert f \rVert$ for $\rho > r(a)$, and so $\lVert a^n \rVert \le C_\rho \rho^{n+1}$.
3. Write $\zeta$ for the function $z$. In $A$, $w - \zeta$ has an inverse exactly when it has no zero on the circle, that is, when $|w| \ne 1$. So the spectrum in $A$ is the circle. In $B$, for $|w| > 1$ the series $\sum_n \zeta^n w^{-n-1}$ converges uniformly on the circle to $1/(w - \zeta)$, so these $w$ are not in the spectrum. An inverse in $B$ is also one in $A$, so the circle lies in the spectrum in $B$. Let $|w| < 1$, and suppose that $c \in B$ is an inverse of $w - \zeta$. Take polynomials $p_n \to c$ uniformly on the circle. The polynomials $q_n(z) = (w - z) p_n(z) - 1$ tend to $0$ uniformly on the circle. By the maximum modulus principle (@cor:cif-maximum-boundary) they tend to $0$ on $\overline{\mathbb{D}}$. But $q_n(w) = -1$ for each $n$. So the spectrum in $B$ is $\overline{\mathbb{D}}$.
:::

::: solution exr:sptr-volterra-compute
The table gives the values for $N = 800$, rounded.

| $n$ | $\lVert V_N^n \rVert$ | $1/n!$ | $\lVert V_N^n \rVert^{1/n}$ | $(1/n!)^{1/n}$ | $n! \, \lVert V_N^n \rVert$ |
| --- | --- | --- | --- | --- | --- |
| $1$ | $0.63662$ | $1$ | $0.6366$ | $1$ | $0.6366$ |
| $2$ | $0.28441$ | $0.5$ | $0.5333$ | $0.7071$ | $0.5688$ |
| $3$ | $0.090812$ | $0.16667$ | $0.4495$ | $0.5503$ | $0.5449$ |
| $5$ | $4.3852 \cdot 10^{-3}$ | $8.3333 \cdot 10^{-3}$ | $0.3376$ | $0.3839$ | $0.5262$ |
| $10$ | $1.4133 \cdot 10^{-7}$ | $2.7557 \cdot 10^{-7}$ | $0.2065$ | $0.2208$ | $0.5129$ |
| $15$ | $3.8897 \cdot 10^{-13}$ | $7.6472 \cdot 10^{-13}$ | $0.1488$ | $0.1557$ | $0.5087$ |
| $20$ | $2.0830 \cdot 10^{-19}$ | $4.1103 \cdot 10^{-19}$ | $0.1164$ | $0.1204$ | $0.5068$ |

1. The first value is $\lVert V \rVert = 2/\pi$ to five digits, as in @ex:bop-volterra-norm. Each value is below the bound $1/n!$, by about a factor $2$ for large $n$.
2. The estimates decrease to $0$, as @prop:sptr-volterra says, but slowly. By Stirling's formula, $(1/n!)^{1/n}$ behaves like $e/n$, and the estimates follow this bound closely.
3. The products decrease and seem to settle near $\frac12$. This is an observation from the table, and the chapter does not prove it.
:::

::: solution exr:sptr-lean
For part 1, a solution is

```lean
example {A : Type*} [NormedRing A] [NormedAlgebra ℂ A] [CompleteSpace A] [Nontrivial A]
    (a : A) : ∃ z : ℂ, ¬ IsUnit (algebraMap ℂ A z - a) := by
  obtain ⟨z, hz⟩ := spectrum.nonempty a
  exact ⟨z, hz⟩
```
The membership `z ∈ spectrum ℂ a` is by definition the statement `¬ IsUnit (algebraMap ℂ A z - a)`, so `hz` has the required type.

For part 2, `[Nontrivial A]` says that $A$ has two different elements, so $1 \ne 0$; for $A = B(X)$ this holds exactly when $X \ne \{0\}$. `[CompleteSpace A]` matches the completeness of $X$, since $B(X)$ is complete when $X$ is. With $A = B(X)$ and $a = T$, $z \in$ `spectrum ℂ T` says that $z - T$ has no inverse in $B(X)$, which is $z \in \sigma(T)$.
:::
