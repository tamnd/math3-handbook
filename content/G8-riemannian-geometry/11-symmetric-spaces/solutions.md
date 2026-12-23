---
title: Solutions
---

## Check yourself

::: answer chk:rsym-opening
1. $\langle s_p x, s_p y \rangle = 4\langle x, p \rangle \langle y, p \rangle - 2\langle x, p \rangle \langle p, y \rangle - 2\langle x, p \rangle \langle p, y \rangle + \langle x, y \rangle = \langle x, y \rangle$. A fixed point has $x = \langle x, p \rangle p$, so it is $p$ or $-p$.
2. Yes: the turn by $180°$ about the line that goes through the point and meets the axis at a right angle.
3. $A \mapsto 16A^{-1}$. It is $S$ after the isometry $A \mapsto \frac{1}{4}A$ and before $A \mapsto 4A$.
:::

::: answer chk:rsym-definition
1. At the end: the new geodesic runs to $2t_0$, and only for $t_0 > \frac{b}{2}$ is this later than $b$.
2. No. It is not complete, against @thm:rsym-homogeneous.
3. The rotation by the angle $t$ about the axis of the equator. It is the identity for $t \in 2\pi\mathbb{Z}$.
:::

::: answer chk:rsym-local
1. No. $R(-u, -v)(-w) = -R(u, v)w$ holds for each tensor of this kind. An even number of vectors in all gives no condition.
2. $M$ is not simply connected, since $\pi_1(L(5, 1)) \cong \mathbb{Z}/5$. The map $L$ keeps the curvature.
3. No. It is locally symmetric, but its fundamental group is not abelian, against @exr:rsym-abelian.
:::

::: answer chk:rsym-pairs
1. The second and the third can fail. The first holds for each subgroup.
2. $K$ is embedded, so $h_i \to e$ in $G$ gives $h_i \to e$ in $K$. It is closed, so $G/K$ is a Hausdorff space. Compactness is used only for the inner product in @thm:rsym-pair.
3. The element $(a, a)$ acts by $x \mapsto axa^{-1}$, so it acts on $T_1U$ by $\mathrm{Ad}(a)$. For $\mathrm{SU}(2)$ these are the rotations of $\mathbb{R}^3$.
:::

::: answer chk:rsym-curvature
1. $R(X, Y)Z$ stays the same, and $K$ is divided by $c$.
2. Only if $[\mathfrak{p}, \mathfrak{p}] = 0$, since $[\mathfrak{p}, \mathfrak{p}] \subseteq \mathfrak{k}$ and $\mathfrak{k} \cap \mathfrak{p} = 0$. In the same way a Lie triple system is a subalgebra exactly if it is abelian.
3. By @eq:rcur-cpn $R(u, v)v = u + 3\langle u, iv \rangle iv$ for orthonormal $u, v$. Take $u = e_1$ and $v = \frac{1}{\sqrt{2}}(ie_1 + e_2)$. Then $\langle u, iv \rangle \ne 0$, and $iv = \frac{1}{\sqrt{2}}(-e_1 + ie_2)$ is not in the plane of $u$ and $v$.
:::

::: answer chk:rsym-duality
1. None of the three. The factors are $M_+ = S^2$ and $M_- = \mathbb{H}^2$, and $M_0$ is a point.
2. It is flat, since $R^* = 0$ by @prop:rsym-dual.
3. The matrix $i \cdot 1$ lies in $\mathfrak{k}$ and commutes with all of $\mathfrak{p}$.
:::

::: answer chk:rsym-spd
1. $\sqrt{2}\log 4 \approx 1.961$ and $\sqrt{3}\log 4 \approx 2.401$.
2. Exactly if $VW = WV$, for linearly independent $V, W$, since $\operatorname{tr}([V, W]^2) = -|[V, W]|^2$.
3. In both cases, yes. The geodesics are $4^t \cdot 1$ and $\operatorname{diag}(1, 4^t)$, and they run on the segments.
:::

::: answer chk:rsym-rank
1. Both have rank $2$. A geodesic in each factor gives a flat of $S^2 \times \mathbb{H}^2$.
2. Those with two equal entries. They commute with matrices that are not diagonal.
3. The factor $\mathbb{R}$. It adds $1$ to the rank $n - 1$.
:::

::: answer chk:rsym-uses
1. Yes. Let $C \supseteq \mathrm{O}(n)$ be compact. It has a fixed point $P$ in the Hadamard manifold $\mathcal{P}_n$. As in @cor:rsym-maximal-compact $P = c \cdot 1$, so $gg^{\mathsf{T}} = 1$ for $g \in C$.
2. No. For equal weights $f$ has two least points, the two points in the middle between them.
3. They commute, so it is $\operatorname{diag}(\sqrt[3]{8}, \sqrt[3]{27}) = \operatorname{diag}(2, 3)$.
:::

## Exercises

::: solution exr:rsym-cylinder
$s(e^{i\theta}, y) = (e^{i(2a - \theta)}, 2b - y)$ is an isometry of the product that keeps the point and has the derivative $-1$ there. A fixed point has $y = b$ and $e^{i\theta} = \pm e^{ia}$. So there are two of them.
:::

::: solution exr:rsym-diagonal
$A^{-1}B = \operatorname{diag}(2, 1, \frac{1}{4})$. The logarithms are $\log 2$, $0$ and $-2\log 2$, so $d = \sqrt{5}\log 2 \approx 1.550$. The matrices commute, so the middle is $A^{1/2}B^{1/2} = \operatorname{diag}(\sqrt{2}, 2, 2)$.
:::

::: solution exr:rsym-rank-products
For $S^2 \times S^2$ we have $\mathfrak{p} = \mathfrak{p}_1 \oplus \mathfrak{p}_2$, and the parts commute. An abelian subspace has abelian images in $\mathfrak{p}_1$ and $\mathfrak{p}_2$. These have dimension at most $1$, since $S^2$ has $K = 1$. So the rank is $2$, and a product of two great circles is a maximal flat. The torus is flat, so its rank is $2$, and the maximal flat is $T^2$.
:::

::: solution exr:rsym-h2-brackets
$[E_1, E_2] = 2U$, $[U, E_1] = -2E_2$ and $[U, E_2] = 2E_1$. Here $\mathfrak{p} = \mathbb{R}E_1 + \mathbb{R}E_2$ and $\mathfrak{k} = \mathbb{R}U$. So $[\mathfrak{p}, \mathfrak{p}] \subseteq \mathfrak{k}$, $[\mathfrak{k}, \mathfrak{p}] \subseteq \mathfrak{p}$ and $[\mathfrak{k}, \mathfrak{k}] = 0$.
:::

::: solution exr:rsym-product
If $M$ and $N$ are symmetric, $(x, y) \mapsto (s_p(x), s_q(y))$ is the symmetry at $(p, q)$.

Conversely let $s$ be the symmetry of $M \times N$ at $(p, q)$. The product is complete by @thm:rsym-homogeneous, so $M$ is complete. Each $x \in M$ is $\exp_p v$ for some $v$. By @eq:rsym-exp $s(\exp_p v, q) = (\exp_p(-v), q)$. So $s$ maps $M \times \{q\}$ to itself, and since $s \circ s = \mathrm{id}$, onto itself. The restriction is an isometry of $M$ with fixed point $p$ and derivative $-1$. The same holds for $N$.
:::

::: solution exr:rsym-transport
Let $c$ consist of geodesics from $p_{i-1}$ to $p_i$ for $i = 1, \dots, m$. By @prop:rsym-transvection the parallel transport along the $i$-th one is the derivative at $p_{i-1}$ of a transvection $\varphi_i$ with $\varphi_i(p_{i-1}) = p_i$. So the transport along $c$ is the derivative at $p$ of $\varphi_m \circ \dots \circ \varphi_1$. If $q = p$, this isometry fixes $p$.

On $S^2$ let the triangle have the vertices $e_1, e_2, e_3$. The three transvections are the rotations by $90°$ about $e_3$, $e_1$ and $e_2$. The first takes $e_2$ to $-e_1$, the second keeps $-e_1$, and the third takes it to $e_3$. So the product fixes $e_1$ and takes $e_2$ to $e_3$. It is the rotation by $90°$ about $p = e_1$.
:::

::: solution exr:rsym-invariance
The maps $A \mapsto A^{-1}$ and $A \mapsto CAC^{\mathsf{T}}$ are isometries by @thm:rsym-spd, so they keep $d$. Let $P$ be the middle of the geodesic from $A$ to $B$. By @eq:rsym-exp its symmetry $X \mapsto PX^{-1}P$ exchanges $A$ and $B$.
:::

::: solution exr:rsym-closed-geodesics
Write $M = G/K$ as in @prop:rsym-converse. The group $G$ is compact, since $M$ and $K$ are and $G$ is locally a product of both by @lem:rsym-quotient. Let $X \in \mathfrak{p}$ be a unit vector, and let $T$ be the closure of $\{\exp(tX)\}$ in $G$. It is a compact connected abelian group, and a Lie group by the proof of @thm:lgp-closed-subgroup. Since $\sigma(\exp tX) = \exp(-tX)$, we have $\sigma(a) = a^{-1}$ for all $a \in T$. So the Lie algebra of $T$ lies in $\mathfrak{p}$. It is abelian and contains $X$, and the rank is $1$, so it is $\mathbb{R}X$. So $T$ is a compact connected group of dimension $1$, a circle, and $\exp(tX) = e$ for some $t > 0$. Hence $\exp(tX)o$ is a closed geodesic.

Let $Y$ be another unit vector in $\mathfrak{p}$. The lines $\mathbb{R}X$ and $\mathbb{R}Y$ are maximal abelian. By @thm:rsym-maximal-flats there is a $k \in K$ with $\mathrm{Ad}(k)X = \pm Y$. So $k$ takes the one geodesic to the other, perhaps with the reverse direction, and the periods are equal. For geodesics from other points use that $G$ is transitive.
:::

::: solution exr:rsym-determinant
Let $S = A^{-1/2}BA^{-1/2}$ with the eigenvalues $\lambda_i > 0$. Then $\det\gamma(t) = \det A \, (\det S)^t = \det A \, (\frac{\det B}{\det A})^t$. This is the formula.

On the segment $(1 - t)A + tB = A^{1/2}((1 - t) + tS)A^{1/2}$ has the determinant $\det A\prod_i(1 - t + t\lambda_i)$. The logarithm is concave, so $\log(1 - t + t\lambda_i) \ge t\log\lambda_i$. The product over $i$ gives the claim. For $0 < t < 1$ the logarithm gives equality only if all $\lambda_i = 1$. So the two are equal exactly if $A = B$ or $t \in \{0, 1\}$.
:::

::: solution exr:rsym-abelian
*Each class contains a geodesic loop.* Let $\tilde{p}$ lie over $p$ in the universal cover, which is complete by @cor:hori-covering-complete. A loop $c$ at $p$ lifts to a path from $\tilde{p}$ to some $\tilde{p}'$ over $p$. A shortest geodesic from $\tilde{p}$ to $\tilde{p}'$ has the same ends, so its image is a geodesic loop in the class of $c$.

*The symmetry reverses it.* Let $\gamma \colon \mathbb{R} \to M$ be a geodesic with $\gamma(0) = \gamma(1) = p$ that is not constant. For its transvections $\gamma(t + 1) = \tau_t\tau_1(p) = \tau_t(p) = \gamma(t)$. So $s_p(\gamma(t)) = \gamma(-t) = \gamma(1 - t)$, the loop run backwards.

So the homomorphism $(s_p)_*$ of $\pi_1(M, p)$ is $\alpha \mapsto \alpha^{-1}$. Hence $\beta^{-1}\alpha^{-1} = (\alpha\beta)^{-1} = \alpha^{-1}\beta^{-1}$ for all $\alpha, \beta$, and the group is abelian.
:::

::: solution exr:rsym-cpn-dual
*Part 1.* Since $\operatorname{Re} v^*w = 0$, we have $v^*w = i\tau$ with $\tau \in \mathbb{R}$. A product of matrices gives
$$ [X_v, X_w] = \begin{pmatrix} -2i\tau & 0 \\ 0 & wv^* - vw^* \end{pmatrix} , \qquad [[X_v, X_w], X_w] = X_u \ \text{ with } \ u = (wv^* - vw^*)w + 2i\tau w = 3i\tau w - v . $$
By @eq:rsym-curvature $K = \langle -u, v \rangle = 1 - 3\operatorname{Re}((i\tau w)^*v) = 1 + 3\tau^2$. Here $\tau^2 = \langle iw, v \rangle^2$, so this is @eq:rcur-cpn. All $\tau \in [-1, 1]$ occur, and $1 \le K \le 4$.

*Part 2.* By @prop:rsym-dual the dual space has the curvatures from $-4$ to $-1$. For $\tau = \pm 1$ the plane is the complex line of $v$. For $\tau = 0$ it is a plane with $v^*w = 0$. In both cases $u$ lies in the plane, and so does the bracket with $X_v$. So these planes are Lie triple systems. They are tangent to totally geodesic surfaces with $K = -4$ and with $K = -1$ (@prop:rsym-triple).
:::

::: solution exr:rsym-conjugate
By @eq:rsym-curvature $R(Y, X)X = -[[Y, X], X] = -(\operatorname{ad} X)^2 Y$. The left side is symmetric in $Y$ by the symmetries of $R$. Write a Jacobi field along $\gamma$ as $J(t) = d(\exp tX)j(t)$ with $j(t) \in \mathfrak{p}$. The maps $d(\exp tX)$ are the parallel transport and keep $R$. So $j'' = (\operatorname{ad} X)^2 j$.

In an eigenbasis $e_1, \dots, e_n$ of $\mathfrak{p}$ the solutions with $j(0) = 0$ are sums of $\sin(\lambda t)e_j$ for the eigenvalue $-\lambda^2$, of $te_j$ for $0$, and of $\sinh(\mu t)e_j$ for $\mu^2 > 0$. Only the first kind has zeros with $t > 0$, at $t = \frac{\pi m}{\lambda}$. The multiplicity of $\gamma(t)$ is the number of the $e_j$ with an eigenvalue $-\lambda^2 < 0$ and $\lambda t \in \pi\mathbb{Z}$.

For $S^n$ the eigenvalue $-1$ has multiplicity $n - 1$, and the conjugate points are at $\pi m$. For $\mathbb{C}P^n$ and $X = X_w$ the last solution gives the eigenvalue $-4$ on $iw$ and $-1$ on the $2n - 2$ directions with $v^*w = 0$. So the multiplicity is $1$ at $\frac{\pi}{2}, \frac{3\pi}{2}, \dots$ and $2n - 1$ at $\pi, 2\pi, \dots$. For the noncompact type $K \le 0$ gives no negative eigenvalue and no conjugate point.
:::

::: solution exr:rsym-polar
Let $A = gg^{\mathsf{T}}$. The geodesic from $1$ to $A$ is $A^t$. Let $p = A^{1/2}$ be its middle and $k = p^{-1}g$. Then $kk^{\mathsf{T}} = p^{-1}Ap^{-1} = 1$, so $k \in \mathrm{O}(n)$ and $g = pk$. If also $g = p'k'$, then $p'^2 = gg^{\mathsf{T}} = A$. So $p'$ is the middle of the only geodesic from $1$ to $A$, and $p' = p$, $k' = k$.

The map $(p, k) \mapsto pk$ is smooth, and it is a bijection. By @thm:rsym-spd $\exp_1$ is a diffeomorphism, so $A^{1/2} = \exp_1(\frac{1}{2}\exp_1^{-1}(A))$ depends smoothly on $A$. So $p$ and $k = p^{-1}g$ depend smoothly on $g$.
:::

::: solution exr:rsym-sl3
Take an orthonormal eigenbasis of $V$ with the eigenvalues $\mu_1, \mu_2, \mu_3$. The entries of $[V, W]$ are $(\mu_a - \mu_b)W_{ab}$. So
$$ K(V, W) = -\tfrac{1}{4}|[V, W]|^2 = -\tfrac{1}{4}\sum_{a \ne b}(\mu_a - \mu_b)^2 W_{ab}^2 . $$
Here $(\mu_a - \mu_b)^2 \le 2(\mu_a^2 + \mu_b^2) \le 2$ and $\sum W_{ab}^2 \le 1$, so $K \ge -\frac{1}{2}$. The plane of @ex:rsym-spd2, put in the first two coordinates, has $K = -\frac{1}{2}$.

$K = 0$ holds exactly if $V$ and $W$ commute, so if they are diagonal in one orthonormal basis. These are the tangent planes of the maximal flats through $1$.

A maximal flat that contains $e^{tV}$ belongs to a maximal abelian subspace with $V \in \mathfrak{a}$, so to three orthogonal eigenlines of $V$. If the $\mu_a$ are different, there is one. If two of them are equal, each orthogonal pair of lines in their plane gives a flat, and there are infinitely many.
:::

::: solution exr:rsym-tori
The metric gives an inner product on $\mathfrak{u}$ that $\mathrm{Ad}(U)$ keeps. So each $\operatorname{ad} A$ is skew, and $\langle [Z, Y], H \rangle = \langle Z, [Y, H] \rangle$.

*Part 1.* The maps $(\operatorname{ad} A)^2$ for $A \in \mathfrak{t}$ are symmetric and commute. So $\mathfrak{u}$ has a basis $e_j$ with $(\operatorname{ad} A)^2 e_j = q_j(A)e_j$, and $q_j(A)|e_j|^2 = -|[A, e_j]|^2$. If $q_j = 0$, then $e_j$ commutes with $\mathfrak{t}$, so $e_j \in \mathfrak{t}$ by maximality. The zeros of the other quadratic forms $q_j$ do not cover $\mathfrak{t}$. Choose $H$ off these zeros. If $[H, X] = 0$ for $X = \sum x_j e_j$, then $q_j(H)x_j = 0$ for all $j$. So $X \in \mathfrak{t}$.

*Part 2.* Let $\varphi(u) = \langle \mathrm{Ad}(u)X, H \rangle$ have its maximum on the compact group $U$ at $u$, and $Y = \mathrm{Ad}(u)X$. For each $Z \in \mathfrak{u}$ the derivative of $\varphi(\exp(tZ)u)$ at $t = 0$ is $0 = \langle [Z, Y], H \rangle = \langle Z, [Y, H] \rangle$. So $[Y, H] = 0$ and $Y \in \mathfrak{t}$.

*Part 3.* Let $T$ and $T'$ be maximal tori with the Lie algebras $\mathfrak{t}$ and $\mathfrak{t}'$. They are maximal abelian: for an abelian $\mathfrak{s} \supseteq \mathfrak{t}$ the closure of $\exp\mathfrak{s}$ is a torus that contains $T$, as in Section 11.8. Let $H' \in \mathfrak{t}'$ be as in part 1. By part 2 there is a $u$ with $\mathrm{Ad}(u)H' \in \mathfrak{t}$. All of $\mathfrak{t}$ commutes with $\mathrm{Ad}(u)H'$, so $\mathfrak{t} \subseteq \mathrm{Ad}(u)\mathfrak{t}'$. Both are maximal, so they are equal, and $T = uT'u^{-1}$.

Let $g \in U$. By @cor:hori-group-exp $g = \exp X$ for some $X \in \mathfrak{u}$. With $u$ from part 2 $ugu^{-1} = \exp(\mathrm{Ad}(u)X) \in T$. So $g$ lies in the maximal torus $u^{-1}Tu$.
:::

::: solution exr:rsym-negative
The manifold $M$ is complete, so $\tilde{M}$ is complete, simply connected and locally symmetric. By @thm:rsym-global it is a symmetric space. As $K < 0$ and $\dim \ge 2$, $\operatorname{Ric} < 0$. So it is of noncompact type. If it had a flat of dimension $2$, the tangent planes of the flat would have $K = 0$ by @lem:rsym-flats and @eq:rsym-curvature. So the rank is $1$.

Let $X, Y$ be unit vectors in $\mathfrak{p}$. The lines $\mathbb{R}X$ and $\mathbb{R}Y$ are maximal abelian, so by @thm:rsym-maximal-flats some $k \in K$ has $\mathrm{Ad}(k)X = \pm Y$. If the sign is $-1$, follow $k$ by the symmetry $s_o$. So the isometries that fix $o$ are transitive on the unit vectors at $o$. The space is homogeneous, so the isometries are transitive on all unit tangent vectors.

We state the list without a proof. Up to scale $\tilde{M}$ is $\mathbb{H}^n$, or the dual of the complex projective space $\mathbb{C}P^n$ or of the quaternionic one for $n \ge 2$, or the dual of the Cayley plane, of dimension $16$ [@helgason2001].
:::

::: solution exr:rsym-newton
At $X$ let $L_i = \log(X^{-1/2}A_iX^{-1/2}) = U_i\operatorname{diag}(\mu)U_i^{\mathsf{T}}$. Minus the gradient is $S = \sum w_iL_i$. Along the geodesic to $A_i$ the curvature is $-\kappa^2$ times the square of its length in the direction of the entry $(a, b)$, by @exr:rsym-sl3. So the Jacobi fields are multiples of $\sinh$, and this gives the factor $\kappa\coth\kappa$. A step of Newton solves the linear equations $\sum w_iU_i(m_i \circ (U_i^{\mathsf{T}}DU_i))U_i^{\mathsf{T}} = S$ for a symmetric $D$. Here $m_i$ is the matrix of the factors, and $\circ$ is the product entry by entry. Then it replaces $X$ by $X^{1/2}e^DX^{1/2}$.

The function `Newton` in `examples/G8/symmetric` does this. For ten random matrices and the start $A_1$ the lengths of the gradient are as follows.

| Step | $0$ | $1$ | $2$ | $3$ | $4$ |
| --- | --- | --- | --- | --- | --- |
| Newton | $3.43$ | $0.399$ | $1.5 \cdot 10^{-3}$ | $2.7 \cdot 10^{-8}$ | $< 10^{-14}$ |
| @alg:rsym-mean | $3.43$ | $0.951$ | $0.549$ | $0.332$ | $0.210$ |

So Newton needs $4$ steps for the error $10^{-12}$, and @alg:rsym-mean needs $68$. The means of the matrices $CA_iC^{\mathsf{T}}$ and $CXC^{\mathsf{T}}$ agree to $10^{-9}$, as part 3 of @prop:rsym-mean says.
:::

::: solution exr:rsym-lean
The two signs cancel, by `neg_lie` and `lie_neg`.

```lean
example {L : Type*} [LieRing L] [LieAlgebra ℝ L] (θ : L →ₗ⁅ℝ⁆ L) {X Y : L}
    (hX : θ X = -X) (hY : θ Y = -Y) : θ ⁅X, Y⁆ = ⁅X, Y⁆ := by
  rw [LieHom.map_lie, hX, hY, neg_lie, lie_neg, neg_neg]
```
:::
