---
title: Answers and solutions
---

## Check yourself

::: answer chk:gexp-opening
1. The first turn fixes $\mathbf{e}_1$ and the second sends it to $-\mathbf{e}_3$. In the same way $\mathbf{e}_2 \mapsto \mathbf{e}_3 \mapsto \mathbf{e}_1$ and $\mathbf{e}_3 \mapsto -\mathbf{e}_2 \mapsto -\mathbf{e}_2$. The vector $(1, 1, -1)$ is fixed, so it gives the axis.
2. $\cos\frac{\theta}{2} = 0$, so $\theta = 180^\circ$. Only the term with $k$ is left, so the axis is the $z$ axis.
3. The first correction is $\frac{1}{2} \, \mathbf{a} \times \mathbf{b}$. It vanishes exactly if $\mathbf{b}$ is a multiple of $\mathbf{a}$. For such $\mathbf{b}$ both turns have the same axis, and the angles add.
:::

::: answer chk:gexp-abelian
1. The vector $v_1 = (1, 1)$ is a shortest one, of length $\sqrt{2}$. The projection of $(2, 0)$ onto the line orthogonal to $v_1$ is $(1, -1)$, and the projections of the group are the multiples of it. So $(1, 1)$, $(2, 0)$ is a basis. Another basis is $(1, 1)$, $(1, -1)$.
2. It is $\mathbb{R}^2$. The map $(s, t) \mapsto \operatorname{diag}(e^s, e^t)$ is an isomorphism.
3. Yes. $\exp(tY) = \exp(sX) \exp(tY) \exp(-sX) = \exp(t \operatorname{Ad}(\exp sX) Y)$ for all $t$ gives $\operatorname{Ad}(\exp sX) Y = Y$. The derivative at $s = 0$ is $[X, Y] = 0$.
:::

::: answer chk:gexp-derivative
1. It is $Y$, because $[X(t), X'(t)] = [X_0 + tY, Y] = 0$.
2. From $[H, E] = 2E$ and $[H, F] = -2F$ the eigenvalues are $0$, $2$ and $-2$. The matrix $\pi(E - F)$ has the eigenvalues $\pm i\pi$, so $\operatorname{ad} \pi(E - F)$ has the differences $0$ and $\pm 2\pi i$ as eigenvalues. So $\exp$ is not a local diffeomorphism there.
3. By @eq:gexp-su2 the image is one point exactly if $\sin\frac{\theta}{2} = 0$, so for $\theta = 2\pi k$ with $k = 1, 2, \dots$
:::

::: answer chk:gexp-bch
1. $X * Y = tE + tF + \frac{t^2}{2} H + \cdots$, since $[E, F] = H$.
2. For perpendicular vectors $\mathbf{a} \times (\mathbf{a} \times \mathbf{b}) = -|\mathbf{a}|^2 \, \mathbf{b}$. The bracket of $Y$ with $[X, [X, Y]]$ is then a multiple of $\mathbf{b} \times \mathbf{b} = \mathbf{0}$.
3. For $|X| + |Y| < \frac{1}{3} \ln 2 = 0.231$.
:::

::: answer chk:gexp-coordinates
1. With $x = y = 1$ and $z = -\frac{1}{2}$ the right side is $\exp(X + Y)$. So $\exp(X + Y) = \exp X \exp Y \exp(-\frac{1}{2} Z)$, with the coordinates $(1, 1, -\frac{1}{2})$.
2. The turn by $90^\circ$ about the $y$ axis sends $\mathbf{e}_3$ to $\mathbf{e}_1$. So $\exp(x\hat{\mathbf{e}}_1) \exp(\frac{\pi}{2} \hat{\mathbf{e}}_2) \exp(z\hat{\mathbf{e}}_3) = \exp((x + z)\hat{\mathbf{e}}_1) \exp(\frac{\pi}{2} \hat{\mathbf{e}}_2)$. All triples $(x, 90^\circ, -x)$ belong to this turn. Coordinates must be unique near the point.
:::

::: answer chk:gexp-continuous
1. They are $t \mapsto e^{ct}$ with $c \in \mathbb{R}$, by Step 2 for $H = \mathbb{R}_{>0}$.
2. It is used to find $t_0$ with $\gamma(t) \in V$ for $|t| \le t_0$, and to go from the dense set of the numbers $t_0 k/2^m$ to all $t$.
3. Yes, by @thm:gexp-continuous-smooth. They are $(s, t) \mapsto e^{i(as + bt)}$ with $a, b \in \mathbb{R}$.
:::

::: answer chk:gexp-small
1. Yes, the group of the three cube roots of $1$, with the angles $0^\circ$ and $\pm 120^\circ$.
2. The interval $(-1, 1)$ contains no subgroup except $\{0\}$, so $\mathbb{Q}$ is a group with no small subgroups. It is not locally compact: each neighborhood of $0$ contains a sequence that converges in $\mathbb{R}$ to an irrational number near $0$. So @thm:gexp-gleason-yamabe says nothing about $\mathbb{Q}$.
3. $G' = \mathbb{Z}_p$ and $K = p^m \mathbb{Z}_p$. The quotient is a finite group with $p^m$ elements.
:::

::: answer chk:gexp-computing
1. $T_{1, 1} = [Z_1, X + Y] = 0$ and $T_{1, 0} = 0$, so $T_{2, 2} = [Z_1, T_{1, 1}] + [Z_2, T_{1, 0}] = 0$. So $3Z_3 = \frac{1}{2} [X - Y, Z_2] = \frac{1}{4} [X - Y, [X, Y]]$. This is $Z_3$ of @eq:gexp-low.
2. It is $A + B$, by @lem:gexp-commuting.
3. The error of the first method is about $57.1^\circ/n$, so $n = 115$ steps are needed. The error of the second method is about $17.3^\circ/n^2$, so $6$ steps are enough.
:::

## Exercises

::: solution exr:gexp-axb
Let $M$ be the matrix. Then $M^2 = xM$, so $M^k = x^{k - 1} M$ for $k \ge 1$. Let $E(x) = \frac{e^x - 1}{x}$ with $E(0) = 1$. Then
$$ e^M = I + \sum_{k \ge 1} \frac{x^{k - 1}}{k!} M = I + E(x) M = \begin{pmatrix} e^x & y E(x) \\ 0 & 1 \end{pmatrix} . $$
So $\exp(x, y) = (e^x, y E(x))$, as in @eq:gexp-axb. The function $E$ is smooth and positive. So $\exp$ has the smooth inverse $(a, b) \mapsto (\ln a, b/E(\ln a))$, and it is a diffeomorphism onto $G$.

The product of $(a, b)$ and $(a', b')$ is $(aa', ab' + b)$. So
$$ (x, y) * (x', y') = \Big( x + x' , \; \frac{e^x E(x') \, y' + E(x) \, y}{E(x + x')} \Big) . $$
Here $\exp$ is injective, so this holds for all pairs, and not only for small ones.
:::

::: solution exr:gexp-right-angles
In @eq:gexp-quaternion exchange the factors. The product $\frac{1}{2} (1 + j)(1 + i) = \frac{1}{2} (1 + i + j + ji)$ has $ji = -k$. So $\cos\frac{\theta}{2} = \frac{1}{2}$, and the axis is $(1, 1, -1)$. The rotation vector is $\frac{2\pi}{3\sqrt{3}} (1, 1, -1) = (1.2092, 1.2092, -1.2092)$.

The rotation that takes one result to the other is given by the quaternion
$$ \tfrac{1}{4} (1 + i + j + k)(1 - i - j + k) = \tfrac{1}{2} (1 + i - j + k) , $$
since $1 - i - j + k$ is the conjugate of $1 + i + j - k$. Its real part is $\frac{1}{2}$, so the angle is $120^\circ$. The order of two turns by $90^\circ$ makes a difference as large as the product itself.
:::

::: solution exr:gexp-degree-two
Up to degree $2$,
$$ u = e^X e^Y - 1 = (X + Y) + \big( \tfrac{1}{2} X^2 + XY + \tfrac{1}{2} Y^2 \big) + \cdots , \qquad \log(1 + u) = u - \tfrac{1}{2} u^2 + \cdots . $$
The part of degree $2$ of $u^2$ is $(X + Y)^2 = X^2 + XY + YX + Y^2$. So the part of degree $2$ of the logarithm is
$$ \tfrac{1}{2} X^2 + XY + \tfrac{1}{2} Y^2 - \tfrac{1}{2} (X^2 + XY + YX + Y^2) = \tfrac{1}{2} (XY - YX) . $$
:::

::: solution exr:gexp-heisenberg
A product of three strictly upper triangular $3 \times 3$ matrices is $0$. So $e^M = I + M + \frac{1}{2} M^2$, and
$$ e^X e^Y = I + X + Y + \tfrac{1}{2} X^2 + XY + \tfrac{1}{2} Y^2 . $$
Let $W = X + Y + \frac{1}{2} [X, Y]$. Then $W^2 = (X + Y)^2$, because all other products have at least three factors. So
$$ e^W = I + X + Y + \tfrac{1}{2} (XY - YX) + \tfrac{1}{2} (X^2 + XY + YX + Y^2) = e^X e^Y . $$
Let $g = I + u$ be in $\mathrm{Heis}$, so $u$ is strictly upper triangular. If $e^M = g$, then $u = M + \frac{1}{2} M^2$ and $u^2 = M^2$, so $M = u - \frac{1}{2} u^2$. Conversely, this $M$ has $M^2 = u^2$ and $e^M = I + u$. So each $g$ has exactly one logarithm.
:::

::: solution exr:gexp-unitary
If $X^* = -X$, then $(e^X)^* = e^{-X}$, so $e^X \in U(n)$. If also $\operatorname{tr} X = 0$, then $\det e^X = e^{\operatorname{tr} X} = 1$.

Let $U \in U(n)$. It is normal, so $U = VDV^{-1}$ with $V$ unitary and $D$ diagonal (@thm:spec-complex). The entries of $D$ have the absolute value $1$, so $D = \operatorname{diag}(e^{i\theta_1}, \dots, e^{i\theta_n})$. Put $X = V \operatorname{diag}(i\theta_1, \dots, i\theta_n) V^{-1}$. Then $X^* = -X$ and $e^X = U$.

Let $\det U = 1$. Then $\theta_1 + \dots + \theta_n = 2\pi m$ with $m \in \mathbb{Z}$. Replace $\theta_1$ by $\theta_1 - 2\pi m$. This does not change $D$, and now $\operatorname{tr} X = 0$.
:::

::: solution exr:gexp-sl2
By @prop:lgp-sl2-not-onto, $\operatorname{tr} e^X \ge -2$, with equality only for $-I$. So the image lies in the given set. We show that each element $g$ of the set is an exponential.

- If $\operatorname{tr} g > 2$, then $g$ has two real eigenvalues $\lambda$ and $1/\lambda$ with $\lambda > 1$. So $g = P \operatorname{diag}(\lambda, 1/\lambda) P^{-1}$, and this is $\exp\big( P \operatorname{diag}(\ln\lambda, -\ln\lambda) P^{-1} \big)$.
- If $\operatorname{tr} g = 2$, let $N = g - I$. By the Cayley-Hamilton theorem $N^2 = 0$. Also $\operatorname{tr} N = 0$, and $e^N = I + N = g$.
- If $-2 < \operatorname{tr} g < 2$, write $\operatorname{tr} g = 2\cos\omega$ with $0 < \omega < \pi$. The Cayley-Hamilton theorem gives $g^2 - 2\cos\omega \, g + I = 0$, so $(g - \cos\omega \, I)^2 = -\sin^2\omega \, I$. Let $X = \frac{\omega}{\sin\omega} (g - \cos\omega \, I)$. Then $\operatorname{tr} X = 0$ and $X^2 = -\omega^2 I$. So $e^X = \cos\omega \, I + \frac{\sin\omega}{\omega} X = g$.
- $-I = \exp(\pi(E - F))$, the turn by $180^\circ$.
:::

::: solution exr:gexp-so3-dexp
Let $A = \hat{\mathbf{a}}$. As a map of $\mathbb{R}^3$, $\operatorname{ad} \hat{\mathbf{a}}$ is $\mathbf{y} \mapsto \mathbf{a} \times \mathbf{y}$, which is $A$. We have $A^3 = -\theta^2 A$. So the odd powers are $A^{2m + 1} = (-\theta^2)^m A$, and the even ones are $A^{2m + 2} = (-\theta^2)^m A^2$ for $m \ge 0$. Insert them in @eq:gexp-beta:
$$ \beta(A) = I - \sum_{m \ge 0} \frac{(-1)^m \theta^{2m}}{(2m + 2)!} A + \sum_{m \ge 0} \frac{(-1)^m \theta^{2m}}{(2m + 3)!} A^2 . $$
The two sums are $\frac{1 - \cos\theta}{\theta^2}$ and $\frac{\theta - \sin\theta}{\theta^3}$.

On the axis $\mathbb{R}\mathbf{a}$ the map $\beta(A)$ is the identity. On the plane orthogonal to $\mathbf{a}$, $A$ acts as the multiplication by $i\theta$ if we take the plane as $\mathbb{C}$. So $\beta(A)$ acts there as the multiplication by $\beta(i\theta) = \frac{1 - e^{-i\theta}}{i\theta}$. This is $0$ exactly for $\theta = 2\pi k$ with $k = 1, 2, \dots$ For all other $\theta > 0$ the inverse exists, and in the plane it is the multiplication by
$$ \frac{i\theta}{1 - e^{-i\theta}} = \frac{\theta}{2} \cot\frac{\theta}{2} + \frac{i\theta}{2} . $$
The map $I + \frac{1}{2} A + cA^2$ is the identity on the axis, and in the plane it is $1 + \frac{i\theta}{2} - c\theta^2$. So
$$ \beta(A)^{-1} = I + \tfrac{1}{2} \hat{\mathbf{a}} + \frac{1}{\theta^2} \Big( 1 - \frac{\theta}{2} \cot\frac{\theta}{2} \Big) \hat{\mathbf{a}}^2 . $$
:::

::: solution exr:gexp-su2-singular
The eigenvalues of $\operatorname{ad} X$ are $0$, $i\theta$ and $-i\theta$, so
$$ \det \beta(\operatorname{ad} X) = \beta(0) \beta(i\theta) \beta(-i\theta) = \frac{(1 - e^{-i\theta})(1 - e^{i\theta})}{\theta^2} = \frac{2 - 2\cos\theta}{\theta^2} = \Big( \frac{2}{\theta} \sin\frac{\theta}{2} \Big)^2 . $$
At $X = 0$ the determinant is $1$. So the points where $\exp$ is not a local diffeomorphism are those with $\theta = 2\pi k$ and $k = 1, 2, \dots$

At such a point $\beta(\operatorname{ad} X)$ is the identity on $\mathbb{R}X$, and it is $0$ on the plane orthogonal to $\mathbf{a}$. So the kernel of $d\exp_X$ is this plane, which is the tangent plane of the sphere. The image is the line spanned by $d(L_g) X$ with $g = \exp X = (-1)^k I$.

Near $X$ the map is not injective: each neighborhood of $X$ contains infinitely many points of the sphere, and all of them go to $g$.
:::

::: solution exr:gexp-closed-rn
Let $V = \{ v \in \mathbb{R}^n : \mathbb{R}v \subseteq H \}$. For $v, w \in V$ we have $t(v + w) = tv + tw \in H$, so $V$ is a vector space. Let $v_1, \dots, v_p$ be a basis of $V$, and let $H' = H \cap V^\perp$. Write $h \in H$ as $v + w$ with $v \in V$ and $w \in V^\perp$. Then $w = h - v \in H$, so $H = V \oplus H'$.

*$H'$ is discrete.* If not, there are $h_m \in H'$ with $h_m \ne 0$ and $h_m \to 0$. Pass to a subsequence with $h_m/|h_m| \to u$, so $|u| = 1$ and $u \in V^\perp$. Let $t \in \mathbb{R}$, and let $k_m$ be the largest integer with $k_m |h_m| \le t$. Then $k_m |h_m| \to t$, so $k_m h_m \to tu$. The set $H'$ is closed, so $tu \in H'$. As this holds for all $t$, $u \in V$. But $V \cap V^\perp = \{0\}$, a contradiction.

By @lem:gexp-discrete $H' = \mathbb{Z} v_{p + 1} + \dots + \mathbb{Z} v_{p + q}$ with independent vectors of $V^\perp$. Together with $v_1, \dots, v_p$ they are independent.
:::

::: solution exr:gexp-degree-four
Let $B = [X, Y]$. We have $T_{1, 0} = 0$ and $T_{1, 1} = [Z_1, X + Y] = 0$. For $n = 1$ this gives $2Z_2 = \frac{1}{2} [X - Y, X + Y] = B$. For $n = 2$ also $T_{2, 2} = 0$, so
$$ 3Z_3 = \tfrac{1}{2} [X - Y, \tfrac{1}{2} B] , \qquad Z_3 = \tfrac{1}{12} [X - Y, B] = \tfrac{1}{12} \big( [X, [X, Y]] + [Y, [Y, X]] \big) . $$
For $n = 3$ we need $T_{2, 3} = [Z_1, T_{1, 2}] + [Z_2, T_{1, 1}] + [Z_3, T_{1, 0}] = [X + Y, T_{1, 2}]$. Here $T_{1, 2} = [Z_1, 0] + [Z_2, X + Y] = -\frac{1}{2} [X + Y, B]$. With $b_2 = \frac{1}{12}$,
$$ 4Z_4 = \tfrac{1}{24} [X - Y, [X - Y, B]] - \tfrac{1}{24} [X + Y, [X + Y, B]] = -\tfrac{1}{12} \big( [X, [Y, B]] + [Y, [X, B]] \big) . $$
By the Jacobi identity, $[X, [Y, B]] - [Y, [X, B]] = [[X, Y], B] = [B, B] = 0$. So $4Z_4 = -\frac{1}{6} [Y, [X, B]]$, and $Z_4 = -\frac{1}{24} [Y, [X, [X, Y]]]$.
:::

::: solution exr:gexp-symmetric
For small $s$ let $S(s) = \log\big( \exp(\frac{s}{2} X) \exp(sY) \exp(\frac{s}{2} X) \big)$. The coefficient of $s^n$ is the part of degree $n$. The inverse of the product is $\exp(-\frac{s}{2} X) \exp(-sY) \exp(-\frac{s}{2} X)$. So $\exp S(-s) = \exp(-S(s))$. Since $\exp$ is injective near $0$, $S(-s) = -S(s)$. So all even powers of $s$ have the coefficient $0$.

Let $B = [X, Y]$. By @eq:gexp-low, $W = (\frac{1}{2} X) * Y$ has the parts
$$ W_1 = \tfrac{1}{2} X + Y , \qquad W_2 = \tfrac{1}{4} B , \qquad W_3 = \tfrac{1}{48} [X, B] - \tfrac{1}{24} [Y, B] . $$
Let $V = \frac{1}{2} X$. The part of degree $3$ of $W * V$ is
$$ W_3 + \tfrac{1}{2} [W_2, V] + \tfrac{1}{12} \big( [W_1, [W_1, V]] + [V, [V, W_1]] \big) . $$
The second term is $-\frac{1}{16} [X, B]$. Since $[W_1, V] = -\frac{1}{2} B$, the third is $\frac{1}{12} [-\frac{1}{2} W_1 + \frac{1}{2} V, B] = -\frac{1}{24} [Y, B]$. The sum is
$$ -\tfrac{1}{24} [X, [X, Y]] - \tfrac{1}{12} [Y, [X, Y]] . $$
:::

::: solution exr:gexp-unipotent
The Lie algebra $\mathfrak{n}$ consists of the strictly upper triangular matrices, and a product of $n$ of them is $0$. So for $M \in \mathfrak{n}$ and $u = g - I$ with $g \in N$,
$$ \exp M = \sum_{k = 0}^{n - 1} \frac{M^k}{k!} , \qquad \log g = \sum_{k = 1}^{n - 1} \frac{(-1)^{k - 1}}{k} u^k . $$
Both are polynomial maps, from $\mathfrak{n}$ to $N$ and from $N$ to $\mathfrak{n}$. The formal power series of $e^z - 1$ and $\log(1 + w)$ are inverse to each other. So $\log \exp M = M$ and $\exp \log g = g$, because all terms from the power $n$ on are $0$. Polynomial maps are smooth, so $\exp$ is a diffeomorphism.

Let $\mathfrak{h}$ be a subalgebra and $X, Y \in \mathfrak{h}$. The algebra $\mathfrak{n}$ is nilpotent, so $\exp X \exp Y = \exp(X * Y)$ by @prop:gexp-nilpotent. Here $X * Y$ is a finite sum of brackets of $X$ and $Y$, so it lies in $\mathfrak{h}$. Also $(\exp X)^{-1} = \exp(-X)$. So $\exp \mathfrak{h}$ is a subgroup. The subspace $\mathfrak{h}$ is closed in $\mathfrak{n}$, and $\exp$ is a homeomorphism, so $\exp \mathfrak{h}$ is closed in $N$.
:::

::: solution exr:gexp-borel
*The case $G = \mathbb{R}$.* Let $V$ be a neighborhood of $e$ in $H$. By continuity of $(g, h) \mapsto gh^{-1}$ there is an open neighborhood $V_0$ of $e$ with $V_0 V_0^{-1} \subseteq V$. The topology of $H$ has a countable basis, so countably many of the translates $V_0 h$ cover $H$, say $V_0 h_1, V_0 h_2, \dots$ The sets $B_m = F^{-1}(V_0 h_m)$ are Borel sets and cover $\mathbb{R}$. So one of them has positive Lebesgue measure. For $s, t \in B_m$,
$$ F(s - t) = F(s) F(t)^{-1} \in V_0 h_m h_m^{-1} V_0^{-1} \subseteq V . $$
By @exr:omeas-steinhaus the differences $s - t$ contain an interval around $0$. So $F$ is continuous at $0$. Since $F(t_0 + t) = F(t_0) F(t)$, it is continuous everywhere.

*The general case.* Let $E_1, \dots, E_n$ be a basis of $\mathfrak{g}$. The map $t \mapsto F(\exp tE_i)$ is Borel measurable, as a composite of a continuous map and a Borel measurable one. It is a homomorphism, so it is continuous by the first case. By Step 2 of the proof of @thm:gexp-continuous-smooth it is $\exp(tY_i)$. Step 3 of that proof uses only this, and it shows that $F$ is smooth.
:::

::: solution exr:gexp-sl2c
*Not onto.* Let $g = -(I + E)$ with $E = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$. Its trace is $-2$. Suppose that $g = e^X$ with $\operatorname{tr} X = 0$. By the Cayley-Hamilton theorem $X^2 = \mu^2 I$ for some $\mu \in \mathbb{C}$. If $\mu = 0$, then $e^X = I + X$ has the trace $2$. So $\mu \ne 0$, and the series gives $e^X = \cosh\mu \, I + \frac{\sinh\mu}{\mu} X$. The trace gives $\cosh\mu = -1$. Then $\sinh^2\mu = \cosh^2\mu - 1 = 0$, so $e^X = -I \ne g$.

*Onto after the quotient.* Let $g \in SL(2, \mathbb{C})$. If $g$ is diagonalizable, then $g = P \operatorname{diag}(z, 1/z) P^{-1}$. Choose $\mu$ with $e^\mu = z$. Then $g = \exp\big( P \operatorname{diag}(\mu, -\mu) P^{-1} \big)$. If $g$ is not diagonalizable, its two eigenvalues are equal, so both are $1$ or both are $-1$. Then $g = \pm(I + N)$ with $N^2 = 0$ and $\operatorname{tr} N = 0$. Here $I + N = e^N$, so the class of $g$ is the class of $e^N$.
:::

::: solution exr:gexp-goldberg
*The generating function.* For a number $t$ let
$$ \Gamma(z) = \frac{e^z - 1}{1 + t(e^z - 1)} = \sum_{s \ge 1} \gamma_s(t) z^s . $$
The first coefficient is $1$. A direct computation gives $\frac{\partial\Gamma}{\partial t} = -\Gamma^2$ and
$$ \frac{\partial\Gamma}{\partial z} = \frac{e^z}{(1 + t(e^z - 1))^2} = (1 - t\Gamma)\big( 1 + (1 - t)\Gamma \big) = 1 + (1 - 2t)\Gamma - t(1 - t)\Gamma^2 = 1 + \frac{\partial}{\partial t} \big( t(1 - t)\Gamma \big) . $$
The coefficients of $z^{s - 1}$ with $s \ge 2$ give $s\gamma_s = \frac{d}{dt} \big( t(1 - t)\gamma_{s - 1} \big)$. So these are the $\gamma_s$ of the exercise.

*The inverse of $1 + tu$.* Let $u = e^x e^y - 1$, $p = \Gamma(x)$ and $q = \Gamma(y)$. Then $(1 - tp)^{-1} = 1 + t(e^x - 1)$ and $(1 - tp)^{-1} p = e^x - 1$, and the same holds for $q$ and $y$. So
$$ (1 - tp)^{-1} \big( 1 - t(t - 1) pq \big) (1 - tq)^{-1} = (1 - t + te^x)(1 - t + te^y) - t(t - 1)(e^x - 1)(e^y - 1) . $$
The right side is $1 - t + te^x e^y = 1 + tu$. We take inverses and get
$$ \frac{u}{1 + tu} = \frac{1}{t} \big( 1 - (1 + tu)^{-1} \big) = \frac{1}{t} \Big( 1 - (1 - tq) \sum_{k \ge 0} t^k (t - 1)^k (pq)^k (1 - tp) \Big) . $$

*The coefficients.* The product $(pq)^k$ with $k \ge 1$ has the coefficient $-t^{k - 1}(t - 1)^k = a_{2k}$. The products $(pq)^k p$ and $q(pq)^k$ both have $t^k(t - 1)^k = a_{2k + 1}$. The product $(qp)^k$ with $k \ge 1$ has $-t^k(t - 1)^{k - 1}$. Now insert $p = \sum \gamma_s x^s$ and $q = \sum \gamma_s y^s$. A word $w$ that begins with $x$ and has $m$ blocks comes only from the product $pqp\cdots$ with $m$ factors. Its coefficient there is $\gamma_{s_1} \cdots \gamma_{s_m}$. Integrate over $t$.

*Words that begin with $y$.* For odd $m$ nothing changes. For $m = 2k$ the factor $a_{2k}$ is replaced by $-t^k(t - 1)^{k - 1}$. Here the substitution $t \mapsto 1 - t$ helps. From $\frac{e^z - 1}{1 + (1 - t)(e^z - 1)} = -\frac{e^{-z} - 1}{1 + t(e^{-z} - 1)}$ we get $\gamma_s(1 - t) = (-1)^{s - 1} \gamma_s(t)$. Let $n$ be the number of letters. The substitution changes the product of the $\gamma_{s_i}$ by $(-1)^{n - m}$, which is $(-1)^n$ for $m = 2k$, and it turns $-t^k(t - 1)^{k - 1}$ into $-a_{2k}$. So the coefficient is $(-1)^{n - 1}$ times that of the word with $x$ and $y$ exchanged.

*Examples.* We have $\gamma_2 = \frac{1}{2} - t$. So
$$ c_{xy} = \int_0^1 (1 - t) \, dt = \tfrac{1}{2} , \qquad c_{xxy} = \int_0^1 (1 - t)(\tfrac{1}{2} - t) \, dt = \tfrac{1}{12} , $$
$$ c_{xyx} = \int_0^1 t(t - 1) \, dt = -\tfrac{1}{6} , \qquad c_{xyxy} = -\int_0^1 t(t - 1)^2 \, dt = -\tfrac{1}{12} . $$
:::

::: solution exr:gexp-zassenhaus
*The neighborhood.* Choose a norm on $\mathfrak{g}$. Let $c(X, Y)$ be the logarithm of the commutator $\exp X \exp Y \exp(-X) \exp(-Y)$. It is defined and smooth for $|X|, |Y| \le \varepsilon_0$ with some $\varepsilon_0 > 0$. Since $c(X, 0) = c(0, Y) = 0$,
$$ c(X, Y) = \int_0^1 \!\! \int_0^1 \frac{\partial^2}{\partial s \, \partial t} \, c(sX, tY) \, ds \, dt , \qquad |c(X, Y)| \le K |X| |Y| $$
with a constant $K$. Choose $\varepsilon \le \varepsilon_0$ with $K\varepsilon \le \frac{1}{2}$ and so small that $\exp$ is a homeomorphism from the closed ball of radius $\varepsilon$ onto its image, and that it maps the open ball $B_\varepsilon$ onto an open set. Let $U = \exp B_\varepsilon$, and write $|g| = |X|$ for $g = \exp X \in U$. Then for $g, h \in U$ the commutator $[g, h]$ lies in $U$, and $|[g, h]| \le \frac{1}{2} |h|$.

*Finitely many elements.* Let $\Gamma$ be discrete and generated by elements of $U$, and let $S = \Gamma \cap U$. If $S$ were infinite, its elements would accumulate at a point of the compact set $\exp \overline{B_\varepsilon}$. Then there would be $g \ne h$ in $S$ with $g^{-1} h$ as near to $e$ as we like, against the discreteness. So $S$ is finite. The commutator of two elements of $S$ lies in $S$.

*Long commutators.* Let $S_1 = S$ and $S_{i + 1} = \{ [g, h] : g \in S, h \in S_i \}$. From $S_2 \subseteq S_1$ we get $S_{i + 1} \subseteq S_i$ by induction. The elements of $S_{i + 1}$ have a length of at most $2^{-i} \varepsilon$. As $S$ is finite, there is a $c$ with $S_{c + 1} = \{e\}$.

*A central series.* Let $\Gamma_i$ be the subgroup generated by $S_i$. So $\Gamma_1 = \Gamma$, $\Gamma_{i + 1} \subseteq \Gamma_i$ and $\Gamma_{c + 1} = \{e\}$. We claim that $\Gamma_i$ is normal and $[\Gamma, \Gamma_i] \subseteq \Gamma_{i + 1}$ for $i \le c$. Go down from $i = c$, and suppose that $\Gamma_{i + 1}$ is normal in $\Gamma$. In $\Gamma/\Gamma_{i + 1}$ the images of $S_i$ commute with the images of $S$, because $[g, h] \in S_{i + 1}$ for $g \in S$ and $h \in S_i$. The set $S$ generates $\Gamma$, so the image of $\Gamma_i$ is central in $\Gamma/\Gamma_{i + 1}$. This is the claim for $i$. So $\Gamma_1 \supseteq \Gamma_2 \supseteq \dots \supseteq \Gamma_{c + 1} = \{e\}$ is a central series, and $\Gamma$ is nilpotent (@def:solv-nilpotent).
:::

::: solution exr:gexp-radius
*The estimate.* The recursion @eq:gexp-recursion gives $Z_n(1)$ for $n \le 60$. The smallest of the numbers $|Z_n(1)|^{-1/n}$ is $3.316$ for $10 \le n \le 20$, $3.488$ for $20 \le n \le 40$, and $3.573$ for $40 \le n \le 60$. They grow slowly, so the radius of convergence is somewhat larger than $3.57$.

*The exact value.* By @eq:gexp-quaternion the product has the angle $2\arccos c$ with $c = \cos^2\frac{\theta}{2} = \frac{1}{2} (1 + \cos\theta)$. The last three terms are $\frac{1}{2} \sin\theta$, $\frac{1}{2} \sin\theta$ and $\frac{1}{2} (1 - \cos\theta)$, and the length of this vector is $\sqrt{1 - c^2}$. So the rotation vector is
$$ h(c) \, \big( \tfrac{1}{2} \sin\theta, \; \tfrac{1}{2} \sin\theta, \; \tfrac{1}{2} (1 - \cos\theta) \big) , \qquad h(c) = \frac{2\arccos c}{\sqrt{1 - c^2}} . $$
With $c = \cos w$ we have $h = 2w/\sin w$, an even function of $w$ that is analytic for $|\operatorname{Re} w| < \pi$. So $h$ is an analytic function of $c$ on $\mathbb{C}$ without the ray $(-\infty, -1]$, and $|h| \to \infty$ for $c \to -1$.

The number $c$ lies on the ray exactly if $\cos\theta \le -3$. For complex $\theta$ this means $\theta = (2k + 1)\pi \pm i\tau$ with $\cosh\tau \ge 3$. The nearest such points to $0$ are $\pm\pi \pm i \operatorname{arcosh} 3$. So the rotation vector is analytic in the disk around $0$ up to the radius
$$ \rho = \sqrt{\pi^2 + (\operatorname{arcosh} 3)^2} = 3.6023 , $$
and its power series converges there. For small $\theta$ it is the series $\sum Z_n(\theta)$. At $\theta = \pi + i \operatorname{arcosh} 3$ we have $c = -1$ and $\frac{1}{2} (1 - \cos\theta) = 2$, so the third coordinate is not bounded near this point. So the radius is exactly $\rho$, which is $206.4^\circ$. This is much more than the bound $\frac{1}{2} \ln 2$ of @thm:gexp-dynkin, which is $19.9^\circ$.

*The turns by $0.3$ and $0.4$.* Replace the angles by $0.3s$ and $0.4s$. Then $c(s) = \cos(0.15s) \cos(0.2s)$, and for $|s| \le 1$ we have $|c(s) - 1| \le \cosh 0.15 \cosh 0.2 - 1 < 0.04$. This also holds with $0.05$ on a slightly larger disk. So $c(s)$ stays far from the ray, the rotation vector is analytic there, and the series converges at $s = 1$.
:::

::: solution exr:gexp-lean
For commuting matrices the binomial theorem holds, so
$$ \sum_{m \ge 0} \frac{(A + B)^m}{m!} = \sum_{m \ge 0} \sum_{k = 0}^{m} \frac{A^k}{k!} \frac{B^{m - k}}{(m - k)!} = e^A e^B . $$
The double series converges absolutely, so the order of its terms is free. In Mathlib this is one theorem.

```lean
import Mathlib.Analysis.Normed.Algebra.MatrixExponential

open Matrix NormedSpace

theorem exp_add_of_commuting {n : Type*} [Fintype n] [DecidableEq n]
    (A B : Matrix n n ℂ) (h : A * B = B * A) :
    exp (A + B) = exp A * exp B :=
  Matrix.exp_add_of_commute A B h
```

The hypothesis `h` is a term of the type `Commute A B`. The file was checked against Mathlib.
:::
